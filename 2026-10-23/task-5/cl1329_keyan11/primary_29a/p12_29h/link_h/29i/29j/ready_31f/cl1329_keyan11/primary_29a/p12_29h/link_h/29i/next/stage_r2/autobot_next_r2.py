"""AB-only copy of the common fold consumer. Undefined reverse remains absent."""
from ab_collect_r2 import modules,packets
import measured_next as m
from measured_next import require,link,c,np
from chain_i import student,weights_i,Window,NS,ALPHAS,TAGS,stu

def physical(rows,arm,own,available=None):
    for i,r in enumerate(rows):
        k=int(arm.source[i])
        j=int(arm.j[i])
        if own:require(k==(i if r.positions and (available is None or available[i]) else -1),'own-row')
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
    physical(rec,p.T,False);physical(rec,p.R,True,p.T.source>=0)
    require(np.array_equal(p.T.source,p.arms['Sdonor'].source),'donor')
    for k in ('CG','N6','S','Sdonor','C'):
        b=p.arms[k]
        require(b.act.dtype==np.bool_ and not b.act[~active].any() and np.isfinite(b.move_mm).all()
                and np.array_equal(b.move_mm,np.where(b.act[:,None,None],b.raw_mm,0.)),'move')
    for k in ('CG','S'):
        c=p.choices[k]
        require(c['alpha'] in ALPHAS and c['lam'] in tuple(x/10 for x in link.blocks.GRID),'params')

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
            W3=row.W-wh[3]*other+wh[3]*p.R.move_mm[i] if p.R.source[i]>=0 else row.W)
        loss={k:link.loss(u-y) for k,y in preds.items()}
        six=tuple(loss[k] for k in ('B','V','J','F'))+(float(np.mean(own_d**2)),float(np.mean((own_d-q[h])**2)))
        records[i]=NS(row=row,window=win,errors=six,loss=loss,student=q[h],donor=int(d.source[i]),
                      donor_gate=bool(d.act[i]),t_gate=bool(p.T.act[i]),reverse_gate=bool(p.R.act[i]) if p.R.source[i]>=0 else None)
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


def autobot(read_ab,report):
    """read_ab() delivers data, independent view, rep from one authorized call."""
    action,sel,adapter,views=modules()
    original=sel.bind_selection(m.ROOT)
    rep=None
    def read():
        nonlocal rep
        data,view,rep=read_ab()
        require(data['columns']==views['all'] and rep['columns']==views['replacement'],'AB-columns')
        return data,view,adapter.side_input(data,rep)
    def fit(src,bank):
        return consume(src.cell,bank,packets(src.cell,bank,rep,action,original))
    return m._job(read,fit,report)
