"""Read-only calculations on public administrative and aggregate records in T5."""
from pathlib import Path as P
from datetime import datetime,timedelta
import re,hashlib,json,zipfile,ast
R=P(__file__).resolve().parent
root=R.parent
D=root/'cl1327_keyan10'
def rd(p):return p.read_text('utf-8-sig')
def sha(b):return hashlib.sha256(b).hexdigest()
def h(p):return sha(p.read_bytes())
def hit(p,s):return next(z for z in rd(p).splitlines() if z.startswith(s))
report=D/'SUMMARY_CL1327_r2.md'
assert h(report) in rd(D/'CLAIMS_SUMMARY_CL1327_r2.txt').splitlines()[1]
C={int(i):(root/name,v) for i,name,v in re.findall(r'^C(\d+) \| sha \| T5\\(.*?) \| ([0-9a-f]{64})$',rd(report),re.M)}
assert len(C)==71 and all(h(f)==g for f,g in C.values())
print('CL1327',h(report),'bindings',len(C))
def f(i):return C[i][0]
m=json.loads(rd(f(51)))
assert all(h(D/'cpu'/k)==v for k,v in m.items())
wf=D/'cpu/wf24'
z=json.loads(rd(wf/'WF21.json'))['code']
with zipfile.ZipFile(wf/'WF21_tree.zip') as a:
 assert len(a.namelist())==len(z) and all(sha(a.read(k))==v for k,v in z.items())
print('WF manifest',len(m),'tree',len(z),'verified')
dense=json.loads(rd(f(52)))
bases=[D/'dense',root/'cl1326_keyan10/dense',root/'cl1324_keyan10/dense/numeric_a02_r2']
for k,v in dense.items():
 assert any((b/k).is_file() and h(b/k)==v for b in bases),k
assert dense['budget21_r2.py'] in rd(f(62)) and dense['k6r3/series19.py'] in rd(D/'dense/budget21_r2.py')
print('DenseTNT candidate',len(dense),'verified')
w=R/'WF_CLOSE.txt'
steps=[s.split() for s in rd(w).splitlines() if s.startswith('step ')]
assert len(steps)==6 and all(s[4:]==['0','True','5858','148468'] for s in steps)
assert hit(w,'39 39 ')=='39 39 True True 6 True'
assert hit(w,'wait ')=='wait 0 0 True True True'
assert hit(w,'chain ').startswith('chain True True True True True SHARED_O')
o=[ast.literal_eval(s[s.index('{'):]) for s in rd(w).splitlines() if s.startswith('same ')]
assert len(o)==3 and all(k['references']==5858 and not k['top_changed'] for k in o)
print('WF admin 6/6 & 39/39, maxima', {k:max(x[k] for x in o) for k in o[0]})
snap=R/'FINAL241.txt'
k=ast.literal_eval(hit(snap,'K6 ')[3:])
g=2**30
use=k['RssAnon']+int(hit(snap,'K6_banks ').split()[2])
have=min(int(s.split()[1]) for s in rd(snap).splitlines() if s.startswith('MemAvailable:'))*1024
need=int(rd(f(32)).splitlines()[27].split('\t')[2])
print('GiB: at 15:47 missing post-K6',(need-54079762432-43569696240)/g,'new available',have/g,'K6',use/g,'HP minimum',need/g)
print('GiB: WF after K6 commitment and 24 GiB floor', (have+use)/g-70-24,'HP gap now',(need-have-use)/g+70,'post K6 balance',(have+use-need)/g,'post K6 with idle 24GiB committed',(have+use-need)/g-24)
ref=json.loads(rd(f(23)).splitlines()[0])['cache']
elapsed=(int(hit(snap,'obs_time_ns ').split()[1])-ref['at_ns'])*1e-9
limit=(172800-7200-ref['init_seconds'])/133.5
x=[json.loads(s) for s in rd(f(54)).splitlines()[:4]]
assert x[3]['byte_equal'] and x[3]['each_cost_and_value_count']==3247*930*8
a,b=[sum(z)/1e9 for z in zip(*x[2]['paired_ns_by_25_positions'])]
y=[json.loads(s) for s in rd(f(53)).splitlines()[1:7]]
assert all(v['byte_equal'] for v in y)
c,d=[sum(v['elapsed_ns'][k] for v in y)/1e9 for k in ['old','new']]
print('Synthetic refit',a,b,a/b,'tap',c,d,1-d/c)
print('K6 real interval (not G)',elapsed,'G cap',limit,'factor if G=interval',elapsed/limit,'if retained 4x, remove at least',1-limit*a/b/elapsed,'remaining after refit-only scenario',limit-b*150)
rate=R/'RATE241.txt'
def clock(p):return datetime.fromisoformat(rd(p).splitlines()[0].split()[0])
def eta(t,n,s):return (t+timedelta(seconds=n/s)).isoformat(timespec='seconds')
for q in ('equal_pre','all_O','equal_post_to_now'):
 s=hit(rate,q).split()
 print(q,int(s[2])/float(s[3]))
n=3150786-int(hit(rate,'through ').split()[2])
print('06 remaining',n,[(q,eta(clock(rate),n,float(hit(rate,q).split()[-1]))) for q in ['post ','equal_post_to_now ']])
r=R/'SITE139.txt'
t,_,v=map(int,hit(f(35),'C_COUNT ').split()[1:4])
v1=int(hit(r,'C_COUNT ').split()[2])
s=(v1-v)/((int(rd(r).splitlines()[22])-t)*1e-9)
print('07',s,eta(clock(r),3150786-v1,s))
j=dict(zip(rd(f(71)).splitlines()[0].split('\t'),hit(f(71),'AutoBot\tWOMD\tmean\t').split('\t')))
w,i,a,harm,oracle=[float(j[k]) for k in ('W2_mm','net_improve_mm','net_avoid_mm','h_N_mm','R_mm')]
assert abs(w-i-a)<1e-10 and abs(w-harm-oracle)<1e-10
print('W2, improve, avoid, R',w,i,a,oracle)
