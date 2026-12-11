"""Read outer-test gains once after all stopping decisions and refits are sealed."""
from bootstrap import *
from cross_backbone.features import select
from scipy.stats import rankdata
import numpy as np
from cross_backbone.common import write_csv
def ci(x):
    x=np.array(x);rng=np.random.default_rng(20261020);return np.quantile(x[rng.integers(0,len(x),(5000,len(x)))].mean(1),[.025,.975]).tolist()
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');c=config(plan['formal_config']);choice=read(root/'selected_steps.json')
    for w in range(3):assert read(root/('refit_progress_'+str(w)+'.json'))['status']=='complete'
    rows=[];summary=[];arrays={};folds=[];seeds=[]
    for name in plan['models']:
        for variant in ['fixed100','fixed1000','inner_stopped']:
            rr=[]
            for f in range(5):
                for seed in plan['seeds']:
                    out=root/'outer_refit'/name/str(f)/str(seed);cc=digest([plan,choice,name,f,seed]);verify_commit(out/'complete.json',cc)
                    decisions=read(out/variant/'decisions.json');assert not decisions['outer_test_labels_read']
                    for r in decisions['rows']:
                        sid=r['scene_id'];g=verified_gain(c,name,sid);d=g['D'].ravel();score=load_npz(out/variant/'scores'/(sid+'.npz'))['scores']
                        ix,subset=select(score,p['native_N'][name][sid],plan['native_K'][name]);assert ix==r['action_index'] and list(subset)==r['subset']
                        u=0. if ix is None else float(d[ix]);oracle=None
                        if len(d) and d.max()>1e-5:oracle=float(100*(rankdata(-score)[d>=d.max()-1e-5].mean()-1)/(len(d)-1)) if len(d)>1 else 0.
                        z=dict(model=name,variant=variant,fold=f,seed=seed,scene_id=sid,updates=decisions['selected_updates'],U=u,J0=float(g['J0']),
                            selected_ADE=float(g['J0'])-u,E=0. if ix is None else u-float(d.mean()),G1=float(g['G1']),
                            oracle_percentile=oracle,beneficial=u>1e-5,neutral=abs(u)<=1e-5,worsened=u<-1e-5,swapped=ix is not None,
                            catastrophic_0p1=u<-.1,catastrophic_0p5=u<-.5)
                        rows.append(z);rr.append(z)
            assert len(rr)==300
            uv=np.array([np.mean([r['U'] for r in rr if r['scene_id']==sid]) for sid in p['scene_order']]);arrays[name,variant]=uv
            sm=[];fm=[]
            for seed in plan['seeds']:
                z=[r['U'] for r in rr if r['seed']==seed];m=float(np.mean(z));sm.append(m);seeds.append(dict(model=name,variant=variant,seed=seed,U=m))
            for f in range(5):
                z=[r['U'] for r in rr if r['fold']==f];m=float(np.mean(z));fm.append(m);folds.append(dict(model=name,variant=variant,fold=f,U=m))
            j=float(np.mean([r['J0'] for r in rr]));gg=float(np.mean([r['G1'] for r in rr]));oracle=[r['oracle_percentile'] for r in rr if r['oracle_percentile'] is not None]
            summary.append(dict(model=name,variant=variant,mean_U=float(uv.mean()),U_CI95=ci(uv),relative_improvement_pct=100*float(uv.mean())/j,
                baseline_ADE=j,selected_ADE=j-float(uv.mean()),mean_E=float(np.mean([r['E'] for r in rr])),mean_G1=gg,oracle_capture_pct=100*float(uv.mean())/gg,
                oracle_percentile=float(np.mean(oracle)),beneficial_ratio=float(np.mean([r['beneficial'] for r in rr])),
                neutral_ratio=float(np.mean([r['neutral'] for r in rr])),worsened_ratio=float(np.mean([r['worsened'] for r in rr])),swap_ratio=float(np.mean([r['swapped'] for r in rr])),
                catastrophic_rate_0p1=float(np.mean([r['catastrophic_0p1'] for r in rr])),catastrophic_rate_0p5=float(np.mean([r['catastrophic_0p5'] for r in rr])),
                worst5pct_U=float(np.sort(uv)[:5].mean()),worst10pct_U=float(np.sort(uv)[:10].mean()),trimmed5pct_mean_U=float(np.sort(uv)[5:-5].mean()),
                seed_mean_U=sm,seed_std=float(np.std(sm,ddof=1)),fold_mean_U=fm,positive_seeds=sum(x>0 for x in sm),positive_folds=sum(x>0 for x in fm)))
    comparison=[]
    for name in plan['models']:
        for control in ['fixed100','fixed1000']:
            delta=arrays[name,'inner_stopped']-arrays[name,control]
            comparison.append(dict(model=name,control=control,delta_U=float(delta.mean()),paired_CI95=ci(delta),median_scene_delta=float(np.median(delta)),
                improved_scenes=int((delta>1e-5).sum()),unchanged_scenes=int((abs(delta)<=1e-5).sum()),worsened_scenes=int((delta<-1e-5).sum())))
    write_csv(root/'tables/main.csv',summary);write_csv(root/'tables/paired_comparison.csv',comparison);write_csv(root/'tables/per_scene.csv',rows)
    write_csv(root/'tables/per_seed.csv',seeds);write_csv(root/'tables/per_fold.csv',folds)
    write(root/'tables/summary.json',dict(models=summary,paired_comparisons=comparison,choices=choice,plan=plan,
        original_cache_controls_not_mixed=True,outer_test_evaluated_only_after_selection_and_refit=True))
    print('STRICT_NESTED_OUTER_REPORT_COMPLETE',summary,flush=True)
if __name__=='__main__':main()
