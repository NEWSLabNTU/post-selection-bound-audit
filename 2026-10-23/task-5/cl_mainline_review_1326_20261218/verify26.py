"""Offline CL1326 cross-check. Reads reports, code, code packages and telemetry only."""
from pathlib import Path
import sys, ast, hashlib, json, csv, re, zipfile, statistics
from datetime import datetime, timezone, timedelta
from decimal import Decimal
R=Path(__file__).resolve().parent; T=R.parent; K=T/'cl1326_keyan10'
W=T/'cl1326_wf_origin/C2'; F=K/'firstC'; D=T/'cl1324_keyan10/dense/numeric_a02_r2'
Z=timezone(timedelta(hours=8)); U=2**30
def clock(t):return datetime.fromtimestamp(t,Z).strftime('%m/%d %H:%M:%S')
def H(b):return hashlib.sha256(b).hexdigest()
def h(p):return H(p.read_bytes())
def lines(p):return p.read_text('utf-8-sig').splitlines()
def js(p):return json.loads(p.read_bytes())
def logs(j):return lines(T/'cl131_post_seed2_tools/phase_b/ssh_log'/f'{j}_10.4.42.241'/'stdout.txt')
rep=K/'SUMMARY_CL1326_r1.md'
pins=[l.split(' | ') for l in lines(rep) if ' | sha | ' in l]
assert len(pins)==72
for id,kind,p,d in pins: assert p[:3]=='T5\\' and h(T/p[3:])==d,id
assert h(rep) in lines(K/'CLAIMS_SUMMARY_CL1326_r1.txt')[1]
print('report',h(rep),'T5',len(pins),'ok')
def manifest(root,idx,archive):
 d=js(root/idx)
 with zipfile.ZipFile(root/archive) as z:
  assert sorted(z.namelist())==sorted(list(d)+[idx])
  assert z.read(idx)==(root/idx).read_bytes()
  for name,digest in d.items():assert h(root/name)==digest==H(z.read(name)),name
 return len(d)
assert manifest(W,'LAYOUT.json','WF26C.zip')==10
with zipfile.ZipFile(W/'WF_O_ENTRY.zip') as z:
 assert sorted(z.namelist())==sorted(list(js(W/'FILES.json'))+['FILES.json'])
 assert z.read('FILES.json')==(W/'FILES.json').read_bytes()
 for name,digest in js(W/'FILES.json').items():assert H(z.read(name))==digest
 for name in ('parent.py','run.py'):assert H(z.read(name))==h(W.parent/'changed'/name)
count=0
for l in logs(9750)[1:]:
 n,size,d=l.split()
 assert h(W/n)==d and (W/n).stat().st_size==int(size)
 count+=1
assert count==11
ev=K/'coordC/event26.json'; e=js(ev); d=e['decision']
assert logs(9751)[0].split()[1:]==[h(ev),h(W/'LAYOUT.json')]
assert h(W/'registrar.py')==h(K/'coordC/registrarC2.py')
print('WF26C',count,'installed hashes, 18 O sources, order and registrar OK')
assert manifest(F,'MANIFEST.json','CPU26.zip')==13
x=F/'wf24'; wf=js(x/'WF21.json')
assert wf['active']==False and wf['order_entry']==h(W/'FILES.json')
p3=json.loads(logs(9753)[6])
assert not p3['issued'] and p3['manifest']==h(F/'MANIFEST.json') and p3['archive']==h(F/'CPU26.zip') and p3['site']['tree']==wf['plan_code']
with zipfile.ZipFile(x/'WF21_tree.zip') as z, zipfile.ZipFile(T/'cl1323_keyan10/work/WF21_tree.zip') as base:
 assert sorted(z.namelist())==sorted(wf['code'])==sorted(base.namelist())
 for name,digest in wf['code'].items():assert H(z.read(name))==digest
 print('firstC',len(wf['code']),'vs CL1323 diff',*[f for f in wf['code'] if z.read(f)!=base.read(f)],'issued',p3['issued'])
 for name in ['wf16/parent.py','wf16/receipts.py','wf16/gain20.py']:
  for i,l in enumerate(z.read(name).decode('utf-8-sig').splitlines(),1):
   if any(k in l for k in ['gain20.wf','archive,split20)',"=='SHARED_O'","abs(direct-(points[2]-b['h_N']))"]):print(name,i,l.strip())
ov=js(K/'dense/OVERLAY.json')
assert len(ov)==65
for n,digest in ov.items():
 src=next(p/n for p in (K/'dense',T/'cl1325_keyan10/dense',D) if (p/n).is_file())
 assert h(src)==digest,n
print('E9 overlay 65 incl base OK; inactive')
s=js(K/'coordC/event26.json')['decision']
v=sum(s['vram'].values())
print('order',clock(s['from_ns']/1e9),clock(s['until_ns']/1e9),'latest pre-admission',clock(s['until_ns']/1e9-s['budget']['seconds']-120),'vram MiB',v)
HP=107045211160
def mem(label,avail,extra):
 limit=extra+28*U
 credit=70*U-extra
 print(label,'avail / outstanding K6 / WF required / WF gap / HP gap / HP gap if K6 recovered (negative=surplus)',*[round(x/U,4) for x in (avail,extra,limit,limit+1-avail,HP-avail,HP-avail-credit)])
for j in (9738,9748):
 data={l.split(' ',1)[0]:json.loads(l.split(' ',1)[1]) for l in logs(j) if ' {' in l}
 k6=data['K6_a02']
 anon=int(k6['counters']['RssAnon'].split()[0])*1024
 banks=sum(min(y) for y in k6['cache_sizes_allocated'])
 avail=int(data['capacity']['memory']['MemAvailable'].split()[0])*1024
 mem(j,avail,70*U-anon-banks)
