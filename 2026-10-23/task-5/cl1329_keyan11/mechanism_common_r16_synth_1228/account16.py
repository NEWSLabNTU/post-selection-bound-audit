"""Point and paired, draw-specific reoptimization. No host data adapters."""
import numpy as np
from exact16 import fit,solve,Q
from book16 import axis_rule,choice,bins

def draws(b):
    # synthetic stratified scene order, one immutable pair schedule per book
    rng=np.random.default_rng(20261228)
    n=len(b['i'])
    ids=rng.integers(0,50,(2000,50))
    freq=np.array([np.bincount(v,minlength=50) for v in ids])
    return np.vstack([np.ones(50,int),freq])[:,b['i']]

def div(x,y):
    x,y=np.broadcast_arrays(x,y)
    return np.divide(x,y,out=np.full(x.shape,np.nan),where=y!=0)

def coeff(b,t):
    u=b['u']
    err=lambda x:np.abs(u-x)
    alpha=t['Vw'][:,-1]
    base=t['Vw'][:,0]*t['G']+t['Vw'][:,2]*t['N']
    Wbase=t['Ww'][:,0]*t['G']+t['Ww'][:,2]*t['N']
    return base,alpha,err(base+alpha*t['D']),err(base+alpha*t['T']),err(Wbase+t['Ww'][:,-1]*t['R']),err(base+alpha*t['H'])

def aim30(u,g,a,b):
    """Independent of gates. Rows are (window,30,2)."""
    dot=lambda x,y:np.sum(x*y,axis=-1)
    norm=lambda x:np.sqrt(dot(x,x))
    unit=lambda x:np.divide(x,norm(x)[...,None],out=np.zeros_like(x,dtype=float),where=norm(x)[...,None]>0)
    axis=unit(g);target=unit(u);has=norm(g)>0
    travel=np.minimum(norm(a),norm(b));d=unit(a)-unit(b)
    along=dot(d,axis)[...,None]*axis
    amount=lambda x:travel*dot(target,x)
    return np.stack([travel,amount(d),amount(along),amount(d-along)*has,
                     amount(d)*(~has),amount(np.where(has[...,None],2*along-d,d))],axis=-1).mean(1)

def traj(x):
    return np.tile(np.column_stack([x,np.zeros_like(x)])[:,None,:],(1,30,1))

