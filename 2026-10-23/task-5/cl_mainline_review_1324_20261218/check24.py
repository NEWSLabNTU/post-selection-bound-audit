"""只对照交付文件、已发布汇总、源码摘要和非数值收货元数据。"""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import csv,json,hashlib,zipfile,re,math
R=Path(__file__).resolve().parent
T=R.parent
K=T/'cl1324_keyan10'
N=K/'dense/numeric_a02_r2'
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1324_dense/e9_a02_r3/event'
def read(p):return p.read_text('utf-8-sig')
def table(p):return list(csv.DictReader(read(p).splitlines(),delimiter='\t'))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p):return read(p).splitlines()
def log(i):return T/f'cl131_post_seed2_tools/phase_b/ssh_log/{i}_10.4.42.241/stdout.txt'
def get(p):return json.loads(read(p))
index=table(K/'INDEX_CL1324_FULL.tsv')
for a in index:
    p=T/a['relative_to_T5']
    assert p.stat().st_size==int(a['bytes']) and h(p)==a['sha256'],p
claims=[l.split(' | ') for l in lines(K/'DELIVERY_CL1324_r1.md') if ' | sha | ' in l]
for i,k,p,sha in claims:
    assert p.startswith('T5\\') and h(T/p[3:])==sha,p
z=K/'CL1324_FULL_20261218.zip'
with zipfile.ZipFile(z) as f:
    members=f.namelist()
    originals={Path(a['relative_to_T5']).name:T/a['relative_to_T5'] for a in index if a['status']=='package'}
    for p in members:assert Path(p).name==p and f.read(p)==originals.get(p,K/p).read_bytes(),p
assert h(z)=='9f307b27329352a9d2d167e9d4ecac5720fe20d93f663bc873265d1b7fd9e968'
print('index,claims,zip checked',len(index),len(claims),len(members),h(z))
grant=K/'dense/grant_a02.json'
g=get(grant)
a=json.loads(read(log(9722)).split(' ',1)[1])
c=get(D/'cached241.json')
assert a['event']==c['event']==g['sessions']['241'] and a['go']==h(D/'issue.json')
assert get(D/'issue.json')['grant']==h(grant) and g['numeric']==h(N/'FILES.json')
assert g['B5']==lines(log(9697))[1].split()[1] and g['activation']==lines(log(9700))[1].split()[1]
files=get(N/'FILES.json')
for p,d in files.items():assert h(N/p)==d,p
print('from B5,activation to a02 via grant, event, cache',g['attempt'],len(files),'numeric matches')
base=table(T/'cl1323_keyan10/AUTOBOT_WOMD.tsv')
sw=table(K/'AUTOBOT_SWINGS.tsv')
assert len(base)==len(sw)==4
for b,a in zip(base,sw):
    assert all(b[t]==a[t] for t in b if t in ('model','dataset','member'))
    assert all(abs(float(b[t])-float(a[t]))<1e-10 for t in b if t.endswith('_mm'))
    w,i,v,hs,hn,p,q,u,r,oracle,plus,minus,ab,op,om=[float(a[key]) for key in a if key.endswith('_mm')]
    assert max(map(abs,[w-i-v,i-p+u,v-q+r,hn-hs-v,oracle-w+hn,plus-p-q,minus-u-r,ab-plus-minus,w-plus+minus,op-p,oracle-op+om]))<1e-10
for key in sw[-1]:
    if key.endswith('_mm'):assert abs(sum(float(a[key]) for a in sw[:3])/3-float(sw[-1][key]))<1e-10
print('AutoBot W2, net improve, net avoid, R, positive, negative, abs, W2/abs',w,i,v,oracle,plus,minus,ab,w/ab)
I=c['cache']['init_seconds']
cap=(48*3600-7200-I)/133.5
print('seconds I,G upper,old-minus-new pre-round',I,cap,132.5*I)
L=lines(R/'LATEST_241.txt')
Z=timezone(timedelta(hours=8))
now=datetime.fromisoformat(L[25])
since=int(now.timestamp()-c['cache']['at_ns']/1e9)
print('seconds after cached (not G), ratio, scenario hours 107/59',since,since/cap,*[(math.ceil(I+(1+1.25*(m-1))*since)+7200)/3600 for m in [107,59]])
print('CPU cores, MemAvailable GiB, HP floor GiB',((13*3600+68)-(12*3600+18*60+58))/323,73093296/2**20,107045211160/2**30)
marks=[tuple(map(int,s.split()[1:])) for s in L if s.startswith('mark ')]
w,ns,a=marks[-1]
done=2202694+a-marks[0][2]
for ww,t,m in marks[1:-1]:
    rate=(a-m)*1e9/(ns-t)
    eta=datetime.fromtimestamp(ns/1e9+(3150786-done)/rate,Z)
    print('241 06, windows actions segment rate eta plus2',w,done,w-ww,rate,eta.isoformat(),(eta+timedelta(hours=2)).isoformat())
E=T/'cl829_mtr_formal_training_entry/exec'
L=lines(R/'LATEST_139.txt')
w,a=map(int,L[20].split()[1:3])
ns=int(L[21])
now=datetime.fromisoformat(L[0].split()[0])
u=lines(E/'cl1311_mtr139_r2/collect07c1312013.out')
q=lines(E/'cl1312_139/c1312014_139.out')[3].split()
for t,ww,m in [(int(u[0].split()[1]),*map(int,u[12].split()[2:4])),tuple(map(int,q[1:4]))]:
    rate=(a-m)*1e9/(ns-t)
    print('139 07, windows actions segment rate eta',w,a,w-ww,rate,(now+timedelta(seconds=(3150786-a)/rate)).isoformat())
print('3 seeds x 3 D3 learners x 5 outer x (4 inner + 1 outer)',3*3*5*5,'fits full group',3*3*5*5*107,'fits plan')
