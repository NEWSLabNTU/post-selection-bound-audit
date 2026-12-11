"""Audit this dispatch's tool-call inputs without extracting tool outputs."""

import json
from pathlib import Path
import re
import sys


DISPATCH = "DISPATCH_CL436_WOMD_METHODS_LEGENDS_r2.md"
DIGEST = "86cf8ed27708396e1bcbb5a0e5e3a31733e6ea21de1593a19ed2a44f086ba5b2"
RISK = re.compile(r"(?im)(?:^|[;&\n]|cmd:\s*\"|cmd:\s*`)\s*(?:"
                  r"Remove-Item|Move-Item|Stop-Process|Clear-Content|rm|rmdir|mv|del|kill|"
                  r"ssh|scp|Invoke-WebRequest|curl|wget|rg|grep|git\s+push)\b")
RECURSION = re.compile(r"(?i)\b(?:Get-ChildItem|dir)\b[^\n\r]*(?:-Recurse|/s\b)")
LITERAL = re.compile(r"(?i)(?:[\w./\\-]+[/\\])?[\w.-]+\.(?:md|txt|py|yaml|sha256)\b")
SHELL_CALL = re.compile(r"\btools\.exec_command\(\{(?:cmd|workdir)\b")


def main(path):
    active = False
    start = 0
    line_no = 0
    defects = []
    hits = []
    calls = 0
    references = {}
    size = path.stat().st_size
    with path.open("rb") as source:
        while source.tell() < size:
            line_no += 1
            line = source.readline(size - source.tell())
            try:
                entry = json.loads(line)
            except (json.JSONDecodeError, UnicodeError):
                if active:
                    defects.append(line_no)
                continue
            if entry.get("type") != "response_item":
                continue
            payload = entry.get("payload", {})
            if payload.get("type") not in ("custom_tool_call", "function_call"):
                continue
            call = payload.get("input", payload.get("arguments", ""))
            if not isinstance(call, str):
                continue
            shell = bool(SHELL_CALL.search(call)) and "tools.apply_patch(" not in call
            if not active and shell and DISPATCH in call and DIGEST in call and "Test-Path -LiteralPath" in call:
                active, start = True, line_no
            if not active:
                continue
            calls += 1
            if shell and (RISK.search(call.replace("\\n", "\n")) or RECURSION.search(call)):
                hits.append(line_no)
            for filename in set(LITERAL.findall(call)):
                references.setdefault(filename, []).append(line_no)

    print(f"session={path.name} snapshot_bytes={size} lines={start}..{line_no} tool_calls={calls}")
    print(f"dispatch step-0 anchor: expected present | observed {active}")
    print(f"unparsed in-scope records: expected [] | observed {defects}")
    print(f"shell destructive, remote, network and recursive search patterns: expected [] | observed {hits}")
    print("literal names in tool-call inputs, first..last mention (may include editor text)")
    for filename, occurrences in sorted(references.items()):
        print(f"{filename}\t{occurrences[0]}..{occurrences[-1]}")
    print("Coverage limits: expanded variables, script-internal operations, output records, and later calls.")
    return int(not active or bool(defects or hits))


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
