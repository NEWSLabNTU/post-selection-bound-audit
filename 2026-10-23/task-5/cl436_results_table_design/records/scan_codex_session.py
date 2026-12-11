"""Inventory command calls in the one Codex transcript named on the command line."""

import json
from pathlib import Path
import re
import sys


DISRUPTIVE = re.compile(
    r"(?im)(?:^|[;&\n])\s*(?:(?:Remove-Item|Move-Item|Clear-Content|Stop-Process|"
    r"rm|rmdir|mv|del|kill|ssh|scp)\b|git\s+(?:push|reset|clean)\b)"
)
SHELL_MODE = re.compile(r"\btools\.exec_command\s*\(")
LITERAL_FILES = re.compile(
    r"""(?i)(?:[\w.-]+[/\\])+[\w.-]+\.(?:md|txt|py|jsonl|json)|"""
    r"""\b(?:DISPATCH_CL436_RESULTS_TABLE_DESIGN|CLAIMS_DISPATCH_CL436_RESULTS_TABLE_DESIGN_2|"""
    r"""RULING_CL436_TABLE_DESIGN_SCOPE_01|CLAIMS_RULING_CL436_TABLE_DESIGN_SCOPE_01)\.(?:md|txt)"""
)


def main(path):
    calls = 0
    commands = 0
    flagged = []
    scope_event = []
    refs = {}
    unparsed = []
    total = 0
    with path.open(encoding="utf-8") as transcript:
        for total, raw in enumerate(transcript, 1):
            try:
                row = json.loads(raw)
            except json.JSONDecodeError:
                unparsed.append(total)
                continue
            if row.get("type") != "response_item":
                continue
            payload = row.get("payload", {})
            if payload.get("type") not in ("custom_tool_call", "function_call"):
                continue
            calls += 1
            command = payload.get("input", payload.get("arguments", ""))
            if not isinstance(command, str):
                command = json.dumps(command)
            if SHELL_MODE.search(command):
                commands += 1
                if DISRUPTIVE.search(command.replace("\\n", "\n")):
                    flagged.append(total)
                if "rg --files --hidden" in command:
                    scope_event.append(total)
            for reference in LITERAL_FILES.findall(command):
                refs.setdefault(reference, []).append(total)
    print(f"session={path.name} | lines=1..{total}")
    print(f"parse errors: expected no interior errors | observed {unparsed}")
    print(f"tool calls={calls} | calls with exec_command={commands}")
    print(f"shell delete/move/stop/SSH/push patterns: expected [] | observed {flagged}")
    print(f"known initial recursive listing: expected 1 | observed {len(scope_event)} | lines={scope_event}")
    print("tool calls with literal paths, first and last mention")
    for name, line_numbers in sorted(refs.items()):
        print(f"{name}\t{line_numbers[0]}..{line_numbers[-1]}")
    print("Uncovered: shell expansions, commands inside script bodies, paths in tools' results, "
          "connector document bodies, and calls after this snapshot. Classify references by actual use manually.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
