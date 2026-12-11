"""One-scene frozen inference orchestration and auditable result persistence."""
import hashlib
import json
import os
from pathlib import Path
import numpy as np

from .common import SCHEMA, load_pool, read_json, sha256, scene_seed, write_json
from .search import Evaluator, exact_one, conditional_stats, multi_search, matched_random


def ordering_check(score, subset, repetitions, rng):
    reference = score(subset)['J']
    values = []
    permutations = []
    for _ in range(repetitions):
        order = tuple(int(i) for i in rng.permutation(subset))
        values.append(score(order)['J'])
        permutations.append(order)
    return dict(subset=subset, canonical_J=reference, permutation_J=values,
                permutations=permutations,
                variance=float(np.var(values)) if values else None,
                max_abs_delta=float(np.max(np.abs(np.array(values)-reference))) if values else None)


def run_scene(pool_path, model, output, options, signature):
    arrays, meta = load_pool(pool_path)
    destination = Path(output)/meta['scene_id']
    result_path = destination/'result.json'
    if result_path.exists():
        existing = read_json(result_path)
        if existing['run_signature'] != signature or existing['pool_sha256'] != meta['npz_sha256']:
            raise ValueError('Resume signature mismatch; choose a new output directory')
        if sha256(destination/'gains.npz') != existing['gains_sha256']:
            raise ValueError('Completed gain matrix hash mismatch')
        return 'resumed'
    destination.mkdir(parents=True, exist_ok=True)
    score = model.bind(arrays, meta)
    baseline_subset = tuple(range(min(meta['K'], meta['N'])))
    baseline = score(baseline_subset)
    original_mapping = dict(score.mapping(baseline_subset), agents=arrays['baseline_agents'])
    original = score.score_mapping(original_mapping)
    repeats = [score(baseline_subset)['J'] for _ in range(options['baseline_repeats'])]
    noise = max(abs(value-baseline['J']) for value in repeats+[original['J']])
    if noise > options['epsilon_num']:
        raise ValueError(f'Baseline noise {noise} exceeds epsilon_num; investigate inference determinism')
    result = dict(schema=SCHEMA, scene_id=meta['scene_id'], pool_sha256=meta['npz_sha256'],
                  run_signature=signature, baseline=baseline, numerical_max_delta=noise,
                  status='complete', selected_metrics=[dict(method='baseline', **baseline)])
    if meta['N'] < meta['K']:
        # No invented agents/padding. Preserve the actual original baseline only.
        result.update(status='ineligible_N_less_than_K', stats={}, outside=[], search=[], random=[], ordering=[])
        gains = np.empty((meta['N'], 0))
    else:
        evaluate = Evaluator(meta['N'], meta['K'], score)
        evaluate.cache[baseline_subset] = baseline
        gains, best = exact_one(evaluate)
        stats, columns = conditional_stats(gains, baseline['J'], options['epsilon_num'])
        result.update(stats=stats, outside=columns, best_one=best,
                      r1_subsets=int(gains.size), search=[], random=[], ordering=[])
        result['selected_metrics'].append(dict(method='exact_r1', **evaluate(best)))
        if options['level2']:
            for cutoff in options['cutoffs']:
                search = multi_search(evaluate, cutoff, options['max_r'], options['exact_limit'], options['beam_width'])
                result['search'].extend(search)
                result['random'].extend(matched_random(evaluate, search, options['random_repeats'],
                                                       scene_seed(options['seed']+(cutoff or 0), meta['scene_id'])))
                for row in search:
                    if row['r'] >= 2:
                        result['selected_metrics'].append(dict(method=f"{row['method']}_r{row['r']}_{row['cutoff']}",
                                                               **evaluate(row['best_subset'])))
        if options['ordering_repeats']:
            rng = np.random.default_rng(scene_seed(options['seed'], meta['scene_id']))
            for label, subset in [('baseline', baseline_subset), ('exact_r1', best)]:
                result['ordering'].append(dict(method=label,
                    **ordering_check(score, subset, options['ordering_repeats'], rng)))
        result['unique_canonical_subsets'] = len(evaluate.cache)
    # Result JSON is the completion marker. Interrupted scenes restart, never skip.
    with (destination/'gains.tmp').open('wb') as handle:
        np.savez_compressed(handle, D=gains,
                            out_tokens=np.asarray(meta['agent_tokens'][:meta['K']], dtype=str),
                            in_tokens=np.asarray(meta['agent_tokens'][meta['K']:], dtype=str))
    (destination/'gains.tmp').replace(destination/'gains.npz')
    result['gains_sha256'] = sha256(destination/'gains.npz')
    write_json(result_path, result)
    return result['status']


def run(pools, checkpoint, output, device, options, vae_weights=None, z_stats=None, scene_ids=None):
    # Must be set before CUDA context initialization.
    os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
    from .model import FrozenSkillFormer
    import torch
    repository = Path(__file__).resolve().parent.parent
    provenance = dict(options=options, checkpoint_sha256=sha256(checkpoint), device=device,
                      torch_version=torch.__version__, numpy_version=np.__version__,
                      vae_sha256=sha256(vae_weights) if vae_weights else None,
                      z_stats_sha256=sha256(z_stats) if z_stats else None,
                      code_sha256={str(p.relative_to(repository)): sha256(p) for p in
                                   list(sorted(Path(__file__).parent.glob('*.py'))) +
                                   list(sorted((repository/'Wayformer').glob('*.py')))})
    signature = hashlib.sha256(json.dumps(provenance, sort_keys=True).encode()).hexdigest()
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    manifest = output/'run_manifest.json'
    if manifest.exists() and read_json(manifest)['signature'] != signature:
        raise ValueError('Output directory belongs to another run configuration')
    model = FrozenSkillFormer(checkpoint, device, vae_weights, z_stats, options['seed'])
    write_json(manifest, dict(signature=signature, **provenance))
    files = sorted(Path(pools).glob('*.npz'))
    if scene_ids is not None:
        wanted = set(scene_ids)
        files = [p for p in files if p.stem in wanted]
        if {p.stem for p in files} != wanted:
            raise ValueError('Requested scene IDs are missing from pools')
    if not files:
        raise ValueError('No extracted pools')
    for file in files:
        print(file.stem, run_scene(file, model, output, options, signature), flush=True)
