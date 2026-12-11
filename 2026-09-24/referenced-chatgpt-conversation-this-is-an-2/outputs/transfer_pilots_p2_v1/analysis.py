"""Token-aligned, paired descriptive summaries without any model inference."""
from pathlib import Path
import numpy as np

from .common import align_matrix,load_pool,read_json,sha256,validate_panel,write_csv,write_json
from .core import action,cluster_summary,transfer_row


def load_result(root, model, entry, meta, panel):
    folder=Path(root)/model/entry['scene_id']
    r=read_json(folder/'result.json')
    manifest=read_json(Path(root)/model/'run_manifest.json')
    if r.get('status') != 'complete' or r['panel_signature'] != panel['signature']:
        raise ValueError('Incomplete or wrong-panel result: '+str(folder))
    if r.get('scene_id') != entry['scene_id'] or r.get('model') != model:
        raise ValueError('Result scene/model identity differs')
    if r['signature'] != manifest['signature'] or r['pool_sha256'] != entry['pool_sha256']:
        raise ValueError('Result provenance differs: '+str(folder))
    if r.get('metadata_sha256') != entry['metadata_sha256']:
        raise ValueError('Result metadata hash differs')
    if sha256(folder/'gains.npz') != r['gains_sha256']:
        raise ValueError('Corrupt gain matrix: '+str(folder))
    with np.load(folder/'gains.npz',allow_pickle=False) as z:
        D=align_matrix(z['D'],z['out_tokens'],z['in_tokens'],meta)
    if D.size != r['r1_subsets']:
        raise ValueError('Expected full action-domain enumeration')
    j=r['baseline_ADE']
    if not np.isfinite(j) or j<0 or np.any(j-D < -panel['decision_epsilon_m']):
        raise ValueError('Result contains impossible trajectory errors')
    return D,r


def summarize(args):
    panel=validate_panel(args.panel,args.pools)
    ids=list(args.models)
    if len(set(ids)) != len(ids) or len(ids) < 2:
        raise ValueError('At least two distinct model IDs required')
    groups=sorted({e['group'] for e in panel['entries']})
    rng=np.random.default_rng(panel['seed'])
    draws=rng.integers(0,len(groups),size=(args.bootstrap,len(groups)))
    rows=[];sensitivity=[];meta_by_id={}
    all_data={}
    eps=panel['decision_epsilon_m']
    for entry in panel['entries']:
        _,meta=load_pool(Path(args.pools)/(entry['scene_id']+'.npz'))
        data={m:load_result(args.results,m,entry,meta,panel) for m in ids}
        meta_by_id[entry['scene_id']]=meta
        all_data[entry['scene_id']]=data
        for m,(D,r) in data.items():
            g=action(D,eps)[1];j=r['baseline_ADE']
            sensitivity.append(dict(scene_id=entry['scene_id'],group=entry['group'],model=m,
                N=entry['N'],K=entry['K'],J0=j,G1=g,G1_over_J0=g/j if j>eps else None,
                beneficial_swap_fraction=float((D>eps).mean()),
                uniform_swap_expected_gain=float(D.mean()),source_active=action(D,eps)[0] is not None))
        for source in ids:
            for target in ids:
                if source==target:continue
                A,ra=data[source];B,rb=data[target]
                rows.append(transfer_row(source,target,A,B,ra['baseline_ADE'],rb['baseline_ADE'],entry,meta,eps))
    directions={}
    for source in ids:
        for target in ids:
            if source==target:continue
            rs=[r for r in rows if r['source']==source and r['target']==target]
            result=cluster_summary(rs,draws,groups)
            # Predeclared descriptive baseline/pool strata, never used to choose panel.
            strata={}
            for label,lo,hi in [('ADE_lt_0.1',0,.1),('ADE_0.1_0.2',.1,.2),
                                ('ADE_0.2_0.4',.2,.4),('ADE_ge_0.4',.4,float('inf'))]:
                subset=[r for r in rs if lo<=r['target_baseline_ADE']<hi]
                from .core import aggregate
                strata[label]=aggregate(subset)
            result['target_baseline_strata']=strata
            result['pool_size_strata']={label:aggregate([r for r in rs if lo<=r['N']<hi])
                for label,lo,hi in [('N19_39',19,40),('N40_59',40,60),('N60_plus',60,float('inf'))]}
            directions[source+'->'+target]=result
    normalized_contrasts={}
    for i,ma in enumerate(ids):
        for mb in ids[i+1:]:
            paired=[]
            for e in panel['entries']:
                da,ra=all_data[e['scene_id']][ma];db,rb=all_data[e['scene_id']][mb]
                ja,jb=ra['baseline_ADE'],rb['baseline_ADE']
                if min(ja,jb)<=eps:continue
                x=action(da,eps)[1]/ja-action(db,eps)[1]/jb
                paired.append(dict(group=e['group'],delta=x))
            by_group={g:[r['delta'] for r in paired if r['group']==g] for g in groups}
            boot=[]
            for indices in draws:
                vals=[v for index in indices for v in by_group[groups[index]]]
                if vals:boot.append(float(np.mean(vals)))
            normalized_contrasts[ma+'-'+mb]=dict(n=len(paired),
                mean_paired_G1_over_J0_difference=float(np.mean([r['delta'] for r in paired])) if paired else None,
                descriptive_recording_ci95=np.percentile(boot,[2.5,97.5]).tolist() if boot else None)
    summary=dict(protocol=panel['protocol'],panel_signature=panel['signature'],scenes=len(panel['entries']),
        recording_groups=len(groups),models=ids,decision_epsilon_m=eps,bootstrap_repetitions=args.bootstrap,
        objective='top-score single-trajectory ego XY ADE; SkillFormer has one mode',
        directions=directions,normalized_sensitivity_contrasts=normalized_contrasts,
        interpretation='Exploratory oracle-effect alignment on this fixed panel and fixed checkpoints; '
                       'does not establish causal agent value, deployable selection or skill-latent mechanism.')
    dest=Path(args.output);dest.mkdir(parents=True,exist_ok=True)
    write_csv(dest/'transfer_per_scene.csv',rows)
    write_csv(dest/'sensitivity_per_scene.csv',sensitivity)
    write_json(dest/'summary.json',summary)
    table=[]
    for direction,r in directions.items():
        table.append(dict(direction=direction,**r['all']))
    write_csv(dest/'transfer_summary.csv',table)
    # Both transfer heatmaps and per-direction scatterplots can be made from these CSVs.
    write_json(dest/'figure_data.json',dict(panel_signature=panel['signature'],
        transfer_matrix=table,normalized_contrasts=normalized_contrasts,
        data_files=['transfer_per_scene.csv','sensitivity_per_scene.csv']))
    print('Verified',len(panel['entries']),'shared scenes;',len(directions),'directions')
    print('Summary:',dest/'summary.json')
