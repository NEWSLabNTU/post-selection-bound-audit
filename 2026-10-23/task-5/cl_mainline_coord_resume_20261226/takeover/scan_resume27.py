import sys
"""Codex read_thread, own turn 01a2b6b2-7a35-7542-98c2-1563687c7a96.
PowerShell command strings with or without the common PowerShell launcher. File additions by path.
Tool orchestration and field expansions are not shell commands. No command outputs read.
"""
import collections, hashlib, json, re
from pathlib import Path
p=Path(__file__).parent/'records/own_resume27.jsonl'
data=p.read_bytes()
h=hashlib.sha256(data).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(1)
check('pre',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
check('input',h,'512224c896efa17a7b2ad2b79ad1856684bbef0ed32bb8958e3f6497319c5092')
ops=list(map(json.loads,data.decode('utf-8').splitlines()))
check('distinct ids',len({r[0] for r in ops}),156)
check('first',ops[0][0],'exec-5bb1fc7e-d005-4ced-9cd0-84cd8c3db427')
check('last',ops[-1][0],'exec-12df42bd-df19-4fab-b8f1-8d5ae122c9c9')
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=risk.findall(body)
    if words:found.append((j,i,words))
    print(j,i,k,rc,words,sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?)\b',body,re.I))))
check('types',dict(collections.Counter(x[1] for x in ops)),{'commandExecution':139,'fileChange':17})
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)


check('post',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
