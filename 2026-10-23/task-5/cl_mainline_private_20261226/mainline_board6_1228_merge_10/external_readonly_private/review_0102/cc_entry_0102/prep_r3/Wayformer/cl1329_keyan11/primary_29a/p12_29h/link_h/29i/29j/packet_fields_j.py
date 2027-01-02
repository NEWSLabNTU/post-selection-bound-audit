"""29I common fold seam, after the original modules are bound, one synthetic stream.
Keep the original packet checks and external AB/WF numerical conventions.
No owner, worker, I/O, model loader, or additional teacher/student fit here.
"""
import chain_i as c
from chain_i import NS,ALPHAS,TAGS,stu,np,link,require,student,Window
from training_j import bind,ARMS
import menu_fields_j as menus
import ledger_fields_j
import profile_fields_j
import paired_b3 as s4
DIRECT=('C','CG','N1','N2','N3','N4','N5','N6')
OLD=('S','CG','N6','C')

def choices_wf(f,z,lib):
    """Complete only the direct-arm utilities missing from the five original grids.
    Use cl298_core's training rows and fields. No refit and no held-out utility.
    """
    grids=dict(f.grids)
    choices=dict(f.choices)
    tr=f.train_idx
    live=np.flatnonzero(z.d.repl)
    pos=np.searchsorted(live,tr)
    k=lib.K9
    for label in DIRECT[2:-1]:
        candidates=[]
        for ai,alpha in enumerate(k.ALPHAS):
            rh=f.prediction_m[ai,live]
            if label=='N5':
                options=[dict(lam=l,b=b) for l in k.LAM8 for b in k.STEPS]
            else:
                options=[dict(p=s) for s in k.STEPS]
                field=rh
                if label=='N3':field=k.n3_field(rh)
                if label=='N4':
                    field=np.stack([k.n4_field(v,z.acts[i]['M6'],z.acts[i]['k0'])
                                    for v,i in zip(rh,live)])
                gate=lib.W.gate_score(rh)[pos]
            for opt in options:
                if label=='N5':
                    delta,gate,ok=k.n5_corr(rh[pos],opt['lam'],opt['b'])
                elif label=='N2':
                    delta,ok=k.n2_corr(rh[pos],opt['p'])
                else:
                    delta,ok=k.step_corr(field[pos],opt['p'])
                gain=lib.Q.corr_gain(f.residual_m[tr],delta)
                for row in lib.Z.grid_candidates(lib.GRID,z.d,k.gate_nan(gate,ok),gain,tr,f.keep):
                    candidates.append(dict(row,alpha=alpha,**opt))
        grids[label]=candidates
        choices[label]=(k.select_n5 if label=='N5' else k.select_step)(candidates,lib.TOL)

    # The WF and T1 ports already have N6 inner holdouts and grid. Select only
    # within its twelve inherited rows; no additional fit or target access.
    import math
    n6=choices['N6']
    inherited=[t for t in grids['N6'] if t['alpha']==n6['alpha'] and t['p']==n6['p']]
    gains=np.zeros(z.d.n)
    gains[tr]=f.arms['N6'].gain_mm[tr]
    units=lib.F.scenario_units(z.d,gains,f.keep)
    require(len(inherited)==12 and len(units)>=2,'inherited-grid')
    se=float(np.std(units,ddof=1)/math.sqrt(len(units)))
    pick=lib.F.select_1se(inherited,n6['U'],se)
    one=dict(pick,U_star=n6['U'],tau_star=n6['tau'],SE=se,D_units=len(units),
             agg_z_equals_U_star=bool(lib.GRID.agg3(z.d,gains,f.keep)['mean']==n6['U']),
             flag=lib.F.UNFROZEN)
    info=selection(f.outer,grids,choices,lib.TOL)
    info['no_utility']=no_utility(info['selected'],grids['N6'],one)
    return info

def no_utility(selected,grid,one):
    # Never add inherited rows to DIRECT. U inside the nested row belongs to N6.
    def scalar(k,x):
        if isinstance(x,np.generic):x=x.item()
        if k in ('tau','tau_star') and not np.isfinite(x):
            require(np.isinf(x),'inherited-threshold')
            return '-inf' if x<0 else '+inf'
        return x
    parent=selected['N6']
    require(parent['U']==one['U_star'] and parent['tau']==scalar('tau_star',one['tau_star'])
            and parent['alpha']==one['alpha'] and parent['p']==one['p'],'N6-parent')
    rows=[(i,v) for i,v in enumerate(grid) if v['alpha']==one['alpha'] and v['p']==one['p']]
    require(len(rows)==12 and np.isfinite(one['SE']) and one['SE']>=0,'N6-grid')
    i,v=min(((i,v) for i,v in rows if v['U']>=one['U_star']-one['SE']),
            key=lambda t:(t[1]['rate'],t[1]['grid']))
    require(all(one[k]==x for k,x in v.items()),'1se-index')
    ref=dict(U=None,source='N6',index=parent['index'])
    return {'M1':dict(ref),'M2':dict(ref),
            'N6-1se':dict(ref,grid_index=i,inherited={k:scalar(k,x) for k,x in one.items()})}

