"""Run with python -I -B check28.py. No production invocation, no raw records."""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import hashlib, json, re, zipfile, math, ast, sys
R=Path(__file__).resolve().parent
T=R.parent
D=T/'cl1328_keyan10'
def rd(p):return p.read_text('utf-8-sig')
def sha(b):return hashlib.sha256(b).hexdigest()
def h(p):return sha(p.read_bytes())
tz=timezone(timedelta(hours=8))
def fmt(n):return datetime.fromtimestamp(int(n)/1e9,tz).isoformat(timespec='milliseconds')
def dt(s):return datetime.fromisoformat(s)
def match(s,k):return next(l for l in s.splitlines() if l.startswith(k))
def out(p):return rd(R/p).split('\n---\n',1)[1]
report=D/'SUMMARY_CL1328_r2.md'
c={int(i):(T/n,v) for i,n,v in re.findall(r'^C(\d+) \| sha \| T5\\(.*?) \| ([0-9a-f]{64})$',rd(report),re.M)}
receipt=rd(D/'CLAIMS_SUMMARY_CL1328_r2.txt').splitlines()
assert h(report) in receipt[1] and receipt[-1]=='RESULT: PASS'
assert len(c)==99 and all(h(f)==v for f,v in c.values())
print('Python',sys.version.split()[0],h(report),'matched',len(c))
def x(i):return rd(c[i][0])
def j(i):return json.loads(x(i))
def js(i):return [json.loads(l) for l in x(i).splitlines() if l.startswith('{')]
def event(k):return json.loads(match(x(5),k+' ').split(' ',1)[1])
WF=j(6); F=j(37); adm=event('C2_EXCEPTION'); obs=event('OBSERVATION_END')
assert adm['status'] is WF['C2_exit'] is None and obs['observation_rc']==WF['observer_exit']==0
assert adm['ruling']==c[14][1]==WF['authority'] and c[5][1]==WF['O'] and WF['request']==c[15][1]
assert WF['A']==j(26)['A'] and WF['registration']==c[25][1] and WF['release'] is False
assert WF['science']==h(T/'cl1308_keyan10/wf/MODULE_WOMD_v0_6_CL1308.txt')
assert j(7)['freeze']==c[6][1] and obs['at_ns']==j(7)['prior_O_end']<WF['ns']<j(7)['ns']
w=D/'wf'; z=w/'cpu28'/'wf24'/'WF21_tree.zip'
assert h(z)==WF['A']['zip_sha256'] and h(w/'cpu28/MANIFEST.json')==WF['manifest']
assert all(h(w/'cpu28'/k)==v for k,v in json.loads(rd(w/'cpu28/MANIFEST.json')).items())
with zipfile.ZipFile(z) as b:
 assert len(b.namelist())==len(WF['code'])==81 and all(sha(b.read(k))==v for k,v in WF['code'].items())
assert WF['handler']==h(w/'callback/handler27.py') and WF['receiver']==h(w/'callback/receive27.py')
assert h(w/'authorized28.json') in x(8)
steps=[json.loads(l[5:]) for l in x(5).splitlines() if l.startswith('STEP ')]
assert len(steps)==6 and all(i['wait']['rc']==0 and (i['tally']['windows'],i['tally']['actions'])==(5858,148468) for i in steps)
assert event('RECONCILED')['pins']==39
print('C2 status',adm['status'],'admin rc',obs['observation_rc'],'O 6 stages, 39 pins; freeze, 81 members and callback digests OK')
print('time admin freeze stamp',*[fmt(k) for k in (obs['at_ns'],WF['ns'],j(7)['ns'])])
print('F config, O observed GPUs',set(f['waiter_reference']['configured_gpu'] for f in F.values()),set(a['gpu_proof']['uuid'] for a in steps[::2]))
site=out('LATEST241.txt'); host139=out('SITE139.txt')
for k,v in j(9).items():
 if isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):
  assert 'SHA '+k.split('/')[-1]+' '+v in site
print('WF registration pins',sum(k.startswith('WF_') for k in j(9)),'verified; start',match(site,'ADMIN WF_CPU_CALLBACK28 start').split()[-1])
assert dt(match(site,'ADMIN WF_CPU_CALLBACK28 start').split()[-1]).timestamp()>j(7)['ns']/1e9
for s in site.splitlines():
 if s.startswith('STAGE') and not s.endswith(' -'):
  v=s.split();print(v[1],'seconds start to exit by mtime',(dt(v[5])-dt(v[2])).total_seconds())
GIB=2**30
k6=ast.literal_eval(match(site,'K6 {')[3:])
anon=k6['RssAnon'];bank=int(match(site,'K6_banks').split()[-1])
free=int(match(site,'MemAvailable:').split()[1])*1024
hp=int(x(87).splitlines()[27].split('\t')[2])
print('GiB available, K6 measured, post release delta vs HP if no other change',free/GIB,(anon+bank)/GIB,(free+anon+bank-hp)/GIB)
m6=[list(map(int,l.split()[1:])) for l in site.splitlines() if l.startswith('mark ')]
old=match(x(92),'mark 5323 ').split()
assert match(x(92),'mark 4033 ')==match(site,'mark 4033 ')
old_count,total=map(lambda v:int(v.replace(',','')),re.search('窗，([0-9,]+)/([0-9,]+) 动作',x(91)).groups())
assert total==3150786
n=old_count+m6[-1][-1]-int(old[-1])
print('06 count',m6[-1][0],n)
for count in (50,200):
 _,ns0,q=next(x for x in m6 if x[0]==m6[-1][0]-count)
 rate=(m6[-1][-1]-q)*1e9/(m6[-1][1]-ns0)
 print('06',count,rate,fmt(m6[-1][1]+(3150786-n)/rate*1e9))
