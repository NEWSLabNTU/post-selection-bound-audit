import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import sys,json,csv,hashlib
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from val_r2_three_seed_v1 import workflow as w
from val_r2_three_seed_v1.common import checked,load,sha,save
from val_r2_three_seed_v1.statistics import top_actions,spearman,cluster_mean
from val_r2_three_seed_v1._engine.common import write_csv

root=HERE/'received/val_r2_seed20261003_early_v1'
completion=checked(load(root/'completion.json'))
for name,fingerprint in completion['files'].items():
    assert sha(root/name)==fingerprint,name
c=checked(load(root/'provenance/contract_original.json'))
panel=checked(load(root/'panel/panel.json'))
assert sha(root/'panel/panel.json')==c['panel_sha256']
for name,fingerprint in c['code_sha256'].items():
    assert sha(root/'frozen_r2_code'/name)==fingerprint,name
boot=load(root/'tables/bootstrap_plan.json')
groups=boot['groups'];draws=np.asarray(boot['draws'],dtype=int)
rows=[];add=[];elapsed=0;calls=0
model='skillformer_seed_20261003'
for e in panel['entries']:
    _,meta=w.load_pool(root/'pools'/(e['scene_id']+'.npz'))
    D1,j,r1=w.r1(root,c,panel,model,e,meta)
    D2,r2=w.load_r2(root,c,model,e,meta,j)
    elapsed+=r2.get('inference_seconds',0)
    calls+=r2['exact_r2_subsets']
    values=w.self_values(D1,D2,j)
    rows.append(dict(scene_id=e['scene_id'],group=e['group'],**values))
    if D2 is None:continue
    with np.load(root/'runs'/model/e['scene_id']/'gains.npz',allow_pickle=False) as z:
        op=z['out_pairs'];ip=z['in_pairs']-18
    A=D1[op[:,0,None],ip[None,:,0]]+D1[op[:,1,None],ip[None,:,1]]
    B=D1[op[:,0,None],ip[None,:,1]]+D1[op[:,1,None],ip[None,:,0]]
    M=(A+B)/2
    actual=D2.ravel();uniform=float(actual.mean())
    oracle_idx,_=top_actions(actual);oracle=float(actual[oracle_idx].mean())
    row=dict(scene_id=e['scene_id'],group=e['group'],baseline_ADE_m=j,
             action_count=actual.size,uniform_gain_m=uniform,oracle_top5_gain_m=oracle,
             r1_top5_gain_m=float(D1.ravel()[top_actions(D1)[0]].mean()),
             rms_matching_difference_m=float(np.sqrt(np.mean((A-B)**2))))
    for name,P in (('M',M),('A',A),('B',B)):
        pred=P.ravel();error=actual-pred
        idx,_=top_actions(pred);gain=float(actual[idx].mean())
        x=pred-pred.mean();y=actual-actual.mean()
        denom=np.linalg.norm(x)*np.linalg.norm(y)
        variance=float(np.dot(y,y))
        row.update({name+'_pearson':float(np.dot(x,y)/denom) if denom>0 else None,
                    name+'_spearman':spearman(pred,actual),
                    name+'_R2':float(1-np.dot(error,error)/variance) if variance>0 else None,
                    name+'_bias_m':float(error.mean()),
                    name+'_RMSE_m':float(np.sqrt(np.mean(error**2))),
                    name+'_top5_gain_m':gain,
                    name+'_top5_excess_m':gain-uniform,
                    name+'_top5_gain_over_J0':gain/j if j>1e-5 else None,
                    name+'_regret_vs_oracle_top5_m':oracle-gain,
                    name+'_top5_minus_r1_top5_m':gain-row['r1_top5_gain_m'],
                    name+'_top5_overlap':float(np.intersect1d(idx,oracle_idx).size/idx.size)})
    add.append(row)
assert calls==4620141 and len(rows)==100 and len(add)==96
original=load(root/'tables/summary.json')
eligible=[r for r in rows if r['r2_eligible']]
for key in ('baseline_ADE_m','G_le1_m','G_le2_m','additional_r2_m','J_le1_m','J_le2_m'):
    result=cluster_mean(eligible,key,groups,draws)
    assert np.isclose(result['mean'],original['eligible96'][key]['mean'],rtol=0,atol=1e-12),key
    assert np.allclose(result['descriptive_recording_bootstrap_ci95'],original['eligible96'][key]['descriptive_recording_bootstrap_ci95'],rtol=0,atol=1e-12),key
summary={k:cluster_mean(add,k,groups,draws) for k in add[0] if k not in ('scene_id','group','action_count')}
distribution={}
for key in ('G_le1_m','G_le2_m','additional_r2_m','additional_r2_over_J0'):
    x=np.asarray([r[key] for r in eligible]);distribution[key]=dict(zip(('min','q25','median','q75','max'),np.quantile(x,[0,.25,.5,.75,1]).tolist()))
details=dict(verified_source_files=len(completion['files']),verified_scene_results=100,
    exact_r2_actions=calls,committed_inference_hours=elapsed/3600,
    additional_gt_001m=sum(r['additional_r2_m']>.01 for r in eligible),
    additional_gt_002m=sum(r['additional_r2_m']>.02 for r in eligible),
    additional_gt_005m=sum(r['additional_r2_m']>.05 for r in eligible),
    additional_gt_010m=sum(r['additional_r2_m']>.10 for r in eligible),
    r2_shell_oracle_positive=sum(r['exact_r2_shell_max_gain_m']>1e-5 for r in eligible),
    M_top5_positive=sum(r['M_top5_gain_m']>1e-5 for r in add),
    M_top5_negative=sum(r['M_top5_gain_m']< -1e-5 for r in add),
    distribution=distribution,
    ratio_of_mean_G1_to_baseline=original['eligible96']['G_le1_m']['mean']/original['eligible96']['baseline_ADE_m']['mean'],
    ratio_of_mean_G2_to_baseline=original['eligible96']['G_le2_m']['mean']/original['eligible96']['baseline_ADE_m']['mean'],
    additional_over_r1_mean_ADE=original['eligible96']['additional_r2_m']['mean']/original['eligible96']['J_le1_m']['mean'])
save(HERE/'verified_analysis.json',dict(details=details,additivity_self96=summary))
write_csv(HERE/'additivity_self96_per_scene.csv',add)
print(json.dumps(details,indent=2))
for key in ('M_spearman','M_pearson','M_R2','M_RMSE_m','M_top5_gain_m','M_top5_excess_m','M_regret_vs_oracle_top5_m','M_top5_overlap','M_top5_minus_r1_top5_m','A_spearman','A_R2','A_top5_gain_m','B_spearman','B_R2','B_top5_gain_m','rms_matching_difference_m'):
    print(key,summary[key]['mean'],summary[key]['descriptive_recording_bootstrap_ci95'])
