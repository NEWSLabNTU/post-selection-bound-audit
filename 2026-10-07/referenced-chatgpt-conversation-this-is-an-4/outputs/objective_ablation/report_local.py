"""CPU post-selection evaluation: native exact grids, paired scene bootstrap."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
import argparse
from pathlib import Path
import sys
from local_support import config,panel,verified_gain,feature_path
import numpy as np
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
sys.path.insert(0,'/root/autodl-tmp/wf_diagnostics_code_v1')
from cross_backbone.common import read,write,write_csv,load_npz,verify_commit,digest,sha
from cross_backbone.features import select
from metrics import scene_metrics,summarize
from losses import tail_recall

def ci(values,draws=5000,seed=20261020):
    x=np.asarray(values).mean(0);rng=np.random.default_rng(seed)
    samples=np.array([x[rng.integers(0,len(x),len(x))].mean() for _ in range(draws)])
    return np.quantile(samples,[.025,.975]).tolist()

def main():
    a=argparse.ArgumentParser();a.add_argument('--plan',default=str(Path(__file__).absolute().parent/'plan.local.json'));args=a.parse_args();plan=read(args.plan)
    root=Path(plan['run_root']);c=config(plan['formal_config']);p=panel(c)
    for model in ('SF','WF'):assert read(root/('progress_'+model+'.json'))['status']=='complete'
    all_rows=[];train_rows=[];summary=[];fold_rows=[];seed_rows=[];metric_rows=[];train_tail_rows=[]
    gains={name:{sid:verified_gain(c,name,sid) for sid in p['scene_order']} for name in ('SF','WF')}
    u_arrays={}
    for name in ('SF','WF'):
        lock=read(root/('lock_'+name+'.json'));assert lock['GPU_used'] is False
        for kind in plan['losses']:
            rows=[];calibration=[];train_stats=[]
            for seed in plan['seeds']:
                for fold in range(5):
                    path=root/'training'/kind/name/str(seed)/str(fold);cc=digest([lock['contract'],kind,name,seed,fold])
                    verify_commit(path/'complete.json',cc);record=read(path/'complete.json')
                    for sid,h in record['train_gain_files'].items():assert sha(Path(c['run_root'])/'gains'/name/(sid+'.npz'))==h
                    for key,h in record['feature_files'].items():
                        part,sid=key.split('/',1)
                        assert sha(feature_path(name,fold,part,sid))==h
                    choice=read(path/'decisions.json');assert choice['heldout_gain_read_for_selection'] is False
                    selected={r['scene_id']:r for r in choice['rows']}
                    for part,key in [('train','outer_train'),('test','outer_test')]:
                        for sid in p['splits'][str(fold)][key]:
                            g=gains[name][sid];d=g['D'].ravel();score=load_npz(path/'scores'/part/(sid+'.npz'))['scores']
                            ix,subset=select(score,p['native_N'][name][sid],c['K'][name])
                            if part=='test':assert ix==selected[sid]['action_index'] and list(subset)==selected[sid]['selected_ranks']
                            u=0. if ix is None else float(d[ix]);j0=float(g['J0'])
                            r=dict(model=name,loss=kind,seed=seed,fold=fold,part=part,scene_id=sid,J0=j0,selected_ADE=j0-u,U=u,
                                E=0. if ix is None else u-float(d.mean()),G1=float(g['G1']),action_index=ix,
                                beneficial=u>1e-5,neutral=abs(u)<=1e-5,worsened=u<-1e-5,
                                catastrophic_0p1=u<-.1,catastrophic_0p5=u<-.5,swapped=ix is not None,
                                **{k:v for k,v in scene_metrics(score,d).items() if k in ('AUC','pairwise_accuracy','NDCG10pct','oracle_percentile_rank_lower_is_better','spearman')})
                            for t in (.1,.5):
                                tail=tail_recall(score,d,t);r['tail_count_'+str(t)]=tail['count'];r['tail_suppressed_'+str(t)]=tail['suppressed'];r['tail_recall_'+str(t)]=tail['recall']
                            if part=='test':rows.append(r);all_rows.append(r)
                            else:train_rows.append(r);train_stats.append(r)
            assert len(rows)==300 and len({r['scene_id'] for r in rows})==100
            uu=np.array([[next(r['U'] for r in rows if r['seed']==seed and r['scene_id']==sid) for sid in p['scene_order']] for seed in plan['seeds']])
            u_arrays[(name,kind)]=uu;scene_mean=uu.mean(0);means=uu.mean(1)
            foldmeans=[]
            for fold in range(5):
                fr=[r for r in rows if r['fold']==fold];mean=float(np.mean([r['U'] for r in fr]));foldmeans.append(mean)
                fold_rows.append(dict(model=name,loss=kind,fold=fold,observations=60,unique_scenes=20,mean_U=mean,
                    catastrophic_rate_0p1=float(np.mean([r['catastrophic_0p1'] for r in fr])),
                    catastrophic_rate_0p5=float(np.mean([r['catastrophic_0p5'] for r in fr]))))
            for seed,values in zip(plan['seeds'],uu):
                seed_rows.append(dict(model=name,loss=kind,seed=seed,mean_U=float(values.mean()),
                    worst5pct_U=float(np.sort(values)[:5].mean()),worst10pct_U=float(np.sort(values)[:10].mean()),
                    catastrophic_rate_0p1=float((values<-.1).mean()),catastrophic_rate_0p5=float((values<-.5).mean())))
            for part,rr in [('train',train_stats),('test',rows)]:
                mr=dict(model=name,loss=kind,part=part,**summarize([{**r,'selected_U':r['U'],
                    'accuracy':None,'active_AUC':None,'active_accuracy':None,'majority_accuracy':None,'TPR':None,'TNR':None,
                    'predicted_positive_rate':None,'selected_harmful':r['worsened'],'selected_beneficial':r['beneficial'],
                    'selected_large_negative':r['catastrophic_0p1'],'beneficial_rate':None} for r in rr]))
                metric_rows.append(mr)
                for t in (.1,.5):
                    count=sum(r['tail_count_'+str(t)] for r in rr);supp=sum(r['tail_suppressed_'+str(t)] for r in rr)
                    valid=[r['tail_recall_'+str(t)] for r in rr if r['tail_recall_'+str(t)] is not None]
                    train_tail_rows.append(dict(model=name,loss=kind,part=part,threshold_m=t,catastrophic_actions=count,
                        suppressed=supp,action_weighted_recall=supp/count if count else None,
                        scene_equal_defined_recall=float(np.mean(valid)) if valid else None,defined_scene_observations=len(valid)))
            j0=float(np.mean([r['J0'] for r in rows]));g1=float(np.mean([r['G1'] for r in rows]));u=float(scene_mean.mean())
            oracle=[r['oracle_percentile_rank_lower_is_better'] for r in rows if r['oracle_percentile_rank_lower_is_better'] is not None]
            worst_sid=p['scene_order'][int(scene_mean.argmin())]
            r=dict(model=name,loss=kind,K=c['K'][name],unique_scenes=100,OOF_decisions=300,baseline_ADE=j0,selected_ADE=j0-u,
                mean_U=u,mean_E=float(np.mean([r['E'] for r in rows])),relative_improvement_pct=100*u/j0,
                beneficial_ratio=float(np.mean([r['beneficial'] for r in rows])),neutral_ratio=float(np.mean([r['neutral'] for r in rows])),
                worsened_ratio=float(np.mean([r['worsened'] for r in rows])),swap_ratio=float(np.mean([r['swapped'] for r in rows])),
                catastrophic_selection_rate_0p1=float(np.mean([r['catastrophic_0p1'] for r in rows])),
                catastrophic_selection_rate_0p5=float(np.mean([r['catastrophic_0p5'] for r in rows])),
                mean_G1=g1,oracle_capture_pct=100*u/g1 if g1>0 else None,
                oracle_percentile_rank_mean=float(np.mean(oracle)) if oracle else None,
                worst5pct_seed_averaged_scene_U=float(np.sort(scene_mean)[:5].mean()),
                worst10pct_seed_averaged_scene_U=float(np.sort(scene_mean)[:10].mean()),worst_scene=worst_sid,worst_scene_U=float(scene_mean.min()),
                U_without_worst_scene=float(np.delete(scene_mean,int(scene_mean.argmin())).mean()),
                U_seed_std=float(np.std(means,ddof=1)),seed_mean_U=means.tolist(),fold_mean_U=foldmeans,
                positive_seeds=int((means>0).sum()),positive_folds=sum(x>0 for x in foldmeans),
                conditional_U_CI95=ci(uu,plan['bootstrap']['draws'],plan['bootstrap']['seed']))
            summary.append(r)
            print(name,kind,'EVAL_DONE',u,flush=True)
    for r in summary:
        delta=u_arrays[(r['model'],r['loss'])]-u_arrays[(r['model'],'baseline')]
        r['delta_U_vs_baseline']=float(delta.mean());r['paired_delta_U_CI95']=ci(delta)
    base=read(Path(c['run_root'])/'tables/summary.json')['models']
    for name in ('SF','WF'):
        r=next(r for r in summary if r['model']==name and r['loss']=='baseline')
        assert abs(r['mean_U']-base[name]['mean_U'])<1e-12
    init={}
    for name in ('SF','WF'):
        for seed in plan['seeds']:
            for fold in range(5):
                vals=[read(root/'training'/kind/name/str(seed)/str(fold)/'complete.json')['initialization'] for kind in plan['losses']]
                assert len(set(vals))==1
    comparisons=[]
    for kind in plan['losses'][1:]:
        sf=next(r for r in summary if r['model']=='SF' and r['loss']==kind);wf=next(r for r in summary if r['model']=='WF' and r['loss']==kind)
        comparisons.append(dict(loss=kind,WF_delta_U=wf['delta_U_vs_baseline'],SF_delta_U=sf['delta_U_vs_baseline'],
            descriptive_screen=(wf['mean_U']>0 and wf['delta_U_vs_baseline']>0 and sf['delta_U_vs_baseline']>=-.001),
            conditional_paired_CI_screen=(wf['paired_delta_U_CI95'][0]>0 and sf['paired_delta_U_CI95'][0]>=-.001),
            SF_noninferiority_margin_m=.001))
    tables=root/'tables';write_csv(tables/'main.csv',summary);write_csv(tables/'per_seed.csv',seed_rows);write_csv(tables/'per_fold.csv',fold_rows)
    write_csv(tables/'per_scene.csv',all_rows);write_csv(tables/'train_per_scene.csv',train_rows)
    write_csv(tables/'train_test_metrics.csv',metric_rows);write_csv(tables/'catastrophic_action_recall.csv',train_tail_rows)
    write_csv(tables/'cross_backbone_comparison.csv',comparisons)
    probe_results={}
    for name in ('SF','WF'):
        probe_results[name]=read(root/'probe'/name/'curve.json')
        out=root/'probe'/name;lock=read(root/('lock_'+name+'.json'));verify_commit(out/'complete.json',digest([lock['contract'],'upper_bound_probe',name]))
    write(tables/'summary.json',dict(plan=plan,models=summary,comparison=comparisons,probe=probe_results,
        baseline_OOF_decisions_and_utilities_reproduced_exact=True,original_parameters_bitwise_equal=False,execution_platform='Windows_CPU',all120_main_models_freshly_trained=True,all_initializations_matched=True,no_test_tuning=True,
        no_native_forward_performed=True,GPU_used=False,formal_contract=p['contract'],
        uncertainty='5000 scene bootstraps after seed averaging; paired loss delta on same scenes, conditional on fitted OOF models. Exploratory Val100 and multiple objectives, not independent validation or architecture identification.'))
    print('ALL_REPORTS_COMPLETE',flush=True)

if __name__=='__main__':main()
