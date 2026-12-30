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
  "965": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/scan_coord28g.jsonl",
    "99d0c9e6e6b1e998adbceab386d7471129e686ecd1ab63b4d5c6a2749288eff9"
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
    role='工具'
    trail=[]
    for pat,section in [('owner_28g','前提 1'), ('HOLD','前提 3'),('HANDOFF','前提 1、3'),('28g','前提 1、2、3'),('28G','前提 1、2、3'),('ssh_log','前提 3'),('12758','前提 3'),('12759','前提 3'),('W28G','前提 2、3'),('CUSTODY','背景'),('28f','前提 1'),('28F','前提 1'),('deep_02','前提 1'),('arm','前提 1'),('K31','前提 1'),('session','前提 3'),('G_WF','前提 2'),
        ('ab_scope','前提 1'),
        ('routes28','前提 1'),
        ('DISPATCH','前提 1'),
        ('TABLE2','前提 1、2'),
        ('T2_28G','前提 2'),
        ('first28g','前提 2'),
        ('handoff2','前提 2'),
        ('draw_contract','前提 2'),
        ('b2_item4','前提 2、3'),
        ('b2_sec','前提 2'),
        ('b2_1226','前提 2、3'),
        ('RANGE','前提 3'),
        ('28D','前提 3'),
        ('28E','前提 3'),
        ('more','前提 3'),
        ('MORE','前提 3'),
        ('review_layer_axes','前提 3'),
        ('extensions','前提 3'),
        ('review_handoffs','前提 1、3、4'),
        ('ab_offset','前提 4'),
        ('ab_literal','前提 4'),
        ('dev35','前提 4'),
        ('AB_OFFSET','前提 4'),
        ('WOMD_OFFSET','前提 4'),
        ('ab_paths','前提 4'),
        ('womd_table2','前提 4'),
        ('IDENTITY','前提 4'),
        ('CUSTODY','前提 4'),
        ('TRACE','前提 4'),
        ('evidence_link','前提 4'),
        ('AUX_BOARD','前提 5'),
        ('check_board','前提 5'),
        ('CLAIMS_','前提 文证'),
        ('SKILL.md','前提 规则'),
        ('TALLY','背景'),
        ('HANDOVER','背景'),
        ('STUDENT','背景')]:
        if pat in body:trail.append(section)
    print(j,i,k,rc,words,sorted(set(trail)) or [role],sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?|html)\b',body,re.I))))
print('types',collections.Counter(r[1] for r in ops))
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)
check('unique',len(set(r[0] for r in ops)),len(ops))
check('post',sha(script.read_bytes()),sys.argv[1])

check("source records",len(ops),269)
check("complete commands",all(len(s)<20000 for _,kind,_,s in ops if kind=="commandExecution"),True)
