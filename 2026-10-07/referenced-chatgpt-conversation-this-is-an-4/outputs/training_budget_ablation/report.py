"""Evaluate all saved train/OOF decisions only after 30 trajectories finish."""
from bootstrap import *
import numpy as np
from scipy.stats import rankdata

def oracle_percentile(s,d):
    if not len(d) or d.max()<=1e-5:return None
    ranks=rankdata(-s,method='average')[d>=d.max()-1e-5].mean()
    return float(100*(ranks-1)/(len(s)-1)) if len(s)>1 else 0.

def interval(x,draws=5000,seed=20261020):
    x=np.asarray(x);rng=np.random.default_rng(seed)
    sampled=x[rng.integers(0,len(x),(draws,len(x)))].mean(1)
    return np.quantile(sampled,[.025,.975]).tolist()

def core_metrics(rows):
    values=[x['oracle_percentile'] for x in rows if x['oracle_percentile'] is not None]
    out=dict(oracle_percentile=float(np.mean(values)) if values else None,
        beneficial_ratio=float(np.mean([x['beneficial'] for x in rows])),swap_ratio=float(np.mean([x['swapped'] for x in rows])))
    for key in ('0p1','0p5'):
        count=sum(x['cat_count_'+key] for x in rows);supp=sum(x['cat_suppressed_'+key] for x in rows)
        out['cat_action_recall_'+key]=supp/count if count else None
        out['cat_selection_rate_'+key]=float(np.mean([x['catastrophic_selection_'+key] for x in rows]))
    return out