def static(b,t):
    u,d=b['u'],b['d'];g=lambda a:np.abs(u)-np.abs(u-a)
    h,m=t['h'],t['m'];z=t['dstar'];G=t['pg'];S=t['S']
    delta=g(z)-g(G)
    data=dict(S=g(S),CG=g(t['G']),C=g(t['c']),N6=g(t['N']),donor=g(t['D']),
              Sfield=m*g(t['ps']),a=(m&h)*delta,b=(m&~h)*g(z),c=-(~m&h).astype(float)*g(G))
    data['H']=np.maximum(0,(np.abs(u[:,None])-np.abs(u[:,None]-d)).max(1))
    for label,mask in [('mh',m&h),('m',m&~h),('h',~m&h),('none',~m&~h)]:
        data[label+'Count']=mask*1.
        for key,x in [('s',g(z)),('g',g(G)),('diff',delta)]:data[label+key]=mask*x
    for arm,flag in [('G',h),('N',t['nh'])]:
        x=t[arm];a=m*(g(x+z)-g(x))
        data[arm+'all']=a;data[arm+'on']=flag*a;data[arm+'off']=(~flag)*a
        data[arm+'change']=flag*(a-m*g(z))
        data[arm+'upper']=np.maximum(0,(np.abs(u-x)[:,None]-np.abs((u-x)[:,None]-d)).max(1))
        for suf,r in [('S',m),('O',flag),('both',m&flag)]:data[arm+suf+'Count']=r*1.
    q=np.abs(G-z);e=np.abs(u-G);q0=np.abs(G[:,None]-d).min(1)
    data.update(q=q,e=e,qmin=q0,excess=q-q0,delta=delta,band=bins(q,e))
    for name in ['CG','N6','S']: data[name+'-H']=data[name]-data['H']
    for name,key in [('S','S'),('G','G'),('C','c'),('N6','N'),('donor','D')]:
        x=t[key];pr=x*np.sign(u)
        data[name+'.aim']=pr;data[name+'.gap']=pr-g(x);data[name+'.distance']=np.abs(x)
    data['SG.aim']=data['S.aim']-data['G.aim'];data['SG.gap']=data['S.gap']-data['G.gap']
    # IDs start at 1. Zero belongs to the oracle and nearest projection only.
    ids=t['j']+1
    reps=np.take_along_axis(d,b['rep']-1,axis=1)
    j,r,_,fire=choice(t['ps'],reps,t['threshold'])
    actual=fire*r
    R0=np.column_stack([np.zeros(len(u)),reps])
    near=np.abs(R0-S[:,None]).argmin(1)
    proj=R0[np.arange(len(u)),near]
    data.update(HR=np.abs(u)-np.abs(u[:,None]-R0).min(1),SR=g(actual),LS=g(S)-g(actual),
                near=near,nearDist=np.abs(S-proj),step1=g(S)-g(proj),step2=g(proj)-g(actual),
                hit=m*(ids[:,None]==b['rep']).any(1),closed=(~fire)*1.,fired=m*1.)
    I=t['I'];ii=np.arange(len(u))
    own=d[ii,np.abs(d-G[:,None]).argmin(1)];other=t['dd'][ii,np.abs(t['dd']-G[:,None]).argmin(1)]
    w,a0,parallel,perp,noaxis,mirror=aim30(*map(traj,[u,G,own,other])).T
    data.update(common=w,A0=a0,parallel=parallel,perp=perp,noaxis=noaxis,mirror=mirror,
                ownSize=I*d.shape[1],otherSize=I*t['dd'].shape[1])
    for key,pre in [('D','ds'),('T','td')]:
        for lab,travel in [('own',S),('other',t[key])]:
            length=np.abs(travel)*I
            data[key+lab+'len']=length
            for side,action in [('L',z),('R',t[pre])]:
                data[key+lab+side]=length*np.sign(action)*np.sign(u)
    E=lambda k:np.abs(u-t[k])
    for pre in ('','three'):
        B,V,W,J,K=[E(pre+k) for k in 'BVWJK']
        vals=[B-V,J-K,B-E('S'),J-V,B-J,W-V,E('S')-J,E('G')-K,E('S')-K,E('G')-V]
        for k,x in zip(('A','B','C','D','E','F','G','Hcg','Hs','CGV'),vals):
            if not pre or k in 'ABC':data['r'+pre+k]=x
            if pre and k in 'ABC':data['change'+k]=x-data['r'+k]
    V,W,J=E('V'),E('W'),E('J')
    base,alpha,W1,W2,W3,F=coeff(b,t)
    off=~(t['h']|t['nh'])
    data.update(O=off*(np.abs(u)-V),borrow=off*(np.abs(u)-W),fv=F-V,rho2=(alpha*(S-t['H']))**2,
                studentSwap=I*(W2-F),studentOwn=I*(F-V),refit=J-F,missing=(~I)*1.,
                studentMSE=(S-t['H'])**2,zeroMSE=S*S)
    for sec,mask in [('off',off),('on',~off)]:
        for key,v in dict(total=W-V,weights=I*(W-W1),rules=I*(W1-W2),menu=I*(W2-V),
                          alt=I*(W-W3),back=I*(W3-V),absent=(~I)*(W-V),missing=~I,
                          whole1=W1-V,whole2=W2-V).items():
            data[sec+key]=v*mask
    return data

