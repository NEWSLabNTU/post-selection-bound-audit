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
  "3010": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/coord_28h_ops.jsonl",
    "7eddbf5b07cce50e60d63b0d870f88e00238d3948c33819923e40d2b295ff4ce"
  ],
  "3050": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/coord_b3_delta28h.jsonl",
    "9967451575a096d203e263751c4badeb9f460750f9e807967611d8fc7505fbcd"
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
    for pat,section in [
        ('owner_aux_resume','前提 总述'), ('OWNER_','前提 总述'), ('RELEASE','前提 总述'),('TALLY','背景'),('SKILL.md','规则'),('DISCIPLINE','规则'),
        ('DISPATCH','前提 总述'), ('received_roles','前提 总述'), ('closed_roles','前提 总述'),
        ('AUX_BOARD','前提 总述与四'), ('board_r10','前提 四'), ('check_filters','前提 四'), ('AUX_REGISTER','前提 总述与四'),
        ('W05','前提 一'), ('W10','前提 一'),('W09','前提 一'),('DENSE','前提 一及三'), ('Densetnt','前提 一及三'), ('1187','前提 一'), ('READINESS','前提 一'), ('edges_28h','前提 一及四'),
        ('MTR','前提 二及三'),('mtr','前提 二及三'),('a03_','前提 二'),('w21_','前提 二'),
        ('A04','前提 三'),('range_a04','前提 三'),('RANGE','前提 三'),('28D','前提 三'),('28E','前提 三'),('28G','前提 三'),('28g','前提 三'),('extensions','前提 三'), ('intake','前提 一至三'),
        ('B3','前提 四'),('b3','前提 四'),('b2_item4','前提 四'),('check_seven','前提 四'),('coord_28h','工具 首段'),('ROLE','前提 四'),('A23','前提 四'),('supplement','前提 四'),('service','前提 四'),('apply_','前提 四'),('P09','前提 四'),('host13','前提 四'),('phase.py','前提 四'),
        ('CLAIMS_','前提 文证'),('HANDOFF','前提 本机收件'),('HANDOVER','背景'),('Gate','工具')]:
        if pat in body:trail.append(section)
    print(j,i,k,rc,words,sorted(set(trail)) or [role],sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?|html)\b',body,re.I))))
print('types',collections.Counter(r[1] for r in ops))
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)
check('unique',len(set(r[0] for r in ops)),len(ops))
old=[json.loads(x)[0] for x in v[3010].splitlines()]
check('previous cutoff count',len(old),125)
check('disjoint',not bool(set(old).intersection(x[0] for x in ops)),True)
check('post',sha(script.read_bytes()),sys.argv[1])

check("source records",len(ops),41)
check("complete commands",all(len(s)<20000 for _,kind,_,s in ops if kind=="commandExecution"),True)
