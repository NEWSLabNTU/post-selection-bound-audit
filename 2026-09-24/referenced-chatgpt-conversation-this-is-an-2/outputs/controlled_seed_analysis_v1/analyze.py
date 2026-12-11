"""Recompute received results; added tail diagnostics are post-hoc descriptive only."""
import csv
import json
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'outputs'))
from controlled_seed_diagnostics_v1._engine.common import read_json,sha256,digest_json,load_pool
from controlled_seed_diagnostics_v1.result_checks import load_manifest,load_result
from controlled_seed_diagnostics_v1.statistics import top_actions,scene_metrics,direction_summary,spearman,cluster_mean

received=ROOT/'work/controlled_seed_received_v1/controlled_seed_diagnostic_workspace_v1'
prior=ROOT/'work/confirmation_received_v1'
destination=Path(__file__).parent
binding=read_json(received/'binding.json')
assert binding['signature']==digest_json({k:v for k,v in binding.items() if k!='signature'})
assert sha256(received/'models.json')==binding['models_sha256']
assert sha256(prior/'panel/panel.json')==binding['panel_sha256']
panel=read_json(prior/'panel/panel.json')
assert panel['signature']==binding['panel_signature']
summary=read_json(received/'tables/summary.json')
input_audit=read_json(received/'tables/input_audit.json')
assert input_audit['binding_sha256']==sha256(received/'binding.json')
ids=summary['models']
manifests={mid:load_manifest(received/'runs',mid,panel)[0] for mid in ids}
for mid,m in manifests.items():
    assert m['checkpoint_sha256']==binding['completed_records'][mid]['checkpoint_sha256']
assert len(panel['entries'])==len({e['group'] for e in panel['entries']})==100
bootstrap=read_json(received/'tables/bootstrap_plan.json')
groups=sorted(e['group'] for e in panel['entries'])
draws=np.asarray(bootstrap['draws'],dtype=int)
assert bootstrap['groups']==groups
assert np.array_equal(draws,np.random.default_rng(panel['selection_seed']).integers(0,100,size=(2000,100)))
audit_by_scene={r['scene_id']:r for r in input_audit['scene_records']}
rows=[]
structure_rows=[]
component_rows=[]
sensitivity_rows=[]
verified_swaps=0
for e in panel['entries']:
    pool=prior/'pools'/(e['scene_id']+'.npz')
    assert sha256(pool)==e['pool_sha256'] and sha256(pool.with_suffix('.json'))==e['metadata_sha256']
    _,meta=load_pool(pool)
    cache={mid:load_result(received/'runs',mid,e,meta,panel,manifests[mid]) for mid in ids}
    parts={}
    for mid,(D,_,_) in cache.items():
        mu=D.mean();a=D.mean(axis=1)-mu;b=D.mean(axis=0)-mu
        h=D-mu-a[:,None]-b[None,:]
        assert np.max(np.abs(mu+a[:,None]+b[None,:]+h-D))<1e-12
        total=np.square(D-mu).sum()
        parts[mid]=(a,b,h)
        structure_rows.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,
            outgoing_fraction=float(np.square(a).sum()*D.shape[1]/total),
            incoming_fraction=float(np.square(b).sum()*D.shape[0]/total),
            pairing_fraction=float(np.square(h).sum()/total)))
        base=cache[mid][1]
        headroom=max(0.,float(D.max()))
        verified_swaps+=D.size
        sensitivity_rows.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,
            baseline_ADE_m=base,G1_m=headroom,G1_over_J0=headroom/base if base>1e-5 else None,
            uniform_gain_m=float(D.mean())))
    for mid,(_,_,r) in cache.items():
        stored=audit_by_scene[e['scene_id']]['results'][mid]
        assert r['result_sha256']==stored['result_sha256'] and r['gains_sha256']==stored['gains_sha256']
    for source,target in (ids,ids[::-1]):
        A,ja,_=cache[source];B,jb,_=cache[target]
        selected,details=top_actions(A)
        o,i=np.unravel_index(selected,A.shape)
        ao,bi,h=parts[target]
        outgoing=float(ao[o].mean());incoming=float(bi[i].mean());pairing=float(h[o,i].mean())
        assert np.isclose(outgoing+incoming+pairing,float(B.ravel()[selected].mean()-B.mean()),atol=1e-12)
        component_rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,
            outgoing_lift_m=outgoing,incoming_lift_m=incoming,pairing_lift_m=pairing,
            fixed_out_random_in_advantage_m=incoming+pairing,
            fixed_in_random_out_advantage_m=outgoing+pairing,
            outgoing_spearman=spearman(parts[source][0],ao),incoming_spearman=spearman(parts[source][1],bi)))
        rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,
                         **details,**scene_metrics(A,B,ja,jb,selected,1e-5)))


def close(a,b):
    if isinstance(a,dict):
        assert set(a)==set(b)
        for k in a: close(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b): close(x,y)
    elif isinstance(a,(float,int)) and not isinstance(a,bool):
        assert np.isclose(a,b,atol=1e-12,rtol=1e-12),(a,b)
    else: assert a==b,(a,b)

