import sys
"""Codex read_thread, own turn 01a2b337-f7f6-75d1-b755-7cb1197cc5c1.
PowerShell command strings without the common PowerShell launcher. File additions by path.
Tool orchestration and field expansions are not shell commands. No command outputs read.
"""
import collections, hashlib, json, re
from pathlib import Path
p=Path(__file__).parent/'records/own_join27.jsonl'
data=p.read_bytes()
h=hashlib.sha256(data).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(1)
check('pre',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
check('input',h,'5d56566ee3b87866f123beeefd7b1053cdde235b5756f80f7da5e6f5a70f5503')
ops=list(map(json.loads,data.decode('utf-8').splitlines()))
check('distinct ids',len({r[0] for r in ops}),438)
check('first',ops[0][0],'exec-cbaa56bf-af5e-47f1-a21e-89a787d90b17')
check('last',ops[-1][0],'exec-6c03118e-324d-4592-86eb-ceaa595fc1b8')
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=risk.findall(body)
    if words:found.append((j,i,words))
    print(j,i,k,rc,words,sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?)\b',body,re.I))))
check('types',dict(collections.Counter(x[1] for x in ops)),{'commandExecution':400,'fileChange':38})
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)


check('post',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