def selected_row(label,grid,pick,tol):
    top=max(v['U'] for v in grid)
    if label=='C':
        idx=min(range(len(grid)),key=lambda i:(-grid[i]['U'],grid[i]['lam'],-grid[i]['alpha']))
    else:
        def order(i):
            t=grid[i]
            keys=(t['b'],t['lam']) if label=='N5' else (t['p'] if 'p' in t else t['lam'],)
            return keys+(-t['alpha'],t['rate'],t['grid'])
        idx=min((i for i,t in enumerate(grid) if top-t['U']<=tol),key=order)
    ch=grid[idx]
    require(ch is pick and np.isfinite(ch['U']),'inner-selection')
    # Keep signed infinite thresholds distinguishable from a missing gate.
    record={key:(x.item() if isinstance(x,np.generic) else x) for key,x in ch.items() if not key.startswith('_')}
    if 'tau' in record and not np.isfinite(record['tau']):
        require(np.isinf(record['tau']),'threshold')
        record['tau']='-inf' if record['tau']<0 else '+inf'
    # F0-29 uses 'index' for its 40-slot ranking cache. The retained index
    # always denotes the selected row in the entire inner tuning grid.
    if label in ('S','Sdonor'):record.pop('index',None)
    return dict(index=idx,**record)

def selection(outer,grids,choices,tol):
    selected={label:selected_row(label,grids[label],choices[label],tol)
              for label in DIRECT+('S','Sdonor')}
    arm=max(DIRECT,key=lambda label:choices[label]['U'])
    return dict(outer=int(outer),selected=selected,direct=arm)

def witness(p,i,u):
    """Keep the native score for the gate. Bind the independent mm score to Row."""
    s,cg=p.arms['S'],p.arms['CG']
    f=p.fit
    r=p.seed.rows[i]
    if getattr(p,'view',None)=='F0-29':
        require(np.array_equal(u,p.u_mm[i]) and
                np.max(np.abs(u+1000.*f.residual_m[i]))<=p.atol_mm,'T1-target')
    else:
        outer=(-1000.*p.seed.residuals_m[frozenset((f.outer,))][i] if hasattr(p.seed,'residuals_m')
               else p.seed.outer_mm[i])
        require(np.array_equal(u,p.seed.u_mm[i]) and np.array_equal(p.u_mm[i],outer)
                and (hasattr(p.seed,'residuals_m') or np.max(np.abs(u-outer))<=p.atol_mm),'target-coordinates')
    for label,arm,prior in (('S',s,s.prior_mm),('CG',cg,cg.raw_mm)):
        rule=p.choices[label]
        v=rule['lam']*f.prediction_m[ALPHAS.index(rule['alpha']),i]
        require(np.array_equal(-1000.*v,prior[i]),'selected-field')
        if label=='CG':
            require(p.impl.W.gate_score(v)==arm.score[i],'cg-score')
    ps=s.prior_mm[i]
    score=np.hypot(*ps.T).mean()-np.hypot(*(ps-r.delta).transpose(2,0,1)).mean(1)
    j=int(score.argmax())
    require(j==s.j[i] and np.isfinite(score[j]) and abs(score[j]-s.score[i])<=p.atol_mm,
            'independent-score')
    return float(score[j])

def retained_pair(m,h,signed_s,signed_g,s,g):
    """Both operands are the executed displacements in mm. No post-gate substitution."""
    require(type(m) is bool and type(h) is bool and s.shape==g.shape==(30,2)
            and np.isfinite(s).all() and np.isfinite(g).all(),'pair-shape')
    def L(x):
        return float(np.hypot(x[:,0],x[:,1]).mean())
    return {'m':m,'h':h,'S':float(signed_s),'CG':float(signed_g),
            'S.distance':L(s),'G.distance':L(g),'SG.distance':L(s-g)}

def check_pair(x,y,tol):
    require(all(type(y[k]) is bool and x[k]==y[k] for k in ('m','h')),'pair-gates')
    for k in ('S','CG','S.distance','G.distance','SG.distance'):
        require(type(y[k]) in (float,int) and np.isfinite(y[k]) and abs(x[k]-y[k])<=tol,'pair-value')
    a,b,d=(y[k] for k in ('S.distance','G.distance','SG.distance'))
    require(min(a,b,d)>=0 and abs(y['S']-y['CG'])<=d+tol,'executed-bound')
    if not y['m']:
        require(y['S']==a==0 and abs(d-b)<=tol,'S-closed')
    if not y['h']:
        require(y['CG']==b==0 and abs(d-a)<=tol,'CG-closed')


