"""From the T5 root: python -I -B cl_mainline_review_1329_progress_20261218/check.py
Only archived administrative evidence, approved aggregates and hand-coded toys.
No model environment, remote access, row-level data or reader. Deterministic.
"""
from pathlib import Path
from datetime import datetime,timedelta
from hashlib import sha256
import ast,csv,io,json,sys,math,re,types,itertools,zipfile
P=Path(__file__).resolve().parent
T=P.parent
def read(path):return (T/path).read_text(encoding='utf-8-sig')
def sha(path):return sha256((T/path).read_bytes()).hexdigest()
def tsv(path):return list(csv.reader(io.StringIO(read(path)),delimiter='\t'))
def eq(a,b):assert abs(a-b)<1e-9,(a,b)
def fmt(*args):return ' '.join('%.9f'%x for x in args)
def avg(xx):return math.fsum(xx)/len(xx)
# Timing spans on each host, forecasts on Taipei wall clock.
a=read(P/'SITE241.txt');b=read(P/'SITE139.txt')
ad=json.loads(next(l for l in a.splitlines() if l.startswith('{"absent":')))
print('K6 original',ad['status'],'released',ad['released'],'post-cache elapsed hrs not G',(ad['at_ns']-ad['cache']['at_ns'])/3.6e12)
m=ad['host_memavailable_bytes']
print('HP07 available, minimum, gap GiB',fmt(m/2**30,107045211160/2**30,(107045211160-m)/2**30))
I=ad['cache']['init_seconds']
for hr in (48,64):
    cap=(hr*3600-I-7200)/133.5
    print('budget hours',hr,'I',I,'G cap',cap,'extra vs synthetic high 1267 s',cap-1267)
print('old synthetic share of three fits [low with low, high with high]',30163/38738.06,45499/54357.06)
print('sensitivity 100s of G translates to budget hours',133.5*100/3600)
marks={int(k):(int(stamp),int(v)) for k,stamp,v in re.findall(r'^mark (\d+) (\d+) (\d+)',a,re.M)}
t0=datetime.fromisoformat(a[:25])
def dstr(x):return x.strftime('%m-%d %H:%M')
last,part=marks[max(marks)]
orig=read('cl131_post_seed2_tools/phase_b/ssh_log/9769_10.4.42.241/stdout.txt')
assert 'mark 5323 1797587675954123159 1203070' in orig
done=2866008+part-1203070
n=3150786
for size in (50,200):
    ts,start=marks[max(marks)-size]
    rate=(part-start)*1e9/(last-ts)
    end=t0+timedelta(seconds=(n-done)/rate)
    print('06 since',size,'windows',max(marks),done,round(rate,4),'actions/s C ends',dstr(end),'plus 2 h',dstr(end+timedelta(hours=2)))
w7,v7=map(int,re.search(r'^C_COUNT (\d+) (\d+) other 0',b,re.M).groups())
life=int(re.search(r'^ *4126006 +2496744 +\w +(\d+)',b,re.M)[1])
t7=datetime.fromisoformat(b[:25])
tns=int(re.findall(r'^(\d{19})$',b,re.M)[-1])
speeds=[]
for file in ('k11c001_139.out','c1312018_139.out'):
    prev=read('cl829_mtr_formal_training_entry/exec/cl1312_139/'+file)
    ts0,sid,v0=map(int,re.findall(r'^C_COUNT (\d+) (\d+) (\d+)',prev,re.M)[-1])
    speeds.append((str(sid),(v7-v0)*1e9/(tns-ts0)))
for name,rate in speeds+[('start',v7/life)]:
    end=t7+timedelta(seconds=(n-v7)/rate)
    print('07 since',name,'windows',w7,v7,round(rate,4),'actions/s C ends',dstr(end),'08 extrapolated incl 6.605h',dstr(end+timedelta(seconds=n/rate,hours=6.605)))

# Verify the additional lower bound in the consultation using approved summaries.
wf=json.loads(read('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
print('Wayformer: seed, W4, absY, upper T without DA, lower active N abs share, S fraction (nonempty), min active mean absY, max nonempty skip mean absY, lower ratio, mirror R')
Z=[]
for j,(left,right) in enumerate(zip(wf['W2_side_mm'],wf['gain_appendix_mm'])):
    w,a,b0=left[3:]
    hs,hn,p,q,cp,cb,r=right[3:]
    assert left[:3]==right[:3]
    ey,=[r[5] for r in wf['core'] if r[3]==left[1] and r[4]=='W4']
    if j<3:
        sid,(empty,skip,on)=wf['support'][j]
        assert empty==2611 and empty+skip+on==5858 and left[1]==[sid]
        Z.append((skip,on,ey,hn,cp,q))
    else:
        sid='mean'
        skip,on,ey0,hn0,cp0,q0=map(avg,zip(*Z))
        for x,y in [(ey,ey0),(hn,hn0),(cp,cp0),(q,q0)]: eq(x,y)
    eabs=ey+2*hn
    bound=cp+q
    amin=(eabs-bound)*5858/on
    amax=bound*5858/skip
    assert amin>amax
    print(sid,fmt(ey,eabs,bound,1-bound/eabs,on/(on+skip),amin,amax,amin/amax,-w-hs))
for x,y in itertools.product((-3,-1,0,1,4),repeat=2):
    for on in ([0,1] if x==0 else [1]):
        a=max(x,0)-max(y,0)
        b0=max(-y,0)-max(-x,0)
        assert (1-on)*abs(y)<=max(-a,0)+max(b0,0)
        assert abs(x-y)==2*(max(a,0)+max(b0,0))-(x-y)
print('Checked all sign regions and ties, including zero outcome with a real action.')
# A changed mask need not invalidate count, zero fallback or aggregate checks.
x=[0,0,1];y=[2,-2,0]
for mask in ([1,0,1],[0,1,1]):
    assert sum(mask)==2 and all(a or v==0 for a,v in zip(mask,x))
    da=avg([a*(v-z) for a,v,z in zip(mask,x,y)])
    off=avg(x)-avg(y)-da
    t=avg([(1-a)*abs(z) for a,z in zip(mask,y)])
    eq(da+avg([a*z for a,z in zip(mask,y)]),avg(x))
    print('mask',mask,'DA, Doff, T_off',fmt(da,off,t))
