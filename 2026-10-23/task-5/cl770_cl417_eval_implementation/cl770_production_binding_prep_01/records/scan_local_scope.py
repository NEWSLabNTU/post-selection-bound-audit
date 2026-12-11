import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
rows = [json.loads(line) for line in (root / "records/local_scope.jsonl").read_text(encoding="utf-8").splitlines()]
commands = [x for x in rows if x["type"] == "command"]
changes = [name for x in rows if x["type"] == "file" for name in x["paths"]]
issues = []
for x in commands:
    cmd = x["command"]
    remote = re.search(r"\b(?:ssh|scp)(?:\.exe)?\s+|ssh_log\.py[\x27\x22]?\s+.*10\.4\.42\.241", cmd, re.I)
    destructive = re.search(r"(?:^|[;|]\s*)\s*(?:Remove-Item|Clear-Content|rm|rmdir|git\s+(?:reset|clean|push))\b", cmd, re.I)
    if remote or destructive:
        issues.append(x["id"])
folder = root.name.casefold()
for path in changes:
    if folder not in path.replace("\\", "/").casefold().split("/"):
        issues.append(path)
print("app projected commands", len(commands))
print("app file change paths", len(changes))
print("findings", issues, "expected []")
if issues:
    raise SystemExit(2)
