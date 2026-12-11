"""Add token identity and independent positive-support counts; no numerical choices."""
from pathlib import Path
import json,numpy as np,hashlib
r=Path(__file__).absolute().parent;gainroot=r/'C_snapshot/selector_listwise_v1/inputs/gains/WF'
def load(s):
 with np.load(gainroot/(s+'.npz'),allow_pickle=False) as z:return {k:z[k] for k in z.files}
g={s.stem:load(s.stem) for s in gainroot.glob('*.npz')}
rows=json.loads((r/'results/C.json').read_text());ctx=json.loads((r/'results/C_query_registration.json').read_text())['contexts'];lookup={}
for c in ctx:
 f=str(c['fold']);p=c['pair'];seed=str(c['seed']);proofpath=r/'C_snapshot/selector_selection_conditioned_v1/results'/c['stage']/'R1/WF'/f/(p or '')/seed/'weight_provenance.json'
 proof=json.loads(proofpath.read_text());tops={}
 for rec in proof:
  source=r/'C_snapshot'/rec['policy_source'].split('/root/autodl-tmp/',1)[1]
  with np.load(source,allow_pickle=False) as z:v=z['scores']
  tops[rec['scene_id']]=int(v.argmax()) if len(v) and v.max()>0 else None
 lookup[(c['stage'],c['fold'],p,c['seed'])]=tops
for row in rows['cases']:
 ref=row['training_reference_ids'];top=lookup[(row['stage'],row['fold'],row['pair'],row['seed'])]
 anypos=[s for s in ref if (g[s]['D'].ravel()<-.5).any()]
 selectedpos=[s for s in ref if top[s] is not None and g[s]['D'].ravel()[top[s]]<-.5]
 row['reference_any_cat_scenes']=anypos;row['reference_selected_cat_scenes']=selectedpos
 row['reference_positive_scene_count']=len(anypos if row['library']=='all_legal_actions' else selectedpos)
 for n in row['neighbors']:
  z=g[n['scene_id']];o,i=divmod(n['action_index'],len(z['in_tokens']))
  n['out_token']=str(z['out_tokens'][o]);n['in_token']=str(z['in_tokens'][i])
 if row['scene_id'] in g:
  z=g[row['scene_id']];o,i=divmod(row['query_action_index'],len(z['in_tokens']));row['query_out_token']=str(z['out_tokens'][o]);row['query_in_token']=str(z['in_tokens'][i])
(r/'results/C.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
# Rewrite per-checkpoint tables from the same canonical local results.
group={}
for row in rows['cases']:
 key=f"{row['stage']}_{row['arm']}_{row['fold']}_{row['pair']}_{row['seed']}_{row['step']}.json";group.setdefault(key,[]).append(row)
for name,rr in group.items():(r/'results/C_cases'/name).write_text(json.dumps(rr,indent=2),encoding='utf-8')
print('TOKEN_AND_POSITIVE_SUPPORT_ANNOTATED',len(rows['cases']))
