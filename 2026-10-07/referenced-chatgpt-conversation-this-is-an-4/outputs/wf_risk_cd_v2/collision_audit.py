"""Audit whether raw-feature dedup in the completed C contrast erased evidence."""
from pathlib import Path
import json,sys,hashlib,numpy as np
ROOT=Path(__file__).absolute().parent;OLD=ROOT.parent/'wf_risk_failure_attribution';SNAP=OLD/'C_snapshot'
def read(p):return json.loads(Path(p).read_text())
ctx=read(SNAP/'selector_wf_risk_failure_attribution_v1/results/C_query_registration.json')['contexts'];panel=read(SNAP/'selector_listwise_v1/inputs/panel.json');records={e['scene_id']:e['group'] for e in panel['entries']};records.update({e['scene_id']:e['group'] for e in read(SNAP/'selector_selection_conditioned_v1/development/SF_extraction.json')['entries']});collisions=[];within=0;checked=0
for c in ctx:
 p=SNAP/'selector_selection_conditioned_v1/results'/c['stage']/'R1/WF'/str(c['fold'])/(c['pair'] or '')/str(c['seed']);meta=read(p/'complete.json');prefix=SNAP/'selector_risk_veto_v1/results/deep_features/WF'/str(c['fold'])/c['pair'] if c['stage']=='deep' else SNAP/'selector_listwise_v1/inputs/outer_features/WF'/str(c['fold'])
 xs={s:np.load(prefix/'train'/(s+'.npz'))['X'] for s in meta['train_ids']}
 within+=sum(len(x)-len(np.unique(x,axis=0)) for x in xs.values())
 for q in c['queries']:
  s=q['scene_id'];file=SNAP/'selector_selection_conditioned_v1/development/features/WF'/str(c['fold'])/(s+'.npz') if q['part']=='development' else prefix/q['part']/(s+'.npz');x=np.load(file)['X'][q['index']]
  for t,y in xs.items():
   if records[t]==records[s]:continue
   same=np.flatnonzero(np.all(y==x,axis=1));checked+=len(y)
   if len(same):collisions.append(dict(query=s,reference=t,indices=same.tolist(),context=[c['stage'],c['fold'],c['pair'],c['seed']]))
out=dict(passed=not collisions and within==0,independent_raw_feature_collision_rows=collisions,within_scene_duplicate_action_features=within,checked_pairs=checked,raw_feature_dedup_had_no_effect_on_current_cases=not collisions and within==0,future_rule='Deduplicate identities, not feature values; preserve independent equal-feature different-label examples',no_retraining=True)
(ROOT/'C_results/FEATURE_COLLISION_AUDIT.json').write_text(json.dumps(out,indent=2));print('C_COLLISION_AUDIT',out['passed'],checked,within,len(collisions))
assert out['passed'],'C requires a new rerun preserving independent equal-feature collisions'
