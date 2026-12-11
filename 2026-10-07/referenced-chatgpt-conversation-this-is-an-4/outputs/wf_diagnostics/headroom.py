"""Read exact formal gains, independent of remote inference."""
import csv
import io
import json
from pathlib import Path
import zipfile
import numpy as np

def main():
    root=Path(__file__).absolute().parent;archive=root.parent/'cross_backbone_selector_results_v2.zip'
    rows=[];summary={}
    with zipfile.ZipFile(archive) as z:
        for name in ('WF','SF'):
            arrays=[];model_rows=[]
            for path in sorted(x for x in z.namelist() if x.startswith('gains/'+name+'/') and x.endswith('.npz')):
                with np.load(io.BytesIO(z.read(path))) as g:d=g['D'].ravel();j0=float(g['J0']);g1=float(g['G1'])
                r=dict(model=name,scene_id=Path(path).stem,actions=len(d),J0=j0,G1=g1,oracle_ADE=j0-g1,
                    beneficial_swap_ratio=float((d>1e-5).mean()) if len(d) else None,
                    mean_D=float(d.mean()) if len(d) else None,median_D=float(np.median(d)) if len(d) else None,
                    large_negative_ratio=float((d<-.1).mean()) if len(d) else None)
                rows.append(r);model_rows.append(r);arrays.append(d)
            gg=np.array([r['G1'] for r in model_rows]);dd=np.concatenate(arrays)
            summary[name]=dict(scenes=100,actions=len(dd),scenes_without_swaps=sum(r['actions']==0 for r in model_rows),
                mean_G1=float(gg.mean()),median_G1=float(np.median(gg)),
                G1_quantiles={str(q):float(np.quantile(gg,q)) for q in (0,.1,.25,.5,.75,.9,1)},
                probability_G1_gt={str(t):float((gg>t).mean()) for t in (.02,.05,.1)},
                probability_G1_ge={str(t):float((gg>=t).mean()) for t in (.02,.05,.1)},
                mean_oracle_ADE=float(np.mean([r['oracle_ADE'] for r in model_rows])),
                oracle_relative_improvement_pct=float(100*gg.mean()/np.mean([r['J0'] for r in model_rows])),
                scene_equal_mean_beneficial_swap_ratio=float(np.mean([r['beneficial_swap_ratio'] for r in model_rows if r['actions']])),
                median_scene_beneficial_swap_ratio=float(np.median([r['beneficial_swap_ratio'] for r in model_rows if r['actions']])),
                action_weighted_beneficial_swap_ratio=float((dd>1e-5).mean()),
                scene_equal_mean_D=float(np.mean([r['mean_D'] for r in model_rows if r['actions']])),
                median_scene_median_D=float(np.median([r['median_D'] for r in model_rows if r['actions']])),
                pooled_mean_D=float(dd.mean()),pooled_median_D=float(np.median(dd)),
                share_total_headroom_top1=float(gg.max()/gg.sum()),share_total_headroom_top5=float(np.sort(gg)[-5:].sum()/gg.sum()))
    (root/'results').mkdir(exist_ok=True)
    (root/'results/headroom_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    with (root/'results/headroom_per_scene.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print(json.dumps(summary['WF'],indent=2))

if __name__=='__main__':main()
