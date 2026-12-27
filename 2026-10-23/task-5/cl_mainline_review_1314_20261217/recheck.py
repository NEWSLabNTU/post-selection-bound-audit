"""CL1314 independent arithmetic on local public administrative aggregates only.
From T5: python -B cl_mainline_review_1314_20261217/recheck.py
No network, reader imports, experiment execution, labels or model data.
"""
import csv, hashlib, json, re, sys, zipfile, math
from datetime import datetime, timezone, timedelta
from pathlib import Path
root=Path(__file__).resolve().parents[1]
here=Path(__file__).parent
k=root/'cl1314_keyan10'
s=k/'SUMMARY_CL1314.md'
z=k/'CL1314_20261217.zip'
def get(p):return p.read_text(encoding='utf-8-sig')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(get(p))
def refs(p):
    result={}
    for n,name,h in re.findall(r'^C(\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})',get(p),re.M):
        f=root/name
        assert sha(f)==h
        result[int(n)]=f
    return result
print('python -B cl_mainline_review_1314_20261217/recheck.py   Python',sys.version.split()[0],'standard library only; deterministic arithmetic')
print('summary',sha(s))
print('archive',sha(z))
m=refs(s)
r=refs(m[19])
rows=list(csv.DictReader(get(k/'INDEX_CL1314.tsv').splitlines(),delimiter='\t'))
for row in rows:
    p=root/row['relative_to_T5']
    assert (p.stat().st_size,sha(p))==(int(row['bytes']),row['sha256'])
with zipfile.ZipFile(z) as archive:
    names=archive.namelist()
    assert len(set(names))==len(names)
    for name in names:assert archive.read(name)==(k/name).read_bytes()
print('summary refs / read note refs / index / local zip files all matched',len(m),len(r),len(rows),len(names))
items=[]
for l in get(m[41]).splitlines():
    h,f=l.split('\t')
    p=root/f
    assert sha(p)==h
    items.append(p)
assert len(items)==len(set(items))
py=[p for p in items if p.suffix=='.py']
print('READS pins / Python / native_link in 67',len(items),len(py),m[38] in items)
for term in [r'def claim_metadata_only_once\b',r'claim_metadata_only_once\(',r'min[_-]?fde|\bfde\b|top[_-]?1[_-]?fde',r'\.last\b']:
    print('search in selected Python',term,[(p.name,i) for p in py for i,l in enumerate(get(p).splitlines(),1) if re.search(term,l,re.I)])
w=load(m[35])
for f,h in w['records'].items():assert sha(Path(f))==h
assert sha(m[35]) in get(m[38]) and sha(items[65]) in get(items[57])
out=next(Path(f) for f in w['records'] if f.endswith('stdout.txt'))
a,b,c=get(out).splitlines()
assert a=='OUTER 0' and json.loads(b.split(' ',1)[1])==w['child_wait'] and json.loads(c.split(' ',1)[1])==w['complete']
print('WF9 receipt pins / run / child,outer,ssh / input,expected,scoring / downstream',len(w['records']),w['run'],w['child_wait']['rc'],w['outer_wait'],w['ssh']['rc'],*[w['complete'][i] for i in ['count','exceptions','scoring_reads']],w['downstream_release'])
hp=load(m[47])
M=hp['maximum_bytes']
assert hp['status']=='MATCH' and hp['exit']==hp['wrapper_exit']==0 and not hp['retry']
hpout=root/'cl131_post_seed2_tools/phase_b/ssh_log/9652_10.4.42.241/stdout.txt'
assert get(hpout).split()==['MATCH',*map(str,hp['counts'].values()),str(M)]
n=M//7233
cpu=3*((6*4817+4081)*60*8+4081*36*8+n*(728+480))
hp3=74832956439+cpu+6*M
print('HP-M files / M / row bound / 2M / 3CPU / HP one pair / HP three pairs',sum(hp['counts'].values()),M,n,2*M,cpu,hp3-4*M,hp3)
N=3150786
mirror=N*(6*30*2*4+6*4+2)
top=N*30*2*8
draws=20000*5858*8
wf=mirror+top+draws
print('WF one seed live array sizes in bytes: Mirror / top XY / draws / subtotal / with HP three-pair scenario',mirror,top,draws,wf,wf+hp3)
print('WF receiver and HP three-pair subtotal exclude runtime, Python objects, other work and transient buffers; no measured peak')
print('synthetic only: geometric lower bound vs uniform, mm before negligible optimization residual',(math.hypot(157.8,40)-40)/2)
text=get(here/'OBS_CL1314.txt')
def host(h):
    parts=[w.split('\n--\n',1) for w in text.split('\n## ')[1:] if w.startswith(str(h)+' ')]
    return [(datetime.fromisoformat(hdr.split()[1]),body) for hdr,body in parts]
