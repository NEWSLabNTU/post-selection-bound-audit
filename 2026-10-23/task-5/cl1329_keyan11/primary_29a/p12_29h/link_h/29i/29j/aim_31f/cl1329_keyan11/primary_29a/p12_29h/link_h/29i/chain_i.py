"""P12, per-process memory only. The caller owns the authorized parent, view and report."""
from pathlib import Path
from hashlib import sha256
HERE=Path(__file__).resolve().parent
for file,h in [('worlds_i.py','57d7ddcc81b79acd72a892a080672acdf19abcb3c1466f01c338c7a51524179c'),('weights_i.py','08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906')]:
    if sha256((HERE/file).read_bytes()).hexdigest()!=h:raise ValueError('common-source')
import worlds_i as w
from worlds_i import require,link
import numpy as np
from types import SimpleNamespace as NS
import student28c as stu
import weights_i
from shared_target import Window
TAGS=('06','07','08')
ALPHAS=(.1,10.,1e3,1e5,1e7)

def wf_packet(p,f):
    """Keep the sender's full-axis fields. No second scoring or millimetre re-ranking."""
    dev=p.dev
    return NS(tag=f.tag,outer=f.outer,fold=dev.fold,axis=dev.window_id,live=p.cell.live,
              x=p.seeds[f.tag].X[list(p.cell.live)],speed=p.strata[frozenset({f.outer})],
              target_mm=p.seeds[f.tag].target_mm,train_idx=f.train_idx,test=f.test,
              keep=f.keep,test_idx=f.test_idx,u_mm=f.u_mm,arms=f.arms,
              T=f.T,R=f.R,choices=f.choices,cal_mm=p.seeds[f.tag].cal_mm)

def physical(rows,arm,own):
    for i,r in enumerate(rows):
        k=int(arm.source[i])
        j=int(arm.j[i])
        if own:require(k==(i if r.positions else -1),'own-row')
        if k<0:
            require(k==j==arm.position[i]==arm.executed_position[i]==-1 and
                    arm.actions[i] is None and not arm.act[i] and not arm.move_mm[i].any(),'no-pool')
        else:
            require(r.positions and k<len(rows) and (own or k!=i),'recipient')
            s=rows[k]
            require(0<=j<len(s.positions) and s.positions[j]==arm.position[i] and
                    s.actions[j]==arm.actions[i] and np.array_equal(arm.raw_mm[i],s.delta[j]),'physical')
            require(arm.executed_position[i]==(s.positions[j] if arm.act[i] else -1),'executed-position')
    require(np.array_equal(arm.move_mm,np.where(arm.act[:,None,None],arm.raw_mm,0.)),'executed-move')

def check_packet(cell,bank,p,j,a):
    n=len(cell.keys)
    rec=cell.records[j]
    f=np.array([r.fold for r in rec])
    active=np.zeros(n,bool); active[list(cell.live)]=True
    require((p.tag,p.outer)==(TAGS[j],a) and p.axis==cell.keys and p.live==cell.live,'sequence')
    require(np.array_equal(f,p.fold) and np.array_equal(p.keep,f!=a) and np.array_equal(p.test,f==a),'fold')
    require(np.array_equal(np.flatnonzero(active & (f!=a)),p.train_idx)
            and np.array_equal(np.flatnonzero(active & (f==a)),p.test_idx),'train-test')
    require(p.x.shape==(len(cell.live),36) and np.isfinite(p.x).all(),'live-X')
    require(p.speed.shape==(n,) and p.speed.dtype.kind in 'iu' and
            ((p.speed>=0)&(p.speed<10)).all(),'outer-cuts')
    require(np.array_equal(p.target_mm,np.stack([y for _,_,y in bank])),'same-bank')
    for z in (p.u_mm,p.cal_mm):
        require(z.shape==(n,30,2) and np.isfinite(z).all(),'unit-shape')
    for k in ('S','Sdonor'):physical(rec,p.arms[k],k=='S')
    physical(rec,p.T,False);physical(rec,p.R,True)
    require(np.array_equal(p.T.source,p.arms['Sdonor'].source),'donor')
    for k in ('CG','N6','S','Sdonor','C'):
        b=p.arms[k]
        require(b.act.dtype==np.bool_ and not b.act[~active].any() and np.isfinite(b.move_mm).all()
                and np.array_equal(b.move_mm,np.where(b.act[:,None,None],b.raw_mm,0.)),'move')
    for k in ('CG','S'):
        c=p.choices[k]
        require(c['alpha'] in ALPHAS and c['lam'] in tuple(x/10 for x in link.blocks.GRID),'params')

def student(p,idx,draw):
    fold=p.fold[idx]
    teach=p.arms['S'].move_mm[idx]
    x=np.column_stack((p.x,p.arms['S'].prior_mm[idx].reshape(len(idx),60),p.speed[idx]))
    q=np.empty_like(teach)
    trace=[]
    for f in range(5):
        pred,log=stu.student(x,teach,fold,p.outer,f,draw)
        require(not (set(log['refit']) & {p.outer,f}) and log['valid'] in log['refit'],'student-fold')
        q[fold==f]=pred
        trace.append(log)
    return q,trace

