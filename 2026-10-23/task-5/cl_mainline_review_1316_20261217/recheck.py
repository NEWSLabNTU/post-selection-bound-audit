"""Run from T5: python -B cl_mainline_review_1316_20261217/recheck.py. Local evidence only, no model imports or randomness."""
from pathlib import Path as P
import csv, re, sys, hashlib, datetime as dt, zipfile
here=P(__file__).resolve().parent
K=P('cl1316_keyan10')
D=P('cl993_ndpnet_densetnt_seed08_ledger_criticalpath')
def t(p):return p.read_text(encoding='utf-8-sig')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.reader(t(p).splitlines(),delimiter='\t'))
def table(s):return [tuple(map(int,x)) for x in re.findall(r'^20261006\.[01]/windows w=(\d+) a=(\d+) disk0=(\d+) disk1=(\d+) other=0',s,re.M)]
print(sys.version.split()[0], 'T5 only. Decimal B. Times Asia/Taipei. Estimates exclude readback unless indicated.')
s=K/'SUMMARY_CL1316_r2.md'
z=K/'CL1316_20261217.zip'
print('CL1316 summary',h(s),'zip',h(z))
index=rows(K/'INDEX_CL1316.tsv')[1:]
for _,f,n,k in index:
    p=P(f)
    assert p.resolve().is_relative_to(P.cwd()) and p.stat().st_size==int(n) and h(p)==k
names=re.findall(r'^C\d+ \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',t(s),re.M)
assert len(names)==56 and all(h(P(f))==k for f,k in names)
print('Index count',len(index),'summary bindings',len(names),'all matched')
layout=rows(K/'wf/LAYOUT.tsv')
prev=rows(P('cl1315_keyan10/wf2/READS.tsv'))
assert all(h(P(f))==k for k,_,f in layout) and len(set(dst for _,dst,_ in layout))==len(layout)
assert [[k,f] for k,_,f in layout[:len(prev)]]==prev
print('WF layout, prior list, prior runtime, added runtime, excluded from runtime',len(layout),len(prev),sum(x[1].startswith('wf16/') for x in layout[:len(prev)]),len(layout)-len(prev),sum(x[1].startswith('review_only/') for x in layout))
def capacity(s,delta=0):
    margin=[]
    a=table(s)
    assert len(a)==2
    w,n,*written=map(sum,zip(*a))
    print('06 windows and actions',w,n)
    for i,(fs,seed,floor) in enumerate([('nvme0n1p2',8948588544,30*10**9),('nvme1n1p1',10347745280,15*10**9)]):
        avail=min(map(int,re.findall(r'^/dev/'+fs+r' +(\d+) +/',s,re.M)))
        end=avail-(seed-written[i])
        need=floor+2*seed
        gap=end-need
        full=gap-512000000
        margin.append(full)
        print('disk',i,'available',avail,'credited',written[i],'projected',end,'required_07',need,'start margin',gap,'full margin',full,'scenario after A+B',full+delta*(1-2*i))
    return n,margin
print('reported sample at 18:44:44')
old,_=capacity(t(D/'n0_entry/records/cl1316_c05_02'))
snapshot=t(here/'OBS_CL1316.txt').split('## 241')[0]
smoke=sum(map(int,re.findall(r'^(\d+)\s+cl829-reference-smoke-[ab]$',snapshot,re.M)))
print('new sample. Candidate bytes',smoke,'only if allowed, cold and restored correctly')
new,m=capacity(snapshot,smoke)
now=dt.datetime.fromisoformat(re.search('^2026-.*$',snapshot,re.M)[0])
for n0,t0 in [(0,'14:29:59'),(old,'18:44:44')]:
    rate=(new-n0)/(now-dt.datetime.fromisoformat('2026-12-17T'+t0+'+08:00')).total_seconds()
    print('118 from',t0,round(rate,4),'actions/s, ETA 06 and three uninterrupted',*[str(now+dt.timedelta(seconds=(q-new)/rate))[:19] for q in (3299254,9897762)])
print('If new two-seed allocation is needed: shift about 2GB of planned writes per remaining seed to disk 1. Hypothetical margins at this snapshot:',m[0]+4000000000,m[1]-4000000000)
mt=P('cl829_mtr_formal_training_entry/exec/cl1312_139')
def mtobs(k):
    v=t(mt/('c131200%d_139.out'%k))
    stamp,w,n=map(int,re.search(r'C_COUNT (\d+) (\d+) (\d+)',v).groups())
    return stamp,w,n,float(re.search(r'C_PID_ELAPSED_S ([\d.]+)',v)[1])
a,b=mtobs(5),mtobs(6)
v=b[2]/b[3]
N=3150786
print('139 aligned rate, cumulative, actions/window: interval, observed cumulative, whole', (b[2]-a[2])*1e9/(b[0]-a[0]),v,(b[2]-a[2])/(b[1]-a[1]),b[2]/b[1],N/5858)
# Equal symmetric retention only, remaining solo load on 08 larger. Overlapped work per seed is x.
x=(N-b[2])/v/3600-2-.5
# During F8 readback 07 runs unshared. Its work was subtracted from x but that overlap also saves 0.5h.
for r in (.45,.6,x/(2*x+2+.25+.5)):
    print('139 retention',round(r,6),'gain h (2x-x/r+one close+handover+F8 readback)', round(2*x-x/r+2+.25+.5,4))
log=t(P('cl131_post_seed2_tools/phase_b/ssh_log/9659_10.4.42.241/stdout.txt'))
marks={int(i):(int(ns)/1e9,int(n)) for i,ns,n in re.findall(r'^mark (\d+) (\d+) (\d+)',log,re.M)}
ts,actions=marks[4035];rate=(actions-marks[2980][1])/(ts-marks[2980][0])
n=2202694+actions-marks[4033][1]
print('241 from CL1315 4033 to 4035, actions, rate, estimated completion from mark',n,rate,dt.datetime.fromtimestamp(ts+(N-n)/rate,now.tzinfo))
ram=int(re.search(r'MemAvailable: +(\d+)',t(P('cl1316_wf_main/records/site.txt')))[1])*1024
print('241 18:29 RAM, residual, residual with combo peak',ram,ram-74987715475-7144328420-1,ram-74987715475-7144328420-1-42229316)