assert verified_swaps==67248
for mid in ids:
    rs=[r for r in sensitivity_rows if r['model']==mid]
    for key in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m'):
        close(cluster_mean(rs,key,groups,draws),summary['model_sensitivity'][mid][key])
    assert sum(r['G1_m']>1e-5 for r in rs)==summary['positive_G1_scenes'][mid]
per_model={mid:{r['scene_id']:r for r in sensitivity_rows if r['model']==mid} for mid in ids}
for key in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m'):
    paired=[]
    for e in panel['entries']:
        x,y=(per_model[mid][e['scene_id']][key] for mid in ids)
        paired.append(dict(group=e['group'],delta=x-y if x is not None and y is not None else None))
    close(cluster_mean(paired,'delta',groups,draws),summary['paired_model_difference']['measures'][key])


with (received/'tables/transfer_per_scene.csv').open(encoding='utf-8-sig',newline='') as f:
    stored={(r['scene_id'],r['source']):r for r in csv.DictReader(f)}
for r in rows:
    old=stored[(r['scene_id'],r['source'])]
    for key in ('spearman','top5_gain_m','uniform_gain_m','top5_excess_over_uniform_m',
                'top5_gain_over_J0','top5_excess_over_uniform_over_J0'):
        assert np.isclose(r[key],float(old[key]),atol=1e-12,rtol=1e-12)

extra={}
influence=[]
for source,target in (ids,ids[::-1]):
    name=source+'->'+target
    current=[r for r in rows if r['source']==source]
    close(direction_summary(current,groups,draws),summary['directions'][name])
    direction={}
    for key in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0'):
        values=np.asarray([r[key] for r in current])
        loo=(values.sum()-values)/99
        sorted_v=np.sort(values)
        direction[key]=dict(mean=float(values.mean()),median=float(np.median(values)),
            q05_q25_q75_q95=np.percentile(values,[5,25,75,95]).tolist(),
            minimum=float(values.min()),maximum=float(values.max()),positive=int((values>0).sum()),
            leave_one_parent_out_mean_range=[float(loo.min()),float(loo.max())],
            remove_largest_5_mean=float(sorted_v[:-5].mean()),
            remove_largest_10_mean=float(sorted_v[:-10].mean()),
            symmetric_5pct_trimmed_mean=float(sorted_v[5:-5].mean()),
            largest_5_sum_over_net_sum=float(sorted_v[-5:].sum()/values.sum()))
        if key=='top5_gain_m':
            for index in np.argsort(-values)[:10]:
                influence.append(dict(direction=name,scene_id=current[int(index)]['scene_id'],
                    U_m=float(values[index]),target_baseline_ADE_m=current[int(index)]['target_baseline_ADE_m'],
                    U_over_J0=current[int(index)]['top5_gain_over_J0']))
    u=np.asarray([r['top5_gain_m'] for r in current])
    base=np.asarray([r['target_baseline_ADE_m'] for r in current])
    direction['reduction_of_mean_ADE']=float(u.mean()/base.mean())
    direction['mean_transferred_ADE_m']=float((base-u).mean())
    extra[name]=direction
structure={mid:{key:cluster_mean([r for r in structure_rows if r['model']==mid],key,groups,draws)
                for key in ('outgoing_fraction','incoming_fraction','pairing_fraction')} for mid in ids}
components={source+'->'+target:{key:cluster_mean([r for r in component_rows if r['source']==source],key,groups,draws)
    for key in ('outgoing_lift_m','incoming_lift_m','pairing_lift_m','fixed_out_random_in_advantage_m',
                'fixed_in_random_out_advantage_m','outgoing_spearman','incoming_spearman')}
    for source,target in (ids,ids[::-1])}
by_source={mid:{r['scene_id']:r for r in rows if r['source']==mid} for mid in ids}
both=sum(by_source[ids[0]][e['scene_id']]['top5_gain_m']>1e-5
         and by_source[ids[1]][e['scene_id']]['top5_gain_m']>1e-5 for e in panel['entries'])
audit=dict(archive_sha256='bcc95373c513545365cb6535f664fa817c6814c851bea3f1b7ec70ea2ebc3757',
    verified_complete_scene_matrices=200,verified_swaps=67248,raw_to_csv_and_summary_recomputed=True,
    numerical_tolerance_for_recomputation=1e-12,bootstrap_draws_exactly_reproduced=True,
    input_pool_checksums_matched_original_backup=True,
    weights_not_in_archive='Final checkpoint binaries and training complete files not bundled; bound fingerprints are retained, not independently rehashed locally.',
    posthoc_diagnostics='Tail deletion and trimming are sensitivity descriptions, never replacements for full-panel estimates.',
    extra=extra,posthoc_structure=structure,posthoc_components=components,both_directions_beneficial_scenes=both)
(destination/'audit_and_distribution.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
with (destination/'largest_gain_scenes.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(influence[0]));writer.writeheader();writer.writerows(influence)
print(json.dumps(extra,ensure_ascii=False,indent=2))
print('POSTHOC STRUCTURE',json.dumps(structure))
print('POSTHOC COMPONENTS',json.dumps(components))
print('BOTH DIRECTIONS BENEFICIAL',both)
print('Passed: raw matrices, repeat checks, CSV, summary, input hashes and bootstrap plan.')