def parse(expr,s):return re.search(expr,s,re.M).group(1)
def hours(t,n):return t+timedelta(hours=n)
def fmt(t):return t.strftime('%m-%d %H:%M')
def stamp(x):return datetime.fromtimestamp(x,timezone(timedelta(hours=8)))
for t,q in host(241):
    avail=int(parse(r'^Mem:.*?(\d+)$',q))
    marks=[(int(i),float(tm),int(a)) for i,tm,a in re.findall(r'^mark \((\d+), ([\d.]+), \d+\) (\d+)',q,re.M)]
    i,last,added=marks[-1]
    assert (marks[0][0],marks[0][2])==(2979,4744)
    act6=1662938+added
    speed=(added-4744)/(last-marks[0][1])
    eta=stamp(last+(N-act6)/speed)
    print('241',fmt(t),'MemAvailable / less HP three / less HP three and WF partial',avail,avail-hp3,avail-hp3-wf)
    print('06 C',i+1,act6,'actions/s since first new',round(speed,4),'computed / closed (+2h)',fmt(eta),fmt(hours(eta,2)))
ready=hours(eta,2)
print('WF-O proxy end if first / behind medium HP / behind slow HP',*[fmt(hours(ready,.182+d)) for d in (0,30.38,56.88)])
print('MTR training forward proxy end after O & medium HP / slow HP',*[fmt(hours(ready,.182+d+.94)) for d in (30.38,56.88)])
for t,p in host(139):
    n7,a7=map(int,re.search(r'^C (\d+) (\d+)$',p,re.M).groups())
    sec=int(parse(r'^4126006\s+2496744\s+(\d+)',p))
    v=a7/sec
    c7=(N-a7)/v/3600
    f8=6678.163888165/3600
    c8=N/v/3600
    t7=hours(t,c7+2)
    t8=hours(t7,.25+f8+.5+c8+2)
    print('139',fmt(t),'07 C',n7,a7,'actions/s incl startup',round(v,4),'serial 07 and 08 closes',fmt(t7),fmt(t8))
print('139 shared scenarios per-job retention / 07 and 08 closes / hours saved for three / with training (medium HP)')
for v in (.45,.5,.6):
    # Both tasks retain the same fraction, after a 2 h prep. The 0.5 h F readback leaves C7 alone.
    rem7=c7-2-f8-.5
    assert 0<rem7<c8
    shared7=hours(t,2+f8/v+.5+rem7/v+2)
    shared8=hours(shared7,c8-rem7)
    def savings(when):return round((max(when,t8)-max(when,shared8)).total_seconds()/3600,3)
    print(v,fmt(shared7),fmt(shared8),savings(ready),savings(hours(ready,.182+30.38+.94)))
K,width=3299254,5845
pad=5858*4095
B2=896234890
full=45*10**9+2*512000000+6*pad+3*K*width+B2
A=2*K*width
bound=(A+46150436)//4096*4096-A
pair=45*10**9+2*512000000+4*pad+A+B2+143360
final=43*10**9+2*512000000+2*pad+3*K*width+B2+143360+2957096+bound+64*width
old=41005768704+61893820416
assert old-final==29333348
print('118 reference free / ordinary triple / B2 first, B1 package and pair / conditional last (B2 full) / original last net',old,full,pair,final,old-final)
for t,d in host(118):
    fs=[int(x) for x in re.findall(r'^/dev/nvme\S+ +(\d+) ',d,re.M)]
    assert len(fs)==2
    f=sum(fs)
    count=sum(map(int,re.findall(r'^ +(\d+) 2026100[678]$',d,re.M)))
    ts=[datetime.fromisoformat(x) for x in re.findall(r'^(\S+) SHARD_RC 20261008_t.*? rc=0',d,re.M)]
    print('118',fmt(t),count,'disks / change / net triple / net B2 and pair / net last with B2 full / with B2 reduced',fs,f-old,f-full,f-pair,f-final,f-final+B2-646410240)
    for length in (4,6):
        pace=(ts[-1]-ts[-1-length]).total_seconds()/length
        finish=ts[-1]+timedelta(seconds=pace*(288-count))
        print('118 intervals / s per shard / compute / ideal plus 14.39h',length,round(pace,2),fmt(finish),fmt(hours(finish,14.39)))
print('All forecasts conditional. No extra time for I/O, authorization, interference, delivery or unexpected holds beyond explicit assumptions.')
