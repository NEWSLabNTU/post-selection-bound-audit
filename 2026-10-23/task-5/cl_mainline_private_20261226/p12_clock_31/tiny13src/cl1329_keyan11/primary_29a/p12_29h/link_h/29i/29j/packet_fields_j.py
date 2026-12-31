"""29I common fold seam, after the original modules are bound, one synthetic stream.
Keep the original packet checks and external AB/WF numerical conventions.
No owner, worker, I/O, model loader, or additional teacher/student fit here.
"""
import chain_i as c
from chain_i import NS,ALPHAS,TAGS,stu,np,link,require,student,Window
from training_j import bind,ARMS

def verify_wf(p):
    for arm,spec in [(p.arms['S'],'S'),(p.arms['Sdonor'],'Sdonor'),(p.T,'S'),(p.R,'Sdonor'),
                     (p.arms['CG'],'CG'),(p.arms['N6'],'N6')]:
        raw=arm.score
        require(np.array_equal(arm.act,np.isfinite(raw)&(raw>p.choices[spec]['tau'])),'wf-metres-gate')

def fold_records(cell,bank,p,j,a,draw,check_packet):
    check_packet(cell,bank,p,j,a)
    ix=np.array(cell.live)
    cg,n,s,d=[p.arms[k] for k in ('CG','N6','S','Sdonor')]
    q,trace=student(p,ix,draw)
    cols=(cg.move_mm[ix],n.move_mm[ix],s.move_mm[ix],d.move_mm[ix])
    trained=bind(p.u_mm[ix],*cols,q,p.speed[ix],p.fold[ix]!=a)
    weights,out=trained.weights,trained.pred
    require(q is trained.student,'same-student')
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
        if cell.name=='Wayformer':require(np.array_equal(u,p.u_mm[i]),'target-coordinates')
        preds={k:out[k][h] for k in ('B','V','W','J','joint','F')}
        wh=weights['W'][int(row.speed>=3)]
        own_d=s.move_mm[i]; other=d.move_mm[i]
        preds.update(CG=cg.move_mm[i],S=own_d,N6=n.move_mm[i],C=p.arms['C'].move_mm[i],
            W1=row.direct+row.alpha*other,W2=row.direct+row.alpha*row.T,
            W3=row.W-wh[3]*other+wh[3]*p.R.move_mm[i] if p.R.source[i]>=0 else row.W)
        preds.update({'fine_'+k:trained.alt[k][h] for k,_,_ in ARMS})
        loss={k:link.loss(u-y) for k,y in preds.items()}
        six=tuple(loss[k] for k in ('B','V','J','F'))+(float(np.mean(own_d**2)),float(np.mean((own_d-q[h])**2)))
        source=int(d.source[i])
        same=False
        if source<0:
            require(source==-1 and not row.D.any() and not row.T.any(),'absent-not-still')
        else:
            donor=cell.records[j][source]
            same=(tuple(r.positions)==tuple(donor.positions) and
                  all(x.dtype==y.dtype and x.shape==y.shape and x.tobytes()==y.tobytes()
                      for x,y in zip(r.delta,donor.delta)))
            if same:
                for a1,a2 in ((s,p.T),(d,p.R)):
                    require(a1.j[i]==a2.j[i] and a1.act[i]==a2.act[i] and
                            a1.move_mm[i].tobytes()==a2.move_mm[i].tobytes(),'same-menu')
        records[i]=NS(row=row,same=same,window=win,errors=six,loss=loss,student=q[h],donor=int(d.source[i]),
                      donor_gate=bool(d.act[i]),t_gate=bool(p.T.act[i]),reverse_gate=bool(p.R.act[i]) if p.R.source[i]>=0 else None)
    return records,NS(student=trace,weights=weights,choices=p.choices,
                      fine=trained.fine,audit=trained.audit,unresolved=trained.unresolved)

def consume(cell,bank,packets,ab=None):
    if cell.name=='Wayformer':
        require(ab is None,'cell')
        check_packet=c.check_packet
    else:
        require(cell.name=='AutoBot' and ab is not None and ab.c is c,'cell')
        check_packet=ab.check_packet
    records=[{} for _ in TAGS]; traces={}
    it=iter(packets)
    draw=stu.bank(36+60+1)
    for j in range(3):
        for a in range(5):
            p=next(it,None)
            require(p is not None,'short-stream')
            if ab is None:
                verify_wf(p)
            result,traces[j,a]=fold_records(cell,bank,p,j,a,draw,check_packet)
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
    failures=tuple((j,a,k,arm) for (j,a),t in traces.items() for k,arm in t.unresolved)
    return NS(rows=rows,held=held,traces=traces,groups=link.entry.groups(rows,errors),unresolved=failures)
