# -*- coding: utf-8 -*-
"""Single-approval readback walk (TEST ONLY; policy COPY; 241 site profile; no server contact).

Context (2026-11-13): qout1001 k=1 was launched under BATCH_LIVE5 and finished. Its readback r1 clock call through
the batch wrapper failed ("round trip is too long"), so by RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7 that action does not
run under the batch. The user chose option A: a per-rerun user approval (RERUN_APPROVAL_SCHEMA, the standard
single-approval path) naming the same plan SHAs, after a Codex review relayed by the user.

This walk checks that path end to end on a copy, before the review:
- `build`: a copy of the live policy; single-approval bindings built by `build_single` (the function the real run
  uses) from BATCH_LIVE5/B_qout1001: every file except the batch member record and the spec reference, plus a scope
  note appended to the approval draft; the launch's runner SUMMARY copied byte-identical into the copy's record root;
  a synthetic review (TEST) covering the executor's required files and every plan; the real finalize; a synthetic
  token reply (TEST) as RERUN_APPROVAL.json.
- `run`: the real probe tool with an injected SSH runner replaying the real 241 probe q6r1_p output; the real clock
  tool with an injected `date`; a real VPN record (argument, made just before); the real executor v14 for readback1
  with the real monitor record m3; the real gate child (init, open) on the copy; the real runner in-process up to an
  injected SSH Popen that saves the payload and exits 255 ("TEST WALK: no SSH").
Declared test patch: amended_state is decided on the LIVE policy and record root (read-only) -- the exact call the
real run makes -- because the classifier cannot re-verify live readbacks against a policy copy.
usage: python -I -B walk_single_rb241_v1.py build <label>
       python -I -B walk_single_rb241_v1.py run <label> <vpn_label>     (within 3 min of the real VPN record)
"""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import execute_delegated_action_v14 as ex  # noqa: E402
import prepare_rerun_v1 as prep  # noqa: E402
import amended_state_v1 as amended  # noqa: E402

c, coexist = ex.c, ex.coexist
from a4_action_wire_v3 import canonical, digest, now  # noqa: E402

SOURCE = HERE / "BATCH_LIVE5" / "B_qout1001"
ENTRY = "a4_dr_qout1001"
PROBE_SOURCE = c.B3 / "POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/q6r1_p/stdout.txt"  # real, 05:20Z
SKIP = {"RERUN_APPROVAL.json", "BATCH_SPEC_REF.json", "APPROVAL_REQUEST_TEXT.md"}
SCOPE_NOTE = (
    "\n\n本次请求的范围（2026-11-13，用户选择方案 A）：qout1001 k=1 已在 BATCH_LIVE5 下启动（%s，LAUNCHED），"
    "训练已结束。它的 readback r1 在批次封装下的时钟调用失败（round trip is too long），按 "
    "RERUN_BATCH_APPROVAL_DESIGN_V4 §3.7，该动作不在批次下运行。本批准只用于这个 run 的 readback r1–r3，"
    "计划与批次成员 B_qout1001 中的计划逐字节相同（SHA 不变）。launch 已经执行；执行器的 init 认领规则不允许第二次 "
    "launch，本批准也不授权任何新的 launch。readback 之后，qout1002、qout1003 仍按 BATCH_LIVE5 的批准进行。" % ENTRY)
STUB = r'''
import sys
open(sys.argv[1], "wb").write(sys.stdin.buffer.read())
sys.stderr.write("TEST WALK: no SSH (injected Popen)\n")
sys.exit(255)
'''


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(value if isinstance(value, bytes) else canonical(value))
    return {"path": str(path.resolve()), "sha256": digest(path.read_bytes())}


def build_single(src, dst):
    """Single-approval bindings from a batch member's bindings: the same plan files (byte-identical), window,
    coexistence records, manifest, state and task controls; no member record; the scope note on the draft."""
    src, dst = Path(src), Path(dst)
    dst.mkdir(parents=True, exist_ok=False)
    for path in sorted(src.iterdir()):
        if path.name in SKIP:
            continue
        if path.is_dir():
            shutil.copytree(path, dst / path.name)
        else:
            (dst / path.name).write_bytes(path.read_bytes())
    draft = (dst / "APPROVAL_REQUEST_DRAFT.md").read_text(encoding="utf-8")
    (dst / "APPROVAL_REQUEST_DRAFT.md").write_bytes((draft + SCOPE_NOTE).encode("utf-8"))
    return dst


