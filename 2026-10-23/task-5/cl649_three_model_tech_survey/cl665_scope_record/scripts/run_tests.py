#!/usr/bin/env python3
"""CL665 part B: pass / must-fail cases for the scope record checks.

T1 (B1, must fail)  shared scan on an empty record -> non-zero exit.
T2 (B2, must pass)  classifier on a small scan output with task-directory paths only -> OUTSIDE = 0.
T3 (B2, must fail)  copy of a real scan output with ONE added path outside the task directory ->
                    the classifier lists exactly that path as OUTSIDE and the OUTSIDE count rises by 1.
T4 (B3)             direct reading of a small record whose first call lacks the marker and whose
                    third call reads a path outside the task directory -> 'calls before marker' = 1
                    and that path is listed as OUTSIDE.

usage: run_tests.py --scan-tool <scan_session.py> --real-scan <one real scan output> --work <new dir>
Each case prints observed and expected; exit 1 if any case does not behave as stated.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCOPE = os.path.join(HERE, "scope_paths.py")
TASK = r"D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey"
FAKE_OUT = r"D:\Codex\2026-10-23\task-5\cl000_fixture_other_task\note_fixture.md"


def run(args):
    p = subprocess.run([sys.executable, "-I"] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout + p.stderr


def outside_count(text, label):
    m = re.search(r"\[(?:scan|direct)\] %s: distinct paths INSIDE=(\d+) OUTSIDE=(\d+)" % re.escape(label), text)
    return int(m.group(2)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scan-tool", required=True)
    ap.add_argument("--real-scan", required=True)
    ap.add_argument("--work", required=True)
    a = ap.parse_args()
    if os.path.exists(a.work):
        print("STOP: work dir exists; choose a new one")
        sys.exit(2)
    os.makedirs(a.work)
    ok = True

    # T1
    empty = os.path.join(a.work, "t1_empty_record.jsonl")
    open(empty, "w", encoding="utf-8").close()
    rc, out = run([a.scan_tool, "--transcript", empty, "--start-marker", "cl649_three_model_tech_survey",
                   "--out", os.path.join(a.work, "t1_scan_out.txt")])
    good = rc != 0 and not os.path.exists(os.path.join(a.work, "t1_scan_out.txt"))
    print(f"T1 empty record: observed rc={rc}, output file written={os.path.exists(os.path.join(a.work, 't1_scan_out.txt'))}; "
          f"expected rc != 0 and no output -> {'OK' if good else 'NOT AS EXPECTED'} :: {out.strip()[:120]}")
    ok &= good

    # T2
    t2 = os.path.join(a.work, "t2_inside_only_scan.txt")
    with open(t2, "w", encoding="utf-8", newline="\n") as f:
        f.write("## coverage\nlines read: 3; malformed: 0\ntool calls from the marker: 2 (of which subagent sidechain: 2)\n\n"
                "## destructive-command scan\n"
                "001 2026-01-01T00:00:00Z Read [subagent] flags=[] :: " + json.dumps({"file_path": TASK + r"\repos\NDPNet\train.py"}) + "\n"
                "002 2026-01-01T00:00:01Z Grep [subagent] flags=[] :: " + json.dumps({"pattern": "x", "path": TASK + r"\repos\NDPNet"}) + "\n"
                "flagged calls: 0\n\n## premise base list\n### read\n" + TASK + r"\repos\NDPNet\train.py" + "\n")
    rc, out = run([SCOPE, "classify-scan", "--out", os.path.join(a.work, "t2.tsv"), f"t2={t2}"])
    oc = outside_count(out, "t2")
    good = rc == 0 and oc == 0
    print(f"T2 inside-only scan output: observed rc={rc} OUTSIDE={oc}; expected rc=0 OUTSIDE=0 -> {'OK' if good else 'NOT AS EXPECTED'}")
    ok &= good

    # T3
    base = open(a.real_scan, encoding="utf-8").read()
    t3a = os.path.join(a.work, "t3_real_copy.txt")
    t3b = os.path.join(a.work, "t3_real_copy_plus_one_outside.txt")
    open(t3a, "w", encoding="utf-8", newline="\n").write(base)
    open(t3b, "w", encoding="utf-8", newline="\n").write(base + FAKE_OUT + "\n")
    rc_a, out_a = run([SCOPE, "classify-scan", "--out", os.path.join(a.work, "t3a.tsv"), f"t3={t3a}"])
    rc_b, out_b = run([SCOPE, "classify-scan", "--out", os.path.join(a.work, "t3b.tsv"), f"t3={t3b}"])
    oa, ob = outside_count(out_a, "t3"), outside_count(out_b, "t3")
    listed = ("OUTSIDE " + FAKE_OUT.lower()) in out_b
    listed_before = ("OUTSIDE " + FAKE_OUT.lower()) in out_a
    good = rc_a == 0 and rc_b == 0 and oa is not None and ob == oa + 1 and listed and not listed_before
    print(f"T3 one added outside path: observed OUTSIDE before={oa} after={ob}, added path listed after={listed}, listed before={listed_before}; "
          f"expected after = before + 1, listed after, not listed before -> {'OK' if good else 'NOT AS EXPECTED'}")
    ok &= good

    # T4
    t4 = os.path.join(a.work, "t4_record.jsonl")
    recs = [
        {"timestamp": "2026-01-01T00:00:00Z", "isSidechain": True, "message": {"role": "assistant", "content": [
            {"type": "tool_use", "id": "u1", "name": "ToolSearch", "input": {"query": "select:Grep"}}]}},
        {"timestamp": "2026-01-01T00:00:01Z", "isSidechain": True, "message": {"role": "assistant", "content": [
            {"type": "tool_use", "id": "u2", "name": "Read", "input": {"file_path": TASK + r"\repos\NDPNet\train.py"}}]}},
        {"timestamp": "2026-01-01T00:00:02Z", "isSidechain": True, "message": {"role": "assistant", "content": [
            {"type": "tool_use", "id": "u3", "name": "Read", "input": {"file_path": FAKE_OUT}}]}},
        {"timestamp": "2026-01-01T00:00:03Z", "isSidechain": True, "message": {"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": "u3", "content": "fixture result text"}]}},
    ]
    with open(t4, "w", encoding="utf-8", newline="\n") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    rc, out = run([SCOPE, "direct", "--marker", "cl649_three_model_tech_survey", "--out", os.path.join(a.work, "t4.tsv"), f"t4={t4}"])
    m = re.search(r"calls before marker '[^']*'=(\d+)", out)
    pre = int(m.group(1)) if m else None
    oc = outside_count(out, "t4")
    listed = ("OUTSIDE " + FAKE_OUT.lower()) in out and "fixture result text" in out
    good = rc == 0 and pre == 1 and oc == 1 and listed
    print(f"T4 direct reading: observed rc={rc} calls_before_marker={pre} OUTSIDE={oc} path+result listed={listed}; "
          f"expected rc=0, 1, 1, listed -> {'OK' if good else 'NOT AS EXPECTED'}")
    ok &= good

    print("TESTS: " + ("ALL AS EXPECTED" if ok else "AT LEAST ONE NOT AS EXPECTED"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
