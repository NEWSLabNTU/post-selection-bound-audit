from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "1014": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/scan_resume_coord28g.jsonl",
    "1bb60bc1c9c1719da12b7f966941f10fc5e84e3706bc66af3a5f9ea318f453b2"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

import collections
ops=[json.loads(s) for s in v[next(iter(v))].splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=terms.findall(body)
    if words:found.append((j,i,words))
    trail=['工具']
    if j in (2,3,4,5,6,7,8,9,10,12,13,14,15,16,17,18,19,20,21):trail=['前提 1']
    if j in (23,24):trail=['背景']
    if j in (27,30,31,32,33,34,35,36,38,39):trail=['前提 1、2']
    if j in (44,45,46,50,51,54):trail=['前提 2']
    if 57<=j<=65:trail=['前提 3']
    if 67<=j<=77:trail=['前提 1、2、4']
    role='工具'
    print(j,i,k,rc,words,sorted(set(trail)) or [role],sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?|html)\b',body,re.I))))
print('types',collections.Counter(r[1] for r in ops))
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)
check('unique',len(set(r[0] for r in ops)),len(ops))
check('post',sha(script.read_bytes()),sys.argv[1])

check("source records",len(ops),77)
check("complete commands",all(len(s)<20000 for _,kind,_,s in ops if kind=="commandExecution"),True)
