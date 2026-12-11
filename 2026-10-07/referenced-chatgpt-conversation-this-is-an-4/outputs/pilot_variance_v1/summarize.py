"""Paired SD planning, never method tuning or sealed outcomes."""
import csv,json,math,sys
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent
def read(p):return json.loads(Path(p).read_text())
def main(stage):
 p=read(R/'plan.json');groups=p['pilot20'] if stage==20 else p['pilot40'];records=[]
 for g in groups:
  row=dict(group=g)
  for name in ['SF','WF']:
   assert read(R/(name+str(stage)+'_complete.json'))['complete']
   rr=[read(R/'results'/name/q['scene_id']/'complete.json') for q in p['queue'] if q['group']==g]
   assert rr and all(r['status'] in ['passed','no_swap'] for r in rr)
   row[name]=float(np.mean([r['U'] for r in rr]));tr=[r['U'] for r in rr if r['status']=='passed'];row[name+'_N_windows']=len(rr);row[name+'_N_truncated']=len(tr);row[name+'_conditional_U']=float(np.mean(tr)) if tr else None
  records.append(row)
 x=np.array([[r['SF'],r['WF']] for r in records]);rng=np.random.default_rng(p['bootstrap_seed']);bs=x[rng.integers(0,len(x),size=(p['SD_bootstrap_repeats'],len(x)))].std(axis=1,ddof=1);bounds=np.quantile(bs,[.025,.975],axis=0);s=x.std(axis=0,ddof=1)
 append=stage==20 and bool(np.any(bounds[1]>p['normal_90pct_SD_limit_m']))
 out=dict(stage=stage,N_recordings=len(records),records=records,mean_U_m=x.mean(axis=0).tolist(),SD_m=s.tolist(),SD_CI95_m=bounds.T.tolist(),SF_WF_correlation=float(np.corrcoef(x.T)[0,1]),SD_limit_m=p['normal_90pct_SD_limit_m'],append20=append,feasibility='conditional normal planning feasible; paired coverage and refit sensitivity still required' if np.all(bounds[1]<=p['normal_90pct_SD_limit_m']) else 'not certified within303-resource ceiling; exploratory unless additional preregistered resources/rules',no_sealed_access=True,no_method_selection=True,planning_effect_scale='all-window U10mm',uncertainty_excludes_training_randomness=True)
 (R/(str(stage)+'_SUMMARY.json')).write_text(json.dumps(out,indent=2,allow_nan=False),encoding='utf-8');print(json.dumps(out,indent=2),flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
