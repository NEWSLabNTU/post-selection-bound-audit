"""WF ordinary CL168/176. Only private, keyed scalar inputs after all three exits.
Output projections contain aggregates. Source keys, per-scene scalar records and
bootstrap prefixes stay with the restricted staging authority, never in reports.
"""
from itertools import combinations
from math import fsum, isfinite
from types import SimpleNamespace as NS
import numpy as np
from scipy.stats import rankdata

SEEDS=(20261006,20261007,20261008)
TRANSFER='oracle-action transfer: scenario-equal mean of D^(dst)_w(a*_src), all windows (zero extension)'
DEST='H-bar of the destination seed'
SAME='1: replaceable windows whose oracle swaps are the same action (both non-abstain)'
SUM='sum of the five scenario-equal means'
def need(x):
    if not x: raise ValueError('pair reconciliation')
def close(x,y,e=1e-9):
    need(isfinite(x) and isfinite(y) and abs(x-y)<=e)
def avg(a):
    return fsum(a)/len(a) if len(a) else None
def rho(a,b):
    need(len(a)==len(b))
    if len(a)<2 or not np.ptp(a) or not np.ptp(b): return None
    u,v=rankdata(a),rankdata(b)
    r=float(np.corrcoef(u,v)[0,1])
    need(isfinite(r))
    return r
def dist(x):
    return dict(n=len(x),five=np.quantile(x,[0,.25,.5,.75,1],method='linear').tolist() if len(x)>4 else None)
def band(x,idx):
    a=np.array([np.nan if v is None else v for v in x],float)
    good=~np.isnan(a)
    need(len(a)==idx.shape[1] and np.isfinite(a[good]).all())
    v=a[good]
    out=dict(n=len(v),point=avg(v),main95=None,nominal9875=None)
    if len(v)<=4:return out
    vals=[]
    for i in range(0,2000,32):
        r=idx[i:min(i+32,2000)]
        k=good[r].sum(1)
        ok=k>0
        row=np.nan_to_num(a)
        g=row[r].sum(1)[ok]/k[ok]
        counts=np.stack([np.bincount(q,minlength=len(a)) for q in r])
        need(np.array_equal(counts@good,k))
        need(np.allclose(g,(counts@row)[ok]/k[ok],rtol=0,atol=1e-9))
        vals.extend(g)
    out['defined']=len(vals)
    if vals:
        q=np.quantile(vals,[.025,.975,.00625,.99375],method='linear').tolist()
        out.update(main95=q[:2],nominal9875=q[2:])
    return out

def scene(m,row):
    sid,slots,out,keys,j=row
    need(list(keys)==m.core.native.menu(slots,out) and len(keys)==len(set(keys)))
    need(list(out)==sorted(out,key=str.encode))
    L=len(out)
    J=np.asarray(j,dtype=float)
    need(J.shape==(len(keys),) and np.isfinite(J).all() and J.min()>=0)
    d=J[0]-J
    def pick(k):
        # Already checked slot-major order, with UTF-8 order inside a slot.
        ind=[i for i,x in enumerate(keys) if x[0]==k]
        if not L or not ind:return 0
        j=ind[int(np.argmax(d[ind]))]
        return j if d[j]>0 else 0
    a,b=pick(2),pick(1)
    sw=d[[x[0]==2 for x in keys]]
    need(len(sw)==31*L)
    self_r=rho(sw,sw)
    if self_r is not None:close(self_r,1.,1e-12)
    return NS(sid=sid,L=L,j=float(J[0]),a=a,b=b,H=float(d[a]),hd=float(d[b]),d=d,
              ties=bool(a and (sw==d[a]).sum()>1),sw=sw)
def targets(s,grid):
    for tag,field in (('E','j'),('H','H'),('Hdel','hd')):
        q=s.stats[tag]
        need(q['n']==len(grid))
        close(q['mean'],avg([getattr(x,field) for x in grid]))
    for x,ref in zip(grid,s.refs):
        need(x.sid==ref[0])
        for a,b in zip((x.j,x.H,x.hd),ref[1:4]):close(a,b)
    need(len(grid)==len(s.refs))

