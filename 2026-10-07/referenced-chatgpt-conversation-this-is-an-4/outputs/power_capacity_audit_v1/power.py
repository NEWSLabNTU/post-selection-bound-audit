"""Old-outcome-only planning. No new labels, tensors, or predictor imports."""
import csv, hashlib, json, math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'work/stat_deps'))
from scipy.stats import t, nct
ROOT=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read_csv(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def paired_records(cohort):
 manifest=json.loads((ROOT.parent/'cross_backbone_validation/reference/SF100_manifest.json').read_text())
 groups={r['scene_id']:r['group'] for r in manifest['entries']}
 if cohort=='Val100_A_OOF':
  rows=[r for r in read_csv(ROOT.parent/'listwise_objective/results/tables/per_scene.csv') if r['objective']=='A']
  expected=3
 else:
  rows=[r for r in read_csv(ROOT/'old64_actions.csv') if r['objective']=='A'];expected=15
 acc={}
 for r in rows:
  m=r['model'];s=r['scene_id'];g=r.get('group') or groups[s]
  key=(g,s,m); acc.setdefault(key,[]).append(float(r['U']))
 assert all(len(v)==expected for v in acc.values())
 scenes={}
 for (g,s,m),v in acc.items():scenes.setdefault((g,s),{})[m]=float(np.mean(v))
 paired={}
 for (g,s),v in scenes.items():
  if set(v)=={'SF','WF'}:paired.setdefault(g,[]).append([v['SF'],v['WF']])
 keys=sorted(paired); x=np.asarray([np.mean(paired[g],axis=0) for g in keys])
 assert len(keys)==len(set(keys)) and np.isfinite(x).all()
 return keys,x,paired
def normal_power(n,sigma,effect=.01):
 return float(nct.sf(t.ppf(.975,n-1),n-1,effect*math.sqrt(n)/sigma))
def required(sigma,power):
 lo,hi=3,1000000
 while lo<hi:
  n=(lo+hi)//2
  if normal_power(n,sigma)>=power:hi=n
  else:lo=n+1
 return lo
def simulate(x,n,delta,repeats,rng,scale=None):
 centered=x-x.mean(axis=0)
 if scale is not None:centered=centered/centered.std(axis=0,ddof=1)*scale
 crit=float(t.ppf(.975,n-1)); hits=np.zeros(2);joint=0; coverage=np.zeros(2)
 for begin in range(0,repeats,32):
  count=min(32,repeats-begin)
  y=centered[rng.integers(0,len(x),size=(count,n))]+delta
  means=y.mean(axis=1);se=y.std(axis=1,ddof=1)/math.sqrt(n)
  ok=means-crit*se>0
  hits+=ok.sum(axis=0);joint+=ok.all(axis=1).sum()
  coverage+=((means-crit*se<=delta)&(means+crit*se>=delta)).sum(axis=0)
 return dict(n=n,SF_power=float(hits[0]/repeats),WF_power=float(hits[1]/repeats),joint_power=float(joint/repeats),SF_CI_coverage=float(coverage[0]/repeats),WF_CI_coverage=float(coverage[1]/repeats),MC_max_SE=math.sqrt(.25/repeats))
def main():
 rng=np.random.default_rng(20261012);summary={};allrows=[]
 for cohort in ['Val100_A_OOF','old64_A_transfer_sensitivity']:
  keys,x,paired=paired_records(cohort)
  ix=rng.integers(0,len(x),size=(20000,len(x)));bs=x[ix].std(axis=1,ddof=1)
  sd=x.std(axis=0,ddof=1);interval=np.quantile(bs,[.025,.975],axis=0)
  stats={}
  for j,m in enumerate(['SF','WF']):
   ci=x[:,j].mean()+np.array([-1,1])*t.ppf(.975,len(x)-1)*sd[j]/math.sqrt(len(x))
   stats[m]=dict(mean_U_mm=float(x[:,j].mean()*1000),recording_SD_mm=float(sd[j]*1000),SD_bootstrap_CI95_mm=(interval[:,j]*1000).tolist(),old_recording_t_CI95_mm=(ci*1000).tolist(),n_for_10mm_80pct_normal=required(sd[j],.8),n_for_10mm_90pct_normal_SDupper=required(interval[1,j],.9),worst_recording_U_mm=float(x[:,j].min()*1000),max_leave_one_recording_SD_mm=float(max(np.delete(x[:,j],i).std(ddof=1) for i in range(len(x)))*1000))
  joint_n=max(v['n_for_10mm_90pct_normal_SDupper'] for v in stats.values())
  sizes=sorted(set([20,80,joint_n]))
  sims=[]
  for n in sizes:
   for name,scale in [('empirical',None),('SD_upper_scaled',interval[1])]:
    if n>30000:
     sims.append(dict(n=n,scenario=name,skipped='n>30000; resource bound'));continue
    row=simulate(x,n,.01,3000,rng,scale);row['scenario']=name
    null=simulate(x,n,0.,3000,rng,scale)
    row.update(SF_null_positive_rate=null['SF_power'],WF_null_positive_rate=null['WF_power'],joint_null_positive_rate=null['joint_power'])
    sims.append(row)
  for i,g in enumerate(keys):allrows.append(dict(cohort=cohort,group=g,N_scenes=len(paired[g]),SF_U_m=x[i,0],WF_U_m=x[i,1]))
  summary[cohort]=dict(N_recordings=len(x),N_scenes=sum(map(len,paired.values())),stats=stats,SF_WF_correlation=float(np.corrcoef(x.T)[0,1]),conservative_normal_joint_n=joint_n,simulations=sims,source_limitation='Val100 developed repeatedly, OOF fitted models overlap; old64 outcome-selected/technical cohort and mini overlap; planning only, not new confirmation or unbiased population variance')
 out=dict(schema=1,effect_for_planning_m=.01,rejection='each two-sided95% recording t CI lower>0; both required; no point-estimate10mm gate',SD_bootstrap_repeats=20000,simulation_repeats=3000,seed=20261012,variance_excludes_training_randomness=True,no_new_outcomes=True,cohorts=summary,inputs_SHA256={str(p.relative_to(ROOT.parent)):sha(p) for p in [ROOT.parent/'cross_backbone_validation/reference/SF100_manifest.json',ROOT.parent/'listwise_objective/results/tables/per_scene.csv',ROOT/'old64_actions.csv']})
 (ROOT/'POWER.json').write_text(json.dumps(out,indent=2,allow_nan=False),encoding='utf-8')
 with (ROOT/'old_recording_utilities.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
 print(json.dumps({c:{'N':v['N_recordings'],'stats':v['stats'],'joint_n':v['conservative_normal_joint_n'],'power_20_80':[z for z in v['simulations'] if z['n'] in [20,80]]} for c,v in summary.items()},indent=2))
if __name__=='__main__':main()
