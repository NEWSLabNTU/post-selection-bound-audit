import sys
"""Codex read_thread, own turn 01a2b37f-5f89-7432-866e-f030f181b25c.
PowerShell command strings without the common PowerShell launcher. File additions by path.
Tool orchestration and field expansions are not shell commands. No command outputs read.
"""
import collections, hashlib, json, re
from pathlib import Path
p=Path(__file__).parent/'records/own_main27.jsonl'
data=p.read_bytes()
h=hashlib.sha256(data).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(1)
check('pre',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
check('input',h,'7e49c18ddce8f23825dd8a5b666dad78d6a6ea15495629df7e17451ed3c487db')
ops=list(map(json.loads,data.decode('utf-8').splitlines()))
check('distinct ids',len({r[0] for r in ops}),231)
check('first',ops[0][0],'exec-e4985e42-b895-4e7b-a233-455e4053579b')
check('last',ops[-1][0],'exec-fa33588b-142e-4c03-b00a-7759a91b7570')
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=risk.findall(body)
    if words:found.append((j,i,words))
    print(j,i,k,rc,words,sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?)\b',body,re.I))))
check('types',dict(collections.Counter(x[1] for x in ops)),{'commandExecution':208,'fileChange':23})
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)


check('post',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
