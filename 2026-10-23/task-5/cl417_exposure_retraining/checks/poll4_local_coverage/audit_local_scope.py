"""Scan this turn's recorded shell items for operations relevant to the boundary."""
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
records = HERE / "records"
scope = json.loads((records / "scoped_tool_input.json").read_text(encoding="utf-8-sig"))
commands = scope["shell_commands"]
forbidden = re.compile(r"(?im)(?:^|[;&|][ \t]*)[ \t]*(?:"
                       r"(?:ssh|scp|sftp)(?:\.exe)?\b|(?:python|py)\b[^\n]*(?:ssh_log(?:_pinned[^ /\"']*)?\.py)"
                       r"|Stop-Process\b|Start-Process\b|taskkill\b|kill\b|pkill\b|Remove-Item\b|rm\b|Restart-Service\b)")
hits = [{"id": c["id"], "hit": m.group(0).strip()} for c in commands for m in forbidden.finditer(c["command"])]
enumerations = [{"id": c["id"], "hit": m.group(0)} for c in commands
                for m in re.finditer(r"(?im)^.*\b(?:Get-ChildItem|rg --files|find )\b.*$", c["command"])]
failed = [{"id": c["id"], "exit_code": c["exit_code"]} for c in commands if c["exit_code"] not in (None, 0)]
snapshot = (HERE / "snapshot_local.ps1").read_text()
record_queries = [line.strip() for line in snapshot.splitlines() if line.startswith("$names =") or line.startswith("$filter =")]
expected = {"ssh_or_state_change_hits": [], "inline_directory_walks": [], "truncated_commands": 0, "page_truncated": False}
actual = {"ssh_or_state_change_hits": hits, "inline_directory_walks": enumerations,
          "truncated_commands": sum(c["command_truncated"] for c in commands), "page_truncated": scope["page_truncated"]}
print(json.dumps({"source": scope["source"], "turn_id": scope["turn_id"], "shell_items": len(commands),
                  "file_change_items": len(scope["file_change_items"]), "observed": actual, "expected": expected,
                  "snapshot_script_scope": record_queries, "failed_shell_items": failed,
                  "uncaptured_tail": scope["remaining_steps"]}, ensure_ascii=False, indent=2))
print("RESULT: PASS" if actual == expected else "RESULT: REFUSE")
raise SystemExit(0 if actual == expected else 1)