def window_values(p,i,u):
    a=p.arms
    L=link.loss
    gain=lambda x:L(u)-L(u-x)
    s,g,n=(a[k] for k in ('S','CG','N6'))
    m,h,nh=(bool(b.act[i]) for b in (s,g,n))
    own=s.raw_mm[i]
    pg=g.raw_mm[i]
    ps=s.prior_mm[i]
    moves=p.seed.rows[i].delta
    sd,gd,pd=map(gain,(own,pg,ps))
    delta=sd-gd
    q=L(pg-own)
    e=L(u-pg)
    q0=min(L(move-pg) for move in moves)
    vmin=np.hypot(*(moves-pg).transpose(2,0,1)).mean(1).min()
    require(abs(q0-vmin)<=p.atol_mm,'qmin')
    tol=p.atol_mm
    require(-q-tol<=delta<=min(q,2*e-q)+tol and -tol<=q-q0<=2*L(ps-pg)+tol,'distance')
    t=dict(m=m,h=h,nh=nh,q=q,e=e,qmin=q0,excess=q-q0,delta=delta,
           band=int(q*2>e)+int(q>e)+int(q>2*e),Sfield=m*pd,
           a=m*h*delta,b=m*(not h)*sd,c=-(not m)*h*gd)
    unit=np.divide(u,np.hypot(*u.T)[:,None],out=np.zeros_like(u),where=np.hypot(*u.T)[:,None]>0)
    for key,name in (('S','S'),('CG','G'),('N6','N6'),('C','C'),('Sdonor','donor')):
        arm=a[key]
        x=arm.move_mm[i]
        val=float(arm.gain_mm[i])
        require(np.isfinite(val) and abs(val-gain(x))<=tol and
                (arm.act[i] or (not x.any() and val==0.)),'executed-gain')
        t[key]=val
        t[name+'.distance']=L(x)
        t[name+'.aim']=float((x*unit).sum(1).mean())
        t[name+'.gap']=t[name+'.aim']-val
    pair=retained_pair(m,h,t['S'],t['CG'],s.move_mm[i],g.move_mm[i])
    check_pair(pair,pair,tol)
    t.update(pair)
    t['SG.aim']=t['S.aim']-t['G.aim']
    t['SG.gap']=t['S.gap']-t['G.gap']
    # Compare the very same masks and pre-gate gains directly to the first read.
    for key,z in (('S',m*sd),('CG',h*gd),('N6',nh*gain(n.raw_mm[i]))):
        original=(p.first.gain_mm[key][TAGS.index(p.tag),i] if hasattr(p,'first')
                  else p.arms[key].gain_mm[i])  # AB checked by compare_first_read before consuming
        require(abs(z-original)<=tol,'first-masked')
    require(abs(t['S']-m*sd)<=tol and abs(t['CG']-h*gd)<=tol
            and abs(t['N6']-nh*gain(n.raw_mm[i]))<=tol,'masked-increment')
    for key,mask in (('mh',m and h),('m',m and not h),('h',h and not m),('none',not m and not h)):
        t[key+'Count']=int(mask)
        t[key+'s'],t[key+'g'],t[key+'diff']=mask*sd,mask*gd,mask*delta
    require(abs(t['a']+t['b']+t['c']-(t['S']-t['CG']))<=tol,'gate-cuts')
    for label,arm,on in (('G',g,h),('N',n,nh)):
        residual=u-arm.move_mm[i]
        change=m*(L(residual)-L(residual-own))
        upper=max(0.,L(residual)-float(np.hypot(*(residual-moves).transpose(2,0,1)).mean(1).min()))
        require(change<=upper+tol and (on or abs(change-t['S'])<=tol),'overlay')
        for part,value in (('all',change),('on',on*change),('off',(not on)*change),
                           ('change',on*(change-m*sd)),('upper',upper),('SCount',int(m)),
                           ('OCount',int(on)),('bothCount',int(m and on))):
            t[label+part]=value
    review,axis=menus.native_window(p,i,u)
    require(abs(review.SA-t['S'])<=tol and review.HA+tol>=t['S'],'menu-gain')
    require(abs(t['S']-t['CG'])<=t['SG.distance']+tol,'executed-distance')
    t['H']=review.HA
    for key in ('S','CG','N6'):t[key+'-H']=t[key]-t['H']
    require(h or abs(t['Gupper']-t['H'])<=tol,'cg-closed')
    require(nh or abs(t['Nupper']-t['H'])<=tol,'n6-closed')
    return t,(review,axis)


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
        mechanism=hasattr(p,'fit')
        score=witness(p,i,u) if mechanism else float(s.score[i])
        row=link.blocks.Row(j,key,a,int(p.speed[i]),bool(cg.act[i]),bool(n.act[i]),rid,rs,gt,st,
            cg.raw_mm[i],s.prior_mm[i],score,int(s.j[i]),bool(s.act[i]),s.move_mm[i],
            n.move_mm[i],out['B'][h],out['direct'][h],float(out['alpha'][h]),out['W'][h],
            d.move_mm[i],p.T.move_mm[i],u)
        require(win.target is bank[i][2] and not target.flags.writeable and np.array_equal(row.s,
            r.delta[row.pick] if row.s_on else np.zeros_like(row.s)),'held-identity')
        if cell.name=='Wayformer' and not mechanism:require(np.array_equal(u,p.u_mm[i]),'target-coordinates')
        preds={k:out[k][h] for k in ('B','V','W','J','joint','F')}
        wh=weights['W'][int(row.speed>=3)]
        own_d=s.move_mm[i]; other=d.move_mm[i]
        preds.update(CG=cg.move_mm[i],S=own_d,N6=n.move_mm[i],C=p.arms['C'].move_mm[i],
            W1=row.direct+row.alpha*other,W2=row.direct+row.alpha*row.T,
            W3=row.W-wh[3]*other+wh[3]*p.R.move_mm[i] if d.source[i]>=0 else row.W)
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
                      donor_gate=bool(d.act[i]),t_gate=bool(p.T.act[i]),reverse_gate=bool(p.R.act[i]) if source>=0 else None)
        if mechanism:
            records[i].values,records[i].menu=window_values(p,i,u)
    audit=trained.audit
    trace_out=NS(student=trace,weights=weights,choices=p.choices,
                 fine=trained.fine,audit=audit,unresolved=trained.unresolved)
    if hasattr(p,'fit'):
        trace_out.selection=(choices_wf(p.fit,p.z,p.impl) if cell.name in ('Wayformer','NDPNet','DenseTNT')
                             else p.fit.selection)
        # Preserve the actual enclosures and 0.001 decision, not copies of training rows.
        trace_out.audit={k:{arm:NS(upper=v.upper,lower_bounds=v.lower_bounds,initial_bounds=v.initial_bounds,
                                    gap_bounds=v.gap_bounds,within=v.within,
                                    prior_gap=getattr(v,'prior_gap',v.gap_bounds),
                                    better_proved=getattr(v,'better_proved',False))
                            for arm,v in group.items()} for k,group in audit.items()}
    return records,trace_out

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
    return finish(cell,records,traces)

