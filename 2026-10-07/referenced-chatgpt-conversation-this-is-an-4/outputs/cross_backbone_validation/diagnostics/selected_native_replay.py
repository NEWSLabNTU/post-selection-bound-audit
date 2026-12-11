"""Post-training original-singleton replay; does not change selected actions or metrics."""
import argparse
from pathlib import Path
import numpy as np
from cross_backbone.common import config,read,write,load_npz
from cross_backbone.panel import panel,scene
from cross_backbone.adapters import create

p=argparse.ArgumentParser();p.add_argument('--model',choices=['SF','WF'],required=True);args=p.parse_args()
c=config('config.server.json');cohort=panel(c);adapter=create(c,args.model);root=Path(c['run_root']);rows=[]
by_id={e['scene_id']:e for e in cohort['entries']}
for seed in c['training']['seeds']:
 for fold in range(5):
  decisions=read(root/'training'/args.model/str(seed)/str(fold)/'decisions.json')['rows']
  for action in decisions:
   sid=action['scene_id'];s=scene(c,by_id[sid],args.model);tokens=adapter.get_candidate_pool(s)
   selected=tuple(tokens[i] for i in action['selected_ranks']);g=load_npz(root/'gains'/args.model/(sid+'.npz'))
   j=adapter.evaluate_subset(s,selected)['J'];ix=action['action_index'];cached=float(g['J0']) if ix is None else float(g['Jswap'].ravel()[ix])
   rows.append(dict(scene_id=sid,seed=seed,fold=fold,selected_native_ADE=j,cached_selected_ADE=cached,
                    absolute_error_m=abs(j-cached),native_tokens=list(selected)))
maximum=max(r['absolute_error_m'] for r in rows)
report=dict(model=args.model,decisions=300,maximum_error_m=maximum,passed=maximum<=c['tolerances']['forward'],
            original_singleton_native_calls=True,actions_changed=False,rows=rows)
write(root/'audit'/(args.model+'_selected_native_replay.json'),report)
print({k:v for k,v in report.items() if k!='rows'},flush=True)
if not report['passed']:raise SystemExit(2)