r=match(host139,'C_COUNT ').split();r0=match(x(94),'C_COUNT ').split()
n=int(r[2]);ts=int(host139.splitlines()[host139.splitlines().index(' '.join(r))+1])
rate=(n-int(r0[3]))*1e9/(ts-int(r0[1]))
base=dt(rd(R/'SITE139.txt').split()[0])
print('07',r[1],n,rate,(base+timedelta(seconds=(3150786-n)/rate)).isoformat(timespec='seconds'))
i=j(47)['cache']['init_seconds'];cap=lambda hrs:(3600*hrs-7200-i)/133.5
o=int(match(site,'obs_ns ').split()[1]);elapsed=(o-j(47)['cache']['at_ns'])/1e9
print('a02 snapshot after cache, NOT G',elapsed,'CPU cores since #9775',(int(match(site,'cpu_ticks').split()[1])/100-j(47)['original_cpu_ticks']/100)/((o-j(47)['at_ns'])/1e9))
print('I, 48h G cap and hypothetical 64h cap',i,cap(48),cap(64))
# Cost from raw paired timings. Reconstruct a complete pass instead of summing rounded rows.
tr={}
for l in x(58).splitlines()[1:]:
 _,pol,_,ms,_=l.split();tr.setdefault(pol,[]).append(float(ms))
print('omitted training proxy min/max seconds',sum(min(v) for v in tr.values())*615,sum(max(v) for v in tr.values())*750)
def fit(lines):
 return [ast.literal_eval(l.split('seconds/fit ')[1].split(' output')[0])[1] for l in lines.splitlines() if l.startswith('paired')]
single=fit(x(62).split('threads 4')[0]);numpy=fit(x(60))
assert len(numpy)==len(single)==3
for l in x(62).split('threads 4')[0].splitlines():
 if l.startswith('paired'):
  assert abs(float(l.split('[')[1].split(']')[0].split(',')[1])*3247/15/1e9-single[int(l.split()[1])-29])<1e-7
bench=js(81)+js(82)
def vs(k):return [y[k] for y in bench if k in y]
other=math.fsum(sum(vs(k)) for k in ['cross0','independent','matrix','average_ratios','reduce','joint_check','canon','local_io','projected_digest','second','ratio'])
refit=sum(r[1] for r in js(67)[2]['paired_ns_by_25_positions'])*150/1e9
partial=sum(float(l.split()[1]) for l in x(69).splitlines())
# Same byte proxy as the report, decimal seconds rounded to 2 places by its authors.
tap_v=js(72)[1:7]
tap=sum(k['elapsed_ns']['new'] for k in tap_v)/sum(k['bytes']['new'] for k in tap_v)*6*3299254*367*8/1e9
print('tap byte proxy',tap,'round used by report',37.17,'refit distance, other refit, other fixed',refit,partial,other)
print('nonzero cross increment over zero',sum(vs('cross4'))-sum(vs('cross0')))
in28=js(75)
totals=[[v*3*3299254/k['actions']/1e9 for v in k['ns']] for k in in28]
assert all(abs(p-q)<1e-7 for a,b in zip(totals,in28) for p,q in zip(a,b['full']))
cc=[tuple(map(float,l.split()[1:3])) for l in x(79).splitlines()[1:]]
def budget(g):return (math.ceil(i+133.5*g)+7200)/3600
for agg in [min,max]:
 vals=[agg(v) for v in zip(*totals)]
 stats=4*cc[0][1]+374*agg(v[1] for v in cc[1:])
 ratios=3*(vs('matrix')[0]+vs('projected_digest')[0])+18*agg(vs('ratio'))
 fixed=vals[0]+vals[5]+37.17+refit+partial+other+ratios
 py=9*agg(numpy)+vals[1]+vals[3]+234*agg(v[0] for v in cc)+144*agg(vs('column_s')[0])+fixed
 g=9*agg(single)+vals[2]+vals[4]+stats+fixed
 print(agg.__name__,'numpy',py,budget(py),'single',g,budget(g),'unmeasured allowance 48/64',cap(48)-g,cap(64)-g)
 print('serial fit, refit distance, reconciler; percent',9*agg(single),refit,vals[4],100*(9*agg(single)+refit+vals[4])/g)
 print('plus omitted 100s,300s,400s,500s',*[budget(g+inc) for inc in (100,300,400,500)])
 print('max fractional slowdown w/o other costs for 48/64',cap(48)/g-1,cap(64)/g-1)
 print('refit acceleration required after adding 100s,300s',*[refit/(refit-(g+inc-cap(48))) for inc in [100,300]])
 print('hours if every group takes G+100s with same tail, contrast to formula only', (i+107*(g+100)+7200)/3600)
