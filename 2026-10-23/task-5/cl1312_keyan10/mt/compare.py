"""Taipei. Event model in hours of uncontended solo work. Does not read host data.
C rates refer only to committed actions. All delay arguments are explicit scenarios.
"""
from datetime import datetime,timedelta
import argparse, math
N=3150786
def parse(x):
    dt=datetime.fromisoformat(x)
    if dt.utcoffset()!=timedelta(hours=8):raise ValueError('Taipei +08:00 required')
    return dt
def compare(c7,f8,c8,prep,arm,tail,link,r7f,rf,r7c,r8c):
    # t=0 at C7 observation. No overlapping activity until changes reviewed.
    serial=(c7+tail,c7+tail+link+f8+arm+c8+tail)
    if min(r7f,rf,r7c,r8c)<=0 or max(r7f,rf,r7c,r8c)>1:raise ValueError
    if prep>=c7:return serial,serial
    # During F8. Residual F8 runs solo once C7 is finished.
    x=c7-prep
    span=min(x/r7f,f8/rf)
    x=max(0.,x-span*r7f)
    endF=prep+span+max(0.,f8-span*rf)
    startC=endF+arm
    if x<=1e-9:return serial,(prep+span+tail,startC+c8+tail)
    if x<=arm:return serial,(endF+x+tail,startC+c8+tail)
    # F8 readback occupies arm, C7 runs solo then shares C7/C8.
    # Any additional IO interference belongs in the measured arm/tail or slowdowns.
    x-=arm
    span=min(x/r7c,c8/r8c)
    return serial,(startC+span+max(0.,x-span*r7c)+tail,
                   startC+span+max(0.,c8-span*r8c)+tail)
def run(a):
    t=a.epoch
    def show(h):return (t+timedelta(hours=h)).strftime('%m/%d %H:%M')
    if not 0<=a.n06<=N or not 0<=a.n07<=N:raise ValueError
    if a.v06<=0 or min(a.arm,a.tail,a.link,a.prep,a.tail06)<0:raise ValueError
    if a.v07 is None:
        if a.n07:raise ValueError
        c7=(parse('2026-12-18T03:46:46+08:00')-t).total_seconds()/3600
        print('F ONLY. Historical residual to projected 07 end includes F tail. No launch during F.')
    else:
        if a.v07<=0:raise ValueError
        c7=(N-a.n07)/a.v07/3600
    f8=a.f8
    c8=a.c8 if a.c8 else (N/a.v07/3600 if a.v07 else 29.42*.88610)
    if min(c7,c8,f8)<=0:raise ValueError
    c06=(a.time06-t).total_seconds()/3600+(N-a.n06)/a.v06/3600
    ready=c06+a.tail06
    later=max(ready,(a.other-t).total_seconds()/3600 if a.other else ready)
    start=max(a.prep,(parse('2026-12-16T23:15:00+08:00')-t).total_seconds()/3600) if not a.v07 else a.prep
    def test(*r):return compare(c7,f8,c8,start,a.arm,a.tail,a.link,*r)
    ser,_=test(1,1,1,1)
    print(vars(a))
    print('solo residual07, F8, C8, prep/earliest overlap offset(h)',*(round(n,3) for n in (c7,f8,c8,start)))
    print('06 compute',show(c06),'incl assumed close',show(ready))
    print('A 07/08 closes',*map(show,ser),'three',show(max(ready,*ser)),'not before',show(max(later,*ser)))
    dt=(t-a.time06).total_seconds()+max(ser)*3600
    print('06 rate to meet serial compute proxy / closures adjusted',round((N-a.n06)/((t-a.time06).total_seconds()+(max(ser)-2*a.tail-a.link-a.arm)*3600),4),round((N-a.n06)/(dt-a.tail06*3600),4))
    print('B retention7F,F8,7C,C8 | closes 07 08 three | saved hours 139 three including other readiness')
    for r in ((.45,)*4,(.5,)*4,(.6,)*4,(.75,.6,.55,.55),(.75,)*4,(1.,)*4):
        _,z=test(*r)
        print(r,show(z[0]),show(z[1]),show(max(ready,*z)),*(round(max(y,*ser)-max(y,*z),3) for y in (0,ready,later)))
    for name,cut in [('139',0),('all',later)]:
        def improves(r):return max(cut,*test(r,r,r,r)[1])<max(cut,*ser)-1e-8
        if not improves(1):
            print(name,'no improvement possible here');continue
        lo,hi=0.,1.
        for _ in range(50):
            r=(lo+hi)/2
            if improves(r):hi=r
            else:lo=r
        print(name,'break-even normalized sum for equal retention',round(2*hi,5))
    print('Assumes original serial handoff disappears under B. 07 safety amendment, protection and review in prep. No rework or IO contention outside supplied rates. Unknown later readiness cannot accelerate a bound.')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--epoch',type=parse,required=True)
    p.add_argument('--time06',type=parse,required=True)
    p.add_argument('--other',type=parse)
    for name in ('n06','n07','v06','v07','prep','arm','tail','tail06','link','c8','f8'):
        p.add_argument('--'+name,type=int if name[0]=='n' else float,required=name not in ('c8','v07'))
    run(p.parse_args())
