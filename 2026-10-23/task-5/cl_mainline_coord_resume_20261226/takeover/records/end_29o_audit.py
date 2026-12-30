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
 "6777": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/coord_end_29o.jsonl",
  "87673193bba627c2b4fe9e58155b248e21fcd07a4bed1d340a5198fb08444fe9"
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

for j in []:pair(j)





import collections
ops=[json.loads(s) for chunk in v.values() for s in chunk.splitlines()]
terms=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget|sudo)(?![\w.-])')
found=[]
for j,(i,k,rc,op) in enumerate(ops,1):
    body=op if k=='commandExecution' else str(op)
    words=terms.findall(body)
    if words:found.append((j,i,words))
    role='工具'
    trail=[]
    for pat,section in [('29O','前提 主线'),('29o','前提 主线'),('1284','前提 演练'),('29N','前提 主线'),('29n','前提 主线'),('cl449','前提 P09'),('1283','前提 241'),('P12','前提 P12'),('P06','前提 开发'),('50II','前提 补充'),
        ('owner_aux_resume','前提 总述'), ('OWNER_','前提 总述'), ('RELEASE','前提 总述'),('TALLY','背景'),('SKILL.md','规则'),('DISCIPLINE','规则'),
        ('DISPATCH','前提 总述'), ('received_roles','前提 总述'), ('closed_roles','前提 总述'),
        ('AUX_BOARD','前提 总述与四'), ('board_r10','前提 四'), ('check_filters','前提 四'), ('AUX_REGISTER','前提 总述与四'),
        ('29H','前提 主线'),('29h','前提 主线'),('12764','前提 连通'),('ssh_log.py','前提 连通'),('29I','前提 主线'),('29i','前提 主线'),('12765','前提 连通'),('29k','前提 P12'),('29K','前提 P12'),('29j','前提 衔接'),('P12','前提 演练'),('29b','前提 辅助'),
        ('29B','前提 辅助'),
        ('29a','前提 主线'),
        ('29A','前提 主线'),
        ('29d','前提 主线'),
        ('29D','前提 主线'),
        ('29g','前提 主线'),
        ('29G','前提 主线'),
        ('29F','前提 主线'),
        ('29E','前提 主线'),
        ('29C','前提 辅助'),('29N','前提 主线'),('29n','前提 主线'),('29M','前提 主线及辅项'),('29m','前提 主线及辅项'),('29L','前提 辅助'),('29l','前提 辅助'),('1281','前提 现场行政'),('29K','前提 P12'),('29k','前提 P12'),
        ('28k','前提 本轮接办'),
        ('28K','前提 本轮接办'),
        ('1274','前提 第一节'),
        ('28j','前提 本轮接办'),
        ('28J','前提 本轮接办'),
        ('28i','前提 本轮接办'),
        ('28I','前提 本轮接办'),
        ('REVIEW_RELEASE','前提 本轮接办'),
        ('owner_','前提 本轮接办'),
        ('FOUR_DECISIONS','前提 裁定沿革'),
        ('v6','工具'),
        ('W05','前提 一'),
        ('W10','前提 一'),
        ('W09','前提 一'),
        ('DENSE','前提 一及三'),
        ('Densetnt','前提 一及三'),
        ('1187','前提 一'),
        ('READINESS','前提 一'),
        ('edges_28h','前提 一及四'),
        ('MTR','前提 二及三'),('mtr','前提 二及三'),('a03_','前提 二'),('w21_','前提 二'),
        ('A04','前提 三'),('range_a04','前提 三'),('RANGE','前提 三'),('28D','前提 三'),('28E','前提 三'),('28G','前提 三'),('28g','前提 三'),('extensions','前提 三'), ('intake','前提 一至三'),
        ('B3','前提 四'),('A23','前提 四'),('supplement','前提 四'),('service','前提 四'),('apply_','前提 四'),('P09','前提 四'),('host13','前提 四'),('phase.py','前提 四'),
        ('CLAIMS_','前提 文证'),('HANDOFF','前提 本机收件'),('HANDOVER','背景'),('Gate','工具')]:
        if pat in body:trail.append(section)
    print(j,i,k,rc,words,sorted(set(trail)) or [role],sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|sh|tsv|jsonl?|html)\b',body,re.I))))
print('types',collections.Counter(r[1] for r in ops))
print('nonzero',[(j[0],j[2]) for j in ops if j[1]=='commandExecution' and j[2]])
print('terms',found)
check('unique',len(set(r[0] for r in ops)),len(ops))







check('ops',len(ops),39)
check('length',all(len(s)<20000 for _,kind,_,s in ops if kind=='commandExecution'),True)





check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
