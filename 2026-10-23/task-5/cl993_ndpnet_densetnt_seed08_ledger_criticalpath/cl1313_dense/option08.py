"""Counterfactual using administrative free space and retained pair only. No change or run."""
from pathlib import Path
from datetime import datetime
import json
p=Path(__file__).resolve().parent.parent/'n0_entry/records'
def row(name):
    msg=(p/name).read_text().splitlines()
    ts=datetime.fromisoformat(next(l for l in msg if l.startswith('2026-')))
    vals=next(json.loads(l) for l in msg if l.startswith('[{'))
    print(name,ts,[v['available'] for v in vals])
    return ts,[v['available'] for v in vals]
t0,q0=row('cl1312_quota118_01')
t1,q1=row('cl1313_quota01')
t2,q2=row('cl1313_post_quota01')
for a,b,x,y,change in [(t0,t1,q0,q1,0),(t1,t2,q1,q2,2661359616)]:
    hours=(b-a).total_seconds()/3600
    drift=[x[0]-y[0],x[1]+change-y[1]]
    print('hours',hours,'net use excluding archive',drift,'5h linear stress B', [round(v*5/hours) for v in drift])
N=3299254
W=5845
r=5858*4095
pair=[168758,3130496]
print('08 only after hypothetical accepted B2 plus pair, no extra retained overhead or concurrent cost during pair')
f=[q2[i]-i*896234890-2*(pair[i]*W+r) for i in (0,1)]
print('assumed fresh',f)
for floor0,budget in [(30,[0,0]),(25,[2500000000,500000000])]:
    floor=[floor0*10**9,15000000000]
    amount=[f[i]-floor[i]-budget[i]-512000000-r for i in range(2)]
    cap=[v//W for v in amount]
    lo,hi=max(0,N-cap[1]),min(N,cap[0])
    print('floor',floor,'competition',budget,'sum slack',sum(amount)-N*W,'target range',lo,hi)
    if lo<=hi:
        target=min(hi,max(lo,(N+cap[0]-cap[1])//2))
        print('root target',target,'second',N-target,'radius support',lo+7472<=target<=hi-7472)
        margins=[amount[i]-(cnt+3736)*W for i,cnt in enumerate([target,N-target])]
        print('extra after radius',margins,'residual after full allowances',[margins[i]+floor[i] for i in (0,1)])
