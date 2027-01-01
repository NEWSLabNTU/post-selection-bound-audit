"""F0-29 T1 fit on the single bank supplied by its owner. No source or product loader."""
from link_n import ROOT, NS, pinned, need
import ast
import itertools, math
import numpy as np

SOURCES={
 "4140": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py",
  "520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
 ],
 "4143": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py",
  "5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"
 ],
 "4144": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "4145": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl245_core.py",
  "d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"
 ],
 "4146": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "4147": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl253_core.py",
  "e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"
 ],
 "4148": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py",
  "1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"
 ],
 "4149": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/analysis_core.py",
  "7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267"
 ],
 "4151": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py",
  "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"
 ]
}

def take(i,names,**env):
    p,h=SOURCES[str(i)]
    tree=ast.parse(pinned(ROOT/p,h),p)
    group={}
    for n in tree.body:
        key=None
        if isinstance(n,(ast.FunctionDef,ast.ClassDef)): key=n.name
        if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name): key=n.targets[0].id
        if key in names.split():
            need(key not in group,'duplicate')
            group[key]=n
    need(set(group)==set(names.split()),'definitions')
    space=dict(np=np,**env)
    exec(compile(ast.Module(body=list(group.values()),type_ignores=[]),p,'exec'),space)
    return NS(**{k:space[k] for k in group})

# Pinned Python ADE and gates. Do not import the native library or T1 driver.
C=take(4151,'SCORE_FRAMES N_NEAREST SPEED_CUTS speed_tier ade_mm gains donor_pools')
P=take(4143,'DECILES stratum_p3 decile_cuts stratum_p10 three_level_mean build_prior dhat best_first',C=C)
Q=take(4144,'stratum_median Ridge corr_gain select_lam_alpha')
Z=take(4145,'N_FOLDS all_keys resid_key model_key lookup grid_candidates',itertools=itertools)
W=take(4146,'gate_score')
B=take(4147,'ALPHAS_B LAM_GATED_B LAM_C_B select_joint3 c_outer',Q=Q)
K=take(4148,'ALPHAS KAPPAS LAM8 prior_stack pick_dhat window_realized first_donor n6_fit n6_lookup n6_inner n6_corr gate_nan _kept select_s select_step',C=C,P=P,W=W,K5=B)
AC=take(4149,'correction_tables',P=P,Q=Q,Z=Z)
orig=take(4140,'Grid scenario_agg',require=need,math=math)
grid=NS(grid_thresholds=orig.Grid.grid_thresholds,agg3=orig.scenario_agg)
tol=orig.Grid.SEL_TOL_MM

def calibrate(rows,target,axis,live):
    n=len(rows)
    idx=np.arange(n)
    dev=NS(n=n,v0=np.array([r.x[20] for r in rows]),fold=np.array([r.fold for r in rows]),
           repl=np.isin(idx,live),day=idx,rec=idx,window_id=axis)
    native=np.stack([r.native for r in rows])
    e=(native-target)/1000.
    keys=Z.all_keys(3)
    train={key:dev.repl & ~np.isin(dev.fold,sorted(key)) for key in keys}
    need(all(x.any() for x in train.values()),'training-support')
    tables=AC.correction_tables(dev,e,keys,train,True)
    residual={}
    strata={}
    basis={}
    for key in keys:
        if len(key)>2: continue
        mask=train[key]
        residual[key]=np.stack([e[i]-tables[Z.resid_key(key,g)][i] for i,g in enumerate(dev.fold)])
        strata[key]=P.build_prior(e,dev.v0,idx,idx,mask,'P10')['strata']
        basis[key]=K.n6_fit(residual[key][mask],strata[key][mask])
    donor=K.first_donor(P.stratum_p3(dev.v0),idx,dev.v0,axis,dev.repl)
    X=np.stack([r.x for r in rows])
    return NS(d=dev,tables=tables,residual=residual,strata=strata,basis=basis,train=train,
              models={},X=X,E=e,native=native,target=target,donor=donor,live=live,rows=rows)

