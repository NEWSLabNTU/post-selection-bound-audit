"""Command scan of Codex's captured shell invocation records for this increment."""
import hashlib
import json
from pathlib import Path
import re

D = Path(__file__).resolve().parent
T = D.parents[2]
raw = D/'records/calls_history.json'
j = json.loads(raw.read_text(encoding='utf8'))
print(j['source'])
for p in (Path(__file__),raw):
    print('scanner source',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
def compare(name,got,want):
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want:
        raise ValueError(name)
compare('calls',len(j['calls']),13)
compare('patch names',[(T/p).relative_to(D).as_posix() for p in j['patches']],
        ['wf_history.py','verify_history.py','PLAN_WF_HISTORY.md'])
rx = re.compile(r'(?i)(?:^|[;|\s&])(?:remove-item|rm|del|erase|mv|move-item|rmdir|rd|copy-item|cp|robocopy|scp|ssh|sftp|curl|wget|invoke-webrequest|invoke-expression|iex|kill|stop-process|start-process|git|sudo|chmod|icacls|format-volume|clear-content|set-content|out-file|unblock-file|takeown)(?:\.exe)?(?=\s|$)')
for i,f in enumerate(j['calls'],1):
    compare('exit '+str(i),f['exit'],0)
    compare('command hits '+str(i),rx.findall(f['cmd']),[])
    for line in f['cmd'].splitlines():
        if '>' in line or 'New-Item' in line:
            print('creation or redirect',i,line)
print('Mapped to the final handoff. Scanner files and delivery tail in section 3.')
for line in (D/'PLAN_WF_HISTORY.md').read_text(encoding='utf8').splitlines():
    if not line.startswith('C') or ' | sha | ' not in line:continue
    ref,_,path,_=line.split(' | ')
    i=int(ref[1:])
    role = 'tool' if i==13 else 'background' if i in (20,21) else 'prerequisite'
    section='3' if i in (12,13) else '1,2' if i in (3,4,5,6,7,8,9,25,26) else '1'
    print(ref,role,section,path)
for p in ('PLAN_WF_HISTORY.md','CLAIMS_PLAN_WF_HISTORY.txt','records/plan_gate.txt','records/verify_first.txt'):
    print('prerequisite 2',p)
print('RESULT: PASS')
