"""mode_forward_v1 (r5) step 3 analysis. Frozen (with its synthetic tests) before any forward.
Reads only formal/outputs_{m}.npz, the round-1 tables (hash-bound) and round-1 wf_proxy_results.json (P_gap, side by side).
All quantities are descriptive; no tests. Units: metres internally, mm in the report."""
import os,sys,json,csv
sys.dont_write_bytecode=True
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment

SEED_BOOT=20261019; NBOOT=2000; MAX_INVALID=100; QS=(5,10,25,50,75,90,95)
STAB_THRESHOLD=0.80; D2_MIN_WINDOWS=20; DSTAR_LADDER=(0.25,0.5,1.0); MIN_TANGENT_M=0.1; SF_DELTA_MIN_M=0.01

# ---------------------------------------------------------------- weighting operators
def check(c,m):
    if not c: raise RuntimeError('ANALYSIS CHECK FAILED: '+str(m))
def rec_means(values,groups):
    d={}
    for v,g in zip(values,groups): d.setdefault(str(g),[]).append(float(v))
    return {g:float(np.mean(v)) for g,v in d.items()}
def W(values,groups):
    """Recording-equal: (1/R) sum_r (1/n_r) sum_{w in r} Z_w."""
    check(len(values)==len(groups) and len(values)>0,'W: empty or misaligned')
    return float(np.mean(list(rec_means(values,groups).values())))
def Wwin(values,groups=None):
    v=np.asarray(values,np.float64); check(v.size>0,'Wwin: empty'); return float(v.mean())
OPS={'recording_equal':W,'window_equal':Wwin}

def bootstrap_ratio(num,den,groups,seed=SEED_BOOT,B=NBOOT):
    """Recording resampling, ratio W(num)/W(den) per resample. den<=0 resamples are invalid and dropped;
    more than MAX_INVALID invalid -> no interval."""
    nr,dr=rec_means(num,groups),rec_means(den,groups); keys=sorted(nr); check(keys==sorted(dr),'bootstrap keys')
    n=np.array([nr[k] for k in keys]); d=np.array([dr[k] for k in keys])
    rng=np.random.Generator(np.random.PCG64(seed)); vals=[]; invalid=0
    for _ in range(B):
        ids=rng.integers(0,len(keys),size=len(keys))
        dd=float(d[ids].mean()); nn=float(n[ids].mean())
        if not np.isfinite(dd) or dd<=0: invalid+=1
        else: vals.append(nn/dd)
    iv=None; reason=None
    if invalid>MAX_INVALID: reason='invalid resamples %d > %d (5%%)'%(invalid,MAX_INVALID)
    elif vals: iv=[float(x) for x in np.quantile(vals,[.025,.975])]
    return dict(B=B,seed=seed,invalid=invalid,valid=len(vals),interval=iv,no_interval_reason=reason)

def qtile(x):
    x=np.asarray(x,np.float64)
    if x.size==0: return dict(n=0)
    out=dict(n=int(x.size),mean=float(x.mean()),min=float(x.min()),max=float(x.max()))
    out.update({'p%d'%q:float(v) for q,v in zip(QS,np.percentile(x,QS))}); return out

def signed_rule(X,Y,G,groups,op_name,interval=None):
    """General rule for signed ledger G = X + Y (oracle only)."""
    op=OPS[op_name]; WX,WY,WG=op(X,groups),op(Y,groups),op(G,groups)
    A=op(np.abs(X)+np.abs(Y),groups)/WG if WG>0 else None
    out=dict(W_X=WX,W_Y=WY,W_G=WG,ratio_X=WX/WG if WG>0 else None,ratio_Y=WY/WG if WG>0 else None,A=A,notes=[])
    if WG<=0: out['label']='分母 W(G) ≤ 0，不计算比例'; return out
    if WX>=0 and WY>=0:
        r=WX/WG; out['label']='X为主' if r>=2/3 else ('Y为主' if r<=1/3 else '两项都有')
        if interval is not None and any(interval[0]<=t<=interval[1] for t in (1/3,2/3)): out['notes'].append('区间跨越分界')
        if A>1.5: out['notes'].append('窗口层面抵消明显')
    else: out['label']='存在符号抵消'
    return out

