from pathlib import Path
import json,zipfile,hashlib
top=Path('/root/autodl-tmp');root=top/'selector_wf_risk_failure_attribution_v1';sc=top/'selector_selection_conditioned_v1';prev=top/'selector_risk_veto_v1';base=top/'selector_listwise_v1'
contexts=json.loads((root/'results/C_query_registration.json').read_text())['contexts'];files={root/'PROTOCOL.md',root/'plan.json',root/'audit.py',root/'REGISTRATION.json',root/'results/C_query_registration.json',sc/'results/checkpoint_choices.json',base/'inputs/panel.json',base/'shared_ranker.py',sc/'development/SF_extraction.json'}
for ctx in contexts:
 f=str(ctx['fold']);p=ctx['pair'];seed=str(ctx['seed']);stage=ctx['stage'];rel=Path(stage)/'R1/WF'/f/(p or '')/seed;ref=sc/'results'/rel;meta=json.loads((ref/'complete.json').read_text());files.add(ref/'complete.json');files.add(ref/'weight_provenance.json')
 for proof in json.loads((ref/'weight_provenance.json').read_text()):files.add(Path(proof['policy_source']))
 feature=prev/'results/deep_features/WF'/f/p if stage=='deep' else base/'inputs/outer_features/WF'/f
 for s in meta['train_ids']:files.add(feature/'train'/(s+'.npz'));files.add(base/'inputs/gains/WF'/(s+'.npz'));files.add(base/'inputs/gains/WF'/(s+'.json'))
 for q in ctx['queries']:
  s=q['scene_id'];files.add(sc/'development/features/WF'/f/(s+'.npz') if q['part']=='development' else feature/q['part']/(s+'.npz'))
  if q['part']!='development':files.add(base/'inputs/gains/WF'/(s+'.npz'));files.add(base/'inputs/gains/WF'/(s+'.json'))
 for arm in ['R0','R-sham','R1']:
  path=(prev/'results/deep/risk/WF'/f/p/seed if stage=='deep' else prev/'results/outer/risk/WF'/f/seed) if arm=='R0' else sc/'results'/stage/arm/'WF'/f/(p or '')/seed
  files.add(path/'complete.json')
  steps=[50,100,250,500,1000] if stage=='deep' else [json.loads((sc/'results/checkpoint_choices.json').read_text())['outer_steps'][arm]['WF'][f]]
  for step in steps:files.add(path/str(step)/'model.pt')
  # Include saved scores for numerical replay on independent local inference.
  for q in ctx['queries']:
   if q['part']!='development':
    for step in steps:files.add(path/str(step)/('val' if q['part']=='test' else q['part'])/(q['scene_id']+'.npz'))
manifest={str(p.relative_to(top)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
with zipfile.ZipFile(root/'C_inputs.zip','w',zipfile.ZIP_STORED) as z:
 for p in sorted(files):z.write(p,str(p.relative_to(top)))
 z.writestr('C_INPUT_MANIFEST.json',json.dumps(manifest,indent=2))
meta=dict(bytes=(root/'C_inputs.zip').stat().st_size,sha256=hashlib.sha256((root/'C_inputs.zip').read_bytes()).hexdigest(),files=len(files),contexts=len(contexts),confirmation_used=False)
(root/'C_INPUT_DELIVERY.json').write_text(json.dumps(meta,indent=2));print('C_INPUT_READY',meta,flush=True)
