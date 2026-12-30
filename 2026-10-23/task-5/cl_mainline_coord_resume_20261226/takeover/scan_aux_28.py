from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"230":["cl_mainline_coord_resume_20261226\\takeover\\records/own_aux28_part1.jsonl","18bce5d3084d61e744d6a122d72bf4a9ac579672bc77533db8ac537c25df574a"],"231":["cl_mainline_coord_resume_20261226\\takeover\\records/own_aux28_part2.jsonl","6fe89d66bd763101ed272ef66ecfa919c1e321581c6a9c022ff7b2d38f0dacbd"],"232":["cl_mainline_coord_resume_20261226\\takeover\\records/own_aux28_part3.jsonl","fb2877a409befeb05838488d4b414f22d8d9ec07b102161fb4c0c7b22a990715"],"233":["cl_mainline_coord_resume_20261226\\takeover\\records/own_aux28_part4.jsonl","16adc1978bede8b080c4be68c19e24bffe23852a0fedb09bd0483c16c8227d34"]}
def read(k):
    p,h=pins[str(k)]
    b=Path(p).read_bytes()
    check("C"+str(k),sha(b),h)
    return b.decode("utf-8-sig").replace("\r\n","\n")
v={int(k):read(k) for k in pins}
# Scope: own thread 01a278fd-4f4d-72d1-9018-7cd1f5bd5826, this turn through the event below. No shell output parsed.
import collections
ops=[json.loads(line) for k in sorted(v) for line in v[k].splitlines()]
check('count',len(ops),315)
check('distinct ids',len({r[0] for r in ops}),315)
check('first',ops[0][0],'exec-2232d101-b4fa-42f0-a0b0-8c9837022322')
check('last',ops[-1][0],'exec-09548041-39ed-49be-b4d5-f0b84576ae56')
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=risk.findall(body)
    if words:found.append((j,i,words))
    print(j,i,k,rc,words,sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?)\b',body,re.I))))
check('types',dict(collections.Counter(x[1] for x in ops)),{"commandExecution":264,"fileChange":51})
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)
check('post',sha(script.read_bytes()),sys.argv[1])