def _check_training_gap(out):
    if not out.unresolved:
        return
    from math import nextafter, inf
    def enclosure(x):
        return (max(0.,nextafter(float(x[0]),-inf)),nextafter(float(x[1]),inf))
    rows = []
    for j,a,k,arm in out.unresolved:
        v = out.traces[j,a].audit[k][arm]
        rows.append(dict(seed=int('202610'+TAGS[j]),fold=int(a),groups=int(k),
                         arm=str(arm),before_mm=enclosure(v.prior_gap),
                         after_mm=enclosure(v.gap_bounds),
                         reason='improvable' if v.better_proved else 'unproved'))
    exc = ValueError('training-gap')
    exc.training_gap_rows = tuple(rows)
    raise exc


def finish(cell,records,traces):
    require(all(set(r)==set(cell.live) for r in records),'live-axis')
    held=tuple(tuple(r[i] for i in cell.live) for r in records)
    rows=tuple(v.row for g in held for v in g)
    require(all(len({(v.row.fold,v.row.scene,v.row.speed) for v in triplet})==1
                and all(v.window.target is triplet[0].window.target for v in triplet)
                for triplet in zip(*held)),'align-seeds')
    errors=np.array([[v.errors for v in g] for g in held])
    failures=tuple((j,a,k,arm) for (j,a),t in traces.items() for k,arm in t.unresolved)
    return NS(rows=rows,held=held,traces=traces,groups=link.entry.groups(rows,errors),unresolved=failures)

def _supplement(prepared,cells,ids,out,tol):
    require(len(cells)==3,'supplement-seeds')
    for j,cell in enumerate(cells):
        # Its independent kappa-zero results must be the same deployed policies.
        ix=list(prepared.cell.live)
        for label,key,flag in (('S|F0','S','m'),('CG|F0','CG','h'),
                               ('Sdonor|F0','Sdonor',None),('N6','N6','nh')):
            gains=[v.values[key] for v in out.held[j]]
            acts=[v.values[flag] if flag else v.donor_gate for v in out.held[j]]
            require(np.all(np.abs(cell.stats[label][ix]-gains)<=tol[j]) and
                    np.array_equal(cell.stats[label+'_act'][ix],acts),'S4-policy')
    band=s4.bands(cells,shared=ids)
    return cells,band

QR_FIELDS=frozenset('window_id repl fold present id_Q id_common id_near id_pool Q_mm R_mm QR_mm '
                    'Q_near_pre_mm Q_pool_pre_mm Q R Q_act R_act shape_limit second_limit pool_on'.split())

def _mark_support(groups,seed,i,v,stats):
    """The full axis is unique and already aligned. Keep no scene keys in the report."""
    def mark(name,yes):
        if yes:
            if name not in groups:groups[name]=(set(),set(),set())
            groups[name][seed].add(i)
    t=v.values
    m,h,n=t['m'],t['h'],t['nh']
    for key in ('mh','m','h','none'):
        mark(key,t[key+'Count'])
    mark('S',m)
    mark('CG',h)
    mark('N6',n)
    mark('Sdonor',v.donor_gate)
    mark('Nboth',m and n)
    mark('Noff',m and not n)
    mark('closed',v.menu[0].closed)
    cut='on' if v.row.cg or v.row.nh else 'off'
    mark(cut,True)
    mark(cut+('_absent' if v.donor<0 else '_present'),True)
    mark('present',v.donor>=0)
    mark('missing',v.donor<0)
    for key in ('near_on','near_off','Q_act','R_act','D_act'):
        mark(key,stats[key][i])
    mark('pool_or_Q',stats['Q_act'][i] or stats['pool_on'][i])

