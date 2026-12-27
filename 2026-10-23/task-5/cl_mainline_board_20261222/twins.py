"""Synthetic 07 sensitivity. Adapted from the 06 program cited in the board. No attempt to recover membership.
From T5: python -IB -X utf8 cl_mainline_board_20261222/twins.py
No access to individual observations. Only prints aggregate checks.
"""
import numpy as np, scipy, scipy.sparse as sp, scipy.optimize as opt, sys, math, hashlib, io, runpy, contextlib
from pathlib import Path
here=Path(__file__).resolve().parent
audit=here.parent/'cl_mainline_overlap_20261221'/'audit.py'
assert hashlib.sha256(audit.read_bytes()).hexdigest()=='e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'
with contextlib.redirect_stdout(io.StringIO()):
    R=runpy.run_path(str(audit))
k='20261007'
W1,W4,W2,T,DA,O,To,u,v,aA,bA,hS,hN,p,q,ca,cb=R['values'][1]
g=R['geometry']['systems'][k];g1=g['groups']['V_prime'];g2=g['groups']['V_double'];gD=g['groups']['V']
c1,c2=g['cuts'];rA=R['get'](k,'S')
s0=R['native']['systems'][k]['C-med - S0']['value']
aP=R['order']['P_diff'][k];aJ=R['order']['actual_J'][k]
speed={b:o[k] for b,o in R['speed']['bands'].items()}
N=4817
def close(a,b,eps=3e-7):assert np.max(np.abs(np.array(a)-np.array(b)))<eps,(a,b)
def raw(d):return R['row'](d)
def tables(seed=823):
    # Anonymous integer contingency with common L margins and common joint-action totals.
    rng=np.random.default_rng(seed)
    def fill(bounds,goal):
        lo=np.array([r[3] for r in bounds]);hi=np.array([r[4] for r in bounds])
        m=lo+(goal-lo.sum())*(hi-lo)/(hi-lo).sum()
        j=np.floor(m).astype(int)
        j[np.argsort(j-m)[:goal-sum(j)]]+=1
        assert np.all((lo<=j)&(j<=hi)) and sum(j)==goal
        return j
    def split(d,i):
        n,a,b=raw(d)[:3]
        return [n-a-b+i,b-i,a-i,i]
    def diffset(a):
        groups=list(a['cells'].values())
        rows=np.zeros((15,4),int)
        for l,total in enumerate([418,462,610]):
            cells=groups[l::3]
            for j,(d,both) in enumerate(zip(cells,fill([(z[:3]+(z[4],)+z[4:]) if a is aJ and h==0 else z for h,z in enumerate(map(raw,cells))],total))):
                rows[3*j+l]=split(d,both)
        return rows
    jtab,ptab=map(diffset,[aJ,aP])
    close(jtab.sum(0),ptab.sum(0))
    # Synthetic slots are arbitrary subdivisions of common margins, never read from an evaluation case.
    L=[];B=[];J=[];P=[]
    for l in range(3):
        for b in range(4):
            j=np.repeat(np.arange(5),jtab[l::3,b]);tt=np.repeat(np.arange(5),ptab[l::3,b])
            L.extend([l]*len(j));B.extend([b]*len(j));J.extend(j);P.extend(rng.permutation(tt))
    L,B,J,P=(np.r_[x,[-1]*736].astype(int) for x in (L,B,J,P));B[L<0]=0
    A=B>=2;F=(B%2)==1;I=A&F;U=A&~F
    assert len(J)==N and sum(I)==1490
    # 243 synthetic day sizes: 226*20 + 16*18 + 1*9. Match actual rate surpluses.
    ll=np.full(N,20)
    def pick(mask,n,key=None):
        z=np.flatnonzero(mask)
        assert len(z)>=n,(len(z),n)
        return rng.permutation(z)[:n] if key is None else z[np.argsort(key[z])[-n:]]
    for b,n in enumerate([2,3,2,2]):ll[pick((B==b)&~(A&(J==0)),n)]=9
    for b,n in enumerate([69,78,41,100]):ll[pick((B==b)&(ll==20)&~(A&(J==0)),n)]=18
    wt=1/(243*ll)
    close([sum(wt),wt@A,wt@F],[1,rA,R['get'](k,'N6')])
    # v groups. Partial association with synthetic J suffices; no day labels used.
    st=np.array([split(d,i) for d,i in zip(speed.values(),[550,96,844])])
    close(st.sum(0),np.bincount(B))
    V=np.zeros(N,int)
    key=np.where(L<0,rng.uniform(.1,3.9,N),J)+rng.normal(0,1.6,N)
    for b in range(4):
        z=pick(B==b,st[1,b],-key)
        V[z]=1
        rem=pick((B==b)&(V==0),st[2,b]);V[rem]=2
    H=np.zeros(N,bool);K=H.copy();M=np.zeros(N,int)
    # On U the two distances agree. H on U implies K. Neither of these flags identifies I.
    for m,n1,n2,j1,j2,bothU in [(18,45,59,38,49,7),(20,366,352,330,285,36)]:
        eligible=ll==m
        key=rng.random(N)+J*.064-2.*(J==0)
        H[pick(eligible&I,j1,key)]=1
        H[pick(eligible&U,n1-j1,key)]=1
        K[pick(eligible&I,j2,rng.random(N)+.075*J+.23*H-2.*(J==0))]=1
        K[eligible&U&H]=1
        K[pick(eligible&U&~H,n2-j2-bothU,key)]=1
        assert sum(K&eligible)==n2
    for m,sz in [(18,[33,0,0]),(20,[390,6,161])]:
        for j,n in enumerate(sz):
            if n:
                mask=(ll==m)&A&(M==0)&(J>0)
                if j==1:mask&=(~H)&(~K)
                ix=pick(mask,n,rng.random(N)+(.57 if j==0 else (-2. if j==1 else .71))*H+(.99 if j==1 else .08)*I)
                M[ix]=j+1
    for mm,data in enumerate(g['cells'].values()):
        edge=(M==mm)&A
        assert sum(edge)==data['x']['counts']['windows']
        if 'pi' in data['x']:close(wt@edge,data['x']['pi']*rA)
    for z,b in [(H,g1),(K,g2)]:
        close([sum(z),wt@z],[411,rA*b['pi']])
    return locals()

