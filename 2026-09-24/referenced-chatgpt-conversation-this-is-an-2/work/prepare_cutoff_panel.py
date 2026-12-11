"""Deterministic design-only selection; does not use model gains or run inference."""
import csv, hashlib, json, math, random, tarfile
from pathlib import Path

src=Path(r'C:/Users/12254/Downloads/skillformer_r2_results_backup.tar.gz')
out=Path('outputs/cutoff_sensitivity_v1');out.mkdir(parents=True,exist_ok=True)
seed=20260926
with tarfile.open(src) as tar:
    def read(name): return json.load(tar.extractfile(name))
    ids=read('diagnostic_r2_full_ids.json')
    meta={sid:read('diagnostic_pools_val_v1/'+sid+'.json') for sid in ids}
    groups={'N41_60':sorted(s for s in ids if 40<meta[s]['N']<=60),
            'N61_80':sorted(s for s in ids if 60<meta[s]['N']<=80),
            'N81_plus':sorted(s for s in ids if meta[s]['N']>80)}
    rng=random.Random(seed)
    selected={label:sorted(rng.sample(pool,4)) for label,pool in groups.items()}
    rows=[]
    for label,chosen in selected.items():
        for sid in chosen:
            m=meta[sid];n=m['N'];k=m['K']
            counts={str(c):math.comb(k,2)*math.comb(min(n,c)-k,2) for c in (40,60,n)}
            rows.append(dict(scene_id=sid,stratum=label,N=n,K=k,stratum_population=len(groups[label]),
                stratum_sample=4,population_weight=len(groups[label])/4,
                r2_40=counts['40'],r2_60=counts['60'],r2_full=counts[str(n)],
                full_r1=k*(n-k),pool_sha256=m['npz_sha256']))
    # Pin existing reference records only after outcome-blind scene selection.
    for row in rows:
        sid=row['scene_id']
        paths=[f'{root}/{sid}/result.json' for root in ['diagnostic_r2_cloud_replay_v1','diagnostic_r2_pilot_v1']]
        path=next(p for p in paths if p in tar.getnames())
        content=tar.extractfile(path).read()
        row['reference_40_path']=path
        row['reference_40_sha256']=hashlib.sha256(content).hexdigest()

panel_ids=sorted(row['scene_id'] for row in rows)
(out/'scene_ids.json').write_text(json.dumps(panel_ids,indent=2)+'\n',encoding='utf-8')
with (out/'panel_counts.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
total_full=sum(r['r2_full'] for r in rows)
manifest=dict(seed=seed,sampling='Python random.Random; sorted scene IDs; sample 4 without replacement per N stratum; ordered strata N41_60,N61_80,N81_plus',
    source_archive_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
    population_counts={k:len(v) for k,v in groups.items()},sample_counts={k:len(v) for k,v in selected.items()},
    selection_uses_outcomes=False,cutoffs=[40,60,'full'],new_run_cutoffs=[60,'full'],
    exact_limit=500000,max_r=2,total_r2_40=sum(r['r2_40'] for r in rows),
    total_r2_60=sum(r['r2_60'] for r in rows),total_r2_full=total_full,
    total_new_r2_unique_forward_calls=total_full,
    total_r1_forward_calls=sum(r['full_r1'] for r in rows),
    maximum_full_r2=max(r['r2_full'] for r in rows),
    rough_hours_from_pilot=total_full/32130*456.727/3600,
    scope='N>40 population of 106 scenes; descriptive pilot, not proof of saturation; N<=40 already full',
    metrics=['G2(60)-G2(40)','G2(full)-G2(60)','G2(full)-G2(40)'],
    reporting='Per-scene values and by-stratum summaries primary. Equal-stratum unweighted pooled mean is not representative of population mix; if estimating N>40 mean use stratum population weights 59/106,24/106,23/106.',
    numerical_thresholds=[1e-6,1e-5],practical_threshold_relative_to_baseline=0.02,
    baseline_cross_run_comparison='compare J0 and full r1 G and subset against saved cutoff40 run before interpretation; 1e-5 is an observed-data screening threshold, not a guaranteed bound',
    rows=rows)
(out/'panel_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in manifest.items() if k!='rows'},indent=2))
print([(r['scene_id'],r['N'],r['r2_full']) for r in rows])