def _projection(out,axis,cells,model,gate_sources,*,live,support):
    result=[]
    for j,seed in enumerate(s4.common.SEEDS):
        # The sole per-window writer input: no coordinate, frame or teacher arrays.
        rows=[]
        require(len(out.held[j])==len(live),'support-axis')
        for i,v in zip(live,out.held[j]):
            _mark_support(support,j,i,v,cells[j].stats)
            m,a=v.menu
            scalar=dict(v.values,**vars(m))
            scalar.update(key=v.row.scene,fold=int(v.row.fold))
            scalar['loss_mm']={k:float(t) for k,t in v.loss.items()}
            scalar.update(zip(('common','A0','parallel','perp','noaxis','mirror'),a))
            rows.append({k:(x.item() if isinstance(x,np.generic) else x) for k,x in scalar.items()})
        qr=cells[j].qr
        require(set(qr)==QR_FIELDS and tuple(qr['window_id'])==tuple(t[0] for t in axis)
                and np.array_equal(qr['fold'],[t[1] for t in axis])
                and np.array_equal(qr['repl'],[t[2] for t in axis])
                and np.array_equal(qr['present'],qr['repl']),'s4-retained-axis')
        require(tuple((r['key'],r['fold']) for r in rows)==tuple((k,f) for k,f,on in axis if on),
                'protected-order')
        # Classification of historical evidence, independent of current m,h,nh.
        gates=(dict(S='action_row',CG='count',N6='count',C='eligibility') if model=='AutoBot'
               else gate_sources[j])
        result.append(dict(seed=seed,axis=axis,rows=tuple(rows),qr=qr,
                           gate_sources=gates,
                           choices=tuple(out.traces[j,f].selection for f in range(5))))
    return tuple(result)

def readback(protected,stored,tolerances_mm):
    """Same in-domain readback as the protected writer. No file access here."""
    require(len(stored)==len(protected)==3,'three-seeds')
    require(len(tolerances_mm)==3,'seed-tolerances')
    for a,b,atol_mm in zip(protected,stored,tolerances_mm):
        axis=a['axis']
        require(a.keys()==b.keys() and a['seed']==b['seed'] and tuple(map(tuple,b['axis']))==axis
                and all(type(f) is int and type(m) is bool for _,f,m in b['axis'])
                and a['gate_sources']==b['gate_sources'] and len(b['choices'])==5
                and len(a['rows'])==len(b['rows'])==sum(int(s[2]) for s in axis),'protected-axis')
        # Do not synthesize positions for empty menus, or replace missing data with zero.
        qr,back=a['qr'],b['qr']
        require(qr.keys()==back.keys()==QR_FIELDS and tuple(back['window_id'])==tuple(qr['window_id']),'qr-axis')
        for key,x in qr.items():
            if key=='window_id':continue
            y=np.asarray(back[key])
            if x.dtype.kind=='f':
                require(x.shape==y.shape and np.allclose(x,y,rtol=0,atol=atol_mm,equal_nan=True),'qr-mm')
            else:
                require(x.dtype.kind==y.dtype.kind and np.array_equal(x,y),'qr-id')
        live=qr['present']
        for key in ('Q','R'):
            shut=live & ~qr[key+'_act']
            require(np.all(np.asarray(back[key])[shut]==0) and
                    np.all(np.asarray(back[key+'_mm'])[shut]==0),'qr-close')
        require(np.all(np.abs(np.asarray(back['Q'])[live]-np.asarray(back['R'])[live])<=
                       np.asarray(back['QR_mm'])[live]+atol_mm),'qr-executed')
        for f,(left,right) in enumerate(zip(a['choices'],b['choices'])):
            aux=right['no_utility']
            require(right['outer']==f and set(aux)=={'M1','M2','N6-1se'}
                    and all(v['U'] is None and v['source']=='N6' and
                            v['index']==right['selected']['N6']['index'] for v in aux.values()),
                    'inherited-only')
            require(left==right and max(DIRECT,key=lambda k:right['selected'][k]['U'])
                    ==left['direct'],'stored-utility')
        for x,y in zip(a['rows'],b['rows']):
            require((x['key'],x['fold'])==(y['key'],y['fold']),'stored-scene')
            require(x.keys()==y.keys() and all(type(y[k]) is bool and y[k]==x[k] for k in ('m','h','nh')),
                    'stored-flags')
            require(x['loss_mm'].keys()==y['loss_mm'].keys() and all(
                abs(t-y['loss_mm'][k])<=atol_mm for k,t in x['loss_mm'].items()),'stored-loss')
            for k,v in x.items():
                if k in ('key','fold','loss_mm'):continue
                if type(v) in (int,bool):
                    require(type(y[k]) is type(v) and y[k]==v,'stored-label')
                else:
                    require(np.isfinite(y[k]) and abs(v-y[k])<=atol_mm,'stored-pair')
            check_pair(x,y,atol_mm)

def _fold_kappa(cell):
    """Only the five Q/R/D selections on the 201-future fit, in the original outer-fold order."""
    selected=getattr(cell,'kappa',None)
    if selected is None and hasattr(cell,'main'):
        selected=tuple(tuple(row['kappa'] for row in fold) for fold in cell.main.chosen)
    if selected is None:return None
    require(len(selected)==5 and all(len(f)==3 and all(
        not isinstance(k,(bool,np.bool_)) and isinstance(k,(int,np.integer)) and k in (0,1)
        for k in f) for f in selected),'summary-kappa')
    return tuple(tuple(int(k) for k in fold) for fold in selected)

