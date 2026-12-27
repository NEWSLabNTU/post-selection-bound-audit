"""PC only. Verify original approval and pins without reserving or issuing."""
import hashlib,re,datetime as dt,os
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
O=T/'cl_mainline_operations_20261222'
p=O/'MTR07_LOC_K7_01.md'
q=O/'CLAIMS_MTR07_LOC_K7_01.txt'
def check(label,expected,observed):
    print(label,'expected',expected,'observed',observed,flush=True)
    if observed!=expected:raise ValueError(label)
def pin(f,d):
    b=f.read_bytes()
    check(f.relative_to(T),d,hashlib.sha256(b).hexdigest())
    return b
g='39172f02c574142b97f539c408603791af687b82b1cf42d42f5900bdaa6ccb3b'
rec=pin(q,'84715c763d6b6878f92eb6f58ed20d5d924202a1f9c60a57e1c43edb716a162d').decode().splitlines()
check('release','RESULT: PASS',rec[-1])
check('document','draft sha256 after fill: '+g,rec[1])
body=pin(p,g).decode()
items=re.findall(r'^C(\d\d) \| (sha|exec) \| T5\\([^|]+?) \| ([0-9a-f]{64})$',body,re.M)
check('order',list(range(1,29)),[int(i) for i,k,n,h in items])
check('exec',['06','07'],[i for i,k,n,h in items if k=='exec'])
raw={}
for i,k,n,h in items:
    f=T/n
    if f.resolve(strict=True)!=f or re.search('truth|真值|sealed|封存|confirmation|judgement',n,re.I):raise ValueError(i)
    raw[int(i)]=pin(f,h)
    check('C'+i+' claims',True,f'C{i} {k} {f} expected {h} | observed {h} | MATCH' in rec)
for i in (3,5):
    lines=raw[i].decode().splitlines()
    check('receipt','RESULT: PASS',lines[-1])
    check('bound','draft sha256 after fill: '+hashlib.sha256(raw[i-1]).hexdigest(),lines[1])
check('request','908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450',hashlib.sha256(raw[6]).hexdigest())
check('assembly pins',True,all(hashlib.sha256(raw[i]).hexdigest() in raw[9].decode() for i in (13,14,27)))
check('simulation pins',True,all(hashlib.sha256(raw[i]).hexdigest() in raw[10].decode() for i in (6,9,12,27)))
check('simulation','EXIT 0',raw[11].decode().splitlines()[-1])
check('10 refusals',10,sum("expected {'match': False" in line and "observed {'match': False" in line for line in raw[11].decode().splitlines()))
check('prior SSH codes',[0,1,0],[int(re.search(rb'SSH_EXIT (\d+)',raw[i])[1]) for i in (17,18,19)])
check('target',True,all(t in raw[8] for t in [b'10.2.15.118',b'thsxw@',b'CUDA_VISIBLE_DEVICES=',hashlib.sha256(raw[25]).hexdigest().encode()]))
start=dt.datetime.fromisoformat(re.search(r'核准时间 (\d{4}-\d\d-\d\d \d\d:\d\d)',body)[1]+'+08:00')
now=dt.datetime.now(start.tzinfo)
print('local',now.isoformat(),'conservative end',(start+dt.timedelta(hours=2)).isoformat())
check('window',True,start<=now<start+dt.timedelta(hours=2))
record=D.parents[1]/'eval_4090_118_20261212/records/mt07_MT07NU118_20261222_A01_LOC_K7_01.txt'
check('local issue exists',False,os.path.lexists(record))
print('PC only no issuance')
