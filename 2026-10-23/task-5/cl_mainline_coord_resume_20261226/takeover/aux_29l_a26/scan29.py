"""Scope: local command record through the first synthetic test only."""
import hashlib
import json
from pathlib import Path
import re

D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[2]
x=json.loads((R/'commands.json').read_text(encoding='utf-8'))
print(x['source'])
print(x['localOnly'])


def ck(k,v,t):
    print(k,'observed',v,'expected',t)
    if v!=t:
        raise SystemExit(k)


ck('command count',len(x['commands']),15)
ck('patch count',len(x['patches']),3)
risk=re.compile(r'(?i)(?:^|[;|\s&])(?:remove-item|rm|del|erase|mv|move-item|rmdir|rd|copy-item|cp|robocopy|scp|ssh|ssh.exe|sftp|curl|wget|invoke-webrequest|invoke-expression|iex|kill|stop-process|start-process|git|sudo|chmod|icacls|format-volume|clear-content|set-content|out-file|unblock-file|takeown)(?:\.exe)?(?=\s|$)')
for i,item in enumerate(x['commands'],1):
    cmd=item['cmd']
    ck('command %s risk tokens'%i,risk.findall(cmd),[])
    writes=[line for line in cmd.splitlines() if '*>' in line or 'New-Item ' in line]
    print('command',i,'explicit writes',writes)
    if item['exit'] is not None:
        ck('exit %s'%i,item['exit'],0)
for f in x['patches']:
    p=T/f
    ck(f+' destination',p.parent,D)
    print('patch',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('Prior 28H static reading excluded. Subsequent scan files, handoff, gate and readbacks excluded.')
print('RESULT: PASS')
