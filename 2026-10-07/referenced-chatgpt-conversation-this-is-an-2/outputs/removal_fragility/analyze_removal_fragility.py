"""Strict J0-priority matching and100-scene removal-gap association diagnostics. No selector training."""
import argparse,csv,hashlib,json
from pathlib import Path
import numpy as np

CASE='0473517ac5465df7__0'
SEEDS=[20261006,20261007,20261008,20261009,20261010]
F_METRICS=['F_max_mean_gap','F_top3_mean_gap','F_max_horizon_gap']


def dump(p,v):
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')


def table(p,rows):
    if not rows:return
    with p.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader();w.writerows(rows)


def read_csv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))


def sha(p):return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())


def ranks(x):
    _,inverse,counts=np.unique(np.asarray(x),return_inverse=True,return_counts=True)
    ends=np.cumsum(counts)
    return (ends-(counts-1)/2.)[inverse]


def standardized(x):
    x=np.asarray(x,dtype=float);sd=x.std()
    if sd<=1e-12:raise ValueError('Constant predictor/target')
    return (x-x.mean())/sd


def pearson(x,y):
    a,b=standardized(x),standardized(y)
    return float(a@b/len(a))


def statistics(f,y,controls,folds=None,with_fold=False,hc3=False):
    # Full average-rank transformation and standardized rank OLS.
    fr,yr=standardized(ranks(f)),standardized(ranks(y))
    cr=np.column_stack([standardized(ranks(controls[:,j])) for j in range(controls.shape[1])])
    if with_fold:
        cr=np.column_stack([cr]+[(folds==g).astype(float) for g in np.unique(folds)[1:]])
    nuisance=np.column_stack([np.ones(len(f)),cr])
    design=np.column_stack([np.ones(len(f)),fr,cr])
    if np.linalg.matrix_rank(design)!=design.shape[1]:raise ValueError('Rank-deficient diagnostic regression')
    beta=np.linalg.lstsq(design,yr,rcond=None)[0]
    res_f=fr-nuisance@np.linalg.lstsq(nuisance,fr,rcond=None)[0]
    res_y=yr-nuisance@np.linalg.lstsq(nuisance,yr,rcond=None)[0]
    out=dict(spearman=pearson(fr,yr),partial_spearman=pearson(res_f,res_y),
             rank_beta=float(beta[1]),condition_number=float(np.linalg.cond(design)))
    if hc3:
        inv=np.linalg.inv(design.T@design);error=yr-design@beta
        leverage=np.einsum('ij,jk,ik->i',design,inv,design)
        if (leverage>=1-1e-10).any():raise ValueError('HC3 leverage1')
        meat=design.T@((error/(1-leverage))[:,None]**2*design)
        covariance=inv@meat@inv
        se=float(np.sqrt(max(0,covariance[1,1])))
        out.update(rank_beta_hc3_se=se,rank_beta_hc3_normal_ci=[float(beta[1]-1.96*se),float(beta[1]+1.96*se)],
                   F_rank_vif=float(np.var(fr)/np.var(res_f)),maximum_leverage=float(leverage.max()))
    return out


def bootstrap_stats(f,y,controls,folds,draws,rng_seed,with_fold=False):
    rng=np.random.default_rng(rng_seed);samples={k:[] for k in ['spearman','partial_spearman','rank_beta']}
    failed=0
    for _ in range(draws):
        ix=rng.integers(0,len(y),len(y))
        try:v=statistics(f[ix],y[ix],controls[ix],folds[ix],with_fold)
        except (ValueError,np.linalg.LinAlgError):failed+=1;continue
        for key in samples:samples[key].append(v[key])
    assert min(map(len,samples.values()))>=draws*.95,'Too many nonidentified bootstrap draws'
    return {key:np.quantile(values,[.025,.975]).tolist() for key,values in samples.items()},failed