def refit(b,t,N):
    u=b['u'];v=b['v'];f=b['f']
    n=len(u); L=len(N)
    off=~(t['nh']|t['h'])
    base,alpha,W1,W2,W3,F=coeff(b,t)
    Z=np.zeros(n)
    err=lambda x: np.abs(u-x)
    V=err(t['V'])
    # fixed[r,i] for model fitted on draw r and evaluated at original row i
    fixed={k:np.zeros((L,n)) for k in ['b1','b2','b3','b5']}
    lower={k:np.zeros(L) for k in ('b1','b2','b3','b2off','b2on','b3off','b3on')}
    stats={'eig':[],'max':0.,'route2':np.zeros(L,bool),'noProof':np.zeros(L,bool),
           'over':np.zeros(L,bool),'inherited':np.zeros(L,int),'decisions':[],'aim':{}}
    dirs={k:np.zeros(n) for k in fixed}
    new={k:np.zeros(n) for k in fixed}
    residual={k:np.zeros(n) for k in fixed}
    for low in (True,False):
        for closed in (True,False):
            ids=np.flatnonzero(((v<3)==low)&(off==closed)&(N[0]>0))
            if not len(ids): continue
            sel=[]
            for pg,ps in [(t['pg'],t['ps']),(Z,Z)]:
                test=axis_rule(t['rg'][ids],t['rs'][ids],t['cg'][ids],t['ss'][ids],
                               t['h'][ids],ps[ids],closed)
                sel.append(all(test))
                stats['decisions'].append([bool(low),bool(closed),list(map(int,np.unique(f[ids]))),
                    np.unique(np.column_stack([f,t['rg'],t['rs'],t['cg'],t['ss']])[ids],axis=0).tolist(),
                    int(np.sum(~t['h'][ids])),int(np.sum((~t['h'][ids])&(ps[ids]!=0))),list(test)])
            c=[t['G'],Z,t['N'],t['B'],base] if not closed else [t['pg'],Z]
            flags=([True]*3+[False]*2) if not closed else [True,True]
            add=[x for x,omit in zip([t['ps'],Z],sel) if not omit]
            rich=c+[t['W'],alpha*t['D'],alpha*t['T']]+add
            rhs=flags+[False]*3+[True]*len(add)
            bounds=[]
            for label,cols,free in [('b2',c,flags),('b3',rich,rhs)]:
                X=np.column_stack(cols)[ids];Y=u[ids]
                # Compress exact repeated constraints. Fit on positive mass only.
                keys,inv=np.unique(np.column_stack([X,Y]),axis=0,return_inverse=True)
                inv=inv.reshape(-1)
                mass=N[:,ids]@(inv[:,None]==np.arange(len(keys)))
                combos,which=np.unique(mass,axis=0,return_inverse=True)
                which=which.reshape(-1)
                original=fit(X,Y,free)
                wp,zp,_=original
                dirs[label][ids]=zp;residual[label][ids]=Y-X@wp
                target=t['V'][ids]
                wn=fit(X,target,free)[0]
                new[label][ids]=np.abs(target-X@wn)
                bank=[];cert=[];route=[];over=[]
                for count in combos:
                    if not count.any():
                        bank.append(np.abs(Y-X@wp));cert.append(0.);route.append(False);over.append(False)
                        continue
                    w,z,proof=fit(keys[:,:-1],keys[:,-1],free,count)
                    val=float(proof.lower)*int(count.sum())
                    # Exact optimum jointly covers all specified feasible starts.
                    bank.append(np.abs(Y-X@w));cert.append(val)
                    if proof.eig:stats['eig'].append(float(proof.eig))
                    stats['max']=max(stats['max'],float(np.max(np.abs(w))))
                    route.append(proof.path==2);over.append(proof.gap>Q(1,1000))

                fixed[label][:,ids]=np.array(bank)[which]
                bounds.append(np.array(cert)[which])
                stats['route2']|=np.array(route)[which];stats['over']|=np.array(over)[which]
            # Inherit
            h2,h3=bounds
            stats['inherited']+=(h3>h2)&(mass.sum(1)>0)
            h2=np.maximum(h2,h3)
            raw=N[:,ids]@np.abs(u[ids])
            if closed:
                fixed['b1'][:,ids]=np.abs(u[ids])
                dirs['b1'][ids]=np.sign(u[ids]);residual['b1'][ids]=u[ids];new['b1'][ids]=np.abs(t['V'][ids])
            else:
                fixed['b1'][:,ids]=fixed['b2'][:,ids]
                for seq in (dirs,new,residual):seq['b1'][ids]=seq['b2'][ids]
            lower['b1']+=raw if closed else h2
            for key,vals in [('b2',h2),('b3',h3)]:
                lower[key]+=vals
                lower[key+('off' if closed else 'on')]+=vals
            for a in range(5):
                ii=ids[f[ids]==a]
                if not len(ii):continue
                X=np.column_stack(c[:3])[ii]
                w,z,_=fit(X,u[ii],[True]*X.shape[1])
                dirs['b5'][ii]=z;residual['b5'][ii]=u[ii]-X@w
                wn=fit(X,t['V'][ii],[True]*X.shape[1])[0]
                new['b5'][ii]=np.abs(t['V'][ii]-X@wn)
                fixed['b5'][:,ii]=np.abs(residual['b5'][ii])
    # exact certificates have zero gap and zero projection allowance
    for label in fixed:
        for tag,mask in ([('',np.ones(n,bool)),('off',off),('on',~off)] if label=='b2' else [('',np.ones(n,bool))]):
            r=residual[label];h=t['V']-u+r
            aim=t['V']*dirs[label]
            miss=fixed[label][0]-V
            stats['aim'][label+tag]=np.column_stack([miss,aim,aim-miss,new[label],
                                                      2*np.abs(h)*(np.abs(r)<.01)])*mask[:,None]
    for k in lower:
        mask=off if k.endswith('off') else ~off if k.endswith('on') else np.ones(n,bool)
        lower[k]-=N@(V*mask)
    return fixed,lower,stats

