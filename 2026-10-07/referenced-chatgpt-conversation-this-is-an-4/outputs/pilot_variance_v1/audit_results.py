"""Acceptance of complete fixed window/policy sets, metadata only."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main(stage):
 p=read(R/'plan.json');tm=read(R/'teacher_manifest.json');groups=set(p['pilot20'] if stage==20 else p['pilot40']);q=[r for r in p['queue'] if r['group'] in groups];counts={};field_audits=[]
 for name,K in [('SF',18),('WF',19)]:
  assert read(R/(name+str(stage)+'_complete.json'))['complete'];rr=[];pids={r['policy_id'] for r in tm['policies'] if r['model']==name};assert len(pids)==15
  for c in q:
   f=R/'results'/name/c['scene_id']/'complete.json';v=read(f);assert v['group']==c['group'] and v['status'] in ['passed','no_swap'] and v['window_in_denominator']
   assert len(v['policies'])==15 and {r['policy_id'] for r in v['policies']}==pids
   assert abs(v['U']-np.mean([r['U'] for r in v['policies']]))<1e-12
   if v['status']=='no_swap':assert int(c['N_upper'])<=K and v['U']==0 and all(r['action_index'] is None and r['U']==0 for r in v['policies'])
   else:
    assert all(v[k] for k in ['future_GT_only_metrics','donor_policy_frozen','same_K','native_noop','repeat','ordering']) and v['N']>K
    assert int(c['N_lower'])<=v['N']<=int(c['N_upper'])
    assert all(abs(v['J0']-a['J']-a['U'])<1e-12 and (a['action_index'] is not None or a['U']==0) for a in v['policies'])
   rr.append(v);field_audits.append(dict(file=str(f.relative_to(R)),SHA256=sha(f)))
  assert len(rr)==len(q);counts[name]=dict(all_windows=len(rr),evaluated_truncated_windows=sum(r['status']=='passed' for r in rr),no_swap_windows=sum(r['status']=='no_swap' for r in rr),independent_recordings=len({r['group'] for r in rr}),catastrophic_selected_scene_policy=sum(a['U']<-.5 for r in rr for a in r['policies']),catastrophic_recordings=len({r['group'] for r in rr if any(a['U']<-.5 for a in r['policies'])}))
 summary=read(R/(str(stage)+'_SUMMARY.json'));assert len(summary['records'])==len(groups) and {r['group'] for r in summary['records']}==groups
 for row in summary['records']:
  for name in ['SF','WF']:
   same=[c for c in q if c['group']==row['group']];assert len(same)==row[name+'_N_windows']
   U=np.mean([read(R/'results'/name/c['scene_id']/'complete.json')['U'] for c in same]);assert abs(U-row[name])<1e-12
 out=dict(passed=True,stage=stage,counts=counts,all_fixed_windows_kept=True,all15_policies_kept=True,old_feature_score_replay=read(R/'OLD_REPLAY.json')['passed'],same_K_native_repeat_ordering_passed=True,no_training=True,confirmation_access=False,files=field_audits)
 (R/'ACCEPTANCE.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print('PILOT_ACCEPTED',counts,flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
