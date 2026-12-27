"""Codex read_thread export, CL1152 parent and MTR child, one active turn each."""
import json,re
from pathlib import Path
raw=(Path(__file__).resolve().parent/'records/access.jsonl').read_text('utf8')
hits=[]
for n,s in enumerate(raw.splitlines(),1):
    item=json.loads(s)
    words=re.findall(r'(?i)(?<![\w./\\-])(?:ssh|ssh\.exe|scp|sftp|rm|rmdir|del|move-item|remove-item|kill|pkill|sudo|systemctl|shutdown|git\s+push|n0_133\.py|ssh_log\.py)(?![\w./\\-])', item.get('cmd',''))
    if words:hits.append((n,words))
    print(n,item['who'],item['role'],item['id'],item.get('rc','fileChange'))
print('shell command matches',hits)
print('Covers recorded commandExecution and fileChange only. Tests use local modules and synthetic files as in the corresponding two plans. No claim to trace OS-level IO. Export, audit run and final document checks after the snapshot are outside this listing.')