def band(x):
    x=np.asarray(x,float)
    ok=np.isfinite(x)
    q=np.quantile(x[1:],[.025,.975]) if ok[1:].all() else (None,None)
    p=float(x[0]) if ok[0] else None
    return [p,*q,int((~ok[1:]).sum()),(p/(p-q[0]) if p is not None and q[0] is not None and 0<q[0]<p else None)]

def pack(b,T,D,F,L,M,N,support):
    mask=b['v']>=0
    if support=='common':mask=b['v']!=8
    A=N*mask
    den=np.full(len(N),50) if support=='all' else A.sum(1)
    avg=lambda x:div(A@x,den)
    out={};z={}
    for k in D[0]:
        vals=np.mean([r[k] for r in D],axis=0)
        z[k]=avg(vals)
        if k not in ('band','near'):out[k]=band(z[k])
        if k.endswith('Count') or k in ('missing','closed','offmissing','onmissing'):
            out[k+'.n']=[int(A[0]@r[k].astype(int)) for r in D]
    for k in ('S','CG','N6'):
        out[k+'Ratio']=band(div(z[k],z['H']))
    out['Q']=band(div(z['HR'],z['H'])*z['S']-z['SR'])
    out['selectedFraction']=band(div(z['hit'],z['fired']))
    out['distanceIfSelected']=band(div(z['nearDist'],z['fired']))
    out['imitationReductionPct']=band(100*(1-div(z['studentMSE'],z['zeroMSE'])))
    rho=div(z['fv'],np.sqrt(z['rho2']));out['rho']=band(rho);out['rho'][2]=None
    for k in ('A0','parallel','perp','noaxis'):
        out[k+'Ratio']=band(div(z[k],z['common']))
    for k in ['D','T']:
        l,r,s,t=[div(z[k+a+c],z[k+a+'len']) for a in ['own','other'] for c in ['L','R']]
        direction=(l-r+s-t)/2
        out[k+'Direction']=band(direction);out[k+'Choice']=band((l+r-s-t)/2)
        out[k+'RatioGap']=band(l-t)
    for j in range(3):
        subset=np.digitize(b['v'],[3,7])==j
        out['segment'+str(j)]=[int((A[0]*subset).sum())]+[band(div((A*subset)@np.mean([r['r'+k] for r in D],axis=0),(A*subset).sum(1))) for k in 'ABC']
    for label in ['replace','both']:
        count=lambda x:int(np.sum(x))
        mean=lambda x:float(np.mean(x)) if len(x) else None
        parts=[]
        for t,d in zip(T,D):
            use=mask&(t['h']&t['m'] if label=='both' else True)
            e=d['e'];q=d['qmin'];ex=d['excess'];delta=d['delta']
            qdist=[count(use),mean(q[use]),np.quantile(q[use],[.1,.25,.5,.75,.9]).tolist() if use.any() else None,
                   mean(ex[use]),mean(q[use]<=e[use])]
            for test in [q>2*e,ex>2*e,(q>2*e)&(ex>2*e)]:
                qdist.append([count(use&test),mean(test[use]),mean(delta[use&test])])
            for j in range(4):
                a=use&(d['band']==j)
                qdist.append([count(a),mean(delta[a]),band(avg(a*delta))])
            parts.append(qdist)
        out['q.'+label]=parts
    # Scope "common" uses only the AutoBot synthetic subset, refit separately.
    V=np.mean([np.abs(bi['u']-t['V']) for bi,t in zip(b['books'],T)],axis=0)
    off=[~(t['h']|t['nh']) for t in T]
    ff=lambda k:np.mean([f[k] for f in F],axis=0)
    B=np.mean([np.abs(bi['u']-t['B']) for bi,t in zip(b['books'],T)],axis=0)
    actual=lambda s:div(np.einsum('ij,ij->i',s,A),den)
    out['b5']=[float(avg(ff('b5')[0]-V)[0])]
    out['retune']=band(avg(B-ff('b1')[0]))
    out['supply']=band(avg(ff('b1')[0]-ff('b2')[0]))
    out['donorRecovery']=band(avg(ff('b2')[0]-ff('b3')[0]))
    measures={}
    for k in L[0]:
        side=[np.ones_like(o) if len(k)==2 else (o if k.endswith('off') else ~o) for o in off]
        mat=np.mean([(f[k[:2]]-np.abs(bb['u']-t['V']))*m for f,bb,t,m in zip(F,b['books'],T,side)],axis=0)
        lower=div(np.mean([r[k] for r in L],axis=0),den)
        trial=np.r_[0,1+np.argsort(lower[1:],kind='stable')[:60]]
        right=np.min(np.quantile(div(mat[trial]@A[1:].T,den[1:]),.025,axis=1))
        left=np.quantile(lower[1:],.025)
        point=actual(mat)
        measures[k]=(point,lower,mat[0])
        out[k]=dict(point=point[0],bound=lower[0],left=left,right=right,
                    trials=trial.tolist(),positive=int((lower[1:]>0).sum()),
                    status='behind' if lower[0]>0 else 'matched' if point[0]<=0 else 'unresolved',
                    factor=float(point[0]/(point[0]-left)) if 0<left<point[0] else None)
    small=np.minimum(measures['b2off'][0],z['offtotal'])
    smallLeft=min(out['b2off']['left'],out['offtotal'][1])
    out['min']=[small[0],smallLeft,int(((measures['b2off'][1][1:]>0)&(z['offtotal'][1:]>0)).sum()),
                float(small[0]/(small[0]-smallLeft)) if 0<smallLeft<small[0] else None]
    out['aim']={k:((A[0]@np.mean([s['aim'][k] for s in M],axis=0))/den[0]).tolist()+[0,0] for k in M[0]['aim']}
    out['diagnostics']=[min((x for s in M for x in s['eig']),default=None),max(s['max'] for s in M)]+[
        int(np.any([s[k][1:] for s in M],axis=0).sum()) for k in ('route2','noProof','over')]+[
        int(sum(s['inherited'].sum() for s in M))]
    out['studentRead']='withheld';out['interval']='individual paired 95%, trained weights fixed'
    out['noSupplyNote']='没有供窗的窗，借来的几样只能不动' if z['missing'][0]>0 else ''
    return out,z,measures
