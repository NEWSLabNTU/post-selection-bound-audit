"""PC only. Verify original approval and pins without reserving or issuing."""
import hashlib,re,datetime as dt,os
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
O=T/'cl_mainline_operations_20261222'
p=O/'MTR07_LOC_K7_02.md'
q=O/'CLAIMS_MTR07_LOC_K7_02.txt'
def check(label,expected,observed):
    print(label,'expected',expected,'observed',observed,flush=True)
    if observed!=expected:raise ValueError(label)
def pin(f,d):
    b=f.read_bytes()
    check(f.relative_to(T),d,hashlib.sha256(b).hexdigest())
    return b
g='0b330b280db1cc9e42d86eef93d087af6b7548143dc8f6318f29f7fd0dfa00b8'
rec=pin(q,'72be0a3ab653c67688043f576dc656d42017895c6b30d7e0955d4aa307b58ccb').decode().splitlines()
check('release','RESULT: PASS',rec[-1])
check('document','draft sha256 after fill: '+g,rec[1])
body=pin(p,g).decode()
items=re.findall(r'^C(\d\d) \| (sha|exec) \| T5\\([^|]+?) \| ([0-9a-f]{64})$',body,re.M)
check('order',list(range(1,36)),[int(i) for i,k,n,h in items])
check('exec',['06','07'],[i for i,k,n,h in items if k=='exec'])
raw={}
for i,k,n,h in items:
    f=T/n
    if f.resolve(strict=True)!=f or re.search('truth|真值|sealed|封存|confirmation|judgement',n,re.I):raise ValueError(i)
    raw[int(i)]=pin(f,h)
    check('C'+i+' claims',True,f'C{i} {k} {f} expected {h} | observed {h} | MATCH' in rec)
for i in (3,5,31):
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
import json
auth=json.loads(raw[29])
check('thread','01a2374b-9adf-7122-8e4f-82852e1ca366',auth['thread'])
question,answer=auth['source']
check('prompt id','call_38c45634aa864feab7c7a7b759a4d2c4',question['id'])
check('user answer',('userMessage','01a29c3b-724c-7952-a0dd-6fad6f601a63','我授权'),(answer['role'],answer['id'],answer['text']))
check('prior stop','MT07NU118_20261222_A01_LOC_K7_01',auth['previous_stop'])
check('old number only comment',[4],[i for i,s in enumerate(raw[6].decode().splitlines(),1) if auth['previous_stop'] in s])
check('comment',True,raw[6].splitlines()[3].startswith(b'#'))
new=record.with_name('mt07_MT07NU118_20261222_A01_LOC_K7_02.txt')
check('sole record',[str(new.relative_to(T))],[s.split('T5'+chr(92),1)[1] for s in body.splitlines() if s.startswith('WRITE | pc | T5')])
check('new record exists',False,os.path.lexists(new))
print('PC only no issuance')