# ---------------------------------------------------------------- geometry
def ade(y,gt):
    """ADE_gt over the 30 xy steps, float64."""
    return float(np.linalg.norm(np.asarray(y,np.float64)-np.asarray(gt,np.float64)[...,:2],axis=-1).mean(-1))
def ade_many(Y,gt):
    return np.linalg.norm(np.asarray(Y,np.float64)-np.asarray(gt,np.float64)[None,:,:2],axis=-1).mean(-1)
def pair_cost(Y0,Ya):
    """C[i,j] = ADE_pred(Y0[i], Ya[j])."""
    d=np.asarray(Y0,np.float64)[:,None]-np.asarray(Ya,np.float64)[None]
    return np.linalg.norm(d,axis=-1).mean(-1)
def hungarian(C):
    """16<->16 assignment minimising total ADE_pred. Returns col: S0 slot i <-> S_a slot col[i]."""
    r,c=linear_sum_assignment(C); check(np.array_equal(r,np.arange(len(C))),'assignment rows'); return c.astype(np.int64)
def along_lateral(y0,ya,minlen=MIN_TANGENT_M):
    """Decompose ya-y0 on y0's local tangent (forward difference y0[t+1]-y0[t]; last step uses y0[T-1]-y0[T-2]).
    Tangents shorter than minlen reuse the previous valid tangent; leading short steps (no previous valid tangent)
    use the first valid one. No valid tangent at all -> None (undeterminable)."""
    y0=np.asarray(y0,np.float64); ya=np.asarray(ya,np.float64); T=len(y0)
    tan=np.empty((T,2)); tan[:-1]=y0[1:]-y0[:-1]; tan[-1]=y0[-1]-y0[-2]
    L=np.linalg.norm(tan,axis=-1); ok=L>=minlen
    if not ok.any(): return None
    first=tan[np.argmax(ok)]/L[np.argmax(ok)]; u=np.empty((T,2)); last=None
    for t in range(T):
        if ok[t]: last=tan[t]/L[t]
        u[t]=last if last is not None else first
    e=ya-y0; along=(e*u).sum(-1); lat=u[:,0]*e[:,1]-u[:,1]*e[:,0]
    return dict(mean_abs_along=float(np.abs(along).mean()),mean_abs_lateral=float(np.abs(lat).mean()),
                end_abs_along=float(abs(along[-1])),end_abs_lateral=float(abs(lat[-1])),reused_steps=int((~ok).sum()))
def softmax(s):
    s=np.asarray(s,np.float64); p=np.exp(s-s.max()); return p/p.sum()

# ---------------------------------------------------------------- per-window decomposition (WF)
def wf_pair(Y0,top0,Ya,topa,gt):
    """Same-slot decomposition and geometric diagnostics for one (S0, S_a) pair of 16 raw slots."""
    m0,m1=int(top0[0]),int(topa[0]); a0,aa=ade_many(Y0,gt),ade_many(Ya,gt)
    G=a0[m0]-aa[m1]; R=a0[m0]-a0[m1]; Sh=a0[m1]-aa[m1]
    C=pair_cost(Y0,Ya); col=hungarian(C); inv=np.empty_like(col); inv[col]=np.arange(len(col))
    ident=(col==np.arange(len(col))); jhat=int(inv[m1])                # S0 slot matched to S_a slot m1
    dist_m1=C[:,m1]; order=np.argsort(dist_m1,kind='stable'); dstar=float(dist_m1[order[0]]); d2=float(dist_m1[order[1]])
    same=np.diag(C); other=np.array([np.min(np.delete(C[j],j)) for j in range(len(C))])
    retA=ade_many(Ya[np.asarray(topa)],gt); best_raw=int(np.asarray(topa)[int(np.argmin(retA))])
    return dict(m0=m0,m1=m1,s=int(m1!=m0),G=float(G),R=float(R),Sh=float(Sh),ident_count=int(ident.sum()),q=float(ident.mean()),
                q6=float(np.mean([ident[j] for j in top0])),d2_hit=int(jhat==m1),jhat=jhat,
                R_geo=float(a0[m0]-a0[jhat]),Sh_geo=float(a0[jhat]-aa[m1]),dstar=dstar,dgap=d2-dstar,nearest=int(order[0]),
                jhat_not_nearest=int(jhat!=int(order[0])),same_med=float(np.median(same)),other_med=float(np.median(other)),
                top6_changed=int(set(map(int,top0))!=set(map(int,topa))),minade_from_outside=int(best_raw not in set(map(int,top0))),
                rank_m1_in_S0=None,m1_in_top6_S0=int(m1 in set(map(int,top0))))

