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
 "4674": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/request.sh",
  "1f246cfee988e751c35014d33ad3793d0723395419ec040f125f814a8fc1403f"
 ],
 "4722": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdelta29k/A01/request.sh",
  "d18e30942aec2ba6f366a007bb9c247c52bb1275a31f6d17315f2583abbd9ff3"
 ],
 "4737": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/start.sh",
  "2b589c55cb1e0bc67568bb216bea6ff041595289fc15b8f3d3f9805a2e30f939"
 ],
 "4738": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "4766": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/observe_AB29K01.sh",
  "73db0ad8fef6219762c62dfb4507f5fff70a76759baf5ba863a051caa2f833c9"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4821": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/request.sh",
  "9c94d97ac64b34cd54187364fd12a3159d3fc537bd3e2ed9f4106c50c95861f5"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4836": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/status.sh",
  "9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"
 ],
 "4986": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/coord_29k_ops.jsonl",
  "f28f4c6588f185f5e510ca19d259378b9bceac1e8ae484168aba7221bc0f4b7e"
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
        ('29C','前提 辅助'),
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







check('ops',len(ops),236)
check('length',all(len(s)<20000 for _,kind,_,s in ops if kind=='commandExecution'),True)
for i in (4674,4722,4737,4738,4766,4774,4821,4835,4836):print('request lines',i,len(v[i].splitlines()))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
