"""Audit the specified Codex transcript using tool-call inputs and metadata."""

import json
from pathlib import Path
import re
import sys


DISRUPTIVE = re.compile(
    r"(?im)(?:^|[;&\n]|cmd:\s*[\"`])\s*(?:(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|"
    r"rm|rmdir|mv|del|kill|ssh|scp)\b|git\s+(?:push|reset|clean)\b)"
)
SHELL = re.compile(r"\btools\.exec_command\s*\(")
KNOWN_EVENTS = {
    "01 root recursive names": "rg --files --hidden",
    "02 root recursive text": "propriate diagnostic for|Count excluded scenes|129",
}
TASK_REF = re.compile(
    r"(?i)\b(?:cl436_results_table_design|cl635_skills_release_active|cl637_reviewer_tools_v4|"
    r"cl430_womd_reader_spec/out|cl428_womd_addendum04_freeze|cl436_womd_reader_implementation)"
    r"[/\\][\w./\\-]+\.(?:md|txt|py|ps1)(?![\w.])|"
    r"\b(?:DISPATCH_CL436_RESULTS_TABLE_DESIGN|RULING_CL436_TABLE_[A-Z_0-9]+|"
    r"CLAIMS_(?:DISPATCH_CL436_RESULTS_TABLE_DESIGN_2|RULING_CL436_TABLE_[A-Z_0-9]+))\.(?:md|txt)(?![\w.])"
)


def main(path):
    n_call = n_shell = total = 0
    not_json = []
    flagged = []
    scope_events = {label: [] for label in KNOWN_EVENTS}
    refs = {}
    # Keep the exact byte boundary of SESSION_SCAN_04.txt for the locator correction.
    size = 2953430
    if path.stat().st_size < size:
        raise ValueError("Transcript is shorter than the original scan snapshot")
    with path.open("rb") as transcript:
        while transcript.tell() < size:
            line = transcript.readline(size - transcript.tell())
            total += 1
            if not line.endswith(b"\n"):
                not_json.append(total)
                break
            try:
                entry = json.loads(line)
            except (json.JSONDecodeError, UnicodeError):
                not_json.append(total)
                continue
            if entry.get("type") != "response_item":
                continue
            payload = entry.get("payload", {})
            if payload.get("type") not in ("custom_tool_call", "function_call"):
                continue
            n_call += 1
            call = payload.get("input", payload.get("arguments", ""))
            if not isinstance(call, str):
                call = json.dumps(call)
            if SHELL.search(call):
                n_shell += 1
                if DISRUPTIVE.search(call.replace("\\n", "\n")):
                    flagged.append(total)
                if "rg --files --hidden -g" in call:
                    scope_events["01 root recursive names"].append(total)
                if "rg -n 'Each row identifies|quantity table contains|" in call and KNOWN_EVENTS["02 root recursive text"] in call:
                    scope_events["02 root recursive text"].append(total)
            for name in TASK_REF.findall(call):
                refs.setdefault(name.replace("\\", "/"), []).append(total)
    print(f"session={path.name} | bytes=1..{size} | lines=1..{total}")
    print(f"unparsed lines: expected [] | observed {not_json}")
    print(f"tool calls={n_call} | calls containing exec_command={n_shell}")
    print(f"direct delete/move/stop/SSH/push patterns: expected [] | observed {flagged}")
    for label, matches in scope_events.items():
        print(f"{label}: expected 1 | observed {len(matches)} | lines={matches}")
    print("fixed task path prefixes in tool-call inputs, first..last mention")
    for name, indices in sorted(refs.items()):
        print(f"{name}\t{indices[0]}..{indices[-1]}")
    print("Uncovered: interpolated paths, command bodies in workspace scripts and later calls. "
          "Tool outputs were excluded from extraction.")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
