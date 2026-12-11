import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
rows = [json.loads(line) for line in (root / "records/local_scope.jsonl").read_text(encoding="utf-8").splitlines()]
commands = [item for item in rows if item["type"] == "command"]
paths = [name for item in rows if item["type"] == "file" for name in item["paths"]]
issues = []
for item in commands:
    command = item["command"]
    remote = re.search(r"\b(?:ssh|scp)(?:\.exe)?\s+|ssh_log\.py[\x27\x22]?\s+.*10\.4\.42\.241", command, re.I)
    destructive = re.search(r"(?:^|[;|]\s*)\s*(?:Remove-Item|Clear-Content|rm|rmdir|git\s+(?:reset|clean|push))\b", command, re.I)
    if remote or destructive:
        issues.append(item["id"])
for path in paths:
    if root.name.casefold() not in path.replace("\\", "/").casefold().split("/"):
        issues.append(path)
print("app projected commands", len(commands))
print("app file change paths", len(paths))
print("findings observed", issues, "expected []")
if issues:
    raise SystemExit(2)