def priors(t,a):
    idx=t.live
    order=t.d.fold[idx]
    out={alpha:np.empty((len(idx),30,2)) for alpha in B.ALPHAS_B}
    V=np.empty((len(idx),30,2)); med=np.empty(len(idx)); has=np.empty(len(idx),bool)
    for g in range(5):
        m=order==g
        key=Z.model_key(a,g)
        use=t.train[key]
        for alpha in B.ALPHAS_B:
            if (key,alpha) not in t.models:
                t.models[key,alpha]=Q.Ridge(t.X[use],t.residual[key][use].reshape(-1,60),alpha)
            out[alpha][m]=t.models[key,alpha].predict(t.X[idx[m]]).reshape(-1,30,2)
        V[m],med[m],has[m]=K.n6_lookup(t.basis[key],t.strata[key][idx[m]])
    return out,V,med,has

def _menu_y(row):
    # Preserve the same floating point operations as the original T1 ranking.
    origin=row.native/1000.
    return np.concatenate((origin[None],origin+row.delta/1000.))

def menu(t,base,res):
    shape=(len(K.ALPHAS)*len(K.LAM8),len(t.live))
    caches=[NS(score=np.full(shape,np.nan),j=np.full(shape,-1,int),utility=np.full(shape,np.nan)) for _ in range(2)]
    for h,i in enumerate(t.live):
        pri=K.prior_stack(np.stack([base[alpha][h] for alpha in K.ALPHAS]),K.LAM8)
        for src,cache in zip((i,t.donor[i]),caches):
            if src<0: continue
            row=t.rows[src]
            # Preserve exactly the relative menu measured by this projection.
            Y=_menu_y(row)
            sw=np.arange(len(Y))>0
            sc,j=K.pick_dhat(Y,0,sw,pri)[0]
            cache.score[:,h]=sc
            cache.j[:,h]=j
            cache.utility[:,h]=K.window_realized(Y,0,sw,res[h:h+1])[0,j]
    return caches

def fit(t,a,base,V,med,has,*,keep_fold=None):
    d,ix=t.d,t.live
    keep=d.fold!=a
    inside=keep[ix]
    tr=ix[inside]
    resid=np.stack([t.residual[Z.model_key(a,d.fold[i])][i] for i in ix])
    own,other=menu(t,base,resid)
    def grid_rows(sc,u,**kw):
        return [dict(row,**kw) for row in Z.grid_candidates(grid,d,sc[inside],u[inside],tr,keep)]
    c,g,n,s,o=[],[],[],[],[]
    for alpha,p in base.items():
        for lam in B.LAM_C_B:
            inc=np.zeros(d.n)
            inc[tr]=B.c_outer(resid[inside],p[inside],lam)
            c.append(dict(alpha=alpha,lam=lam,U=orig.scenario_agg(d,inc,keep)['mean']))
        for lam in B.LAM_GATED_B:
            v=lam*p
            g.extend(grid_rows(W.gate_score(v),Q.corr_gain(resid,v),alpha=alpha,lam=lam))
        ip=K.n6_inner(p,V)
        for step in K.KAPPAS:
            corr,sc,ok=K.n6_corr(ip,V,med,has,step)
            n.extend(grid_rows(K.gate_nan(sc,ok),Q.corr_gain(resid,corr),alpha=alpha,p=step))
    for z,(alpha,lam) in enumerate(itertools.product(K.ALPHAS,K.LAM8)):
        for data,rows in ((own,s),(other,o)):
            rows.extend(grid_rows(data.score[z],data.utility[z],alpha=alpha,lam=lam,index=z))
    choices=dict(C=Q.select_lam_alpha(c),CG=B.select_joint3(g,tol),N6=K.select_step(n,tol),
                 S=B.select_joint3(s,tol),Sdonor=K.select_s(o,tol))
    if keep_fold is not None:
        keep_fold.grids=dict(C=c,CG=g,N6=n,S=s,Sdonor=o)
        keep_fold.residual_m=np.zeros_like(t.native)
        keep_fold.residual_m[ix]=resid
    return choices,own,other