def _third_cuts(observer):
    # Reuse feasible points captured on the original solve. Both cuts have the full denominator.
    denom=3*len(observer.cell.live)
    return tuple(sum((v.mass*v.third.change for key,v in observer.originals.items()
                      if key[-1]==cut),ledger_fields_j.Q(0))/denom for cut in ('off','on'))

def mechanism(prepared,ids,out,first,cells):
    cell,bank=prepared.cell,prepared.bank
    # No silent certification of incomplete or over-limit training fits.
    require(len(out.traces)==15 and all(set(t.audit)=={2,3} and
            all(len(g)==5 for g in t.audit.values()) for t in out.traces.values()),'training-count')
    _check_training_gap(out)
    link.entry.bind(cell,bank,out.rows,tuple(tuple(v.window for v in g) for g in out.held))
    fixed=c.fixed_bands(cell,out,ids)
    ledger=ledger_fields_j.series(cell,out,ids)
    common=first.ab_common if cell.name=='AutoBot' else None
    primary=ledger_fields_j.mechanism(cell,out,ids,sum(first.atol_mm)/3.,ab_common=common)
    menu_report=menus.ratios(cell,{(v.row.seed,v.row.scene):v.menu for g in out.held for v in g},ids,native=True)
    cells,b=_supplement(prepared,cells,ids,out,first.atol_mm)
    kappa=tuple(_fold_kappa(c) for c in cells)
    support={}
    out.protected=_projection(out,first.axis,cells,cell.name,getattr(first,'gate_sources',None),
                              live=cell.live,support=support)
    # The ordinal sets die here. Only distinct support and three per-seed counts cross the seam.
    def distinct(groups):
        return {k:(len(set().union(*g)),tuple(map(len,g))) for k,g in groups.items()}
    counts=distinct(support)
    if common is not None:
        members={i for i,yes in zip(cell.live,common) if yes}
        primary.common._counts=distinct({
            k:tuple(s & members for s in g) for k,g in support.items()
            if k in ('mh','m','h','none','S','CG','N6','Nboth','Noff')})
        del members
    del support
    out.tolerances_mm=first.atol_mm
    observer=profile_fields_j.Observe(cell,out,ledger)
    profile=link.paired_h.paired(cell,out.rows,ids,original=observer.original)
    require(profile[4]['draws']==len(ids),'draw-count')
    # Only out.protected is projected for the per-window sink. No S4 action arrays.
    return out,c.NS(_support=(cell.name,len(cell.live),counts),_kappa=kappa,
                    _third_cuts=_third_cuts(observer),
                    fixed=fixed,profiled=profile,ledger=ledger,menus=menu_report,primary=primary,
                    geometry=observer.summary(),supp04=b,groups=b.groups,f1_201=b.f1_201,
                    f1_101=b.f1_101,agreement=b.agreement,f1_winner=b.f1_winner)

def _number(value):
    """Copy a final scalar only. Keep exact certificates lossless even for long integers."""
    if value is None:return None
    if isinstance(value,ledger_fields_j.Q):
        return hex(value.numerator)+'/'+hex(value.denominator)
    if isinstance(value,np.generic):value=value.item()
    require(type(value) in (int,float) and np.isfinite(value),'summary-number')
    return value

def _tuple(values,size):
    require(len(values)==size,'summary-size')
    return tuple(_number(x) for x in values)

def _widen(result,point,low,scope='single'):
    """r16 L80. Use only the identified positive lower endpoint, before any formatting."""
    if low is None or low<=0:return result
    result['band_scope']=scope
    result['widen']=None
    if point is not None and point>low:
        ratio=point/(point-low)
        if isinstance(ratio,ledger_fields_j.Q) or np.isfinite(ratio):
            result['widen']=_number(ratio)
    return result

def _stat(series,key,*,widen=False):
    band=series.bands[key]
    missing=series.undefined
    point=None if series.point is None else series.point[key]
    result=dict(point=_number(point),band=None if band is None else _tuple(band,2),
                undefined=_number(missing[key] if isinstance(missing,dict) else missing))
    return _widen(result,point,band[0]) if widen and band is not None else result

def _off_minimum(reports):
    """r16 L53. Two separate lower endpoints, same draw positions for the sign count."""
    ledger=reports.ledger
    profile=reports.profiled
    off=reports.geometry.off.change
    q=ledger_fields_j.Q
    own=q(float(ledger.point['off_total']))
    baseline=q(float(ledger.point['O']))
    point=min(off,own)
    bracket=profile[5]
    band=ledger.bands['off_total']
    low=joint=None
    if bracket is not None and band is not None:
        low=min(bracket['two_off'][0],q(float(band[0])))
        left=profile[3]
        require(len(left)==len(ledger.draws)==s4.common.PREFIX_ROWS,'summary-draw-axis')
        joint=0
        for a,b in zip(left,ledger.draws):
            if a is None or b is None or a[2] is None or b['off_total'] is None:
                joint=None
                break
            if a[2]>0 and b['off_total']>0:joint+=1
    sample=profile[1]
    values=dict(point=_number(point),lower=_number(low),both_positive=joint,
                sample_lower=None if sample is None else _number(min(sample[2],own)),
                recovered=_number(baseline-off))
    return _widen(values,point,low,'min_two_single')

