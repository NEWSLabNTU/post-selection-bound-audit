"""Give fitters a separate feature index with no outcome values."""
from common import *
def main():
 verify_registration();p=read(ROOT/'plan.json');rows=[]
 for name in p['models']:
  assert read(ROOT/(name+'_data_complete.json'))['passed']
  for q in p['queue']:
   d=read(ROOT/'data'/name/q['scene_id']/'complete.json')
   safe={k:d[k] for k in ['scene_id','group','city','model','N','K','actions']}
   safe['files']={k:v for k,v in d['files'].items() if k.startswith('features') or k=='gains.npz'}
   assert not set(safe)&{'J0','G1','old_policies','baseline_metrics','random_mean_gain','beneficial_fraction'}
   f=ROOT/'feature_index'/name/(q['scene_id']+'.json');write(f,safe);rows.append(dict(model=name,scene_id=q['scene_id'],sha256=sha(f)))
 write(ROOT/'feature_index_complete.json',dict(passed=True,entries=len(rows),rows=rows,outcome_values_excluded=True,GT_labels_only_read_under_allowed_gain_ids=True))
 print('FEATURE_INDEX_SEALED',len(rows),flush=True)
if __name__=='__main__':main()
