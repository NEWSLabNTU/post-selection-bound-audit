"""Preregister fixed20->40 development pilot before model outcomes."""
import csv,hashlib,json,math,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'work/stat_deps'))
from scipy.stats import t,nct
from scipy.optimize import brentq
R=Path(__file__).resolve().parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 assert not (R/'REGISTRATION.json').exists(),'Preserve original registration'
 part=read(R.parent/'data_expansion_audit_v1/NEW_DATA_PARTITION.json')
 cap=read(R.parent/'power_capacity_audit_v1/CAPACITY.json')
 dev=[r for r in part['rows'] if r['partition']=='ordinary_development']
 cities=['boston','pittsburgh','singapore','vegas_1'];seq=[];groups=[]
 for city in cities:
  rr=sorted([r for r in dev if r['city']==city],key=lambda r:hashlib.sha256(('pilot-variance-v1-20261012|'+r['group']).encode()).hexdigest())
  assert len(rr)>=10,'No outcome-based city substitution permitted'
  groups.append(dict(city=city,pilot20=[r['group'] for r in rr[:5]],additional20=[r['group'] for r in rr[5:10]],available=len(rr)))
 p20=[g for row in groups for g in row['pilot20']];p40=p20+[g for row in groups for g in row['additional20']]
 assert len(set(p40))==40 and not set(p40)&set(part['sealed_confirmation_groups'])
 with (R.parent/'power_capacity_audit_v1/development_anchors.csv').open(encoding='utf-8-sig',newline='') as f:anchors=list(csv.DictReader(f))
 for r in anchors:
  if r['group'] in p40:seq.append(dict(r,stage=20 if r['group'] in p20 else 40,timestamp_us=int(r['timestamp_us']),N_lower=int(r['N_lower']),N_upper=int(r['N_upper'])))
 limit=brentq(lambda sd:nct.sf(t.ppf(.975,302),302,.01*math.sqrt(303)/sd)-.9,.001,.2)
 tm=read(R.parent/'selector_generalization_v4/teacher_manifest.json');tm['policies']=[r for r in tm['policies'] if r['objective']=='A']
 assert len(tm['policies'])==30
 for row in tm['policies']:assert not set(row['train_recordings'])&set(p40)
 tm['cohort']=seq
 (R/'teacher_manifest.json').write_text(json.dumps(tm,indent=2),encoding='utf-8')
 plan=dict(version=1,pilot20=p20,pilot40=p40,city_selection=groups,queue=seq,effect_m=.01,effect_scale='all sampled windows within recording, then recording equal; N<=K utility0',conditional_truncation_secondary=True,selector='Frozen original A, all15 policies per backbone utility average',no_training=True,sealed_performance_access=False,sealed_payload_access=False,seeds=[20261006,20261007,20261008],maximum_confirmation_independent_units=303,normal_90pct_SD_limit_m=limit,SD_bootstrap_repeats=20000,bootstrap_seed=20261012,stage20_rule='if EITHER backbone bootstrap97.5pct SD upper>normal90pct limit, run next preregistered20; otherwise stop20',stage40_rule='do not append more; if either upper remains>limit, classify not power-feasible under current conservative resource ceiling; if below, conditional feasibility only, require paired power/CI coverage planning and acknowledge old-A vs refit variance difference',technical_failure_rule='keep original windows; no substitutes or silent exclusion/zero imputation for truncated failures; repair implementation reproducibly, otherwise variance incomplete/unassessable',policy_selection_rule='score argmax iff >0, else no-op; reject and ordering rules unchanged',gain_scope='baseline+distinct A-selected swaps ONLY; no exhaustive oracle or new selector labels',source_independence_grade='mini-only author-attested bound plus audited disjoint recordings/vehicle-days; donor/policy old100 excluded',labels_in_features=False,sampling='reuse capacity registered15s grid/cap20 exactly',CPU_frontend=True,GPU_backbone=True)
 (R/'plan.json').write_text(json.dumps(plan,indent=2),encoding='utf-8')
 names=['PROTOCOL.md','plan.json','teacher_manifest.json','run.py','summarize.py']
 reg=dict(UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),before_pilot_outcomes=True,files_SHA256={n:sha(R/n) for n in names},scope_SHA256=sha(R.parent/'local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json'),capacity_registration_SHA256=sha(R.parent/'power_capacity_audit_v1/REGISTRATION.json'),main_estimator='all windows, recording equal,15-policy averaged',no_sealed_performance=True)
 (R/'REGISTRATION.json').write_text(json.dumps(reg,indent=2),encoding='utf-8')
 remote='/root/autodl-tmp/pilot_variance_v1';jobs=[dict(action='exec',command='mkdir -p '+remote)]
 jobs.extend(dict(action='put',local=str((R/n).resolve()),remote=remote+'/'+n) for n in names+['REGISTRATION.json'])
 jobs.append(dict(action='exec',command='/root/autodl-tmp/envs/confirmation/bin/python '+remote+'/run.py SF 20 > '+remote+'/SF20.log 2>&1 & echo $!'))
 Path('work/pilot_launch.json').write_text(json.dumps(jobs),encoding='utf-8')
 print('REGISTERED_PILOT',len(seq),len([q for q in seq if q['stage']==20]),'SD_LIMIT_MM',limit*1000)
if __name__=='__main__':main()
