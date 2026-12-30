import sys
"""Codex read_thread, own turn 01a2b844-d3cc-7cc1-8c3b-92bca1e9cece.
PowerShell command strings with or without the common PowerShell launcher. File additions by path.
Tool orchestration and field expansions are not shell commands. No command outputs read.
"""
import collections, hashlib, json, re
from pathlib import Path
p=Path(__file__).parent/'records/own_parallel_b28.jsonl'
data=p.read_bytes()
h=hashlib.sha256(data).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(1)
check('pre',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
check('input',h,'b5010de62ced8644296e21953316e41e13b1dd5901f6df476d73b953671e6bde')
ops=list(map(json.loads,data.decode('utf-8').splitlines()))
check('distinct ids',len({r[0] for r in ops}),98)
check('first',ops[0][0],'exec-de23d21b-cd3e-4ace-8cc9-822c49434bb6')
check('last',ops[-1][0],'exec-b690e2cb-aba3-44b2-ac5b-8f928f5ae219')
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=risk.findall(body)
    if words:found.append((j,i,words))
    print(j,i,k,rc,words,sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?)\b',body,re.I))))
check('types',dict(collections.Counter(x[1] for x in ops)),{'commandExecution':85,'fileChange':13})
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)


check('post',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
