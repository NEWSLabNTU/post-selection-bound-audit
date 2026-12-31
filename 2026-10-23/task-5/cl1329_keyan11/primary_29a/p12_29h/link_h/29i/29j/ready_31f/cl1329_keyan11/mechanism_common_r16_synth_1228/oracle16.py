"""Pure scalar enumeration, receives only raw fixture tuples; no tested imports."""
from math import isfinite,hypot
from itertools import groupby

def dist(x):
    return sum(hypot(x,0) for _ in range(30))/30

def brute(rows):
    byid={r[0]:r for r in rows}
    legal=lambda row:[(i,d-row[4]) for tag,i,d in row[7] if tag=='replace']
    eligible=[r for r in rows if legal(r)]
    grid={};picked={};winners=[]
    def forecast(row,a,ridge):
        train=[w for w in eligible if w[1]!=a and w[1]!=row[1] and w[3]]
        return row[3]*sum(w[6]-w[5] for w in train)/(len(train)+ridge)
    def pick(p,menu,threshold):
        if not menu:return -1,0.,0.,False
        key,d=min(menu,key=lambda pair:(abs(pair[1]-p),pair[0]))
        score=abs(p)-abs(p-d)
        return key,d,score,isfinite(score) and score>threshold
    def donor(r):return legal(byid[r[8]]) if r[8]>=0 else []
    raw=[]
    for a in range(5):
        arms=('CG','N6','C','S','donor','direct_a','direct_b','direct_c')
        grid={};picked={}
        for arm in arms:
            opts=[]
            for reg in (0,1):
                for mul in (10,5):
                    for th in ((-1.5,0.) if arm in ('donor','S') else (2.,) if arm=='CG' else (None,)):
                        inc=[]
                        for r in eligible:
                            if r[1]==a:continue
                            p=forecast(r,a,reg)*mul/10
                            y=r[6]-r[5]
                            if arm in ('S','donor'):
                                _,u,_,fire=pick(p,legal(r) if arm=='S' else donor(r),th)
                                x=u if fire else 0.
                            elif arm=='CG':x=p if abs(p)>th else 0.
                            elif arm=='N6':x=-r[10]
                            else:x=p*{'C':1,'direct_a':.25,'direct_b':.75,'direct_c':1.5}[arm]
                            inc.append(abs(y)-abs(y-x))
                        opts.append([reg,mul,th,sum(inc)/len(inc)])
            # Tie resolution by original serial order on this synthetic grid.
            best=max(r[-1] for r in opts)
            j=next(i for i,v in enumerate(opts) if best-v[-1]<=1e-6)
            grid[arm]=opts
            picked[arm]=[j,*opts[j]]
        winners.append(picked)
        for r in eligible:
            if r[1]!=a:continue
            def prior(name):
                _,reg,mul,th,_=picked[name]
                return forecast(r,a,reg)*mul/10
            G=prior('CG');P=prior('S');h=abs(G)>picked['CG'][3]
            y=r[6]-r[5]
            gain=lambda d:dist(y)-dist(y-d)
            menu=legal(r)
            reps=[(j,d) for j,d in menu if j in r[9]]
            j,d,score,m=pick(P,menu,picked['S'][3])
            _,dR,_,mr=pick(P,reps,picked['S'][3])
            S=d if m else 0.;CG=G if h else 0.;N=-r[10]
            best=lambda x,M:max([0.]+[dist(y-x)-dist(y-x-z) for _,z in M])
            near,z=min([(0,0.)]+reps,key=lambda t:(dist(t[1]-S),t[0]))
            diff=gain(d)-gain(G);q=dist(G-d);e=dist(y-G)
            q0=min(dist(G-v) for _,v in menu)
            R=dR*mr
            A=pick(G,menu,-float('inf'))[1];B=pick(G,donor(r),-float('inf'))[1]
            common=min(abs(A),abs(B))
            sign=lambda x:(x>0)-(x<0)
            a0=common*(sign(A)-sign(B))*sign(y)
            obj=dict(i=r[0],S=gain(S),CG=gain(CG),C=gain(prior('C')),N6=gain(N),m=m,h=h,
                     j=j-1,score=score,dstar=d,pg=G,ps=P,s0=gain(d),g0=gain(G),
                     a=diff if h and m else 0.,b=gain(d) if m and not h else 0.,
                     c=-gain(G) if h and not m else 0.,H=best(0.,menu),HR=best(0.,reps),
                     near=near,nearDist=dist(S-z),step1=gain(S)-gain(z),step2=gain(z)-gain(R),SR=gain(R),
                     band=next(i for i,x in enumerate([e/2,e,2*e,float('inf')]) if q<=x),
                     qmin=q0,q=q,e=e,delta=diff,common=common,A0=a0,
                     parallel=a0 if G else 0.,noaxis=a0 if not G else 0.,perp=0.)
            for lab,x,flag in [('G',CG,h),('N',N,r[10]!=0)]:
                v=dist(y-x)-dist(y-x-S)
                obj[lab+'all']=v;obj[lab+'on']=v*flag;obj[lab+'off']=v*(not flag)
                obj[lab+'upper']=best(x,menu)
            raw.append(obj)
    return {k:[r[k] for r in raw] for k in raw[0]},winners
