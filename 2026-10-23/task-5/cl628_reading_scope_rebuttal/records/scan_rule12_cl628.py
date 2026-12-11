"""Rule-12 scan: all tool calls in this session's transcript from the first call that mentions
DISPATCH_FABLE52_API_CL628 (i.e. after the CL623 report) to the end of the file."""
import json, os, re, sys
TR = os.path.join(os.path.expanduser("~"), ".claude", "projects", "D--Codex-NewsLab-RTX5090----",
                  "35dd0d6a-4aa6-4fbe-8ec3-526783734acf.jsonl")
OUTF = os.path.join(r"D:\Codex\2026-10-23\task-5\cl628_reading_scope_rebuttal\records", "scan_rule12_cl628.out.txt")
PAT = re.compile(r"(\brm\b|\brmdir\b|\bmv\b|\bmove\b|Remove-Item|Move-Item|\bkill\b|Stop-Process|taskkill|"
                 r"Set-Content|Out-File|>\s*[^&>]|\bdel\b)", re.I)
DELIVERED = re.compile(r"(response_fable52\\|RESPONSE_CL6|raw_response|META\.json|check_|call_cl6|scan_rule12)", re.I)
calls, started = [], False
for line in open(TR, encoding="utf-8"):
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
        if not started and "DISPATCH_FABLE52_API_CL628" in s:
            started = True
        if started:
            calls.append((c.get("name"), s))
lines = [f"transcript: {TR}", f"scope: tool calls from first mention of DISPATCH_FABLE52_API_CL628 to end; n_calls={len(calls)}"]
hits = 0
for i, (n, s) in enumerate(calls, 1):
    flags = []
    if n in ("Bash", "PowerShell"):
        cmd = json.loads(s).get("command", "")
        flags += [f"cmd:{m}" for m in sorted(set(x.group(0).strip() for x in PAT.finditer(cmd)))]
    if n in ("Write", "Edit"):
        fp = json.loads(s).get("file_path", "")
        flags.append(f"{n.lower()}:{fp}")
    if flags:
        hits += 1
    lines.append(f"{i:03d} {n} flags={flags} :: {s[:300]}")
lines.append(f"flagged calls: {hits}")
open(OUTF, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