def j0_match(records,out,ratio_caliper=1.5,near_zero=.001):
    case=next(r for r in records if r['scene']==CASE)
    others=[r for r in records if r['scene']!=CASE]
    # Expanded search: all other99, no high-G1 exclusion; J0 gets lexicographic priority.
    pool=[]
    for r in others:
        dj=abs(np.log(r['J0']/case['J0']));dg=abs(np.log(r['G1']/case['G1']));da=abs(np.log(r['actions']/case['actions']))
        qualifies=r['delta_mean']<=0 or abs(r['delta_mean'])<=near_zero
        pool.append(dict(scene=r['scene'],fold=r['fold'],J0=r['J0'],G1=r['G1'],actions=r['actions'],
            delta_mean=r['delta_mean'],J0_ratio_to_case=r['J0']/case['J0'],
            J0_log_distance=float(dj),secondary_G1_action_distance=float(np.hypot(dg,da)),
            nonbenefit_or_nearzero=qualifies,within_J0_caliper=bool(dj<=np.log(ratio_caliper))))
    pool.sort(key=lambda r:(r['J0_log_distance'],r['secondary_G1_action_distance'],r['scene']))
    eligible=[r for r in pool if r['nonbenefit_or_nearzero']]
    strict=[r for r in eligible if r['within_J0_caliper']]
    selected=strict[:5]
    nearest=eligible[:5]
    table(out/'J0_priority_pool_all99.csv',pool)
    table(out/'strict_matched_controls.csv',selected)
    if not selected:
        (out/'strict_matched_controls.csv').write_text('scene,fold,J0,G1,actions,delta_mean\n',encoding='utf-8-sig')
    table(out/'nearest_J0_unmatched_controls.csv',nearest)
    sensitivity=[]
    for factor in [1.25,1.5,2.,2.5,3.,4.]:
        sensitivity.append(dict(J0_ratio_caliper=factor,
            n_any_outcome=sum(r['J0_log_distance']<=np.log(factor) for r in pool),
            n_nonbenefit_controls=sum(r['J0_log_distance']<=np.log(factor) and r['nonbenefit_or_nearzero'] for r in pool)))
    table(out/'J0_caliper_sensitivity.csv',sensitivity)
    diagnostic=[case]+[next(r for r in records if r['scene']==v['scene']) for v in nearest]
    table(out/'nearest_J0_scene_comparison.csv',diagnostic)
    return dict(status='matched' if len(selected)==5 else 'insufficient_common_support',
        n_strict_controls=len(strict),J0_ratio_caliper=ratio_caliper,near_zero_m=near_zero,
        case_J0=case['J0'],maximum_other99_J0=max(r['J0'] for r in others),
        maximum_nonbenefit_J0=max(r['J0'] for r in eligible),
        matching_priority='J0 absolute log ratio first; G1/action-space secondary distance breaks J0 ties',
        strict_controls=[r['scene'] for r in selected],
        nearest_unmatched_controls=[r['scene'] for r in nearest],
        note='No silently relaxed caliper; nearest unmatched comparison is descriptive and cannot rule out case difficulty')


def mean_boot_ci(x,draws,seed):
    rng=np.random.default_rng(seed)
    means=[float(rng.choice(x,len(x),replace=True).mean()) for _ in range(draws)]
    return np.quantile(means,[.025,.975]).tolist()


