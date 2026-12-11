from pathlib import Path
import json,numpy as np
root=Path(__file__).absolute().parents[1];run=root/'outputs/objective_ablation/results_local_cpu';snap=root/'work/objective_snapshot'
panel=json.loads((snap/'panel.json').read_text());g={}
for model in ('SF','WF'):
    assert json.loads((run/('progress_'+model+'.json')).read_text())['status']=='complete'
    for sid in panel['scene_order']:
        with np.load(snap/'formal_reference/gains'/model/(sid+'.npz')) as z:g[model,sid]=z['D'].ravel()
for model in ('SF','WF'):
    for kind in ('baseline','magnitude_BCE','magnitude_RankNet','tail_combined'):
        values={sid:[] for sid in panel['scene_order']};ext=[]
        for seed in (20261006,20261007,20261008):
            for fold in range(5):
                for row in json.loads((run/'training'/kind/model/str(seed)/str(fold)/'decisions.json').read_text())['rows']:
                    ix=row['action_index'];sid=row['scene_id'];u=0. if ix is None else float(g[model,sid][ix]);values[sid].append(u)
                    if sid=='aefc75dc572356d4__0':ext.append(u)
        averaged=np.array([np.mean(values[sid]) for sid in panel['scene_order']])
        print(model,kind,'U_mm',averaged.mean()*1000,'worst5_mm',np.sort(averaged)[:5].mean()*1000,'extreme',ext)