def _triple(values):
    # Only the precomputed S4 point and its two endpoints. Undefined is never zero.
    require(len(values)==3,'summary-band')
    return tuple(None if isinstance(x,(float,np.floating)) and np.isnan(x) else _number(x)
                 for x in values)

def project_summary(reports):
    """One holder-only projection. No draws, solution objects, full choices or window records."""
    model,units,counts=reports._support
    require(model in ('AutoBot','Wayformer','NDPNet','DenseTNT'),'summary-scope')
    if model=='AutoBot':
        # Already imported and source-bound by measured_next.autobot_sources().
        from womdr.writers import addendum_cell
    def cell(n,data):
        # Never let string-valued ratios or decisions survive as identity labels.
        if model=='AutoBot':
            return addendum_cell(data if n>=5 else {},n)
        return data if n>=5 else dict(units=n,suppressed_small_cell=True)
    def gated(name,data,local=counts):
        return cell(local.get(name,(0,()))[0],data)
    if units<5:return cell(units,{})
    p=reports.primary
    def policy(s,local,common):
        # r5 section 3 only on the historical common support. No decisions or addenda.
        base=('S-CG','H','S/H','CG/H','N6/H','S-H','CG-H','N6-H','Gupper','Nupper')
        if not common:base+=('SG.aim','SG.gap')
        fields={k:_stat(s,k,widen=s is p.rep and k=='CG-H') for k in base}
        for name,key in (('S','S'),('CG','G'),('C','C'),('N6','N6'),('Sdonor','donor')):
            if common and name not in ('S','CG','N6'):continue
            guard=name if name!='C' else None
            terms=(name,) if common else (name,key+'.aim',key+'.gap',key+'.distance')
            for k in terms:
                fields[k]=gated(guard,_stat(s,k),local) if guard else _stat(s,k)
        for group in ('mh','m','h','none'):
            for suffix in ('s','g','diff'):
                key=group+suffix
                fields[key]=gated(group,_stat(s,key),local)
        for key,group in (('a','mh'),('b','m'),('c','h'),('Sfield','S'),
                          ('Gall','S'),('Gon','mh'),('Goff','m'),('Gchange','mh'),
                          ('Nall','S'),('Non','Nboth'),('Noff','Noff'),('Nchange','Nboth')):
            judged=s is p.rep and key in ('a','b','c','Gon')
            fields[key]=gated(group,_stat(s,key,widen=judged),local)
        return fields
    def description(item,both):
        if item.n<5:return cell(item.n,{})
        def group(row):
            values=dict(n=int(row.n),delta=_number(row.delta))
            if both:values['contribution']=_number(row.contribution)
            return cell(row.n,values)
        require(len(item.bands)==4,'summary-q')
        return cell(item.n,dict(n=int(item.n),bands=tuple(group(x) for x in item.bands),
                   qmin=_number(item.qmin),quantiles=_tuple(item.quantiles,5),
                   excess=_number(item.excess),within=_number(item.within)))
    def count(group,local=counts):
        n,each=local.get(group,(0,(0,0,0)))
        return cell(n,dict(n=_tuple(each,3),units=n))
    def panel(row,local,common):
        return dict(rep=policy(row.rep,local,common),full=policy(row.full,local,common),
                    counts={g:count(g,local) for g in ('mh','m','h','none','S','CG','N6','Nboth')},
                    description=tuple((description(a,False),description(b,True)) for a,b in row.description))
    primary=panel(p,counts,False)
    if model=='AutoBot':
        n=p.common.counts[0]
        primary['common']=cell(n,dict(units=n,**panel(p.common,p.common._counts,True)))
    # Fixed-weight paired contrasts, not the raw fixed.paired sequence.
    t=reports.ledger
    ledger={key:_stat(t,key,widen=key!='refit') for key in ('A','E','C','D','G','H','X','Kcg','Ks','CgV',
             'A3','E3','C3','change_A','change_E','change_C','fv','refit')}
    zero,student=t.point['zero_mse'],t.point['student_mse']
    drop=None if zero is None or zero<=0 or student is None else 100.*(1.-float(student)/float(zero))
    ledger['student_drop_pct']=None if drop is None or not np.isfinite(drop) else _number(drop)
    for key in ('O','borrow'):ledger[key]=gated('off',_stat(t,key))
    for cut in ('off','on'):
        for part in ('total','weight','rule','menu','absent','alt','back','whole1','whole2','swap','own'):
            group=cut if part in ('total','whole1','whole2') else cut+('_absent' if part=='absent' else '_present')
            key=cut+'_'+part
            ledger[key]=gated(group,_stat(t,key,widen=part in ('total','menu','alt')))
        ledger[cut+'_missing']=count(cut+'_absent')
    require(len(t.speed)==3,'summary-speed')
    ledger['speed']=tuple(cell(n,dict(n=n,**{k:_stat(s,k) for k in ('A','E','C')})) for n,s in t.speed)
    ledger['rho']=dict(point=_number(t.rho.point),undefined=_number(t.rho.undefined),
                       low=None if t.rho.band is None else _number(t.rho.band[0]))
    menus={key:_stat(reports.menus,key,widen=key in ('SA','L','Q')) for key in ('HA','HR','SA','SR','L','Q','first','second')}
    for key in ('selectedFraction','distanceIfSelected'):
        menus[key]=gated('S',_stat(reports.menus,key))
    for key in ('A0','parallel','perp','noaxis','DDirection','DChoice','DRatioGap',
                'TDirection','TChoice','TRatioGap'):
        judged=key in ('A0','perp','DRatioGap','TRatioGap')
        menus[key]=gated('present',_stat(reports.menus,key,widen=judged))
    for key in ('closed','missing'):menus[key]=count(key)
    # Each bracket contains candidate ordinals after the three signed entries.
    # The lower-bound vector profiled[1] is NOT a feasible point estimate.
    stats,brackets=reports.profiled[4:6]
    profiled={key:_number(stats[key]) for key in ('min_eigen','max_weight','route2_draw',
                                                  'missing_draw','over_draw','inherited','undefined')}
    g=reports.geometry
    points=(g.first.change,g.second.change,g.off.change,g.on.change,g.third.change,
            reports._third_cuts[0],reports._third_cuts[1])
    metrics=('B1','two','two_off','two_on','three','three_off','three_on')
    sample=reports.profiled[1]
    for j,key in enumerate(metrics):
        raw=(None,None,None) if brackets is None else brackets[key][:3]
        lower,upper,positive=_tuple(raw,3)
        values=dict(point=_number(points[j]),lower=lower,upper=upper,positive=positive,
                    sample_lower=None if sample is None else _number(sample[j]))
        _widen(values,points[j],raw[0],'single_left')
        cut=key.partition('_')[2]
        profiled[key]=gated(cut,values) if cut else values
    profiled['small']=gated('off',_off_minimum(reports))
    geometry={}
    for key in ('first','second','third','fifth'):
        row=getattr(reports.geometry,key)
        geometry[key]={k:_number(getattr(row,k)) for k in ('change','aim','difference','new',
                                                           'delta','width','new_gap')}
        geometry[key]['allowance']=_tuple(row.allowance,2)
    for cut in ('off','on'):
        row=getattr(reports.geometry,cut)
        geometry[cut]=gated(cut,dict(new=_number(row.new),change=_number(row.change)))
    def futures(table):
        result={k:_triple(table[k]) for k in ('F1','F2','F3','F4','I','old','F1_101','Q_vs_N6','Q_vs_CG',
                                                 'retuning','menu_cost','recovered','nearest_cost','q','forced')}
        for arm in ('Q','R','D','S|F0','CG|F0','Sdonor|F0','N6'):
            group=arm+'_act' if arm in ('Q','R','D') else arm.split('|')[0]
            for key in (arm,arm+'_act'):
                result[key]=gated(group,dict(band=_triple(table[key])))
            if arm in ('Q','R','D'):
                result[arm+'_sim']=gated(group,dict(band=_triple(table[arm+'_sim'])))
        for key in ('mismatch','negative_cost','matched','scoring','shape','question1','change',
                    'shape_limit','gate','question2','second_limit'):
            group='pool_or_Q' if key in ('gate','question2','second_limit') else 'Q_act'
            result[key]=gated(group,dict(band=_triple(table[key])))
        return result
    groups={}
    for key,names in (('near_on',('question1',)),('near_off',('question1','Q'))):
        group=reports.groups[key]
        groups[key]=gated(key,{k:_triple(group.summary[k]) for k in names})
    def decision(x,allowed):
        require(x is None or (type(x) is str and x in allowed),'summary-state')
        return x
    require(reports.agreement is None or type(reports.agreement) is bool,'summary-agreement')
    # Original seed, outer fold, Q/R/D. No per-window weighting and no use of the 101 run.
    kappa=reports._kappa
    require(len(kappa)==3,'summary-seeds')
    share=None if any(seed is None for seed in kappa) else (
        sum(fold[0]==1 for seed in kappa for fold in seed)/15)
    supp04=dict(summary=futures(reports.supp04.summary),all=futures(reports.supp04.all),
                kappa=kappa,kappa_Q1_fold_share=share,
                groups=groups,f1_201=decision(reports.f1_201,('+','-','?')),
                f1_101=decision(reports.f1_101,('+','-','?')),agreement=reports.agreement,
                f1_winner=decision(reports.f1_winner,('Q','R')))
    return cell(units,dict(primary=primary,ledger=ledger,menus=menus,profiled=profiled,
                           geometry=geometry,supp04=supp04))

def receive_summary(reports,protected_writer):
    """CL436 supplies its bound Writer. Other holders supply their own bound one-argument sink."""
    projection=project_summary(reports)
    if reports._support[0]=='AutoBot':
        return protected_writer.autobot_mechanism_summary(projection)
    return protected_writer(projection)