def wf_analysis(Z,oracle_rows,round1):
    sids=[str(x) for x in Z['win_sid']]; recs=[str(x) for x in Z['win_rec']]; gt=Z['gt_xy']; nW=len(sids)
    check(sorted(r['sid'] for r in oracle_rows)==sorted(sids) and sids==sorted(sids),'window set/order')
    orow={r['sid']:r for r in oracle_rows}; check(all(orow[s]['recording']==g for s,g in zip(sids,recs)),'recordings')
    t=Z['fwd_type']; wix=Z['fwd_window']; draw=Z['fwd_draw']
    idx={}
    for k in range(len(t)): idx.setdefault((int(wix[k]),str(t[k]),int(draw[k])),[]).append(k)
    check(all(len(v)==1 for v in idx.values()),'duplicate forwards')
    idx={k:v[0] for k,v in idx.items()}
    # ADE recomputed from the file alone vs the J recorded during the forward.
    rr=[abs(ade(Z['ret6'][k][0],gt[wix[k]])-Z['J_top1'][k]) for k in range(len(t))]
    mm=[abs(float(ade_many(Z['ret6'][k],gt[wix[k]]).min())-Z['J_minADE6'][k]) for k in range(len(t))]
    yr=[float(np.max(np.abs(Z['yhat'][k][Z['top6'][k]].astype(np.float64)-Z['ret6'][k]))) for k in range(len(t))]
    file_checks=dict(max_abs_ade_recomputed_vs_J_top1_m=float(max(rr)),max_abs_minade_recomputed_vs_J_minADE6_m=float(max(mm)),
                     max_abs_yhat_top6_vs_returned_m=float(max(yr)),max_abs_yhat_vs_raw_xy=float(np.max(np.abs(Z['yhat']-Z['raw'][...,:2]))),
                     top1_is_argmax_all=bool(all(int(Z['top6'][k][0])==int(np.argmax(Z['scores'][k])) for k in range(len(t)))))
    check(file_checks['max_abs_yhat_top6_vs_returned_m']<=1e-6 and file_checks['top1_is_argmax_all'],'file-level consistency')
    G=np.zeros(nW);R=np.zeros(nW);Sh=np.zeros(nW);S=np.zeros(nW);Rg=np.zeros(nW);Shg=np.zeros(nW)
    act=np.zeros(nW,bool); per=[None]*nW; Gst=np.asarray(Z['G_stored'],np.float64); ident_err=0.0; gdiff=0.0
    rnd={k:np.zeros(nW) for k in ['D','R','Sh','s','top6_changed','minade_from_outside','D_stored_diff']}; rnd_draws={k:[] for k in ['D','R','Sh']}
    gap_s1=[];gap_s0=[];gap_m0m1=[];rank_m1=[];s0top6=[]
    for w in range(nW):
        k0=idx[(w,'S0',0)]; Y0=Z['yhat'][k0]; top0=Z['top6'][k0]; s0top6.append(top0)
        p=softmax(Z['scores'][k0]); ps=np.sort(p)[::-1]
        if (w,'oracle',0) in idx:
            check(Gst[w]>0,'oracle forward on G=0 window'); act[w]=True; k=idx[(w,'oracle',0)]
            d=wf_pair(Y0,top0,Z['yhat'][k],Z['top6'][k],gt[w])
            order=np.argsort(-np.asarray(Z['scores'][k0],np.float64),kind='stable'); d['rank_m1_in_S0']=int(np.where(order==d['m1'])[0][0])+1
            ident_err=max(ident_err,abs(d['G']-(d['R']+d['Sh'])),abs(d['G']-(d['R_geo']+d['Sh_geo'])))
            gdiff=max(gdiff,abs(d['G']-Gst[w]))
            G[w],R[w],Sh[w],S[w],Rg[w],Shg[w]=d['G'],d['R'],d['Sh'],d['s'],d['R_geo'],d['Sh_geo']; per[w]=d
            (gap_s1 if d['s'] else gap_s0).append(ps[0]-ps[1])
            if d['s']: gap_m0m1.append(p[d['m0']]-p[d['m1']]); rank_m1.append(d['rank_m1_in_S0'])
        else: check(Gst[w]==0,'G>0 window without oracle forward')
        ds=[]
        for dr in (1,2,3):
            k=idx[(w,'random',dr)]; d=wf_pair(Y0,top0,Z['yhat'][k],Z['top6'][k],gt[w]); ds.append(d)
            ident_err=max(ident_err,abs(d['G']-(d['R']+d['Sh'])))
            rnd['D_stored_diff'][w]=max(rnd['D_stored_diff'][w],abs(d['G']-(Z['J_stored_top1'][k0]-Z['J_stored_top1'][k])))
            for q in ('D','R','Sh'): rnd_draws[q].append(d['G' if q=='D' else q])
        for q,src in [('D','G'),('R','R'),('Sh','Sh'),('s','s'),('top6_changed','top6_changed'),('minade_from_outside','minade_from_outside')]:
            rnd[q][w]=float(np.mean([d[src] for d in ds]))
    check(ident_err<=1e-9,'identity G = R + Sh violated %g'%ident_err)
    check(int(act.sum())==int((Gst>0).sum()),'active windows')
    out=dict(windows=nW,recordings=len(set(recs)),active_windows=int(act.sum()),identity_max_abs_err=ident_err,
             max_abs_G_new_minus_G_stored_m=gdiff,file_checks=file_checks)
    # ---- main decomposition (all main windows, G=0 windows as zeros in the denominator)
    boot={'R_slot':bootstrap_ratio(R,G,recs),'Sh_slot':bootstrap_ratio(Sh,G,recs),'A':bootstrap_ratio(np.abs(R)+np.abs(Sh),G,recs)}
    main={'bootstrap_recording':boot}
    for name in OPS: main[name]=signed_rule(R,Sh,G,recs,name,boot['R_slot']['interval'] if name=='recording_equal' else None)
    main['window_signs']=dict(R_negative=int((R<0).sum()),Sh_negative=int((Sh<0).sum()),G_nonpositive_active=int((G[act]<=0).sum()))
    main['active_quantiles_m']=dict(G=qtile(G[act]),R_slot=qtile(R[act]),Sh_slot=qtile(Sh[act]))
    out['main']=main
    # ---- stability diagnostics (active windows only; W restricted to recordings with >=1 active window)
    ga=[recs[w] for w in range(nW) if act[w]]; P=[per[w] for w in range(nW) if act[w]]
    d1=W([d['q'] for d in P],ga); s1=[d for d in P if d['s']]; g1=[g for g,d in zip(ga,P) if d['s']]
    d2=W([d['d2_hit'] for d in s1],g1) if s1 else None
    d2_status='样本不足' if len(s1)<D2_MIN_WINDOWS else ('≥80%' if d2>=STAB_THRESHOLD else '<80%')
    support=bool(d1>=STAB_THRESHOLD and len(s1)>=D2_MIN_WINDOWS and d2 is not None and d2>=STAB_THRESHOLD)
    hist=np.bincount([d['ident_count'] for d in P],minlength=17)
    out['stability']=dict(d1=d1,d1_window_equal=Wwin([d['q'] for d in P]),d2=d2,d2_window_equal=Wwin([d['d2_hit'] for d in s1]) if s1 else None,
        s1_active_windows=len(s1),d2_status=d2_status,threshold=STAB_THRESHOLD,verdict='支持' if support else '不支持',
        all16_identity_W=W([float(d['ident_count']==16) for d in P],ga),all16_identity_windows=int(sum(d['ident_count']==16 for d in P)),
        identity_count_hist=hist.tolist(),top6_identity_W=W([d['q6'] for d in P],ga),
        same_slot_median_m=qtile([d['same_med'] for d in P]),nearest_other_slot_median_m=qtile([d['other_med'] for d in P]),
        note='80% 为预先登记的措辞门槛，未经经验校准')
    # ---- sensitivity (geometric matching), not changing the main label
    gR=np.array([d['R_geo'] for d in P]); gG=np.array([d['G'] for d in P])
    sens=dict(recording_equal=dict(W_R_geo=W(Rg,recs),W_Sh_geo=W(Shg,recs),W_G=W(G,recs),ratio_R_geo=W(Rg,recs)/W(G,recs),A=W(np.abs(Rg)+np.abs(Shg),recs)/W(G,recs)),
              window_equal=dict(W_R_geo=Wwin(Rg),W_Sh_geo=Wwin(Shg),W_G=Wwin(G),ratio_R_geo=Wwin(Rg)/Wwin(G),A=Wwin(np.abs(Rg)+np.abs(Shg))/Wwin(G)),
              bootstrap_recording=dict(R_geo=bootstrap_ratio(Rg,G,recs),A=bootstrap_ratio(np.abs(Rg)+np.abs(Shg),G,recs)),
              ambiguity=dict(dstar_m=qtile([d['dstar'] for d in P]),d2_minus_d1_m=qtile([d['dgap'] for d in P]),
                             jhat_not_nearest_W=W([d['jhat_not_nearest'] for d in P],ga),jhat_not_nearest_windows=int(sum(d['jhat_not_nearest'] for d in P)),
                             jhat_differs_from_m1_windows=int(sum(d['jhat']!=d['m1'] for d in P))),ladder={})
    for th in DSTAR_LADDER:
        keep=[i for i,d in enumerate(P) if d['dstar']<=th]; gk=[ga[i] for i in keep]
        if not keep: sens['ladder'][str(th)]=dict(windows=0); continue
        e=dict(windows=len(keep),recordings=len(set(gk)))
        for name,op in OPS.items():
            wg=op(gG[keep],gk)
            e[name]=dict(W_G=wg,ratio_R_slot=op(np.array([P[i]['R'] for i in keep]),gk)/wg if wg>0 else None,ratio_R_geo=op(gR[keep],gk)/wg if wg>0 else None)
        sens['ladder'][str(th)]=e
    sens['ladder_note']='阶梯只含 G>0 的 oracle 窗口（G=0 窗口没有 S_a）；各档内 recording 等权只计入该档出现的 recording'
    out['sensitivity']=sens
    # ---- descriptives
    ws={}
    for name,op in OPS.items():
        ws[name]=dict(oracle_s1_fraction=op(S,recs),random_s1_fraction=op(rnd['s'],recs),oracle_s1_contribution=op(G*S,recs)/op(G,recs),
                      oracle_top6_changed=op(np.array([per[w]['top6_changed'] if act[w] else 0 for w in range(nW)]),recs),
                      random_top6_changed=op(rnd['top6_changed'],recs),
                      oracle_minade_from_outside_S0_top6=op(np.array([per[w]['minade_from_outside'] if act[w] else 0 for w in range(nW)]),recs),
                      random_minade_from_outside_S0_top6=op(rnd['minade_from_outside'],recs))
    out['descriptives']=dict(weightings=ws,oracle_s1_windows=int(S.sum()),
        bootstrap_s1_contribution=bootstrap_ratio(G*S,G,recs),
        rank_m1_in_S0_hist={str(r):int(sum(1 for x in rank_m1 if x==r)) for r in range(1,17)},
        m1_in_S0_top6_fraction_window=float(np.mean([d['m1_in_top6_S0'] for d in s1])) if s1 else None,
        m1_in_S0_top6_fraction_W=W([d['m1_in_top6_S0'] for d in s1],g1) if s1 else None,
        softmax_top1_minus_top2=dict(s1=qtile(gap_s1),s0=qtile(gap_s0)),softmax_m0_minus_m1_s1=qtile(gap_m0m1),
        softmax_note='softmax 只作描述，不当作概率解释；s=0 组限于 G>0 的 oracle 窗口',
        random=dict(recording_equal=dict(W_D=W(rnd['D'],recs),W_R_slot=W(rnd['R'],recs),W_Sh_slot=W(rnd['Sh'],recs)),
                    window_equal=dict(W_D=Wwin(rnd['D']),W_R_slot=Wwin(rnd['R']),W_Sh_slot=Wwin(rnd['Sh'])),
                    per_window_mean_quantiles_m={q:qtile(rnd[q]) for q in ('D','R','Sh')},per_draw_quantiles_m={q:qtile(v) for q,v in rnd_draws.items()},
                    max_abs_D_new_minus_stored_m=float(rnd['D_stored_diff'].max()),
                    note='每窗口 3 次抽样的蒙特卡洛对照；先在窗口内平均再汇总；不计算比例、抵消诊断或标签'))
    rw=round1['weightings']
    out['round1_side_by_side']=dict(P_gap_recording=rw['recording_equal']['P_gap'],P_gap_window=rw['window_equal']['P_gap'],
        P_gap_interval=round1['bootstrap']['P_gap']['interval'],P_R_slot_recording=main['recording_equal']['ratio_X'],P_R_slot_window=main['window_equal']['ratio_X'],
        note='两者回答的问题不完全相同，不要求数值一致，也不做调和解释')
    rows=[]
    for w in range(nW):
        d=per[w] or {}
        rows.append(dict(sid=sids[w],recording=recs[w],active=int(act[w]),G_stored=Gst[w],G=G[w],R_slot=R[w],Sh_slot=Sh[w],s=int(S[w]),m0=d.get('m0',int(s0top6[w][0])),m1=d.get('m1',''),
                         identity_slots=d.get('ident_count',''),d2_hit=d.get('d2_hit',''),jhat=d.get('jhat',''),R_geo=Rg[w],Sh_geo=Shg[w],dstar=d.get('dstar',''),
                         rank_m1_in_S0=d.get('rank_m1_in_S0',''),top6_changed=d.get('top6_changed',''),minade_from_outside=d.get('minade_from_outside',''),
                         rand_D_mean=rnd['D'][w],rand_R_mean=rnd['R'][w],rand_Sh_mean=rnd['Sh'][w],rand_s_mean=rnd['s'][w]))
    return out,rows