def fold_records(cell,bank,p,j,a,draw):
    check_packet(cell,bank,p,j,a)
    ix=np.array(cell.live)
    cg,n,s,d=[p.arms[k] for k in ('CG','N6','S','Sdonor')]
    q,trace=student(p,ix,draw)
    cols=(cg.move_mm[ix],n.move_mm[ix],s.move_mm[ix],d.move_mm[ix])
    weights,out=weights_i.fit(p.u_mm[ix],*cols,q,p.speed[ix],p.fold[ix]!=a)
    rid,rs=(ALPHAS.index(p.choices[k]['alpha']) for k in ('CG','S'))
    gt,st=(int(round(10*p.choices[k]['lam'])) for k in ('CG','S'))
    records={}
    for h in np.flatnonzero(p.test[ix]):
        i=int(ix[h])
        r=cell.records[j][i]
        key,pin,target=bank[i]
        u=target-p.cal_mm[i]
        win=Window(key,a,pin,target,p.cal_mm[i],u,r.actions,r.delta)
        row=link.blocks.Row(j,key,a,int(p.speed[i]),bool(cg.act[i]),bool(n.act[i]),rid,rs,gt,st,
            cg.raw_mm[i],s.prior_mm[i],float(s.score[i]),int(s.j[i]),bool(s.act[i]),s.move_mm[i],
            n.move_mm[i],out['B'][h],out['direct'][h],float(out['alpha'][h]),out['W'][h],
            d.move_mm[i],p.T.move_mm[i],u)
        require(win.target is bank[i][2] and not target.flags.writeable and np.array_equal(row.s,
            r.delta[row.pick] if row.s_on else np.zeros_like(row.s)),'held-identity')
        preds={k:out[k][h] for k in ('B','V','W','J','joint','F')}
        wh=weights['W'][int(row.speed>=3)]
        own_d=s.move_mm[i]; other=d.move_mm[i]
        preds.update(CG=cg.move_mm[i],S=own_d,N6=n.move_mm[i],C=p.arms['C'].move_mm[i],
            W1=row.direct+row.alpha*other,W2=row.direct+row.alpha*row.T,
            W3=row.W-wh[3]*other+wh[3]*p.R.move_mm[i])
        loss={k:link.loss(u-y) for k,y in preds.items()}
        six=tuple(loss[k] for k in ('B','V','J','F'))+(float(np.mean(own_d**2)),float(np.mean((own_d-q[h])**2)))
        records[i]=NS(row=row,window=win,errors=six,loss=loss,student=q[h],donor=int(d.source[i]),
                      donor_gate=bool(d.act[i]),t_gate=bool(p.T.act[i]),reverse_gate=bool(p.R.act[i]))
    return records,NS(student=trace,weights=weights,choices=p.choices)

def consume(cell,bank,packets):
    records=[{} for _ in TAGS]; traces={}
    it=iter(packets)
    draw=stu.bank(36+60+1)
    for j in range(3):
        for a in range(5):
            p=next(it,None)
            require(p is not None,'short-stream')
            result,traces[j,a]=fold_records(cell,bank,p,j,a,draw)
            require(not records[j].keys() & result.keys(),'repeat')
            records[j].update(result)
    require(next(it,None) is None,'extra-packet')
    require(all(set(r)==set(cell.live) for r in records),'live-axis')
    held=tuple(tuple(r[i] for i in cell.live) for r in records)
    rows=tuple(v.row for g in held for v in g)
    require(all(len({(v.row.fold,v.row.scene,v.row.speed) for v in triplet})==1
                and all(v.window.target is triplet[0].window.target for v in triplet)
                for triplet in zip(*held)),'align-seeds')
    errors=np.array([[v.errors for v in g] for g in held])
    return NS(rows=rows,held=held,traces=traces,groups=link.entry.groups(rows,errors))

def fixed_bands(cell,out,ids):
    """Paired means for fixed deployed rules. The score-optimized bounds use paired_h."""
    link.paired_h.schedule_ok(ids,len(cell.keys))
    names=tuple(out.held[0][0].loss)
    values=np.array([[[v.loss[k] for k in names] for v in group] for group in out.held])
    total=np.vstack([values.mean(1),values.mean((0,1))[None]])
    samples=[]
    for draw in ids:
        counts=np.bincount(draw,minlength=len(cell.keys))[list(cell.live)]
        if counts.sum()==0:samples.append(None);continue
        seeds=np.einsum('sik,i->sk',values,counts)/counts.sum()
        samples.append(np.vstack((seeds,seeds.mean(0))))
    return NS(names=names,point=total,paired=samples)

def resample(cell,out,ids):
    return NS(fixed=fixed_bands(cell,out,ids),profiled=link.paired_h.paired(cell,out.rows,ids))

def wf_stream(src,bank):
    *_,prep,choose=w.wf_modules()
    p=prep.prepare(src.cell,bank)
    return (wf_packet(p,f) for f in choose.iter_folds(p))

def _job(read,fit,report,worlds,downstream):
    require(type(report) is dict and not report,'separate-report')
    meter=link.Meter()
    results={}
    try:
        with meter.measure(report):
            with meter.stage('read'):
                data,view,side=read()
            with meter.stage('projection-signals'):
                src=w.basis(data,view,side)
                del data
                ids=link.paired_h.schedule(len(src.cell.keys))
            for code,role in worlds:
                with meter.stage(code+'/bank'):
                    bank=src.bank(code)
                with meter.stage(code+'/calibration'):
                    stream=fit(src,bank)
                with meter.stage(code+'/folds-student-weights'):
                    out=consume(src.cell,bank,stream)
                with meter.stage(code+'/paired'):
                    paired=downstream(src.cell,out,ids)
                results[code]=(out,paired)
        return results
    except Exception as exc:
        report['failure_class']=type(exc).__name__
        raise

def wayformer(binding,parent,view,report):
    """The original reader is only invoked by this explicit caller, never at import."""
    wf=w.wf_modules()[0]
    return _job(lambda:(wf.assemble(binding,parent),view,None),wf_stream,report,w.ORDER,resample)