def grouped(records,metric,out,draws,seed):
    # Predeclared extreme quartiles, including ties; no threshold/outcome search.
    f=np.array([r[metric] for r in records]);q25,q75=np.quantile(f,[.25,.75])
    groups={'low_F':np.flatnonzero(f<=q25),'high_F':np.flatnonzero(f>=q75)}
    output=[]
    for population in ['all100','without_case']:
        part={g:np.array([i for i in ix if population=='all100' or records[i]['scene']!=CASE]) for g,ix in groups.items()}
        for group,ix in part.items():
            x=np.array([records[i]['delta_mean'] for i in ix])
            lo,hi=mean_boot_ci(x,draws,seed)
            row=dict(metric=metric,population=population,group=group,n_scenes=len(ix),
                F_q25=float(q25),F_q75=float(q75),F_mean=float(f[ix].mean()),
                mean_delta=float(x.mean()),median_delta=float(np.median(x)),win_rate=float((x>0).mean()),
                ci_low=lo,ci_high=hi,
                J0_mean=float(np.mean([records[i]['J0'] for i in ix])),
                G1_mean=float(np.mean([records[i]['G1'] for i in ix])),
                actions_mean=float(np.mean([records[i]['actions'] for i in ix])))
            for s in SEEDS:row[f'delta_seed_{s}']=float(np.mean([records[i][f'delta_seed_{s}'] for i in ix]))
            output.append(row)
        h=np.array([records[i]['delta_mean'] for i in part['high_F']]);l=np.array([records[i]['delta_mean'] for i in part['low_F']])
        rng=np.random.default_rng(seed)
        boot=[float(rng.choice(h,len(h),replace=True).mean()-rng.choice(l,len(l),replace=True).mean()) for _ in range(draws)]
        lo,hi=np.quantile(boot,[.025,.975])
        output.append(dict(metric=metric,population=population,group='high_minus_low',n_scenes=len(h)+len(l),
            F_q25=float(q25),F_q75=float(q75),mean_delta=float(h.mean()-l.mean()),ci_low=float(lo),ci_high=float(hi),
            **{f'delta_seed_{s}':float(np.mean([records[i][f'delta_seed_{s}'] for i in part['high_F']])-np.mean([records[i][f'delta_seed_{s}'] for i in part['low_F']])) for s in SEEDS}))
    return output


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('/root/autodl-tmp/skill_context_selector_workspace_v2'))
    p.add_argument('--capture',type=Path,default=Path('/root/autodl-tmp/coverage_multiseed_v3_recovery_v1'))
    p.add_argument('--report',type=Path,default=Path('/root/autodl-tmp/coverage_diagnostics_v1/full_report_v1'))
    p.add_argument('--out',type=Path,default=Path('/root/autodl-tmp/coverage_diagnostics_v1/removal_fragility_v1'))
    p.add_argument('--draws',type=int,default=5000);p.add_argument('--bootstrap-seed',type=int,default=20261027)
    p.add_argument('--J0-ratio-caliper',type=float,default=1.5)
    args=p.parse_args();assert args.draws>=100 and args.J0_ratio_caliper>1
    args.out.mkdir(parents=True,exist_ok=True)
    metrics=read_csv(args.report/'scene_metrics.csv');assert len(metrics)==100
    raw=json.loads((args.capture/'rows.json').read_text())['rows'];assert len(raw)==1000
    lookup={(r['scene'],r['seed'],r['variant']):r for r in raw}
    assert len(lookup)==1000
    provenance=[sha(Path(__file__)),sha(args.report/'scene_metrics.csv'),sha(args.capture/'rows.json')]
    records=[];selected_details=[]
    for meta in sorted(metrics,key=lambda r:r['scene']):
        sid,fold=meta['scene'],int(meta['fold'])
        xf=args.root/'folds'/str(fold)/'features'/'test'/(sid+'.npz')
        gf=args.root/'prepared'/sid/'gains.npz';provenance.extend([sha(xf),sha(gf)])
        with np.load(xf,allow_pickle=False) as z:X=z['X'].astype(np.float32)
        with np.load(gf,allow_pickle=False) as z:D=z['D'].copy();J0=float(z['J0'])
        assert X.shape==(D.size,184) and len(X)%18==0
        R=X.reshape(18,len(X)//18,184);ds=R[:,0,120:126];di=R[0,:,136:142]
        np.testing.assert_allclose(R[:,:,120:126],np.broadcast_to(ds[:,None,:],R[:,:,120:126].shape),atol=1e-5,rtol=0)
        old=ds.min(0);loss=np.array([ds[np.arange(18)!=o].min(0)-old for o in range(18)])
        assert (loss>=-1e-6).all()
        removal_per_out=loss.mean(1)
        F=float(removal_per_out.max())
        r=dict(scene=sid,fold=fold,group=meta.get('group'),J0=J0,G1=max(0.,float(D.max())),actions=D.size,
            F_max_mean_gap=F,F_top3_mean_gap=float(np.sort(removal_per_out)[-3:].mean()),
            F_max_horizon_gap=float(loss.max()),F_max_mean_gap_outgoing=int(removal_per_out.argmax()),
            BASE_U_mean=float(meta['BASE_U_mean']),COVERAGE_U_mean=float(meta['COVERAGE_U_mean']),delta_mean=float(meta['delta_mean']),
            delta_std=float(meta['delta_std']))
        assert r['G1']>0 and J0>0
        deltas=[]
        for seed in SEEDS:
            b,c=lookup[sid,seed,'BASE'],lookup[sid,seed,'COVERAGE']
            delta=c['U']-b['U'];r[f'delta_seed_{seed}']=delta;deltas.append(delta)
        assert np.isclose(np.mean(deltas),r['delta_mean'],atol=1e-12,rtol=0)
        for arm in ['BASE','COVERAGE']:
            gaps,adds,nets=[],[],[]
            for seed in SEEDS:
                a=lookup[sid,seed,arm]
                detail=dict(scene=sid,fold=fold,seed=seed,variant=arm,swapped=a['swapped'],
                    action_index=a['action_index'],U=a['U'],score_max=a['score_max'],
                    outgoing_slot=None,incoming_pool_slot=None,D_cached=None,
                    removal_loss_mean=None,incoming_added_mean=None,net_coverage_mean=None)
                if not a['swapped']:
                    selected_details.append(detail);continue
                ix=a['action_index'];o,j=divmod(ix,D.shape[1]);retained=ds[np.arange(18)!=o].min(0)
                new=np.minimum(retained,di[j])
                gaps.append(float(loss[o].mean()));adds.append(float((retained-new).mean()));nets.append(float((old-new).mean()))
                assert a['U']==float(D.astype(np.float32).ravel()[ix])
                detail.update(outgoing_slot=o,incoming_pool_slot=18+j,D_cached=float(D.ravel()[ix]),
                    removal_loss_mean=gaps[-1],incoming_added_mean=adds[-1],net_coverage_mean=nets[-1])
                for t in range(6):
                    detail[f'removal_loss_t{t+1}']=float(loss[o,t])
                    detail[f'incoming_added_t{t+1}']=float(retained[t]-new[t])
                    detail[f'net_coverage_t{t+1}']=float(old[t]-new[t])
                selected_details.append(detail)
            r[arm+'_swap_count']=len(gaps)
            r[arm+'_selected_removal_loss_mean']=float(np.mean(gaps)) if gaps else None
            r[arm+'_selected_incoming_added_mean']=float(np.mean(adds)) if adds else None
            r[arm+'_selected_net_coverage_mean']=float(np.mean(nets)) if nets else None
        records.append(r)
    table(args.out/'scene_fragility.csv',records)
    matching=j0_match(records,args.out,args.J0_ratio_caliper)
    dump(args.out/'matching_summary.json',matching)
    table(args.out/'selected_actions_all100.csv',selected_details)
    nearest_scenes={CASE,*matching['nearest_unmatched_controls']}
    nearest_decisions=[r for r in selected_details if r['scene'] in nearest_scenes]
    assert len(nearest_decisions)==60
    table(args.out/'nearest_J0_selected_actions.csv',nearest_decisions)
    association_rows=[];groups=[];stability=[];regression_rows=[]
    controls=np.array([[r[k] for k in ['J0','G1','actions']] for r in records],float)
    folds=np.array([r['fold'] for r in records]);y=np.array([r['delta_mean'] for r in records])
    for metric in F_METRICS:
        f=np.array([r[metric] for r in records])
        for label,mask,with_fold in [
            ('all100',np.ones(100,dtype=bool),False),
            ('without_case',np.array([r['scene']!=CASE for r in records]),False),
            ('all100_plus_fold',np.ones(100,dtype=bool),True)]:
            v=statistics(f[mask],y[mask],controls[mask],folds[mask],with_fold,hc3=True)
            intervals,failed=bootstrap_stats(f[mask],y[mask],controls[mask],folds[mask],args.draws,args.bootstrap_seed,with_fold)
            for statistic in ['spearman','partial_spearman','rank_beta']:
                lo,hi=intervals[statistic]
                association_rows.append(dict(metric=metric,population=label,n_scenes=int(mask.sum()),
                    statistic=statistic,estimate=v[statistic],ci_low=lo,ci_high=hi,
                    bootstrap_valid=args.draws-failed,bootstrap_failed=failed,
                    controls='rank(J0),rank(G1),rank(actions)'+(',fold fixed effects' if with_fold else '') if statistic!='spearman' else 'none'))
            regression_rows.append(dict(metric=metric,population=label,n_scenes=int(mask.sum()),
                rank_beta=v['rank_beta'],hc3_se=v['rank_beta_hc3_se'],
                hc3_normal_ci_low=v['rank_beta_hc3_normal_ci'][0],hc3_normal_ci_high=v['rank_beta_hc3_normal_ci'][1],
                condition_number=v['condition_number'],F_rank_vif=v['F_rank_vif'],maximum_leverage=v['maximum_leverage']))
        for label,mask in [('all100',np.ones(100,dtype=bool)),('without_case',np.array([r['scene']!=CASE for r in records]))]:
            for seed in SEEDS:
                sy=np.array([r[f'delta_seed_{seed}'] for r in records])
                v=statistics(f[mask],sy[mask],controls[mask])
                stability.append(dict(metric=metric,population=label,check='seed',seed=seed,omitted_fold=None,
                    spearman=v['spearman'],partial_spearman=v['partial_spearman'],rank_beta=v['rank_beta']))
        for fold in range(5):
            mask=folds!=fold;v=statistics(f[mask],y[mask],controls[mask])
            stability.append(dict(metric=metric,population='leave_one_fold_out',check='fold',seed=None,omitted_fold=fold,
                spearman=v['spearman'],partial_spearman=v['partial_spearman'],rank_beta=v['rank_beta']))
        groups.extend(grouped(records,metric,args.out,args.draws,args.bootstrap_seed))
    table(args.out/'association_statistics.csv',association_rows)
    table(args.out/'rank_regression_diagnostics.csv',regression_rows)
    table(args.out/'seed_fold_stability.csv',stability)
    table(args.out/'high_low_fragility.csv',groups)
    primary=[r for r in association_rows if r['metric']==F_METRICS[0]]
    # Conservative operational criterion specified before results; do not pick a successful alternate metric.
    primary_tests=[r for r in primary if r['statistic']=='partial_spearman' and r['population'] in ['all100','without_case']]
    no_zero=all(r['ci_low']*r['ci_high']>0 for r in primary_tests)
    signs=[np.sign(r['estimate']) for r in primary_tests]
    stable_sign=no_zero and len(set(signs))==1
    st=[r for r in stability if r['metric']==F_METRICS[0]]
    seed_direction_counts={label:int(sum(np.sign(r['partial_spearman'])==signs[0] for r in st if r['check']=='seed' and r['population']==label)) for label in ['all100','without_case']}
    fold_direction_count=int(sum(np.sign(r['partial_spearman'])==signs[0] for r in st if r['check']=='fold'))
    criterion=bool(stable_sign and min(seed_direction_counts.values())>=4 and fold_direction_count==5)
    result=dict(matching=matching,primary_F_definition='max_o mean_t[min_distance(S0\\{o},t)-min_distance(S0,t)]',
        primary_statistics=primary,association_stability_pass=criterion,
        seed_direction_counts=seed_direction_counts,fold_direction_count=fold_direction_count,
        criterion='Primary partial Spearman CI excludes0 with same sign in all100 and without-case; >=4/5seeds same sign in both,5/5LOFO same sign',
        mechanism_interpretation='Geometric removal-gap proxy only. Positive or negative association is not proof an agent is unsafe to remove.',
        n_scenes=100,n_seeds=5,bootstrap_draws=args.draws,bootstrap_seed=args.bootstrap_seed,
        no_selector_training=True,no_two_stage_selector_implemented=True)
    dump(args.out/'summary.json',result)
    dump(args.out/'provenance.json',dict(sources=provenance,numpy_version=np.__version__,arguments={k:str(v) if isinstance(v,Path) else v for k,v in vars(args).items()}))
    print(json.dumps(result,indent=2,ensure_ascii=False))


if __name__=='__main__':main()