def cl168(m,left,right,idx,mm,eps,stage):
    need(left.seed<right.seed and isfinite(mm) and mm>=0)
    def classify(x,m=mm):
        return 0 if x>m else 2 if x< -m else 1
    need(classify.__defaults__[0]==mm==stage.bound_mm())
    seeds=(left.seed,right.seed)
    grid={s.seed:[scene(m,r) for r in s.rows] for s in (left,right)}
    for s in (left,right):targets(s,grid[s.seed])
    a,b=map(grid.get,seeds)
    need(len(a)==len(b)==len(left.ids) and left.ids==right.ids)
    need(all(x[:4]==y[:4] and x[0]==sid for x,y,sid in zip(left.rows,right.rows,left.ids)))
    rep=[i for i,x in enumerate(a) if x.L]
    same=sum(a[i].a!=0 and a[i].a==b[i].a for i in rep)
    both=sum(a[i].a==b[i].a==0 for i in rep)
    r=[rho(x.sw,y.sw) for x,y in zip(a,b)]
    valid=[x for x in r if x is not None]
    delta=[abs(x.j-y.j) for x,y in zip(a,b)]
    table=dict(m_mm=mm,n=len(a),replaceable=len(rep),
        T1={k:dict(n=len(ii),rho=rho([a[i].H for i in ii],[b[i].H for i in ii]))
            for k,ii in [('all',range(len(a))),('replaceable',rep)]},
        T2=dict(**dist(valid),mean=avg(valid),excluded=len(rep)-len(valid)),
        T3={},T4={SAME:same,'both':both,'inclusive':same+both,'scenario_mean':avg(delta),
            'flat_mean':float(np.mean(delta)),'median':float(np.median(delta)) if len(a)>4 else None})
    for i,j in ((left,right),(right,left)):
        ref=m.paired.ordinary(m,j,i,idx,eps)
        src,dst=grid[i.seed],grid[j.seed]
        g=[y.d[x.a] for x,y in zip(src,dst)]
        d=[y.d[x.b] for x,y in zip(src,dst)]
        H=avg([x.H for x in dst])
        hd=avg([x.hd for x in dst])
        need(H>0)
        close(avg(g)/H,ref.swap)
        if hd:close(avg(d)/hd,ref.deletion)
        else:need(ref.deletion is None)
        x=np.asarray(g)
        y=np.asarray([q.H for q in dst])
        den=y[idx[:2000]].sum(1)
        num=x[idx[:2000]].sum(1)
        prefix=np.divide(num,den,out=np.full(2000,np.nan),where=den!=0)
        need(np.allclose(prefix,ref.prefix,atol=eps,rtol=0,equal_nan=True))
        key=(i.seed,j.seed)
        need(stage.private_prefix(key,prefix,num,den) is True)
        table['T3'][key]={TRANSFER:band(g,idx),DEST:H,'ratio':avg(g)/H}
        acted=[z for x,z in zip(src,g) if x.a]
        bins=np.bincount([classify(k) for k in acted],minlength=3).tolist()
        need(sum(bins)==len(acted))
        table['T4'][key]=dict(**dist(acted),above_middle_below=bins,exact=sum(int(abs(v)==mm) for v in acted),
                              deletion=avg(d),Hdel=hd,ratio=ref.deletion)
    # Staging receives scalar rows only. Never pass a workspace or a fitted tensor.
    def scalar(x,y):
        return (x.a,x.b,x.H,x.hd,x.j,x.d[y.a],x.d[y.b],rho(x.sw,x.sw))
    for x,y,c in zip(a,b,r):
        need(stage.scenario168(x.sid,x.L,scalar(x,y),scalar(y,x),c) is True)
    need(stage.close_and_verify168(table) is True)
    return table

