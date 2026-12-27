"""Administrative accounting only. No model, source rows, credentials or plan generation."""
import json,hashlib,math
from pathlib import Path
from datetime import datetime
D=Path(__file__).resolve().parents[1]
R=D/'n0_entry/records'
def observations(n):
    lines=(R/n).read_text(encoding='utf8').splitlines()
    t=datetime.fromisoformat(next(l for l in lines if l.startswith('2026-')))
    q=next(json.loads(l) for l in lines if l.startswith('[{'))
    f=[e['available'] for e in q]
    print(n,t,f,'free inodes',[e['free_inodes'] for e in q])
    return t,f
t0,f0=observations('cl1313_post_quota01')
t,F=observations('cl1314_dot_state118_01')
dt=(t-t0).total_seconds()
rate=(f0[0]-F[0])/dt
print('net home bytes',f0[0]-F[0],'in s',dt,'5h stress only',round(rate*18000))
B=4096
def up(n):return (n+B-1)//B*B
def package(p,d):
    m=p/('MANIFEST.'+d)
    names=[p/x for x in json.loads(m.read_bytes())]+[m]
    data=[a.stat().st_size for a in names]
    print(d,'files incl manifest',len(data),'logical',sum(data),'rounded',sum(map(up,data)))
    return sum(map(up,data))
p1=package(D/'cl1313_dense/b1_conditional/package','B1')
p2=package(D/'cl1308_dense_receive/B2_r2/package','B2')
N,W,H=3299254,5845,5858
G=10**9
aux=512000000
pad=H*(B-1)
ordinary=(30*G,15*G)
last=(25*G,15*G)
extra=(2500000000,500000000)
P=896234890
train=3*up(36854*W)
print('training rounded',train,'other within pending after package',P-train-p2)
def receipt(i,k,n):
    obj=dict(placement=[i,k,n,'G'*40,1],assignment='a'*64,seed=20261006,sha256='b'*64)
    return len(json.dumps(obj,sort_keys=True,separators=(',',':')))+1
rec=2*H*receipt(5857,N,7472)+4*(B-1)
print('four windows logs upper',rec,'max line',receipt(5857,N,7472))
# K31 aggregate count classes. Padding incurred on only one disk per window per seed.
def rounding(n):return up(W*n)-W*n
classes=[(82,[63]),(2529,[1+2*x for x in range(1,31)]),
         (2126,[63+31*x for x in range(1,32)]),(1120,[63+31*x for x in range(32,240)]),(1,[7472])]
bounds=[2*sum(q*fn(map(rounding,x)) for q,x in classes) for fn in (min,max)]
bounds=[up(2*N*W+bounds[0])-2*N*W,(2*N*W+bounds[1])//B*B-2*N*W]
print('pair combined padding interval',bounds,'single ownership coarse',2*pad)
def wave(k,f,leave,res=(0,0)):
    amounts=[f[i]-leave[i]-res[i]-aux-k*pad for i in range(2)]
    cap=[x//(k*W) for x in amounts]
    lo,hi=max(0,N-cap[1]),min(N,cap[0])
    x=min(hi,max(lo,(N+cap[0]-cap[1])//2)) if lo<=hi else None
    return sum(amounts)-N*W*k,lo,hi,x
print('08 aggregate min normal / conditional', [sum(l)+2*aux+2*pad+N*W+e for l,e in [(ordinary,0),(last,sum(extra))]])
print('slack, lo, hi, target on home')
print('pending triple',wave(3,F,ordinary,(0,P)))
print('pending pair',wave(2,F,ordinary,(0,P)))
for debit in [P,train+p2]:
    free=[F[0]-p1,F[1]-debit]
    print('B2 debit',debit,'before pair after B1 package',free)
    v=wave(2,free,ordinary)
    print('pair',v)
    x=v[-1]
    counts=[x,N-x]
    print('pair target counts each',counts,'raw pair', [2*W*q for q in counts])
    # Bound individual padding by 4095 times the maximum number of windows on that disk.
    # Simultaneous maxima cannot be added. At least ceil((other-31)/7472) on the other.
    high=[min(bounds[1],2*(H-math.ceil((counts[1-i]-31)/7472))*(B-1)) for i in (0,1)]
    raw=[free[i]-2*W*counts[i]-(rec if i==0 else 0) for i in (0,1)]
    low=[a-2*W*31-b for a,b in zip(raw,high)]
    top=[a+2*W*31 for a in raw]
    print('after pair incl upper receipts, no other writes, coordinate box',low,top)
    print('ordinary slack min max',[wave(1,raw,ordinary)[0]-b for b in reversed(bounds)])
    print('conditional slack min max',[wave(1,raw,last,extra)[0]-b for b in reversed(bounds)])
    print('08 minimum hi, maximum lo; not simultaneous',wave(1,low,last,extra)[2],wave(1,low,last,extra)[1])
    t0=wave(1,[low[0],top[1]],last,extra)[3]
    t1=wave(1,[top[0],low[1]],last,extra)[3]
    print('08 target home envelope',t0,t1,'add 31 on each side for nearest whole-window choice')
    print('remaining after 64 widths for integer caps and radius',wave(1,raw,last,extra)[0]-bounds[1]-64*W)
    print('5h additional pre08 stress ONLY, min slack',wave(1,raw,last,extra)[0]-bounds[1]-round(rate*18000))
print('combined ceiling additional loss from snapshot across all stages before 08, less pair padding and upper receipts, B1 package, rounded B2 and package, 64 widths',
      sum(F)-3*N*W-2*pad-sum(last)-sum(extra)-2*aux-bounds[1]-rec-p1-train-p2-64*W)