def packet(t,a,j,name,*,retain=None):
    d,ix=t.d,t.live
    base,V,med,has=priors(t,a)
    fold=NS(outer=a) if retain is not None else None
    choices,own,other=fit(t,a,base,V,med,has,keep_fold=fold)
    def vector(what):
        z=choices[what]
        pred=base[z['alpha']]
        if what=='N6':
            v,sc,ok=K.n6_corr(K.n6_inner(pred,V),V,med,has,z['p'])
            sc=K.gate_nan(sc,ok)
        else:
            v=z['lam']*pred
            sc=W.gate_score(v)
        full=np.full(d.n,np.nan); full[ix]=sc
        act=np.isfinite(full)&(full>z['tau']) if what!='C' else d.repl.copy()
        raw=np.zeros_like(t.native); raw[ix]=-v*1000.
        arm=NS(score=full,act=act,raw_mm=raw,move_mm=np.where(act[:,None,None],raw,0.))
        if fold is not None:
            arm.gain_mm=np.zeros(d.n)
            arm.gain_mm[ix]=np.where(act[ix],Q.corr_gain(fold.residual_m[ix],v),0.)
        return arm
    def physical(what,cache,source):
        z=choices[what]
        row=z['index']
        score=np.full(d.n,np.nan)
        pos=np.full(d.n,-1,int); pick=pos.copy()
        actions=[None]*d.n
        raw=np.zeros_like(t.native)
        prior=np.zeros_like(t.native); prior[ix]=-z['lam']*base[z['alpha']]*1000.
        for h,i in enumerate(ix):
            if source[i]<0: continue
            rec=t.rows[source[i]]
            k=cache.j[row,h]
            need(0<=k<len(rec.actions),'menu-selection')
            score[i]=cache.score[row,h]
            pos[i]=rec.positions[k]; pick[i]=k
            actions[i]=rec.actions[k]; raw[i]=rec.delta[k]
        act=np.isfinite(score)&(score>z['tau'])
        arm=NS(score=score,act=act,source=source,j=pick,position=pos,executed_position=np.where(act,pos,-1),
               actions=tuple(actions),prior_mm=prior,raw_mm=raw,move_mm=np.where(act[:,None,None],raw,0.))
        if fold is not None:
            arm.gain_mm=np.zeros(d.n)
            arm.gain_mm[ix]=np.where(act[ix],cache.utility[row],0.)
        return arm
    idx=np.arange(d.n)
    arms={what:vector(what) for what in ('C','CG','N6')}
    arms['S']=physical('S',own,np.where(d.repl,idx,-1))
    arms['Sdonor']=physical('Sdonor',other,t.donor)
    # The original gate consumes the metre calculation's gain in mm.
    # Row.score independently carries the direct mm geometry for entry_h.bind.
    s=arms['S']
    s.original_score=s.score.copy()
    z=choices['S']
    for h,i in enumerate(ix):
        if name=='DenseTNT':
            rec=t.rows[i]
            origin=rec.native/1000.
            Y=np.concatenate((origin[None],origin+rec.delta/1000.))
            chosen=z['lam']*base[z['alpha']][h]
            gain=C.gains(Y,0,Y[0][None]-chosen[None])[0,1:]
            winner=int(np.argmax(gain))
            raw=gain[winner]
            need(winner==s.j[i] and np.isfinite(raw),'dt-g01')
            need(raw.tobytes()==s.original_score[i].tobytes(),'dt-g02')
            need(bool(raw>z['tau'])==bool(s.act[i]),'dt-g03')
        prior=s.prior_mm[i]
        values=np.hypot(*prior.T).mean()-np.hypot(*(prior-t.rows[i].delta).transpose(2,0,1)).mean(1)
        k=int(np.argmax(values))
        need(k==s.j[i] and np.isfinite(values[k]),
             'dt-g04' if name=='DenseTNT' else 'winner-or-gate-mismatch')
        if name!='DenseTNT':
            need(bool(values[k]>z['tau'])==bool(s.act[i]),'winner-or-gate-mismatch')
        s.score[i]=values[k]
    cross=physical('S',other,t.donor)
    reverse=physical('Sdonor',own,np.where(t.donor>=0,idx,-1))
    cal=t.native-np.stack([t.tables[Z.model_key(a,g)][i] for i,g in enumerate(d.fold)])*1000.
    p=NS(cell=name,view='F0-29',tag=('06','07','08')[j],outer=a,axis=d.window_id,live=tuple(map(int,ix)),
        fold=d.fold,test=d.fold==a,keep=d.fold!=a,train_idx=ix[d.fold[ix]!=a],test_idx=ix[d.fold[ix]==a],
        x=t.X[ix],speed=t.strata[frozenset({a})],target_mm=t.target,cal_mm=cal,u_mm=t.target-cal,
        arms=arms,choices=choices,T=cross,R=reverse)
    if fold is not None:
        # Use the actual T1 grids, cache ordinals and fitted fields, including
        # inner holdouts. No second call to priors(), fit(), or the student.
        pairs=tuple(itertools.product(K.ALPHAS,K.LAM8))
        for label in ('S','Sdonor'):
            ch=choices[label]
            need(pairs[ch['index']]==(ch['alpha'],ch['lam']),'menu-index')
        cg=choices['CG']
        slot=pairs.index((cg['alpha'],cg['lam']))
        pair=[]
        for cache in (own,other):
            winners=np.full(d.n,-1,int)
            winners[ix]=cache.j[slot]
            pair.append(winners)
        fold.pg_pair=tuple(pair)
        fold.prediction_m=np.zeros((len(K.ALPHAS),d.n,30,2))
        for k,alpha in enumerate(K.ALPHAS):
            fold.prediction_m[k,ix]=base[alpha]
        fold.choices,fold.arms=choices,arms
        fold.keep,fold.train_idx=p.keep,p.train_idx
        p.fit,p.z,p.impl=fold,retain.z,retain.impl
        p.first,p.atol_mm=retain.first,retain.first.atol_mm[j]
        p.seed=NS(rows=t.rows,u_mm=p.u_mm)
    return p