def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);c=config(plan['formal_config']);p=panel(c)
    locks={}
    for worker in range(3):
        assert read(root/('progress_worker_'+str(worker)+'.json'))['status']=='complete'
        locks[worker]=read(root/('worker_'+str(worker)+'_lock.json'))
        for path,h in locks[worker]['source'].items():assert sha(path)==h
    gains={name:{sid:verified_gain(c,name,sid) for sid in p['scene_order']} for name in plan['models']}
    rows=[];curves=[];seed_rows=[];fold_rows=[];scene_rows=[];extreme_rows=[];arrays={}
    for name in plan['models']:
        for worker,seed in enumerate(plan['seeds']):
            lock=locks[worker]
            for fold in range(5):
                trajectory=root/'trajectories'/name/str(seed)/str(fold);cc=digest([lock['contract'],name,seed,fold])
                verify_commit(trajectory/'complete.json',cc)
                for step in plan['checkpoints']:
                    cp=trajectory/'checkpoints'/str(step);rec=verify_commit(cp/'complete.json',digest([cc,step]))
                    assert set(rec['train_gain_files'])==set(p['splits'][str(fold)]['outer_train'])
                    for sid,h in rec['train_gain_files'].items():assert sha(Path(c['run_root'])/'gains'/name/(sid+'.npz'))==h
                    for key,h in rec['feature_files'].items():
                        part,sid=key.split('/',1);assert sha(feature_path(name,fold,part,sid))==h
                    choice=read(cp/'decisions.json');assert not choice['heldout_labels_read'] and not choice['checkpoint_selected_by_OOF']
                    for row in choice['rows']:
                        sid=row['scene_id'];part=row['part'];score=load_npz(cp/'scores'/part/(sid+'.npz'))['scores'];g=gains[name][sid];d=g['D'].ravel()
                        ix,subset=select(score,p['native_N'][name][sid],c['K'][name])
                        assert ix==row['action_index'] and list(subset)==row['selected_ranks']
                        u=0. if ix is None else float(d[ix]);j=float(g['J0'])
                        x=dict(model=name,seed=seed,fold=fold,step=step,part=part,scene_id=sid,K=c['K'][name],actions=len(d),
                            J0=j,U=u,selected_ADE=j-u,E=0. if ix is None else u-float(d.mean()),G1=float(g['G1']),
                            oracle_percentile=oracle_percentile(score,d),beneficial=u>1e-5,neutral=abs(u)<=1e-5,worsened=u<-1e-5,
                            catastrophic_selection_0p1=u<-.1,catastrophic_selection_0p5=u<-.5,swapped=ix is not None,
                            action_index=ix,max_score=row['max_score'])
                        for threshold,key in [(.1,'0p1'),(.5,'0p5')]:
                            mask=d<-threshold;count=int(mask.sum());supp=int((score[mask]<=0).sum())
                            x['cat_count_'+key]=count;x['cat_suppressed_'+key]=supp;x['cat_recall_'+key]=supp/count if count else None
                        rows.append(x)
                        if name=='WF' and sid=='aefc75dc572356d4__0':extreme_rows.append(x)
        print('MODEL_DECISIONS_EVALUATED',name,flush=True)
    for name in plan['models']:
        for part,n in [('train',1200),('test',300)]:
            for step in plan['checkpoints']:
                rr=[x for x in rows if x['model']==name and x['part']==part and x['step']==step];assert len(rr)==n
                uv=[]
                for sid in p['scene_order']:
                    sr=[x for x in rr if x['scene_id']==sid];assert len(sr)==(12 if part=='train' else 3)
                    u=float(np.mean([x['U'] for x in sr]));uv.append(u)
                    scene_rows.append(dict(model=name,part=part,step=step,scene_id=sid,versions=len(sr),U=u,J0=sr[0]['J0'],
                        beneficial_ratio=float(np.mean([x['beneficial'] for x in sr])),
                        oracle_percentile=float(np.mean([x['oracle_percentile'] for x in sr])) if sr[0]['oracle_percentile'] is not None else None))
                arrays[(name,part,step)]=np.asarray(uv)
                ms=[]
                for seed in plan['seeds']:
                    ss=[x for x in rr if x['seed']==seed];values=np.asarray([np.mean([x['U'] for x in ss if x['scene_id']==sid]) for sid in p['scene_order']])
                    mu=float(values.mean());ms.append(mu)
                    seed_rows.append(dict(model=name,part=part,step=step,seed=seed,mean_U=mu,
                        worst5pct_U=float(np.sort(values)[:5].mean()),worst10pct_U=float(np.sort(values)[:10].mean()),
                        **core_metrics(ss)))
                fms=[]
                for fold in range(5):
                    ss=[x for x in rr if x['fold']==fold];mu=float(np.mean([x['U'] for x in ss]));fms.append(mu)
                    ids=sorted({x['scene_id'] for x in ss});values=np.array([np.mean([x['U'] for x in ss if x['scene_id']==sid]) for sid in ids])
                    fold_rows.append(dict(model=name,part=part,step=step,fold=fold,mean_U=mu,
                        observations=len(ss),unique_scenes=len(ids),worst5pct_U=float(np.sort(values)[:max(1,int(np.ceil(len(ids)*.05)))].mean()),
                        worst10pct_U=float(np.sort(values)[:max(1,int(np.ceil(len(ids)*.1)))].mean()),**core_metrics(ss)))
                j=float(np.mean([x['J0'] for x in rr]));u=float(np.mean(uv));oracles=[x['oracle_percentile'] for x in rr if x['oracle_percentile'] is not None]
                out=dict(model=name,part=part,step=step,K=c['K'][name],unique_scenes=100,observations=n,mean_U=u,
                    relative_ADE_improvement_pct=100*u/j,baseline_ADE=j,selected_ADE=j-u,
                    oracle_percentile=float(np.mean(oracles)) if oracles else None,beneficial_ratio=float(np.mean([x['beneficial'] for x in rr])),
                    neutral_ratio=float(np.mean([x['neutral'] for x in rr])),worsened_ratio=float(np.mean([x['worsened'] for x in rr])),
                    swap_ratio=float(np.mean([x['swapped'] for x in rr])),mean_E=float(np.mean([x['E'] for x in rr])),mean_G1=float(np.mean([x['G1'] for x in rr])),
                    worst5pct_U=float(np.sort(uv)[:5].mean()),worst10pct_U=float(np.sort(uv)[:10].mean()),
                    U_CI95=interval(uv),seed_std=float(np.std(ms,ddof=1)),seed_mean_U=ms,fold_mean_U=fms,
                    positive_seeds=int(sum(v>0 for v in ms)),positive_folds=int(sum(v>0 for v in fms)),
                    worst_scene=p['scene_order'][int(np.argmin(uv))],worst_scene_U=float(min(uv)),
                    U_without_worst_scene=float(np.delete(uv,int(np.argmin(uv))).mean()))
                for key in ('0p1','0p5'):
                    count=sum(x['cat_count_'+key] for x in rr);sup=sum(x['cat_suppressed_'+key] for x in rr)
                    values=[x['cat_recall_'+key] for x in rr if x['cat_recall_'+key] is not None]
                    out['cat_action_recall_'+key]=sup/count if count else None
                    out['cat_scene_equal_recall_'+key]=float(np.mean(values)) if values else None
                    out['cat_action_count_'+key]=count;out['cat_action_suppressed_'+key]=sup
                    out['cat_selection_rate_'+key]=float(np.mean([x['catastrophic_selection_'+key] for x in rr]))
                curves.append(out)
    contrasts=[];gaps=[]
    for name in plan['models']:
        for part in ('train','test'):
            for before,after in plan['diagnostic_contrasts']:
                delta=arrays[name,part,after]-arrays[name,part,before]
                contrasts.append(dict(model=name,part=part,before=before,after=after,delta_U=float(delta.mean()),paired_delta_CI95=interval(delta)))
        for step in plan['checkpoints']:
            gap=arrays[name,'train',step]-arrays[name,'test',step]
            gaps.append(dict(model=name,step=step,train_minus_OOF_U=float(gap.mean()),CI95=interval(gap)))
    # Reproduce the complete preceding baseline table and its scene decisions.
    baseline=read(Path(plan['reference_run'])/'tables/summary.json')
    for name in plan['models']:
        old=next(x for x in baseline['models'] if x['model']==name and x['loss']=='baseline')
        current=next(x for x in curves if x['model']==name and x['part']=='test' and x['step']==100)
        assert abs(current['mean_U']-old['mean_U'])<1e-12
    tables=root/'tables';write_csv(tables/'learning_curves.csv',curves);write_csv(tables/'per_scene_version.csv',rows)
    write_csv(tables/'per_scene_averaged.csv',scene_rows);write_csv(tables/'per_seed.csv',seed_rows);write_csv(tables/'per_fold.csv',fold_rows)
    write_csv(tables/'contrasts.csv',contrasts);write_csv(tables/'train_OOF_gap.csv',gaps);write_csv(tables/'WF_extreme_scene.csv',extreme_rows)
    write(tables/'summary.json',dict(plan=plan,curves=curves,contrasts=contrasts,train_OOF_gap=gaps,
        baseline100_U_exact=True,OOF_checkpoint_selection_performed=False,selected_final_model=None,
        predetermined_last_checkpoint=1000,GPU_used=False,trajectories=30,checkpoints=150,
        uncertainty='5000 matched scene bootstraps conditional on fitted models. Train scenes averaged over 4 in-sample folds x 3 seeds; OOF over 3 test seeds. Previously developed Val100; descriptive diagnosis, no best-checkpoint selection.'))
    print('ALL_LEARNING_CURVE_REPORTS_COMPLETE',flush=True)

if __name__=='__main__':main()