def required_files(b):
    """What the executor's check_review requires for a single approval, plus every plan, request and the manifest."""
    window = json.loads((b / ex.WINDOW_FILE).read_bytes())
    records = ex.coexistence_records(window, b)
    req = {str(Path(ex.__file__).resolve()): c.sha(ex.__file__),
           str((b / ex.WINDOW_FILE).resolve()): c.sha(b / ex.WINDOW_FILE),
           **{str(p.resolve()): c.sha(p) for p in (ex.GATE, ex.RUNNER)},
           **{item[k]["path"]: item[k]["sha256"] for item in records.values() for k in ("decision", "reply")}}
    for name in ("LAUNCH", "READBACK_R1", "READBACK_R2", "READBACK_R3"):
        for suffix in ("_FINAL.json", "_REQUEST.md"):
            p = (b / (name + suffix)).resolve()
            req[str(p)] = c.sha(p)
    manifest = json.loads((b / "MANIFEST.json").read_bytes())
    req[str((b / "MANIFEST.json").resolve())] = c.sha(b / "MANIFEST.json")
    req[manifest["amended_state"]["path"]] = manifest["amended_state"]["sha256"]
    req[str((b / "APPROVAL_REQUEST_DRAFT.md").resolve())] = c.sha(b / "APPROVAL_REQUEST_DRAFT.md")
    return req


def folder(label):
    return HERE / "test-evidence" / ("ws_" + label)


def build(label):
    w = folder(label)
    w.mkdir(parents=True, exist_ok=False)
    (w / "policy.json").write_bytes(c.LIVE_POLICY.read_bytes())
    b = build_single(SOURCE, w / "single")
    summary = HERE / "A4_ACTIONS" / ENTRY / "ATTEMPT1" / "SUMMARY.json"
    write(b / "A4_ACTIONS" / ENTRY / "ATTEMPT1" / "SUMMARY.json", summary.read_bytes())
    review = w / "review"
    write(review / "REQUEST_RECORD.json", {"files": required_files(b), "note": "TEST WALK synthetic review"})
    review_pin = write(review / "RESPONSE_TEXT.md", b"VERDICT: PASS\nREVIEWED_REQUEST_SHA256: "
                       + c.sha(review / "REQUEST_RECORD.json").encode() + b"\n\nTEST WALK synthetic review.\n")
    request_pin = {"path": str((review / "REQUEST_RECORD.json").resolve()), "sha256": c.sha(review / "REQUEST_RECORD.json")}
    prep.finalize(b, review)
    text = (b / "APPROVAL_REQUEST_TEXT.md").read_text(encoding="utf-8")
    shas = {k: c.sha(b / f) for k, f in (("launch", "LAUNCH_FINAL.json"), ("readback1", "READBACK_R1_FINAL.json"),
                                         ("readback2", "READBACK_R2_FINAL.json"), ("readback3", "READBACK_R3_FINAL.json"))}
    asked = now() - timedelta(minutes=2)
    manifest = json.loads((b / "MANIFEST.json").read_bytes())
    write(b / ex.RERUN_APPROVAL, {
        "schema": c.RERUN_APPROVAL_SCHEMA, "run_id": manifest["run_id"], "k": manifest["k"],
        "manifest_sha256": c.sha(b / "MANIFEST.json"), "plan_sha256": shas, "request_verbatim": text,
        "user_reply_verbatim": c.approval_token(c.approval_body(text)), "requested_at_utc": asked.isoformat(),
        "replied_at_utc": (asked + timedelta(seconds=30)).isoformat(), "review_response": review_pin,
        "review_request": request_pin, "reviewer": "TEST WALK synthetic"})
    same = {f: c.sha(SOURCE / f) == c.sha(b / f) for f in ("LAUNCH_FINAL.json", "READBACK_R1_FINAL.json",
                                                         "READBACK_R2_FINAL.json", "READBACK_R3_FINAL.json",
                                                         "MANIFEST.json", "WINDOW_CONFIRMATION.json")}
    print(json.dumps({"walk": str(w), "plans": shas, "byte_identical_to_member": same}, indent=1))