def days(t,seed=471,steps=490000):
    # Synthetic day packing. Counts, day supports and shared L reached by within-length swaps.
    import random
    rng=random.Random(seed)
    A,F,I,U,J,L,P,H,K,M,ll,V=(t[k] for k in 'A F I U J L P H K M ll V'.split())
    events={}
    for j,(n,d) in enumerate(speed.items()):events[n]=(d,V==j)
    for j,d in enumerate(list(aP['margins'].values())[5:]):events['L'+str(j)]=(d,L==j)
    assert list(aP['margins'].values())[5:]==list(aJ['margins'].values())[5:]
    for tag,r,bin_ in [('P',aP,P),('J',aJ,J)]:
        for j,d in enumerate(list(r['margins'].values())[:5]):events[tag+str(j)]=(d,bin_==j)
        for j,(n,d) in enumerate(r['cells'].items()):
            events[tag+n]=(d,(bin_==j//3)&(L==j%3))
    names=list(events)
    groups=[r[1] for r in events.values()]+[H,K]+[A&(M==q) for q in range(4)]+[A]
    target=[r[0]['counts']['days'] for r in events.values()]+[185,189,239,185,6,109,240]
    goal=[(d['counts']['days']*d['S_rate']['day_equal']['value'],d['counts']['days']*d['N6_rate']['day_equal']['value']) for d,z in events.values()]
    B=[int(a)*2+int(f) for a,f in zip(A,F)]
    day=[None]*N
    lens=[20]*226+[18]*16+[9];board=[[] for _ in lens]
    pools={j:np.flatnonzero(ll==j).tolist() for j in (20,18,9)}
    for l,slots in pools.items():
        rng.shuffle(slots)
        bins=[d for d,n in enumerate(lens) if n==l for _ in range(l)]
        # L>=53 is intentionally concentrated on fewer days in both tabulations.
        allowed=[d for d in bins if d%243<166 or 226<=d<237 or d==242]
        rng.shuffle(allowed)
        for i in slots:
            if L[i]==2:
                d=allowed.pop();day[i]=d;board[d].append(i)
        free=[d for d,n in enumerate(lens) if n==l for _ in range(n-len(board[d]))]
        rng.shuffle(free)
        for i in slots:
            if day[i] is None:day[i]=free.pop()
    # Use three high-index anonymous full days with no S and a fourth without 00.
    def forbidden(i,d):
        return A[i] and (223<=d<226 or (d==222 and M[i]==0))
    for i in range(N):
        if forbidden(i,day[i]):
            h=rng.choice([v for v in pools[20] if not A[v] and L[v]!=2 and day[v]<221])
            day[i],day[h]=day[h],day[i]
    # Give six anonymous Q1 actions their own prescribed support sizes.
    # Keep joint daily counts in these six days fixed during swaps.
    rr=np.random.default_rng(131)
    ij=set(range(6));free0=set(pools[20]);locked=set()
    rem={n:20 for n in range(226)}
    def reserve(mask,j,ct):
        elig=sorted(i for i in free0 if mask[i])
        got=rr.choice(elig,ct,replace=False)
        for i in got:free0.remove(i);day[i]=j
        rem[j]-=ct
    for d,(ell,ng,nq) in enumerate([(1,1,4),(1,2,4),(2,3,5),(2,4,5),(2,5,7),(2,6,12)]):
        reserve((J==0)&(L==ell)&A,d,1)
        reserve((J==0)&(L==ell)&(~A),d,ng-1)
        reserve((J==0)&(L!=ell)&(~A),d,nq-ng)
        reserve(J!=0,d,rem[d])
    assert all(day[i] in ij for i in np.flatnonzero((J==0)&A))
    for d in range(6,166):
        take=(sum(L[i]==2 for i in free0)+165-d)//(166-d)
        if take:reserve(L==2,d,take)
    assert not any(L[i]==2 for i in free0)
    for d in reversed(range(6,226)):
        cnt=sum(day[i]==d and i not in free0 for i in pools[20])
        reserve(~A if d>=222 else (L!=2),d,20-cnt)
    assert not free0
    memberships=[set(np.flatnonzero(x).tolist()) for x in np.array(groups).T]
    width=len(groups)
    # Packed counter of n, nA, nF. All are <=20.
    gain=[1024+32*(b//2)+(b%2) for b in B]
    tab=[[0]*243 for _ in range(width)]
    for i,ii in enumerate(memberships):
        for j in ii:tab[j][day[i]]+=gain[i]
    look={0:(0.,0.)}
    for n in range(1,21):
        for a in range(n+1):
            for f in range(n+1):look[1024*n+32*a+f]=(a/n,f/n)
    cnt=[sum(b>0 for b in col) for col in tab]
    rate=[list(map(sum,zip(*(look[b] for b in col)))) for col in tab]
    def obj(j,m,a,f):
        v=abs(m-target[j])
        if j<len(goal):
            x,y=goal[j]
            v+=.7*((a-x)**2+(f-y)**2)
        return v
    loss=[obj(j,cnt[j],*rate[j]) for j in range(width)]
    rw=rng.random;pick=rng.choice
    for it in range(steps):
        if it%1000==0:
            temp=max(.00005,.85*(1-it/steps)**4)
        pool=pools[20 if rw()<.94 else 18]
        i,h=pick(pool),pick(pool);d,e=day[i],day[h]
        if d==e or (d<6 and J[i]==0) or (e<6 and J[h]==0) or ((d<6 or e<6) and (J[h]==0 or J[i]==0)) or forbidden(i,e) or forbidden(h,d) or (L[i]==2 and 166<=e<226) or (L[h]==2 and 166<=d<226) or (L[i]==2 and 237<=e<242) or (L[h]==2 and 237<=d<242):continue
        l,r=memberships[i],memberships[h];li,ri=gain[i],gain[h]
        cut=0.;deltas=[]
        for j in l|r:
            delta=(ri if j in r else 0)-(li if j in l else 0)
            if not delta:continue
            bd,be=tab[j][d],tab[j][e]
            ad,ae=bd+delta,be-delta
            m=cnt[j]+(ad>0)+(ae>0)-(bd>0)-(be>0)
            a,f=rate[j]
            a+=look[ad][0]+look[ae][0]-look[bd][0]-look[be][0]
            f+=look[ad][1]+look[ae][1]-look[bd][1]-look[be][1]
            v=obj(j,m,a,f);cut+=v-loss[j]
            deltas.append((j,ad,ae,m,a,f,v))
        if cut<=0 or (cut<temp*23 and math.exp(-cut/temp)>rw()):
            day[i],day[h]=e,d
            for j,ad,ae,m,a,f,v in deltas:
                tab[j][d]=ad;tab[j][e]=ae;cnt[j]=m;rate[j]=[a,f];loss[j]=v
    day=np.array(day);lens=np.array(lens)
    assert np.all(lens[day]==ll)
    print('Day support L1 error, rate penalty',sum(abs(x-y) for x,y in zip(cnt,target)),sum(loss))
    errors=[(j,cc-t) for j,(cc,t) in enumerate(zip(cnt,target)) if cc!=t]
    if errors:print(errors)
    support={};deltas=[]
    for j,(name,(d,mask)) in enumerate(events.items()):
        by=np.bincount(day[mask],minlength=243)
        w=mask/np.maximum(1,by[day])/d['counts']['days']
        support[name]=(d,w)
        deltas.extend([w@flag-d[n+'_rate']['day_equal']['value'] for n,flag in zip(('S','N6'),(A,F))])
    print('Unmixed marginal errors, max abs, rms',max(abs(x) for x in deltas),np.mean(np.square(deltas))**.5)
    t.update(day=day,support=support,events=events,groups=groups,target=target)
    return t

def mixture(t):
    # Convexify only activation assignments. Raw totals fixed within each joint cell, at day length 20.
    day,A,F,I,U,L,H,K,M,wt,support,events=(t[j] for j in 'day A F I U L H K M wt support events'.split())
    m0=(t["J"]>0)&(M==0)&(~H)&(~K)&(L>=0)&(((day<222)|(day>=226)))
    mixed=np.zeros(N,bool);aver={}
    P,J,V=t['P'],t['J'],t['V']
    typ=J*100+P*20+L*4+V+300
    # Protect >=1 original 00 action per day. Membership of all supports is fixed.
    prot=np.zeros(N,bool)
    for j in range(243):
        z=np.flatnonzero((day==j)&A&(M==0))
        if len(z):prot[z[np.argmax(H[z]|K[z]|F[z])]]=1
    for arm,flag,elig in [('S',A,m0),('N6',F,(L>=0)&~H&~K&~(A&(J==0)))]:
        ss=np.flatnonzero(elig&~mixed&(t['ll']==20)&((~prot) if arm=='S' else True))
        mask=[z[1] for z in events.values()]
        w=[rr[1] for rr in support.values()]
        f=flag.astype(float)
        cat=typ*2+A.astype(int) if arm=='N6' else typ*2+F.astype(int)
        tt=sp.csr_matrix((np.ones(N),(cat,np.arange(N))),shape=(max(cat)+1,N))
        eqs=[tt,sp.csr_matrix(np.array(w,dtype=float)*150)]
        rhs=[np.zeros(tt.shape[0]),np.array([(d[arm+'_rate']['day_equal']['value']-ww@f)*150 for d,ww in support.values()])]
        X=sp.vstack(eqs,format='csr')[:,ss]
        c=1.-2*f[ss]
        ret=opt.linprog(c,A_eq=X,b_eq=np.concatenate(rhs),bounds=np.stack([-f[ss],1.-f[ss]],1),method='highs')
        if not ret.success:print(arm,ret.message);raise ValueError()
        ff=f.copy();ff[ss]+=ret.x
        changed=abs(ff-f)>1e-8;ff[~changed]=f[~changed]
        print(arm,'changed, abs delta, max per slot',sum(changed),sum(abs(ff-f)),max(abs(ff-f)))
        for d,ww in support.values():
            close(ww@ff,d[arm+'_rate']['day_equal']['value'])
        close(tt@(ff-f),0);close(np.array(mask)@(ff-f),0)
        assert np.max(ff)<=1+1e-8 and np.min(ff)>=-1e-8 and not np.any(mixed&changed)
        if arm=='S':
            assert not np.any(changed&((M!=0)|prot))
        close(wt@ff,wt@f)
        mixed|=changed
        aver[arm]=ff
    t.update(mixed=mixed,aver=aver)
    return t

def design(t,level=2,seed=19301):
    A,F,I,U,J,L,P,H,K,M,wt,V,support=(t[k] for k in 'A F I U J L P H K M wt V support'.split())
    # Fix signs by anonymous synthetic strata and random draws, never by real units.
    rng=np.random.default_rng(seed)
    low=J<=2
    yp=F&(rng.random(N)<np.where(low,.19,.81))
    xp=A&(rng.random(N)<np.where(low,.34,.68))
    # order on same-sign regions. 1 means X >= Y, else X <= Y
    better=np.where(xp!=yp,xp,np.where(I,rng.random(N)<.51,np.where(A,xp,~yp)))
    xp[A&(J==0)]=False
    jj=np.flatnonzero(A&(M==2))
    xp[jj]=[0,0,0,1,1,1];yp[jj]=[0,0,1,0,0,1]
    better[jj]=[False,True,False,True,True,True]
    yp[A&(J==0)]=False;better[A&(J==0)]=True
    names='X Y d e J C R'.split()
    D={k:j*N+np.arange(N) for j,k in enumerate(names)}
    n=len(names)*N
    lo=np.zeros(n);hi=np.full(n,3000.)
    def box(name,lb,ub):
        lo[D[name]]=lb;hi[D[name]]=ub
    box('X',np.where(A&~xp,-780.,0.),np.where(xp,780.,0.))
    box('Y',np.where(F&~yp,-650.,0.),np.where(yp,650.,0.))
    for name,group,cut in [('d',H,c1),('e',K,c2)]:
        x=np.where(group,cut+.6,np.where(A,.05,0.))
        y=np.where(group,850.,np.where(A,cut-.4,0.))
        j=np.flatnonzero(I&group&(J>=3))[0];y[j]=x[j]
        j=np.flatnonzero(I&~group&(J>=3)&~t['mixed'])[0];x[j]=y[j]=cut
        box(name,x,y)
    # Changed flags, if any, carry zero gain. Their low displacement is 1 mm on A.
    mix=t['mixed']
    for name in ['X','Y','d','e']:
        ix=D[name][mix]
        lo[ix]=hi[ix]=A[mix].astype(float) if name in ['d','e'] else 0.
    # Exact native quintile boundaries with 4,081 eligible and integer quantile ranks.
    cuts=np.array([0]+aJ['cuts']+[3000.])
    j0=np.where(L<0,0.,cuts[J]+(J>0)*.00001);j1=np.where(L<0,3000.,cuts[J+1])
    for j in range(4):
        z=np.flatnonzero((J==j)&~F)[0];j0[z]=j1[z]
    box('J',j0,j1)
    rows=[];cols=[];coef=[];rhs=[];types=[]
    lo[D['C']]=.01
    lo[D['C'][mix]]=1.
    def add(c,v,kind='eq',local=None):
        d=np.atleast_1d(v)
        if local is None:
            ix=np.array([len(rhs)]);z=slice(None);rhs.extend(d);types.append(kind)
        else:
            z=np.flatnonzero(local)
            ix=np.arange(len(z))+len(rhs);rhs.extend(np.broadcast_to(d,(N,))[z]);types.extend([kind]*len(z))
        for k,y in c.items():
            b=np.broadcast_to(y,(N,))[z]
            nz=b!=0
            rows.append(np.broadcast_to(ix,b.shape)[nz]);cols.append(D[k][z][nz]);coef.append(b[nz])
    def loc(c,mask=A,vv=0.,kind='ub'):add(c,vv,kind,mask)
    # Pointwise absolute errors and distances. Inactive flags have zero increments.
    loc({'Y':np.where(better,1.,-1.),'X':np.where(better,-1.,1.)},I)
    loc({'X':np.where(xp,1.,-1.),'d':-1.})
    loc({'X':np.where(better,1.,-1.),'Y':np.where(better,-1.,1.),'e':-1.})
    loc({'d':1.,'e':-1.},U,0.,'eq')
    if level>=1:
        allz=np.ones(N,bool)
        loc({'X':1.,'C':-1.},A);loc({'Y':1.,'C':-1.},F)
        loc({'X':1.,'d':1.,'C':-2.},A);loc({'X':1.,'Y':1.,'e':1.,'C':-2.},A)
        loc({'R':1.,'J':-1.},L>=0)
        # Bound the calibration change. This is a synthetic cap, not a learned step.
        for s in (1.,-1.):loc({'J':s,'C':-s},allz,180.)
        add({'J':wt,'C':-wt},s0)
    for name,(r,w) in support.items():
        add({'Y':w},r['N6 - C-med']['value']);add({'X':w,'Y':-w},r['S - N6']['value'])
        if level>=1:
            add({'J':w},r['J_native']['value']);add({'J':w,'C':-w},r['C-med - S0']['value'])
            if 'H_native' in r:add({'R':w},r['H_native']['value'])
    add({'X':wt},W1);add({'Y':wt},W4)
    add({'X':-wt*(~xp)},hS);add({'Y':-wt*(~yp)},hN)
    add({'X':wt*xp*better,'Y':-wt*yp*better},p)
    add({'X':wt*(~xp)*better,'Y':-wt*(~yp)*better},q)
    add({'Y':wt*yp*~A},u);add({'Y':-wt*(~yp)*~A},v)
    for dd,gg,flag in [('d',g1,H),('e',g2,K)]:
        add({dd:wt},gg['acted_U']/gg['acted_per_mm'])
        add({dd:wt*flag},gg['group_U']/gg['group_per_mm'])
    add({'X':wt*H},g1['group_U'])
    add({'X':wt*H,'Y':-wt*H},gD['group_U'])
    add({'X':wt*K,'Y':-wt*K},g2['group_U'])
    for m,b in enumerate(g['cells'].values()):
        if 'pi' not in b['x']:continue
        w=wt*A*(M==m)
        add({'X':w},b['x_prime']['group_U'])
        add({'X':w,'Y':-w},b['x']['group_U'])
        add({'d':w},b['x_prime']['group_U']/b['x_prime']['group_per_mm'])
    # Objective is S-only gain on full day weights.
    obj=np.zeros(n);obj[D['X']]=wt*U
    mat=sp.coo_matrix((np.concatenate(coef),(np.concatenate(rows),np.concatenate(cols))),shape=(len(rhs),n)).tocsr()
    mask=np.array(types)=='eq';rhs=np.array(rhs)
    eq=mat[mask];y=rhs[mask];ub=mat[~mask];z=rhs[~mask]
    return locals()

def double(t,h,both=(0.,4.5),strength=3):
    obj,ub,z,eq,y,lo,hi,D=(h[k] for k in ('obj','ub','z','eq','y','lo','hi','D'))
    # Reuse all synthetic assignments and every continuous coordinate except X.
    size=len(obj);oz=sp.csr_matrix((1,N))
    def split(m):
        ix=m[:,:N].getnnz(axis=1)>0
        return sp.vstack([sp.hstack([m,sp.csr_matrix((m.shape[0],N))]),
          sp.hstack([sp.csr_matrix((sum(ix),N)),m[ix,N:],m[ix,:N]])],format='csr'),ix
    E,ie=split(eq);U,iu=split(ub)
    o=sp.csr_matrix(obj[:N])
    em=sp.vstack([E,sp.hstack([o,sp.csr_matrix((1,size))]),sp.hstack([sp.csr_matrix((1,size)),o])],format='csr')
    emy=np.r_[y,y[ie],both];uzy=np.r_[z,z[iu]]
    daymat=sp.csr_matrix((np.ones(N),(t['day'],np.arange(N))),shape=(243,N))
    for mask in [t['A'],t['H'],t['K']][:strength]:
        dv=daymat.multiply(mask[None,:])
        em=sp.vstack([em,sp.hstack([dv,sp.csr_matrix((243,size-N)), -dv])],format='csr')
        emy=np.r_[emy,np.zeros(243)]
    # Keep G_U and total absolute X on each synthetic day fixed too.
    sg=np.where(h['xp'],1.,-1.)
    for m in (sp.csr_matrix(t['wt']*t['U']*sg),daymat.multiply(sg[None,:])):
        em=sp.vstack([em,sp.hstack([m,sp.csr_matrix((m.shape[0],size-N)),-m])],format='csr')
        emy=np.r_[emy,np.zeros(m.shape[0])]
    print('Joint design dimensions, columns/equalities/inequalities',size+N,len(emy),len(uzy),flush=True)
    ret=opt.linprog(np.zeros(size+N),U,uzy,em,emy,bounds=np.stack((np.r_[lo,lo[:N]],np.r_[hi,hi[:N]]),axis=-1),
       method='highs-ipm',options={'time_limit':240})
    print(ret.message,flush=True)
    if not ret.success:return
    print('Joint numerical residuals',max(abs(em@ret.x-emy)),max(U@ret.x-uzy))
    for arr in (ret.x[:size],np.r_[ret.x[size:],ret.x[N:size]]):
        res=[max(abs(eq@arr-y)),(ub@arr-z).max(),(lo-arr).max(),(arr-hi).max()]
        print('errors',np.round(res,11),'B',obj@arr,'D_I',DA-obj@arr,flush=True)
        yield arr

def check(t,h,worlds,targets,paired):
    A,F,I,U,J,L,P,H,K,M,wt,V,day,events,avg,mix=(t[k] for k in 'A F I U J L P H K M wt V day events aver mixed'.split())
    assert len(worlds)==2 and len(events)==46 and len(np.unique(day))==243
    assert np.max(np.bincount(day))==20
    close(wt,1./(243*np.bincount(day)[day]))
    for mask,nd in zip(t['groups'],t['target']):assert len(np.unique(day[mask]))==nd
    if paired:close(worlds[0][N:],worlds[1][N:])
    D=h['D']; x0,x1=[v[:N] for v in worlds]
    for z in ((A,H,K) if paired else ()):close(np.bincount(day,weights=(x0-x1)*z),0.)
    if paired:
        close(wt@(U*(abs(x0)-abs(x1))),0.)
        close(np.bincount(day,weights=abs(x0)-abs(x1)),0.)
        close(np.bincount(day,weights=(x0-x1)*A),0.)
        print('Verified common G_U across worlds and same daily total absolute X')
    def groupavg(mask,amount):
        ids=day[mask];ws=np.bincount(ids,weights=amount[mask]);ns=np.bincount(ids)
        return np.mean(ws[ns>0]/ns[ns>0])
    def pos(w):return np.maximum(w,0.)
    for goal,result in zip(targets,worlds):
        X,Y,d,e,j,c,r=[result[D[id]] for id in ('X','Y','d','e','J','C','R')]
        a=X-Y;sig=[X,Y,a,A*a,(~A)*abs(a),pos(-X),pos(-Y),pos(pos(X)-pos(Y)),pos(pos(-Y)-pos(-X)),
                   pos(pos(Y)-pos(X)),pos(pos(-X)-pos(-Y)),U*X,I*a]
        close([wt@s for s in sig],[W1,W4,W2,DA,To,hS,hN,p,q,ca,cb,goal,DA-goal])
        close(X[~A],0.);close(Y[~F],0.);close(X[mix],0.);close(Y[mix],0.)
        close(d[mix],A[mix].astype(float));close(e[mix],A[mix].astype(float))
        close(d[U],e[U]);close([wt@(j-c),wt@(j-c+Y),wt@(j-c+X)],[s0,s0+W4,s0+W1])
        close(np.quantile(j[L>=0],[.2,.4,.6,.8]),aJ['cuts'])
        close(np.searchsorted(aJ['cuts'],np.round(j[L>=0],8)-2.e-8),J[L>=0])
        for mask,dst,stat,cut,val in [(H,d,g1,c1,X),(H,d,gD,c1,a),(K,e,g2,c2,a)]:
            close(np.quantile(dst[A],.80),cut)
            assert np.array_equal(A&(dst>cut),mask)
            close(wt@(dst*mask)/(wt@dst),stat['sigma'])
            close(wt@(mask*val),stat['group_U'])
            close(wt@(mask*val)/(wt@(mask*dst)),stat['group_per_mm'])
            close(wt@(A*val)/(wt@dst),stat['acted_per_mm'])
            close(wt@((mask-stat['sigma']*A)*val),stat['V'])
        for m,b in enumerate(g['cells'].values()):
            for key,amt in [('x_prime',X),('x',a)]:
                z=b[key];flag=A&(M==m)
                if 'group_U' in z:
                    close([wt@(amt*flag),wt@(d*flag)/(wt@d),wt@(amt*flag)/(wt@(d*flag))],
                          [z['group_U'],z['sigma'],z['group_per_mm']])
        # Realizability of four scalar ADE distances by nonnegative cut lengths.
        # Vertices: assessment target, C, N and S. Distances to first three vertices for S
        # may vary across worlds. Base distances and positions can stay fixed.
        cn=np.where(F,np.maximum(np.maximum(abs(Y),abs(d-e)),.0001),0.)
        cn[mix&F]=1.
        cn[~A&F&~mix]=np.maximum(abs(Y[~A&F&~mix]),.0001)
        assert min(c-X)>=-1e-7 and min(c-Y)>=-1e-7
        base=np.stack([c-(Y+cn)/2,(cn+Y)/2,(cn-Y)/2],axis=0)
        eall=np.where(A,e,cn)
        residuals=np.stack([c-X,d,eall])-base
        total=residuals.max(axis=0);split=(total-residuals)/2;extra=total-split.sum(axis=0)
        assert min(base.min(),split.min(),(base-split).min(),extra.min())>=-1e-7
        close(base+extra+split.sum(axis=0)-2*split,np.stack([c-X,d,eall]))
        assert not np.any(I & (cn<=0))
        gains=[];raw_rates=[];rates=[];rates_mix=[]
        for name,(b,mask) in events.items():
            assert sum(mask)==b['counts']['windows'] and len(set(day[mask]))==b['counts']['days']
            for key,amount in [('J_native',j),('H_native',r),('C-med - S0',j-c),('N6 - C-med',Y),('S - N6',a)]:
                if key in b:gains.append(groupavg(mask,amount)-b[key]['value'])
            for arm,flag in [('S',A),('N6',F)]:
                err=lambda arr:groupavg(mask,arr)-b[arm+'_rate']['day_equal']['value']
                raw_rates.extend([np.mean(v[mask])-b[arm+'_rate']['raw'] for v in [flag,avg[arm]]])
                rates.append(err(flag));rates_mix.append(err(avg[arm]))
        close(gains,0.);close(rates_mix,0.);close(raw_rates,0.)
        print('Checked B_S, D_I, W2',wt@(U*X),wt@(I*a),wt@a)
        print('Stratum means number, max err',len(gains),max(map(abs,gains)))
        print('Raw rates max err, mixed rate max err, unmixed day rate max err and count over 1e-8',
              max(map(abs,raw_rates)),max(map(abs,rates_mix)),max(map(abs,rates)),np.sum(np.abs(rates)>1e-8))
    if paired:print('Daily X, H1 X, H2 X equal across worlds. Same scalar C, Y, d, e, j, r, assignments.')
    print('Single synthetic schedule: exact counts, day support, reported means, sign and movement totals; stratum day action rates approximate.')
    print('Mixture: stratum day action rates in expectation only. This is not a realized finite-sample witness or a fitted model.')

def detail(t,h,a):
    X,Y,d,e=[a[h['D'][k]] for k in ('X','Y','d','e')]
    w,I,U,A,F=t['wt'],t['I'],t['U'],t['A'],t['F']
    Am,Fm=t['aver']['S'],t['aver']['N6']
    close([w@Am,w@Fm,w@(Am*Fm)],[rA,R['get'](k,'N6'),w@I])
    close((Am-A.astype(float))*(Fm-F.astype(float)),0.)
    # All altered slots carry zero X,Y. A changed S action has d=e=1 if on, d=e=0 if off.
    ds=d+Am-A;es=e+Am-A
    close([w@ds,w@es,w@(ds*(1-Fm))],[w@d,w@e,w@(U*d)])
    close([w@(Am*(1-Fm)*X),w@(Am*Fm*(X-Y))],[w@(U*X),w@(I*(X-Y))])
    assert np.all(Am[t['H']|t['K']]==1.)
    for ix in range(4):
        z=(t['M']==ix)
        close([w@(Am*z),w@(ds*z)],[w@(A*z),w@(d*z)])
    # Amounts recomputed on the common support, using full weights
    pos=lambda x:np.maximum(x,0.)
    b=w@(U*X);di=w@(I*(X-Y));au=w@(U*abs(X))
    i=w@(I*pos(pos(X)-pos(Y)));j=w@(I*pos(pos(-X)-pos(-Y)))
    close([di,au,b],[q-v-ca+u+i-j,p+cb-i-j,p-cb-i+j])
    print('B DI DI/W2 G_U M_U i j common_gross',*(round(float(z),10) for z in (b,di,di/W2,au,w@(U*d),i,j,w@(I*abs(X-Y)))))
if __name__=='__main__':
    print('Synthetic 07 only. Python numpy scipy',sys.version.split()[0],np.__version__,scipy.__version__,'seeds 823 471 131 19301',flush=True)
    t=mixture(days(tables()));h=design(t,1)
    print('U I raw/day mass; two high group masses',sum(t['U']),sum(t['I']),*[float(t['wt']@t[tag]) for tag in ('U','I','H','K')])
    print('Extremes with same schedule, sign cones and mixed slots. Other continuous variables free.')
    endpoints=[]
    for direction,goal in [(-1.,-cb),(1.,p)]:
        ret=opt.linprog(-direction*h['obj'],h['ub'],h['z'],h['eq'],h['y'],bounds=np.stack([h['lo'],h['hi']],axis=1),method='highs-ipm',options={'time_limit':210})
        assert ret.success,ret.message
        a=ret.x
        err=max(max(abs(h['eq']@a-h['y'])),max(h['ub']@a-h['z']),max(h['lo']-a),max(a-h['hi']))
        print('target, attained, maximum violation',goal,h['obj']@a,err,flush=True)
        assert err<3e-7
        close(goal,h['obj']@a)
        endpoints.append(a)
    check(t,h,endpoints,(-cb,p),False)
    for a in endpoints:detail(t,h,a)
    print('Twins. Same scalar coordinates other than X and same daily X, X on H and K.')
    worlds=list(double(t,h))
    check(t,h,worlds,(0.,4.5),True)
    for a in worlds:detail(t,h,a)
    print('Interpolation respects fixed cones. At B=2.5 the common contribution is positive but below half.')
    middle=worlds[0]+(worlds[1]-worlds[0])*(2.5/4.5)
    detail(t,h,middle)
    print('All figures are aggregate witnesses under specified relaxations, no evaluation predictions.')
