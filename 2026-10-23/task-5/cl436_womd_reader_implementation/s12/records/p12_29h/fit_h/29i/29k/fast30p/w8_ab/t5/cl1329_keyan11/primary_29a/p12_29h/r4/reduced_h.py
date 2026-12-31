"""New reduced two-coordinate fixture. No file or host reader. Not the original fit."""
from dataclasses import dataclass
import numpy as np
import book16
import p12_bridge as bridge
import blocks_29g as g
import student28c as student
from shared_target import Window,_fixed
from intake_h import TAGS,need

TURN=np.r_[np.ones(15),-np.ones(15)]
def wave(x,y):
    return TURN[:,None]*np.array([[x,y]],float)

def fake_key(i):
    # Build each synthetic fold intentionally; this is not evidence of any site's split.
    for j in range(10000):
        k='synthetic-h-%d-%d'%(i,j)
        if bridge._fold(k)==i%5:return k
    raise ValueError('fixture-fold')

def read(cell='AutoBot'):
    need(cell in ('AutoBot','Wayformer'),'toy-name')
    axis=tuple(fake_key(i) for i in range(9))
    columns=(('contrast','1'),('tier','index'),('variation','1'))+tuple(
        ('pad%d'%i,'1') for i in range(26))
    seeds=[]
    for j,tag in enumerate(TAGS):
        rows=[]
        for i,key in enumerate(axis):
            active=i%4<2
            n=2 if cell=='AutoBot' else 31
            slots=tuple(range(100,101+n))
            outside=(500,) if i<8 else ()
            d=tuple(('D',k,None) for k in slots[1:])
            r=tuple(('R',k,z) for k in slots[1:] for z in outside)
            if cell=='AutoBot':r=r[::-1]
            actions=(('S0',None,None),)+d+r
            p=np.full((len(actions),30,2),[1.+j/8.,-1.],dtype=float)
            p[1:1+n]+=wave(0.,.25)
            if r:
                p[2+n:]+=wave(0.,3.)
                p[1+n]+=wave(0.,2. if active else .5+j/8.)
            x=np.zeros(29)
            x[:3]=(int(active),2 if i==3 else i,i+j/4.)
            rows.append(dict(key=key,fold=i%5,slots=slots,outside=outside,actions=actions,top_m=p,x=x))
        seeds.append((tag,tuple(rows)))
    return dict(cell=cell,columns=columns,axis=axis,seeds=tuple(seeds))

def generate(cell,world):
    need(cell.keys==tuple(fake_key(i) for i in range(9)),'synthetic-axis')
    bank=[]
    for i,key in enumerate(cell.keys):
        x,y=0.,0.
        if i%4<2 and world in ('direct','both'):x=250.
        if i%4>=2 and world in ('move','both'):x,y=375.,500.
        bank.append((key,'toy-pin-'+str(i),wave(x,y)))
    return tuple(bank)