def run(label, vpn_label):
    import readonly_server_probe_v2 as probe_tool
    import clock241_v1 as clock_tool
    import a4_action_runner_v24 as runner
    w = folder(label)
    b = w / "single"
    stamp = time.strftime("%H%M%S")
    pl, cl = "TESTWS_P%s" % stamp, "TESTWS_C%s" % stamp
    stdout = PROBE_SOURCE.read_bytes()
    counts = {"probe_ssh": 0, "clock_ssh": 0, "action_ssh": 0}
    real_run = subprocess.run

    def probe_ssh(argv, **kwargs):
        counts["probe_ssh"] += 1
        return subprocess.CompletedProcess(argv, 0, stdout, b"")

    def clock_ssh(argv, **kwargs):
        if "date" not in " ".join(str(a) for a in argv):
            return real_run(argv, **kwargs)
        counts["clock_ssh"] += 1
        return subprocess.CompletedProcess(argv, 0, ("%.9f\n" % time.time()).encode(), b"")

    probe_tool.main(pl, runner=probe_ssh)
    write(ex.PROBES / pl / "INSPECTION.json", {
        "probe_label": pl, "stdout_sha256": digest(stdout), "verdict": "CLEAR",
        "inspected_by": "Claude Opus 5.5 (TEST WALK: real 241 probe q6r1_p output replayed through the probe tool)"})
    with patch.object(clock_tool.subprocess, "run", clock_ssh):
        clock_tool.main(cl)
    payloads = w / "payloads"
    payloads.mkdir(exist_ok=True)
    out = {"action": "readback1", "probe": pl, "clock": cl, "vpn": vpn_label}

    def popen(argv, **kwargs):
        counts["action_ssh"] += 1
        return subprocess.Popen([sys.executable, "-I", "-c", STUB, str(payloads / "readback1_payload.bin")], **kwargs)

    def process(argv, capture_output=True, timeout=None, shell=False):
        if str(ex.RUNNER) in [str(a) for a in argv]:
            args = [str(a) for a in argv][[str(a) for a in argv].index(str(ex.RUNNER)) + 1:]
            o, e = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
                code = runner.main(args, popen=popen)
            out["runner_stderr"] = e.getvalue()[-300:]
            return subprocess.CompletedProcess(argv, code, o.getvalue().encode(), e.getvalue().encode())
        return subprocess.run(argv, capture_output=capture_output, timeout=timeout, shell=shell)

    real_decide = amended.decide
    live_decide = lambda policy_path, record_root: real_decide(c.LIVE_POLICY, HERE / "A4_ACTIONS")  # declared patch
    review = json.loads((b / ex.RERUN_APPROVAL).read_bytes())["review_response"]["path"]
    with patch.object(amended, "decide", live_decide):
        code = ex.main("readback1", review, pl, vpn_label, cl, policy_path=w / "policy.json", process=process,
                       out_root=w / "EXECUTION", bindings=b, probe_root=ex.PROBES, vpn_root=ex.VPNS,
                       clock_root=clock_tool.ROOT, monitor_label="m3", monitor_root=HERE / "MONITORS",
                       calls_root=w / "calls")
    steps = []
    for f in sorted((w / "EXECUTION").rglob("STEPS.json")):
        steps += [(s["step"], s["outcome"], s.get("error")) for s in json.loads(f.read_bytes())]
    out.update(executor_exit=code, counts=counts, steps=[s[:2] for s in steps],
               not_ok=[s for s in steps if s[1] != "OK"][-6:],
               reached=[s[0] for s in steps if s[0] in ("approval_precheck", "init", "open", "runner")])
    policy = json.loads((w / "policy.json").read_bytes())
    out["copy_policy_r1"] = {k: (policy.get(ENTRY + "_r1") or {}).get(k) for k in ("status", "completed_action")}
    write(w / "WALK_RESULT.json", out)
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    c.require(counts["action_ssh"] == 1 and "runner" in out["reached"], "the readback did not reach the injected SSH")


if __name__ == "__main__":
    if sys.argv[1:2] == ["build"]:
        build(sys.argv[2])
    elif sys.argv[1:2] == ["run"]:
        run(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
