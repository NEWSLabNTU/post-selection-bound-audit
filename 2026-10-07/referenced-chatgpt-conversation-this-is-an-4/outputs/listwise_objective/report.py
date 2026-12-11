from engine import *
from scipy.stats import rankdata
import csv
def csvwrite(q,rows):
    q=Path(q);q.parent.mkdir(parents=True,exist_ok=True)
    with q.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ci(values):
    x=np.asarray(values,float);rng=np.random.default_rng(20261020)
    return np.quantile(x[rng.integers(0,len(x),(5000,len(x)))].mean(1),[.025,.975]).tolist()
def avg(values):return None if not values else float(np.mean(values))
def main():
    plan=read(ROOT/'plan.json');p=read(INPUT/'panel.json');choices=read(RESULT/'selected_steps.json')
    for w in range(3):assert read(RESULT/('refit_progress_'+str(w)+'.json'))['status']=='complete'
    rows=[];summary=[];arrays={};oraclearrays={};seedrows=[];foldrows=[];ext=[]
    for objective in plan['objectives']:
        for name in plan['models']:
            rr=[];train_diag=[]
            for f in range(5):
                for seed in plan['seeds']:
                    out=RESULT/'refit'/objective/name/str(f)/'all'/str(seed);rec=verify(out/'complete.json');assert rec['no_outer_test_gain_access'] and rec['experiment_contract']==contract()
                    dr=read(out/'decisions.json');assert not dr['outer_test_gain_access']
                    train_diag+=read(out/'train_diagnostics.json')
                    for z in dr['rows']:
                        sid=z['scene_id'];g=gain(name,sid);d=g['D'].ravel();score=npz(out/str(z['step'])/'scores'/(sid+'.npz'))['scores'];ix,ss=subset(score,p['native_N'][name][sid],plan['K'][name]);assert ix==z['action_index'] and ss==z['subset']
                        u=0. if ix is None else float(d[ix]);g1=float(g['G1']);oracle=None
                        if len(d) and g1>plan['epsilon_m']:
                            oracle=float(100*(rankdata(-score)[d>=d.max()-plan['epsilon_m']].mean()-1)/(len(d)-1)) if len(d)>1 else 0.
                        y=d>plan['epsilon_m'];npos=int(y.sum());nneg=len(y)-npos
                        auc=float((rankdata(score)[y].sum()-npos*(npos+1)/2)/(npos*nneg)) if npos and nneg else None
                        rng=np.random.default_rng(20261020+p['scene_order'].index(sid));ia=rng.integers(0,len(d),1000) if len(d) else np.array([],int);ib=rng.integers(0,len(d),1000) if len(d) else np.array([],int)
                        dg=d[ia]-d[ib];keep=np.abs(dg)>plan['epsilon_m'];sd=score[ia]-score[ib]
                        pairacc=float(((np.sign(sd[keep])==np.sign(dg[keep])).astype(float)+.5*(sd[keep]==0)).mean()) if keep.any() else None
                        r=dict(objective=objective,model=name,fold=f,seed=seed,scene_id=sid,step=z['step'],U=u,J0=float(g['J0']),selected_ADE=float(g['J0'])-u,G1=g1,
                            E=0. if ix is None else u-float(d.mean()),top1_regret=g1-u,oracle_percentile=oracle,beneficial=u>plan['epsilon_m'],neutral=abs(u)<=plan['epsilon_m'],worsened=u<-plan['epsilon_m'],
                            catastrophic_0p1=u<-.1,catastrophic_0p5=u<-.5,noop=ix is None,no_beneficial_swap=g1<=plan['epsilon_m'],
                            catastrophic_recall_0p1=avg((score[d<-.1]<=0).tolist()),catastrophic_recall_0p5=avg((score[d<-.5]<=0).tolist()),AUC=auc,classification_accuracy=avg(((score>0)==y).tolist()),pairwise_accuracy=pairacc)
                        rows.append(r);rr.append(r)
            assert len(rr)==300
            uv=np.array([np.mean([r['U'] for r in rr if r['scene_id']==sid]) for sid in p['scene_order']]);arrays[objective,name]=uv
            ov={sid:avg([r['oracle_percentile'] for r in rr if r['scene_id']==sid and r['oracle_percentile'] is not None]) for sid in p['scene_order']};oraclearrays[objective,name]=ov
            sm=[];fm=[]
            for seed in plan['seeds']:
                value=avg([r['U'] for r in rr if r['seed']==seed]);sm.append(value);seedrows.append(dict(objective=objective,model=name,seed=seed,U=value))
            for f in range(5):
                value=avg([r['U'] for r in rr if r['fold']==f]);fm.append(value);foldrows.append(dict(objective=objective,model=name,fold=f,U=value))
            j0=avg([r['J0'] for r in rr]);gg=avg([r['G1'] for r in rr]);no=[r for r in rr if r['no_beneficial_swap']];yes=[r for r in rr if not r['no_beneficial_swap']]
            summary.append(dict(objective=objective,model=name,mean_U=float(uv.mean()),U_CI95=ci(uv),seed_std=float(np.std(sm,ddof=1)),seed_U=sm,fold_U=fm,positive_seeds=sum(v>0 for v in sm),positive_folds=sum(v>0 for v in fm),
                baseline_ADE=j0,selected_ADE=j0-float(uv.mean()),relative_improvement_pct=100*float(uv.mean())/j0,mean_E=avg([r['E'] for r in rr]),G1=gg,capture_pct=100*float(uv.mean())/gg,
                top1_regret=avg([r['top1_regret'] for r in rr]),oracle_percentile=avg([v for v in ov.values() if v is not None]),oracle_CI95=ci([v for v in ov.values() if v is not None]),
                worst5pct_U=float(np.sort(uv)[:5].mean()),worst10pct_U=float(np.sort(uv)[:10].mean()),trimmed5pct_U=float(np.sort(uv)[5:-5].mean()),
                beneficial_ratio=avg([r['beneficial'] for r in rr]),neutral_ratio=avg([r['neutral'] for r in rr]),worsened_ratio=avg([r['worsened'] for r in rr]),
                catastrophic_rate_0p1=avg([r['catastrophic_0p1'] for r in rr]),catastrophic_rate_0p5=avg([r['catastrophic_0p5'] for r in rr]),
                catastrophic_recall_0p1=avg([r['catastrophic_recall_0p1'] for r in rr if r['catastrophic_recall_0p1'] is not None]),catastrophic_recall_0p5=avg([r['catastrophic_recall_0p5'] for r in rr if r['catastrophic_recall_0p5'] is not None]),
                noop_frequency=avg([r['noop'] for r in rr]),correct_noop_when_no_beneficial=avg([r['noop'] for r in no]),missed_noop_when_beneficial=avg([r['noop'] for r in yes]),
                diagnostic_AUC=avg([r['AUC'] for r in rr if r['AUC'] is not None]),diagnostic_pairwise_accuracy=avg([r['pairwise_accuracy'] for r in rr if r['pairwise_accuracy'] is not None]),
                train_U=avg([r['U'] for r in train_diag]),train_oracle_percentile=avg([r['oracle_percentile'] for r in train_diag if r['oracle_percentile'] is not None]),train_top1_regret=avg([r['top1_regret'] for r in train_diag])))
            if name=='WF':
                sid='aefc75dc572356d4__0';ex=avg([r['U'] for r in rr if r['scene_id']==sid]);other=avg([r['U'] for r in rr if r['scene_id']!=sid])
                ext.append(dict(objective=objective,all100_U=float(uv.mean()),extreme_scene_U=ex,other99_U=other,extreme_scene_removed_from_main=False))
    paired=[]
    for name in plan['models']:
        for treatment,control in [('B','A'),('C','A'),('C','B')]:
            delta=arrays[treatment,name]-arrays[control,name];oc=[oraclearrays[treatment,name][sid]-oraclearrays[control,name][sid] for sid in p['scene_order'] if oraclearrays[treatment,name][sid] is not None]
            noext=np.array([delta[i] for i,sid in enumerate(p['scene_order']) if sid!='aefc75dc572356d4__0'])
            paired.append(dict(model=name,treatment=treatment,control=control,delta_U=float(delta.mean()),paired_CI95=ci(delta),median_scene_delta=float(np.median(delta)),improved_scenes=int((delta>1e-5).sum()),neutral_scenes=int((abs(delta)<=1e-5).sum()),worsened_scenes=int((delta<-1e-5).sum()),
                oracle_delta=avg(oc),oracle_delta_CI95=ci(oc),other99_delta=float(noext.mean()),other99_delta_CI95=ci(noext)))
    verdict=[]
    for objective in ['B','C']:
        sf=next(x for x in paired if x['model']=='SF' and x['treatment']==objective and x['control']=='A')
        wf=next(x for x in summary if x['model']=='WF' and x['objective']==objective);a=next(x for x in summary if x['model']=='WF' and x['objective']=='A')
        wx=next(x for x in paired if x['model']=='WF' and x['treatment']==objective and x['control']=='A')
        tests=dict(SF_noninferiority=sf['paired_CI95'][0]>-plan['SF_noninferiority_margin_m'],WF_positive_mean_CI=wf['U_CI95'][0]>0,WF_positive_seeds=wf['positive_seeds']==3,
            WF_positive_folds=wf['positive_folds']>=4,WF_other99_improve=wx['other99_delta']>0,WF_oracle_better_than_random=wf['oracle_CI95'][1]<50,
            WF_catastrophic_tail_not_worse=wf['catastrophic_rate_0p5']<=a['catastrophic_rate_0p5'] and wf['worst5pct_U']>=a['worst5pct_U'])
        verdict.append(dict(objective=objective,passed=all(tests.values()),criteria=tests))
    csvwrite(RESULT/'tables/per_scene.csv',rows);csvwrite(RESULT/'tables/main.csv',summary);csvwrite(RESULT/'tables/paired.csv',paired);csvwrite(RESULT/'tables/per_seed.csv',seedrows);csvwrite(RESULT/'tables/per_fold.csv',foldrows);csvwrite(RESULT/'tables/WF_extreme_sensitivity.csv',ext)
    write(RESULT/'tables/summary.json',dict(models=summary,paired=paired,WF_extreme=ext,predeclared_verdict=verdict,choices=choices,plan=plan,runtime=read(ROOT/'execution.json'),old_CPU_results_not_mixed=True))
    print('OOF_REPORT_COMPLETE',flush=True)
if __name__=='__main__':main()
