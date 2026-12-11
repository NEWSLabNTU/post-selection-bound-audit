import csv, json
from pathlib import Path
import numpy as np

root=Path('C:/Users/12254/Downloads/SkillFormer_R1_results')
def read(name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
scenes=read('scenes.csv'); metrics=read('selected_trajectory_metrics.csv')
assert len(scenes)==265 and len({s['scene_id'] for s in scenes})==265
index={(r['scene_id'],r['method']):r for r in metrics}
assert len(index)==len(metrics)
eligible=[s for s in scenes if int(s['N'])>int(s['K'])]
assert len(eligible)==221
g=np.array([float(s['G1']) for s in eligible]); j=np.array([float(s['J0']) for s in eligible])
w=np.array([int(s['K'])*(int(s['N'])-int(s['K'])) for s in eligible])
assert w.sum()==107478
out={'counts':{'all':len(scenes),'eligible':len(eligible),'equal':sum(int(s['N'])==int(s['K']) for s in scenes),'under':sum(int(s['N'])<int(s['K']) for s in scenes)},'swaps':int(w.sum())}
out['G1']={'mean':g.mean(),'quantiles':dict(zip(['min','p25','median','p75','p90','p95','max'],np.quantile(g,[0,.25,.5,.75,.9,.95,1]))),'relative_mean':(g/j).mean(),'relative_median':np.median(g/j),'top10_share':np.sort(g)[-10:].sum()/g.sum(),'top_10pct_share':np.sort(g)[-23:].sum()/g.sum()}
out['thresholds']=[]
for q in [0,.005,.01,.02]:
    p=np.array([float(s[f'P_beneficial_{q:g}']) for s in eligible])
    counts=np.rint(p*w)
    assert np.allclose(counts,p*w,atol=1e-7)
    out['thresholds'].append({'q':q,'scenes':int((g>np.maximum(1e-6,q*j)).sum()),'scene_mean':p.mean(),'scene_median':np.median(p),'swap_weighted':counts.sum()/w.sum(),'beneficial_swaps':int(counts.sum()),'p_over_half':int((p>.5).sum())})
out['paired']={}
for key in ['minADE','minFDE','miss']:
    b=np.array([float(index[s['scene_id'],'baseline'][key]) for s in eligible]); a=np.array([float(index[s['scene_id'],'exact_r1'][key]) for s in eligible]); d=b-a
    if key=='minADE':
        np.testing.assert_allclose(d,g,rtol=1e-10,atol=1e-12); np.testing.assert_allclose(b,j)
    out['paired'][key]={'baseline':b.mean(),'oracle':a.mean(),'gain':d.mean(),'relative':d.mean()/b.mean(),'improved':int((d>1e-6).sum()),'worse':int((d< -1e-6).sum()),'unchanged':int((abs(d)<=1e-6).sum()),'baseline_sum':b.sum(),'oracle_sum':a.sum()}
out['buckets']=[]
for bucket in sorted({s['pool_bucket'] for s in eligible}):
    ix=[i for i,s in enumerate(eligible) if s['pool_bucket']==bucket]
    out['buckets'].append({'bucket':bucket,'n':len(ix),'Gmean':g[ix].mean(),'Gmedian':np.median(g[ix]),'improve_scenes':int((g[ix]>1e-6).sum())})
out['top5']=[{'scene':eligible[i]['scene_id'],'N':int(eligible[i]['N']),'J0':j[i],'G1':g[i]} for i in np.argsort(g)[-5:][::-1]]
# Reconcile supplied 224-scene aggregate against the paired rows.
for r in read('trajectory_summary.csv'):
    rr=[m for m in metrics if m['method']==r['method']]
    assert len(rr)==int(r['scenes'])
    np.testing.assert_allclose(np.mean([float(m[r['metric']]) for m in rr]),float(r['mean']),atol=1e-12)
print(json.dumps(out,ensure_ascii=False,indent=2,default=lambda x:x.item()))
