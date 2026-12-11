from pathlib import Path
from collections import defaultdict
import json,hashlib,math
T=Path(__file__).resolve().parents[3]
P=T/'cl770_cl417_eval_implementation/cl770_real_entry_integration_01'
B=P/'records/cpu_20261202_r01_binding'
R=B/'raw_target/target_acceptance'
def load(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
observations=[]
checks=0
def ck(v):
 global checks
 checks+=1
 assert v
for number in (5129,5130,5132,5133):
 p=T/f'cl131_post_seed2_tools/phase_b/ssh_log/{number}_10.4.42.241'; m=load(p/'meta.json')
 for name in ('stdout','stderr'):ck(sha(p/(name+'.txt'))==m[name+'_sha256'])
 ck(hashlib.sha256((p/'request.txt').read_text(encoding='utf8').encode()).hexdigest()==m['request_sha256'])
 ck(m['rc']==0)
for p in R.glob('*/entry_control/native_load.json'):
 n=load(p); root=p.parents[1]
 ck(n['pid']==load(root/'parent_control/child_started.json')['child_pid'])
 ck(n['parent_pid']==load(root/'parent_control/launch.json')['pid'])
 for module in n['modules'].values():
  relative=module['path'].split('/cpu_20261202_r01/',1)[1]
  ck(sha(P/relative)==module['sha256'])
for p in R.glob('*/*/M_*/f3/f3.json'):
 n=load(p)
 for column in ('d_top1_vs_cv','d_minade6_vs_k6'):
  rec=defaultdict(list)
  for row in n['windows']:
   if row['reference_available']:rec[(row['vehicle_id'],row['date'],row['recording_id'])].append(float(row[column]))
  days=defaultdict(list)
  for (v,d,_),values in rec.items():days[v,d].append(math.fsum(values)/len(values))
  expected={'|'.join(k):math.fsum(v)/len(v) for k,v in days.items()}
  actual=n['aggregate'][column]
  ck(expected==actual['days']);ck(actual['n_windows']==sum(map(len,rec.values())))
  ck(actual['n_recordings']==len(rec));ck(actual['n_days']==len(days))
  ck(math.isclose(actual['total'],math.fsum(expected.values())/len(expected),abs_tol=1e-11,rel_tol=0))
 observations.append({'file':p.relative_to(R).as_posix(),'windows':actual['n_windows'],'recordings':len(rec),'days':len(days)})
for p in R.glob('*/*/M_*/f3/truth_opened.json'):
 opened=load(p);case=p.parents[3];claim={sha(x):x for x in (case/'registry').glob('*/claim.json')}[opened['claim_sha256']]
 spent=claim.parent/'f3_started.json'
 ck(sha(spent)==opened['spent_sha256']);ck(load(spent)['monotonic_ns']<opened['monotonic_ns'])
 ck(load(p.parent/'A1.json')['monotonic_ns']<load(spent)['monotonic_ns'])
 ck(load(claim)['purpose']==opened['purpose']=='minimum_usability_gate')
for p in R.glob('*/*/M_*/identity/identity.json'):
 n=load(p);inv=n['raw_invariants']
 ck(inv['summary']['T5_pass'])
 ck(all(x['bitwise'] for x in inv['T3'].values() if x.get('applicable')))
invariance=load(R/'first_pair_invariance.json')
for name,want in invariance['first_interval_sha256'].items():
 hits=[p for p in (R/name).rglob('*.json') if sha(p)==want]
 ck(bool(hits))
result={'result':'PASS','checks':checks,'native_f3_results_recomputed':len(observations),'details':observations,'scope':'Saved generated-data evidence. All completed native F3 aggregates and actual recorded purpose/order; not real-dev or CUDA.'}
(Path(__file__).parent/'AUDIT_SCIENCE.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='details'}))
