"""Scan only this CL1027 turn export and named local deliverables."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent
records = root / 'records'
rows = [json.loads(s) for s in (records/'turn_scope.jsonl').read_text('utf8').splitlines()]
risk = re.compile(r'(?i)(?:^|[\s;|&])(?:rm|rmdir|del|remove-item|move-item|kill|stop-process|ssh|scp|rsync|sudo|git\s+(?:push|clean|reset))\b')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

with (records/'premises.tsv').open('x', encoding='utf8') as out:
    for n, row in enumerate(rows, 1):
        cmd = row.get("cmd","").strip("'\"")
        if risk.search(cmd):
            print("candidate destructive/remote command", n, cmd[:180])
        role = "tool"
        if 'Get-Content' in cmd or 'rg ' in cmd or 'Get-FileHash' in cmd:
            role = "context"
        if 'inventory.py' in cmd or 'dev35_ast' in cmd:
            role = "premise A0/A2"
        if 'accept' in cmd or 'a1_' in cmd or 'a2_' in cmd or 'a3_' in cmd or 'diagnose_a2' in cmd:
            role = "premise C1-C3"
        if any(x in cmd for x in ("cl443_", "cl858_", "cl829_", "cl993_", "cl1026_", "cl428_", "cl275_", "cl430_")):
            role = "premise A1/B"
        if "/dev35/" in cmd:
            role = "premise A2/C1-C3"
        print(n, row['id'], role, json.dumps(row,ensure_ascii=False), sep="\t", file=out)
print("scope: Codex read_thread CL1027 turn through a3 post-run hash readback")
print("rows",len(rows),"shell",sum('cmd' in i for i in rows),"patch",sum('writes' in i for i in rows))
print("possible destructive/remote commands", sum(bool(risk.search(i.get("cmd","").strip("'\""))) for i in rows))
print("agent scopes: wf/records/tool_scope.txt, mtr/records/commands.txt, nd/records/COMMANDS.txt")
print("out of scope: this packaging command, self-scan and later document validation")
print("source commands do not expand indirect dependencies; manifest adds solver dependencies")
with (root/'PACKAGE_SHA256SUMS.txt').open('x',encoding='utf8') as out:
    files = list((root/'candidate').glob("*.py")) + list(root.glob("*.py"))
    for sub in ("nd","mtr","wf"):
        files.extend(p for p in (root/sub).rglob("*") if p.is_file())
    files += [p for p in records.iterdir() if p.is_file() and p.name != 'package_scan.txt']
    files += [p for p in root.iterdir() if p.is_file() and p.suffix in ('.md','.txt') and p.name != 'PACKAGE_SHA256SUMS.txt']
    files += [p for p in (records/'a3').rglob("*") if p.is_file() and "input" not in p.parts]
    dev = root.parent/'s12/records/cl885_candidate_and_A/candidate/dev35'
    files.extend(p for p in dev.rglob('*.py') if "SEALED" not in str(p).upper())
    files.extend((root.parents[1]/'cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162').glob("*.py"))
    for p in sorted(files):
        if "SEALED" not in str(p).upper():
            print(digest(p),p.relative_to(root.parents[1]).as_posix(),file=out)
print("manifest",digest(root/'PACKAGE_SHA256SUMS.txt'))
