from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"713":["cl_mainline_coord_resume_20261226\\takeover\\records/scan_coord28e.jsonl","53a3576fc9fb872d8ffacd822dfe661cba69511ac240a0e95343688dd06e978b"]}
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
    for pat,section in [('28e','前提 1、2'),
        ('28E','前提 1、2'),
        ('REGISTER','前提 3'),
        ('EVIDENCE','前提 1'),
        ('counts_e','前提 2'),
        ('board_aux28_r6','前提 4'),
        ('check_receipt_e','前提 1、2、3'),
        ('check_synthetic_e','前提 2'),
        ('range_a04','前提 2、3'),
        ('28d_distance','前提 1、2'),
        ('distance_','前提 1、2'),
        ('A04','前提 1、2'),
        ('features_v1','前提 2、3'),
        ('CL1005','前提 3'),
        ('28d','前提 1、2'),
        ('28D','前提 1、2'),
        ('CONDITIONAL_REGISTER','前提 4'),
        ('finish_check','前提 1、2、3、4'),
        ('student_28c','前提 1'),
        ('owner_student28c','前提 1'),
        ('aux_parent','前提 2'),
        ('aux_w05','前提 2'),
        ('aux_w10','前提 2'),
        ('AUX_BOARD','前提 4'),
        ('AUX_REGISTER','前提 3'),
        ('AUX_PC_RECEIPT','前提 2'),
        ('review_student','前提 1'),
        ('review_provenance','前提 1'),
        ('check_index_and_order','前提 2'),
        ('DISPATCH_COMMON','前提 1'),
        ('CLAIMS_','前提 文证'),
        ('TALLY.md','背景'),
        ('check_board','前提 4'),
        ('HANDOFF','前提 3'),
        ('base_dataset','前提 3'),
        ('history.py','前提 3'),
        ('cl240_run.py','前提 3'),
        ('SKILL.md','前提 规则')]:
        if pat in body:trail.append(section)
    print(j,i,k,rc,words,sorted(set(trail)) or [role],sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?|html)\b',body,re.I))))
print('types',collections.Counter(r[1] for r in ops))
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)
check('unique',len(set(r[0] for r in ops)),len(ops))
check('post',sha(script.read_bytes()),sys.argv[1])

check("source records",len(ops),76)