def train(cell,bank):
    """Known reduced geometry. Refit synthetic calibration, priors, gates and weights.
    No direct-arm signal on the movement rows. D/T have no supplying window here.
    """
    rows=[]; links=[]; trace=[]; outputs=[]
    for seed,full in enumerate(cell.records):
        rr=[full[i] for i in cell.live]
        targets=[bank[i] for i in cell.live]
        y=np.stack([t[2] for t in targets])
        native=np.stack([r.native for r in rr])
        x=np.stack([r.x for r in rr])
        folds=np.array([r.fold for r in rr])
        tier=x[:,1].astype(int)
        active=x[:,0]
        hi=tier>=3
        gate=book16.gate
        arm=np.zeros_like(y)
        student_pred=np.zeros_like(y)
        results=np.zeros((len(rr),6))
        linked=[None]*len(rr)
        per_seed=[None]*len(rr)
        draw=student.bank(x.shape[1]+61)
        for a in range(5):
            test=folds==a
            train_mask=~test
            cal=np.empty_like(y);raw=np.empty_like(y)
            # Fit a constant xy offset from training frames, then a contrast field
            # from training windows only, excluding both a and the recipient fold.
            for f in range(5):
                idx=train_mask & (folds!=f)
                dest=folds==f
                bias=(y[idx]-native[idx]).mean(axis=(0,1))
                cal[dest]=native[dest]+bias
                b=active[idx]
                residual=native[idx]+bias-y[idx]
                pred=np.zeros((30,2),dtype=float)
                pred[:,0]=-np.einsum('i,it->t',b,residual[:,:,0])/(b@b)
                raw[dest]=active[dest,None,None]*pred
            u=y-cal
            loss=student.error
            def utility(z):
                return float((loss(u,0.)-loss(u,z))[train_mask].mean())
            def select(opts):
                best=0
                for k in range(1,len(opts)):
                    if opts[k][0]>opts[best][0]+1.e-6:best=k
                return opts[best],tuple(v[0] for v in opts)
            cgs=[]; moves=[]
            for scale in (10,5):
                p=raw*(scale/10.)
                size=loss(p,0.)
                winners=[];scores=[];dstar=[]
                for i,r in enumerate(rr):
                    sc=size[i]-loss(p[i],r.delta)
                    k=int(sc.argmax())
                    winners.append(k);scores.append(sc[k]);dstar.append(r.delta[k])
                for t in (0.,300.):
                    h=gate(size,t)
                    cgs.append((utility(h[:,None,None]*p),scale,t,p,h))
                for t in (0.,-800.):
                    m=gate(np.array(scores),t)
                    s=np.stack(dstar)*m[:,None,None]
                    moves.append((utility(s),scale,t,p,m,s,winners,scores))
            (_,cg10,tg,pg,h),cg_util=select(cgs)
            (_,s10,ts,ps,m,s,pick,score),s_util=select(moves)
            # Fixture N6 is an extra half-field in the high tier, with a genuine
            # explicit gate and no other signal. It is not a reconstruction of site N6.
            nfield=raw*.5*hi[:,None,None]
            opts=[]
            for t in (0.,300.):
                nh=gate(loss(nfield,0.),t)
                n=nfield*nh[:,None,None]
                opts.append((utility(n),t,nh,n))
            (_,tn,nh,n6),n_util=select(opts)
            feat=np.column_stack([x,ps.reshape(len(rr),60),tier])
            q=np.empty_like(y)
            log=[]
            for f in range(5):
                z,t=student.student(feat,s,folds,a,f,draw)
                q[folds==f]=z
                log.append(t)
            # Exact separable case only: active windows have horizontal u,
            # every S and every student response is vertical. CG and N6 are
            # proportional within each tier. Closest nonnegative optimum to zero.
            cg=pg*h[:,None,None]
            need(np.array_equal(cg,u*active[:,None,None]) and
                 np.array_equal(n6,cg*.5*hi[:,None,None]) and
                 not q[:,:,0].any() and not s[:,:,0].any(),'fixture-geometry')
            direct=np.zeros_like(y)
            for high in (False,True):
                mask=(hi==high)
                need((train_mask & mask & (active==1)).any(),'train-tier')
                c=.5 if high else 0.
                direct[mask]=(cg[mask]+c*n6[mask])/(1.+c*c)
            resid=u-direct
            def weight(p):
                return student.weights(resid[train_mask],p[train_mask],tier[train_mask])
            vcoef=weight(s)
            jcoef=weight(q)
            v=direct+student.put(vcoef,s,tier)
            st=direct+student.put(jcoef,q,tier)
            same=direct+student.put(vcoef,q,tier)
            results[test]=np.column_stack([loss(u,t) for t in (direct,v,st,same)]+
                [np.mean(s*s,axis=(1,2)),np.mean((s-q)**2,axis=(1,2))])[test]
            arm[test]=s[test];student_pred[test]=q[test]
            trace.append((seed,a,(cg_util,s_util,n_util),(cg10,tg,s10,ts,tn),log))
            for i in np.flatnonzero(test):
                r=rr[i]
                k,pin,target=targets[i]
                linked[i]=Window(k,r.fold,pin,target,_fixed(cal[i]),_fixed(u[i]),r.actions,r.delta)
                # Reduced single synthetic slope has one index (0) for both priors.
                per_seed[i]=g.Row(seed,r.key,r.fold,int(tier[i]),bool(h[i]),bool(nh[i]),
                    0,0,cg10,s10,pg[i],ps[i],float(score[i]),int(pick[i]),bool(m[i]),s[i],
                    n6[i],direct[i],direct[i],float(vcoef[int(hi[i])]),direct[i],
                    np.zeros_like(s[i]),np.zeros_like(s[i]),u[i])
        rows.extend(per_seed)
        links.append(tuple(linked))
        outputs.append(results)
    return tuple(rows),tuple(links),tuple(trace),np.stack(outputs)