# ---------------------------------------------------------------- SF descriptives
def sf_analysis(Z,oracle_rows):
    sids=[str(x) for x in Z['win_sid']]; recs=[str(x) for x in Z['win_rec']]; gt=Z['gt_xy']; nW=len(sids)
    check(sorted(r['sid'] for r in oracle_rows)==sorted(sids),'window set')
    t=Z['fwd_type']; wix=Z['fwd_window']; draw=Z['fwd_draw']; idx={(int(wix[k]),str(t[k]),int(draw[k])):k for k in range(len(t))}
    check(len(idx)==len(t),'duplicate forwards')
    rr=max(abs(ade(Z['ret'][k],gt[wix[k]])-Z['J_top1'][k]) for k in range(len(t)))
    res={'oracle':[],'random':[]}; und={'oracle':0,'random':0}; ratio=[]; dz={'oracle':[],'random':[]}; rows=[]
    Gst=np.asarray(Z['G_stored'],np.float64); gdiff=0.0
    for w in range(nW):
        k0=idx[(w,'S0',0)]; y0=Z['ret'][k0]
        for kind,dr in [('oracle',0),('random',1),('random',2),('random',3)]:
            if (w,kind,dr) not in idx: check(kind=='oracle' and Gst[w]==0,'missing forward'); continue
            k=idx[(w,kind,dr)]; ya=Z['ret'][k]; delta=float(np.linalg.norm(ya.astype(np.float64)-y0,axis=-1).mean())
            al=along_lateral(y0,ya); dzn=float(np.linalg.norm(Z['latent'][k].astype(np.float64)-Z['latent'][k0]))
            Gn=float(Z['J_top1'][k0]-Z['J_top1'][k])
            if al is None: und[kind]+=1
            res[kind].append(dict(delta=delta,al=al,G=Gn)); dz[kind].append(dzn)
            if kind=='oracle':
                gdiff=max(gdiff,abs(Gn-Gst[w]))
                if delta>SF_DELTA_MIN_M: ratio.append(Gn/delta)
                rows.append(dict(sid=sids[w],recording=recs[w],G_stored=Gst[w],G=Gn,delta_m=delta,dz=dzn,**({} if al is None else al)))
    def alq(lst):
        v=[r['al'] for r in lst if r['al'] is not None]
        return {k:qtile([x[k] for x in v]) for k in ('mean_abs_along','mean_abs_lateral','end_abs_along','end_abs_lateral')}
    out=dict(windows=nW,recordings=len(set(recs)),oracle_forwards=len(res['oracle']),random_forwards=len(res['random']),
             max_abs_ade_recomputed_vs_J_top1_m=float(rr),max_abs_G_new_minus_G_stored_m=float(gdiff),
             delta_yhat_m=dict(oracle=qtile([r['delta'] for r in res['oracle']]),random=qtile([r['delta'] for r in res['random']])),
             along_lateral_m=dict(oracle=alq(res['oracle']),random=alq(res['random'])),
             undeterminable=dict(oracle=und['oracle'],random=und['random']),
             tangent_rule='切向 = ŷ_0 相邻点前向差分（末步用后向差分）；长度 < 0.1 m 沿用前一个有效切向，开头无前值时用第一个有效切向；整条无有效切向记为无法判定并留在分母中单独计数',
             G_over_delta_oracle_delta_gt_1cm=dict(windows=len(ratio),quantiles=qtile(ratio)),
             latent_delta_norm=dict(oracle=qtile(dz['oracle']),random=qtile(dz['random'])),
             note='随机为全部 3 次抽样逐次汇总的分位数')
    return out,rows

def write_csv(p,rows):
    with open(p,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from mf_common import ROOT,MC,frozen,load_tables,sha,write
    frozen(); outdir=ROOT/'analysis'; check(not (outdir/'analysis_WF.json').exists(),'analysis is once only'); outdir.mkdir(exist_ok=True)
    round1=json.loads((MC/'wf_proxy_results.json').read_text())
    for m in ('SF','WF'):
        p=ROOT/'formal'/f'outputs_{m}.npz'; c=json.loads((ROOT/'formal'/f'COMPLETE_{m}.json').read_text()); check(sha(p)==c['outputs_sha256'],'outputs hash '+m)
        oracle,_=load_tables(m)
        with np.load(p,allow_pickle=False) as z: Z={k:z[k] for k in z.files}
        out,rows=(wf_analysis(Z,oracle,round1) if m=='WF' else sf_analysis(Z,oracle))
        out['outputs_sha256']=c['outputs_sha256']; write(f'analysis/analysis_{m}.json',out); write_csv(outdir/f'per_window_{m}.csv',rows)
        print('ANALYSIS',m,'DONE',flush=True)
if __name__=='__main__': main()