def teacher(src,bank,*,retain=None):
    cell=src.cell
    need(cell.name in ('NDPNet','DenseTNT') and src.view.name=='F0-29' and
         tuple((k,p) for k,p,y in bank)==tuple(zip(cell.keys,src.view.pins)),'target-axis')
    target=np.stack([y for _,_,y in bank])
    need(target.shape==(len(cell.keys),30,2) and target.dtype==np.float64 and np.isfinite(target).all(),'simulation')
    target.setflags(write=False)
    for j,rows in enumerate(cell.records):
        t=calibrate(rows,target,cell.keys,np.array(cell.live))
        if retain is not None:
            # Projection contains only S0 and replaceable actions, in the very
            # same order as the fitted menu. N4 needs the holder's six S0 modes.
            impl=retain.impl
            need(tuple(K.ALPHAS)==tuple(impl.K9.ALPHAS) and tol==impl.TOL,'T1-grid')
            aux=retain.acts[('06','07','08')[j]]
            need(set(aux)==set(cell.live),'T1-live')
            acts={}
            for i in cell.live:
                r=t.rows[i]
                need(r.positions==tuple(range(32,32+len(r.delta))) and
                     len(r.positions)==len(r.actions) and len(r.positions)%31==0,'T1-order')
                modes,k=aux[i]['M6'],aux[i]['k0']
                need(modes.shape==(6,30,2) and np.isfinite(modes).all()
                     and isinstance(k,(int,np.integer)) and not isinstance(k,(bool,np.bool_))
                     and 0<=k<6 and np.array_equal(1000.*modes[k],r.native),'T1-modes')
                y=_menu_y(r)
                kind=np.full(len(y),impl.C.A_REP,dtype=np.int64)
                kind[0]=impl.C.A_S0
                acts[i]=dict(Y=y,kind=kind,M6=modes,k0=int(k),projected=True)
            retain.z=NS(d=t.d,X=t.X,Y0=t.native/1000.,E=t.E,acts=acts,donor=t.donor)
        for a in range(5):
            yield packet(t,a,j,cell.name,retain=retain)
