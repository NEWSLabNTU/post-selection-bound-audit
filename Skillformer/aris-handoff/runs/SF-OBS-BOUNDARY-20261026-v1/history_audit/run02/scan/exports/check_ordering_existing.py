"""Place in the SkillFormer repository ROOT; consumes existing exact-r1 results."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import numpy as np


def probe(score, subset, expected, repeats, epsilon, rng):
    subset = tuple(subset)
    canonical = [float(score(subset)['J']) for _ in range(3)]
    if not np.isfinite(canonical).all():
        raise ValueError('Nonfinite canonical objective')
    drift = max(abs(v-expected) for v in canonical)
    if drift > epsilon:
        raise ValueError(f'Canonical J differs from saved r1 result by {drift}; tolerance {epsilon}')
    permutations, values = [], []
    for _ in range(repeats):
        order = tuple(int(i) for i in rng.permutation(subset))
        if len(set(order)) != len(subset) or set(order) != set(subset):
            raise ValueError('Permutation changed membership')
        value = float(score(order)['J'])
        if not np.isfinite(value):
            raise ValueError('Nonfinite permutation objective')
        permutations.append(order)
        values.append(value)
    delta = np.asarray(values)-canonical[0]
    return dict(canonical_J=canonical[0], canonical_repeats=canonical,
                saved_J=expected, replay_max_abs_delta=drift,
                repeat_range=max(canonical)-min(canonical), subset=subset,
                permutations=permutations, permutation_J=values,
                permutation_variance=float(np.var(values)),
                mean_abs_delta=float(np.abs(delta).mean()),
                max_abs_delta=float(np.abs(delta).max()),
                min_signed_delta=float(delta.min()), max_signed_delta=float(delta.max()),
                above_epsilon_count=int((np.abs(delta)>epsilon).sum()))


def self_test():
    from tempfile import TemporaryDirectory
    invariant = lambda s: {'J': float(sum(s))}
    r = probe(invariant, (0, 1, 2), 3., 20, 1e-6, np.random.default_rng(42))
    assert r['max_abs_delta'] == 0
    sensitive = lambda s: {'J': float(sum((i+1)*v for i,v in enumerate(s)))}
    r = probe(sensitive, (0, 1, 2), 8., 20, 1e-6, np.random.default_rng(42))
    assert r['max_abs_delta'] > 0
    assert all(set(p)=={0,1,2} for p in r['permutations'])
    try:
        probe(invariant, (0, 1, 2), 4., 20, 1e-6, np.random.default_rng(42))
    except ValueError:
        pass
    else:
        raise AssertionError('Replay mismatch was not rejected')
    print('PASS: invariant model, order-sensitive model, membership, replay guard')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--pools')
    parser.add_argument('--results')
    parser.add_argument('--scene-ids')
    parser.add_argument('--checkpoint')
    parser.add_argument('--vae-weights')
    parser.add_argument('--output')
    parser.add_argument('--device', default='cuda:0')
    parser.add_argument('--repeats', type=int, default=20)
    parser.add_argument('--epsilon-num', type=float, default=1e-6)
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    for key in ('pools','results','scene_ids','checkpoint','vae_weights','output'):
        if not getattr(args,key):
            parser.error(f'--{key.replace("_", "-")} is required')
    if args.repeats < 2 or args.epsilon_num < 0:
        parser.error('Need repeats >= 2 and epsilon-num >= 0')
    os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
    from diagnostics.common import read_json, write_json, write_csv, sha256, load_pool, scene_seed
    from diagnostics.model import FrozenSkillFormer
    import torch

    prior = read_json(Path(args.results)/'run_manifest.json')
    if sha256(args.checkpoint) != prior['checkpoint_sha256']:
        raise ValueError('Checkpoint differs from completed r1 run')
    if sha256(args.vae_weights) != prior['vae_sha256']:
        raise ValueError('VAE initialization weights differ from completed r1 run')
    if prior.get('z_stats_sha256') is not None:
        raise ValueError('This script expects the prior run to use checkpoint normalization buffers')
    if args.device != prior['device'] or torch.__version__ != prior['torch_version'] or np.__version__ != prior['numpy_version']:
        raise ValueError('Use the same device, Torch and NumPy versions as the original run')
    for path, expected in prior['code_sha256'].items():
        # Normalize paths if a manifest was originally written on Windows.
        path = Path(path.replace('\\', '/'))
        if sha256(path) != expected:
            raise ValueError(f'Code changed since r1: {path}')
    ids = read_json(args.scene_ids)
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Empty or duplicate scene IDs')
    cfg = dict(prior_signature=prior['signature'], repeats=args.repeats,
               epsilon_num=args.epsilon_num, seed=args.seed, device=args.device,
               script_sha256=sha256(__file__), scene_ids=ids)
    signature = hashlib.sha256(json.dumps(cfg,sort_keys=True).encode()).hexdigest()
    output = Path(args.output)
    output.mkdir(parents=True,exist_ok=True)
    manifest = output/'ordering_manifest.json'
    if manifest.exists() and read_json(manifest)['signature'] != signature:
        raise ValueError('Ordering configuration changed; use a new output directory')
    write_json(manifest,dict(signature=signature,**cfg))
    model = FrozenSkillFormer(args.checkpoint, args.device, args.vae_weights, seed=args.seed)
    rows=[]
    skipped=0
    for scene_id in ids:
        arrays, meta = load_pool(Path(args.pools)/(scene_id+'.npz'))
        result_path=Path(args.results)/scene_id/'result.json'
        result=read_json(result_path)
        if result['scene_id']!=scene_id or result['run_signature']!=prior['signature'] or result['pool_sha256']!=meta['npz_sha256']:
            raise ValueError(f'Pool/result provenance mismatch: {scene_id}')
        if meta['N']<=meta['K']:
            skipped+=1
            continue
        if result['status']!='complete':
            raise ValueError(f'Incomplete r1: {scene_id}')
        destination=output/(scene_id+'.json')
        if destination.exists():
            saved=read_json(destination)
            if saved['signature']!=signature or saved['result_sha256']!=sha256(result_path):
                raise ValueError(f'Resume mismatch: {scene_id}')
            print(scene_id,'resumed',flush=True)
        else:
            score=model.bind(arrays,meta)
            metric={r['method']:r for r in result['selected_metrics']}
            subsets={'baseline':tuple(range(meta['K'])), 'exact_r1':tuple(result['best_one'])}
            if any(len(s)!=meta['K'] or len(set(s))!=meta['K'] or tuple(sorted(s))!=s
                   or any(i<0 or i>=meta['N'] for i in s) for s in subsets.values()):
                raise ValueError('Invalid saved subset')
            saved=dict(signature=signature, scene_id=scene_id, result_sha256=sha256(result_path),
                       G1=result['stats']['G1'], methods={})
            for name,subset in subsets.items():
                saved['methods'][name]=probe(score,subset,float(metric[name]['J']),args.repeats,
                    args.epsilon_num,np.random.default_rng(scene_seed(args.seed,scene_id+name)))
            write_json(destination,saved)
            print(scene_id,'ordering_complete',flush=True)
        for name,r in saved['methods'].items():
            rows.append(dict(scene_id=scene_id,method=name,G1=saved['G1'],
                **{k:v for k,v in r.items() if k not in ('canonical_repeats','subset','permutations','permutation_J')}))
    write_csv(output/'ordering_summary.csv',rows)
    summary=[]
    for name in ('baseline','exact_r1'):
        group=[r for r in rows if r['method']==name]
        if group:
            maxima=np.array([r['max_abs_delta'] for r in group])
            summary.append(dict(method=name,scenes=len(group),
                scenes_above_epsilon=int((maxima>args.epsilon_num).sum()),
                median_max_abs_delta=float(np.median(maxima)),
                p95_max_abs_delta=float(np.quantile(maxima,.95)),
                maximum_abs_delta=float(maxima.max()),
                replay_max_abs_delta=max(r['replay_max_abs_delta'] for r in group),
                scenes_order_delta_ge_G1=sum(r['G1']>args.epsilon_num and r['max_abs_delta']>=r['G1'] for r in group)))
    write_json(output/'ordering_overview.json',dict(skipped_N_le_K=skipped,methods=summary))
    print(json.dumps(dict(skipped_N_le_K=skipped,methods=summary),indent=2))


if __name__=='__main__':
    main()
