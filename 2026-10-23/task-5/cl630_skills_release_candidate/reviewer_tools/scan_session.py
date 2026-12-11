#!/usr/bin/env python3
"""scan_session.py - shared rule-12 scan and premise base list for Claude Code sessions (v1, 2026-11-23).
Generalised from the CL628 executor's scan_rule12_cl628.py (SHA-256 091e3cbf...).

python3 scan_session.py --transcript <session .jsonl> --start-marker <text> --out <output file (new)>
"""
import argparse, json, os, re, sys

PAT = re.compile(r"(\brm\b|\brmdir\b|\bmv\b|\bmove\b|Remove-Item|Move-Item|\bkill\b|Stop-Process|taskkill|"
                 r"Set-Content|Out-File|>\s*[^&>]|\bdel\b)", re.I)
PATHS = re.compile(r"([A-Za-z]:\\[^\s\"'`|<>]+|/(?:home|mnt|data|tmp)/[^\s\"'`|<>;]+)")

ap = argparse.ArgumentParser()
ap.add_argument("--transcript", required=True)
ap.add_argument("--start-marker", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()
if os.path.exists(a.out):
    sys.exit("STOP: output exists; choose a new file name (rule: no overwrite)")

calls, started = [], False
for line in open(a.transcript, encoding="utf-8"):
    try:
        o = json.loads(line)
    except Exception:
        continue
    msg = o.get("message") or {}
    if msg.get("role") != "assistant" or not isinstance(msg.get("content"), list):
        continue
    for c in msg["content"]:
        if c.get("type") != "tool_use":
            continue
        s = json.dumps(c.get("input", {}), ensure_ascii=False)
        if not started and a.start_marker in s:
            started = True
        if started:
            calls.append((c.get("name"), c.get("input", {}), s))

out = [f"transcript: {a.transcript}", f"start marker: {a.start_marker}", f"n_calls: {len(calls)}", "", "## destructive-command scan"]
hits, read_, written, run, ssh = 0, set(), set(), set(), []
for i, (n, inp, s) in enumerate(calls, 1):
    flags = []
    cmd = inp.get("command", "") if isinstance(inp, dict) else ""
    if n in ("Bash", "PowerShell"):
        flags += [f"cmd:{m}" for m in sorted(set(x.group(0).strip() for x in PAT.finditer(cmd)))]
        for p in PATHS.findall(cmd):
            run.add(p)
        if re.search(r"\bssh\b|ssh_log", cmd):
            ssh.append(f"{i:03d} {cmd[:300]}")
    if n == "Read":
        read_.add(inp.get("file_path", ""))
    if n in ("Write", "Edit", "NotebookEdit"):
        fp = inp.get("file_path", "")
        written.add(fp)
        flags.append(f"{n.lower()}:{fp}")
    if flags:
        hits += 1
    out.append(f"{i:03d} {n} flags={flags} :: {s[:300]}")
out.append(f"flagged calls: {hits}")
out += ["", "## premise base list (executor marks each row premise / context / tooling)",
        "### read", *sorted(read_), "### written", *sorted(written), "### paths in shell commands", *sorted(run),
        "### ssh calls (cite the SSH-record file and line range for each)", *ssh]
open(a.out, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[:8])); print(f"... written to {a.out}")
