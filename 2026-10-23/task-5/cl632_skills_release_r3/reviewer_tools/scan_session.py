#!/usr/bin/env python3
"""scan_session.py v3 (2026-11-23) - shared rule-12 scan and premise base list for Claude Code sessions.
Generalised from the CL628 executor's scan_rule12_cl628.py (SHA-256 091e3cbf...).

python3 scan_session.py --transcript <session .jsonl> --start-marker <text> --out <new output file>
Refuses (exit 2) when the output exists, the transcript is empty, or the start marker is never found.
Reports coverage: lines read, malformed lines, sidechain (subagent) records, first and last timestamps.
Not covered: transcripts of other sessions, subagent transcripts kept in separate files, Codex sessions, output ranges inside the ssh wrapper's own logs
(the executor cites those by hand), and paths built by shell expansion at run time.
"""
import argparse, json, os, re, sys

PAT = re.compile(r"(\brm\b|\brmdir\b|\bmv\b|\bmove\b|Remove-Item|Move-Item|\bkill\b|Stop-Process|taskkill|"
                 r"Set-Content|Out-File|>\s*[^&>]|\bdel\b)", re.I)
PATHS = re.compile(r"([A-Za-z]:\\[^\s\"'`|<>]+|/(?:home|mnt|data|tmp)/[^\s\"'`|<>;]+|(?:\./|\.\./)[^\s\"'`|<>;]+|\b[\w.-]+(?:/[\w.-]+)*\.(?:py|sh|md|json|jsonl|txt|csv|yaml|yml|cfg|h5|pt|pkl|npz|log)\b)")

ap = argparse.ArgumentParser()
ap.add_argument("--transcript", required=True)
ap.add_argument("--start-marker", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()
if os.path.exists(a.out):
    print("STOP: output exists; choose a new file name"); sys.exit(2)

n_lines = malformed = sidechain = 0
first_ts = last_ts = None
calls, started = [], False
for line in open(a.transcript, encoding="utf-8"):
    n_lines += 1
    try:
        o = json.loads(line)
    except Exception:
        malformed += 1
        continue
    ts = o.get("timestamp")
    if ts:
        first_ts = first_ts or ts; last_ts = ts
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
            calls.append((c.get("name"), c.get("input", {}), s, bool(o.get("isSidechain")), ts))
            sidechain += bool(o.get("isSidechain"))
if n_lines == 0:
    print("STOP: empty transcript"); sys.exit(2)
if not started:
    print(f"STOP: start marker not found in {n_lines} lines; no coverage"); sys.exit(2)

out = ["## coverage", f"transcript: {a.transcript}", f"lines read: {n_lines}; malformed: {malformed}",
       f"first/last timestamp in file: {first_ts} / {last_ts}", f"start marker: {a.start_marker}",
       f"tool calls from the marker: {len(calls)} (of which subagent sidechain: {sidechain})",
       "not covered: other sessions; subagent transcripts in separate files; Codex sessions; ssh-wrapper output ranges (cite by hand); shell-expanded paths",
       "", "## destructive-command scan"]
hits, read_, written, run, ssh = 0, set(), set(), set(), []
for i, (n, inp, s, side, ts) in enumerate(calls, 1):
    flags = []
    cmd = inp.get("command", "") if isinstance(inp, dict) else ""
    if n in ("Bash", "PowerShell"):
        flags += [f"cmd:{m}" for m in sorted(set(x.group(0).strip() for x in PAT.finditer(cmd)))]
        run.update(PATHS.findall(cmd))
        if re.search(r"\bssh\b|ssh_log", cmd):
            ssh.append(f"{i:03d} {ts} {cmd}")
    if n == "Read":
        read_.add(inp.get("file_path", ""))
    if n in ("Write", "Edit", "NotebookEdit"):
        fp = inp.get("file_path", "")
        written.add(fp)
        flags.append(f"{n.lower()}:{fp}")
    if flags:
        hits += 1
    out.append(f"{i:03d} {ts} {n}{' [subagent]' if side else ''} flags={flags} :: {s if flags else s[:300]}")
out.append(f"flagged calls: {hits}")
out += ["", "## premise base list (mark each row premise / context / tooling)",
        "### read", *sorted(read_), "### written", *sorted(written), "### paths in shell commands", *sorted(run),
        "### ssh calls (cite the SSH-record file and line range for each)", *ssh]
open(a.out, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[:8])); print(f"... written to {a.out}")
