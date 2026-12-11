import json,tarfile,io,hashlib
from pathlib import Path
from collections import Counter
import numpy as np

source=Path(r'C:/Users/12254/Downloads')
allrows=json.loads((source/'level3e_selected_actions.json').read_text(encoding='utf-8'))
summary=json.loads((source/'level3e_summary.json').read_text(encoding='utf-8'))
meta={s['scene_id']:s for s in summary['protocol']['scenes']}
rows=[dict(x) for x in allrows if x['method']=='history_probe']
with tarfile.open(source/'skillformer_r2_results_backup.tar.gz') as t:
    for x in rows:
        sid=x['scene_id']
        with np.load(io.BytesIO(t.extractfile(f'diagnostic_r1_val_v1/{sid}/gains.npz').read())) as a:d=a['D']
        m=json.load(t.extractfile(f'diagnostic_pools_val_v1/{sid}.json'))
        x.update(N=m['N'],timestamp_us=m['timestamp_us'])
        if x['abstained']:continue
        o=x['out_rank']-1;i=x['in_rank']-19
        assert x['gain']==float(d[o,i])
        ro=float(d[o,:].max());co=float(d[:,i].max())
        x.update(fixed_out_best_gain=ro,fixed_in_best_gain=co,
                 fixed_out_has_benefit=ro>1e-5,fixed_in_has_benefit=co>1e-5,
                 regret_fix_out=max(0,ro)-x['gain'],regret_fix_in=max(0,co)-x['gain'],
                 selected_actual_percentile=float(np.mean(d<=x['gain'])),
                 all_swap_positive_fraction=float(np.mean(d>1e-5)),
                 prediction_error=x['predicted_gain']-x['gain'])

active=[x for x in rows if not x['abstained']]
bad=[x for x in active if x['gain']< -1e-5]
good=[x for x in active if x['gain']>1e-5]
def aggregate(rs):
    return dict(n=len(rs),mean_gain=float(np.mean([r['gain'] for r in rs])),
        mean_predicted=float(np.mean([r['predicted_gain'] for r in rs])),
        improved=sum(r['gain']>1e-5 for r in rs),worsened=sum(r['gain']< -1e-5 for r in rs),
        sum_gain=float(sum(r['gain'] for r in rs)))
groups=[]
for group in sorted({x['group'] for x in rows}):
    rs=[r for r in rows if r['group']==group]
    groups.append(dict(group=group,**aggregate(rs),gross_harm=float(sum(max(0,-r['gain']) for r in rs)),
                       time_span_seconds=(max(r['timestamp_us'] for r in rs)-min(r['timestamp_us'] for r in rs))/1e6))
gross_harm=sum(-r['gain'] for r in bad);gross_benefit=sum(r['gain'] for r in good)
ordered_bad=sorted(bad,key=lambda r:r['gain'])
ordered_groups=sorted(groups,key=lambda r:-r['gross_harm'])
predbins=[]
for k,rs in enumerate(np.array_split(sorted(active,key=lambda r:r['predicted_gain']),4)):
    rs=list(rs);predbins.append(dict(bin=k+1,pred_min=min(r['predicted_gain'] for r in rs),pred_max=max(r['predicted_gain'] for r in rs),**aggregate(rs)))
stats=dict(scenes=len(rows),active=len(active),gross_harm=gross_harm,gross_benefit=gross_benefit,
    top2_harm_share=sum(-r['gain'] for r in ordered_bad[:2])/gross_harm,
    top5_harm_share=sum(-r['gain'] for r in ordered_bad[:5])/gross_harm,
    top10_harm_share=sum(-r['gain'] for r in ordered_bad[:10])/gross_harm,
    top2_groups_harm_share=sum(r['gross_harm'] for r in ordered_groups[:2])/gross_harm,
    top5_groups_harm_share=sum(r['gross_harm'] for r in ordered_groups[:5])/gross_harm,
    mean_predicted_active=float(np.mean([r['predicted_gain'] for r in active])),
    mean_actual_active=float(np.mean([r['gain'] for r in active])),
    prediction_actual_correlation=float(np.corrcoef([r['predicted_gain'] for r in active],[r['gain'] for r in active])[0,1]),
    descriptive_prediction_quartiles=predbins,
    harmful_choices=dict(n=len(bad),fixed_out_has_benefit=sum(r['fixed_out_has_benefit'] for r in bad),
                         fixed_in_has_benefit=sum(r['fixed_in_has_benefit'] for r in bad),
                         both_have_benefit=sum(r['fixed_out_has_benefit'] and r['fixed_in_has_benefit'] for r in bad),
                         neither_has_benefit=sum(not r['fixed_out_has_benefit'] and not r['fixed_in_has_benefit'] for r in bad)),
    conditional_oracle_means=dict(fixed_out_best_with_baseline=float(np.mean([max(0,r['fixed_out_best_gain']) for r in active])),
                                 fixed_in_best_with_baseline=float(np.mean([max(0,r['fixed_in_best_gain']) for r in active]))),
    all_selected_percentile_mean=float(np.mean([r['selected_actual_percentile'] for r in active])),
    groups_by_harm=ordered_groups,
    worst_scenes=ordered_bad[:10])
out=Path('outputs/level3e_error_analysis');out.mkdir(parents=True,exist_ok=True)
(out/'error_summary.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
(out/'scene_error_details.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in stats.items() if k not in ['groups_by_harm','worst_scenes']},ensure_ascii=False,indent=2))
print('Top harmed groups',json.dumps(ordered_groups[:5],ensure_ascii=False,indent=2))