a=json.loads(logs(9752)[5].split(' ',1)[1])['notice']
assert a['required']==a['k6_increment']+28*U
mem(9752,a['available'],a['k6_increment'])
def live(n):
 ls=lines(R/n);ls=ls[ls.index('---')+1:]
 def get(p):return next(l for l in ls if l.startswith(p))
 avail=int([l for l in ls if l.startswith('MemAvailable:')][-1].split()[1])*1024
 mark=ast.literal_eval(get('K6 {')[3:]);nrows,c=map(int,get('K6_banks ').split()[1:])
 assert nrows==3 and c==3*9686609744 and mark['VmSwap']==0
 assert all(l.split()[1:3]==['max','max'] for l in ls if l.startswith('scheduler_limits '))
 mem(ls[0],avail,70*U-c-mark['RssAnon'])
 t=int(get('obs_time_ns ').split()[1]);cpu=int(get('cpu_ticks ').split()[1])/100
 return t,cpu,ls
a=live('OBS_B241.txt')
b=live('READ_241.txt')
def physical(b):
 m=[l for l in b[2] if re.match('^[0-9a-f]{64}  /home',l)]
 assert len(m)==6
 for row,p in zip(m,[W/'LAYOUT.json',W/'registrar.py',W/'bridge26.py',ev,F/'MANIFEST.json',x/'control24.py']):assert row.split()[0]==h(p)
 print('current 241 6 source bindings match site')
physical(b)
k=js(T/'cl131_post_seed2_tools/phase_b/ssh_log/9749_10.4.42.241/stdout.txt')
i=round(k['cache']['init_seconds']*1e9);lim=(2*(165600*10**9-i)//267)/1e9
def timing(b):
 dt=(b[0]-k['cache']['at_ns'])/1e9
 print('cache elapsed (scenario, not G)',round(dt,2),'G cap s',lim,'ratio',round(dt/lim,2),'saving %',round(100*(1-lim/dt),2))
timing(b)
print('CPU seconds / elapsed between two snapshots',round(b[1]-a[1],2),round((b[0]-a[0])/1e9,2))
def mt(b):
 marks=[tuple(map(int,l.split()[1:])) for l in b[2] if l.startswith('mark ')]
 nw,t,q=marks[-1]
 anchor=[tuple(map(int,l.split()[1:])) for l in logs(9739) if l.startswith('mark ')][-1]
 n=2779184+(q-anchor[2])
 print('MTR06 continuous',nw,n,round(n/3150786*100,2))
 for w,t0,q0 in marks[-3:-1]:
  v=(q-q0)*1e9/(t-t0)
  print('06',nw-w,round(v,3),clock(t/1e9+(3150786-n)/v))
mt(b)
def read139(f):
 ls=lines(R/f); tick=next(i for i,l in enumerate(ls) if l.startswith('C_COUNT '))
 t=int(ls[tick+1]);w,q=map(int,ls[tick].split()[1:3])
 assert ls[tick].endswith('other 0')
 print('MTR07',w,q,round(q/3150786*100,2))
 for j in (15,16):
  t0,w0,q0=map(int,lines(T/'cl829_mtr_formal_training_entry/exec/cl1312_139'/f'c13120{j}_139.out')[3].split()[1:4])
  v=(q-q0)*1e9/(t-t0)
  print('07',w-w0,round(v,3),clock(datetime.fromisoformat(ls[0].split()[0]).timestamp()+(3150786-q)/v))
read139('OBS_139.txt')
tab=list(csv.reader(lines(T/'cl1324_keyan10/AUTOBOT_MAIN.tsv'),delimiter='\t'))[1:]
def check(x,y):
 if not y: assert x=='—'
 else: assert abs(float(x.replace('−','-'))-float(y))<0.000501,(x,y)
for i in range(8):
 r=[x.strip() for x in lines(rep)[16+i].split('|')][2:10]
 assert len(r)==8
 for v,old in zip(r,tab[8*i:8*i+8]):check(v,old[3])
for i,j in enumerate([24,25,26,27,29,30,59,61,62]):
 cell=[x.strip() for x in lines(rep)[27+i].split('|')][2:4]
 for q,t0 in zip(cell,[5,8]):
  if q=='—':assert not tab[j][t0]
  else:
   lo,hi=q.split(' 至 ');check(lo,tab[j][t0]);check(hi,tab[j][t0+1])
sw=list(csv.reader(lines(T/'cl1324_keyan10/AUTOBOT_SWINGS.tsv'),delimiter='\t'))[1:]
for i,x0 in enumerate(sw):
 for k0,n in enumerate([6,7,8,9,4,5,10,11,12]):check(lines(rep)[41+i].split('|')[k0+2].strip(),x0[n])
 f=lambda j:float(x0[j])
 assert abs(f(3)-f(4)-f(5))<1e-10 and abs(f(3)-f(7)-f(12))<1e-10
print('AutoBot: 64 point/blank cells, 9 interval rows, 4x9 split; W2, R identities match')
print('refit outer*alpha*window per seed-view, total window visits, lambda evaluations, min complete traversals of 3 banks in fixed extraction',5*5*3247,6*5*5*3247,6*5*5*3247*8,6*9686609744)
if len(sys.argv)>1:
 last=live(sys.argv[1])
 timing(last);mt(last);physical(last)
 if len(sys.argv)>2:read139(sys.argv[2])
