"""Scan the shell arguments saved by the active Codex dispatcher."""
from pathlib import Path
import re
import json
import hashlib

here = Path(__file__).resolve().parent
root = here.parents[2]
record = here/'records/commands.json'
log = json.loads(record.read_text(encoding='utf-8'))
def check(tag, seen, expected):
    print(tag, 'observed', seen, 'expected', expected)
    if seen != expected:
        raise ValueError(tag)

print(log['source'])
print('scan version',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
print('session capture',hashlib.sha256(record.read_bytes()).hexdigest())
check('calls', len(log['commands']), 11)
check('new file patches', [str((root/p).relative_to(here)) for p in log['patches']],
      ['womd29.py','verify_womd29.py','PLAN_WOMD29.md'])
hazard = re.compile(r'(?i)(?:^|[;|\s&])(?:remove-item|rm|del|erase|mv|move-item|rmdir|rd|copy-item|cp|robocopy|scp|ssh|sftp|curl|wget|invoke-webrequest|invoke-expression|iex|kill|stop-process|start-process|git|sudo|chmod|icacls|format-volume|clear-content|set-content|out-file|unblock-file|takeown)(?:\.exe)?(?=\s|$)')
for i,row in enumerate(log['commands'], 1):
    check('exit '+str(i),row['exit'],0)
    check('command hits '+str(i),hazard.findall(row['cmd']),[])
    for line in row['cmd'].splitlines():
        if '>' in line or 'New-Item' in line:
            print('creation or redirect',i,line)
print('Sources in creation and dispatch order. Interactive tail and runner reads are mapped by the handoff.')
for line in (here/'PLAN_WOMD29.md').read_text(encoding='utf-8').splitlines():
    if not line.startswith('C') or ' | sha | ' not in line:
        continue
    ref, _, path, _ = line.split(' | ')
    i = int(ref[1:])
    role = 'tool' if i==26 else 'prerequisite'
    sections = '1,2' if i in [3,4,5,6,7,8,9,24] else ('3' if i in [25,26] else '1')
    print(ref,role,sections,path)
for name in ['PLAN_WOMD29.md','CLAIMS_PLAN_WOMD29.txt','records/plan_gate.txt','records/verify_first.txt']:
    print('prerequisite 2', name)
print('RESULT: PASS')