def cl176(m,left,right,idx,stage):
    # Rejoin the sealed targets by role after verifying the CL168 completion and manifest.
    table=stage.verified168()
    seeds=(left.seed,right.seed)
    need(set(table['T3'])=={seeds,seeds[::-1]} and stage.bound_mm()==table['m_mm'])
    rows=[];reasons=np.zeros(4,int);near=shift=same=both=0
    directions=[(i,j) for i in seeds for j in seeds]
    for k,sid in enumerate(left.ids):
        pieces={};fit={};w={};D={}
        for s in (left,right):
            i=s.seed
            x=scene(m,s.rows[k])
            need(x.sid==sid and not x.ties)
            close(x.H,s.refs[k][2])
            D[i]=x.sw.reshape(31,x.L)
            w[i]=None if not x.a else divmod(int(np.argmax(x.sw)),x.L)
            if w[i] is not None:close(D[i][w[i]],x.H)
            if x.L>=2:
                f=fit[i]=m.fit.full_fit(D[i])
                other=s.refs[k][4]
                need((other is None)==(f['R2'] is None))
                if other is not None:close(other,f['R2'])
        L=x.L
        same+=int(L>0 and w[left.seed] is not None and len(set(w.values()))==1)
        both+=int(L>0 and all(v is None for v in w.values()))
        flags=raw=None
        ranks=(None,)*3
        if L>=2:
            vec=[fit[s][u] for u in ('alpha','beta') for s in seeds]
            flags=tuple(bool(np.ptp(v)==0) for v in vec)
            reasons+=flags
            near+=sum(int(0<np.ptp(v)<1e-9) for v in vec)
            if not any(flags):
                ro,ri=rho(*vec[:2]),rho(*vec[2:])
                raw=tuple(rho(*(fit[i][u] for i in seeds)) for u in ('rowmean','colmean'))
                shift+=int(raw!=(ro,ri))
                ranks=ro,ri,ro-ri
        for i,j in directions:
            z=w[i];terms=[0.]*5
            gain=0. if z is None else float(D[j][z])
            if z is not None and L==1:terms[4]=gain
            if z is not None and L>=2:
                f=fit[j]
                terms[:4]=f['mu'],f['alpha'][z[0]],f['beta'][z[1]],gain-f['Dhat'][z]
            close(fsum(terms),gain)
            pieces[i,j]=(*terms,gain)
        need(stage.scenario176(sid,L,w,tuple(fit[i]['R2'] if i in fit else None for i in seeds),
                               flags,raw,ranks,pieces) is True)
        rows.append((L,ranks,pieces,w))
    need(same==table['T4'][SAME] and both==table['T4']['both'])
    good=[L for L,r,_,_ in rows if r[0] is not None]
    n2=sum(L>=2 for L,*_ in rows)
    A=dict(n2=n2,common=len(good),excluded=n2-len(good),L2=good.count(2),constant=reasons.tolist(),
           near=near,raw_difference=shift)
    for col,name in enumerate(('r_out','r_in','d')):
        x=[r[col] for L,r,_,_ in rows]
        strata=[]
        for lo,hi in ((2,26),(27,52),(53,float('inf'))):
            y=[v for v,(L,*_) in zip(x,rows) if lo<=L<=hi and v is not None]
            strata.append((len(y),avg(y)))
        A[name]=(band(x,idx),dist([v for v in x if v is not None]),strata)
    B={}
    for i,j in directions:
        X=np.array([p[i,j] for _,_,p,_ in rows])
        vals=[band(v,idx) for v in X.T[:5]]
        total=fsum(x['point'] for x in vals)
        close(total,avg(X[:,5]))
        close(total,table['T3'][i,j][TRANSFER]['point'] if i!=j else table['T3'][next(k for k in seeds if k!=j),j][DEST])
        B[i,j]={'terms':vals,SUM:total,'observed':avg(X[:,5]),
                'split':sum(L>=2 and w[i] is not None for L,_,_,w in rows),
                'L1':sum(L==1 and w[i] is not None for L,_,_,w in rows)}
    result=dict(T1=A,T2=B,T3=dict(n=table['replaceable'],same=same,both=both))
    need(stage.close_and_verify176(result) is True)
    return result

def all_pairs(m,workers,idx,mm,eps,private):
    out={}
    for i,j in combinations(SEEDS,2):
        if not (i in workers and j in workers):
            out[i,j]=None
            continue
        unit=private.new_pair(i,j,mm)
        base=cl168(m,workers[i],workers[j],idx,mm,eps,unit)
        add=cl176(m,workers[i],workers[j],idx,unit)
        out[i,j]=(base,add)
    return out
