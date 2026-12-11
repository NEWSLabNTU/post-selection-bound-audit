"""Inventory the tool calls of this CL417 turn in the exact local Codex record."""

import json
import re
from pathlib import Path


SOURCE = Path(
    "C:/Users/12254/.codex/sessions/2026/11/24/"
    "rollout-2026-11-24T18-03-07-01a20d02-5a34-7ab1-ba28-11f7ed8c36ea.jsonl"
)
START_MARKER = "DISPATCH_CL417_CPU_REPAIR_1_OF_2.md"
SKILL_MARKER = "research-core/SKILL.md"
AUDIT_NAME = Path(__file__).name
POTENTIALLY_DESTRUCTIVE = re.compile(
    r"(?i)(?<![\w-])(?:rm|rmdir|del|erase|Remove-Item|Move-Item|"
    r"git\s+(?:reset|clean|push)|unlink|rmtree|pkill|kill|sudo)(?![\w-])"
)
PATH = re.compile(r"""[\w./:-]+\.(?:py|md|txt|jsonl?|sh|sha256|diff|h5|pkl)\b""")


def emit(**row):
    print(json.dumps(row, ensure_ascii=True, sort_keys=True))


def main():
    seen_start = False
    calls = 0
    hits = 0
    for line_no, line in enumerate(SOURCE.open(encoding="utf-8"), 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue  # The live session's final line can still be written.
        call = row.get("payload", {})
        if row.get("type") != "response_item" or call.get("type") not in {
            "custom_tool_call", "function_call",
        }:
            continue
        raw = call.get("input", call.get("arguments", ""))
        if not isinstance(raw, str):
            raw = json.dumps(raw)
        if not seen_start:
            if START_MARKER not in raw or SKILL_MARKER not in raw:
                continue
            seen_start = True
            emit(source=str(SOURCE), start_line=line_no, scope="current CL417 CPU repair tool calls")
        if AUDIT_NAME in raw:
            emit(stop_before_line=line_no, coverage="tool call inputs before this audit")
            break
        calls += 1
        matches = sorted(set(POTENTIALLY_DESTRUCTIVE.findall(raw)))
        hits += bool(matches)
        paths = sorted(set(PATH.findall(raw.replace("\\", "/"))))
        remote = "10.4.42.241 --script" in raw or "require_escalated" in raw
        emit(
            line=line_no, tool=call.get("name"), paths=paths,
            destructive_pattern_matches=matches, remote_or_escalation_marker=remote,
        )
    if not seen_start:
        raise RuntimeError("No tool call for this dispatch and skill in the named session")
    emit(
        inspected_tool_calls=calls, calls_with_destructive_pattern=hits,
        limitations="Embedded program behavior and unexpanded variables require manual evidence mapping.",
    )


if __name__ == "__main__":
    main()
