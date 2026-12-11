"""Fixed Top-5% confirmation estimands with shared recording bootstrap draws."""
from pathlib import Path
import numpy as np

from ._engine.common import load_pool, write_csv, write_json
from .common import read_json, require, sha256, verify_signature
from .deployment import MODEL_IDS, verify_config
from .result_checks import load_manifest, load_result
from .run import validate_confirmation_panel, compare_identity, native_sources, code_fingerprints
from .statistics import (BOOTSTRAP_REPETITIONS, direction_summary, paired_contrast,
                         scene_metrics, top_actions)


def analyze_cache(panel, cache):
    rows, selected_rows = [], []
    for entry, meta, data in cache:
        A, ja, _ = data[MODEL_IDS[0]]
        selected, details = top_actions(A)
        for target in MODEL_IDS[1:]:
            B, jb, _ = data[target]
            rows.append(dict(scene_id=entry['scene_id'], group=entry['group'],
                source=MODEL_IDS[0], target=target, N=entry['N'], K=entry['K'], swaps=int(A.size),
                **details, **scene_metrics(A, B, ja, jb, selected, panel['decision_epsilon_m'])))
        for rank, index in enumerate(selected, 1):
            out, col = map(int, np.unravel_index(int(index), A.shape))
            selected_rows.append(dict(scene_id=entry['scene_id'], group=entry['group'],
                source_order_in_top_set=rank, out_rank=out+1, in_rank=entry['K']+col+1,
                out_token=meta['agent_tokens'][out], in_token=meta['agent_tokens'][entry['K']+col],
                source_gain_m=float(A[out,col]), target_v2_gain_m=float(data[MODEL_IDS[1]][0][out,col]),
                target_direct_gain_m=float(data[MODEL_IDS[2]][0][out,col]), selected_by_source_only=True))
    groups = sorted({e['group'] for e in panel['entries']})
    # Keep model RNG separate from the outcome-blind panel/bootstrap RNG.
    draws = np.random.default_rng(panel['selection_seed']).integers(0, len(groups),
        size=(BOOTSTRAP_REPETITIONS, len(groups)))
    by_target = {m: [r for r in rows if r['target']==m] for m in MODEL_IDS[1:]}
    directions = {MODEL_IDS[0]+'->'+m: direction_summary(by_target[m], groups, draws) for m in MODEL_IDS[1:]}
    contrast = paired_contrast(by_target[MODEL_IDS[1]], by_target[MODEL_IDS[2]], groups, draws)
    return rows, selected_rows, directions, contrast, groups, draws


def summarize(args):
    destination = Path(args.output).resolve()
    require(not destination.exists() or not any(destination.iterdir()),
            'Use a new empty summary directory; existing analyses are preserved')
    for source in (Path(args.results), Path(args.pools), Path(args.panel).parent):
        source = source.resolve()
        require(destination != source and source not in destination.parents and destination not in source.parents,
                'Summary must be separate from inputs')
    config, asset = verify_config(args.config)
    panel = validate_confirmation_panel(args.panel, args.pools)
    binding = verify_signature(read_json(Path(args.results)/'confirmation_binding.json'))
    require(binding['config_signature']==config['signature'] and binding['panel_signature']==panel['signature']
            and binding['config_file_sha256']==sha256(args.config) and binding['panel_file_sha256']==sha256(args.panel),
            'Confirmation inputs differ from the locked run')
    require(binding.get('code_sha256')==code_fingerprints(),'Confirmation/analysis code changed after inference')
    manifests, records = {}, {}
    for spec in config['models']:
        m = spec['id']
        manifests[m], records[m] = load_manifest(args.results, m, panel)
        expected = config['expected_models'][m]
        require(manifests[m]['checkpoint_sha256']==expected['checkpoint_sha256'] and
                manifests[m].get('vae_sha256')==expected.get('vae_sha256') and
                manifests[m].get('z_stats_sha256')==expected.get('z_stats_sha256'), 'Model assets changed')
        require(manifests[m]['model']==spec, 'Runtime model config differs from its lock')
        native_sources(spec, expected)
        require(manifests[m]['code_sha256']==expected['code_sha256'], 'Persisted native source inventory differs')
        compare_identity(manifests[m]['adapter'], expected['adapter'], spec,
                         expected.get('harness_sha256', {}).get('adapters.py'))
    cache, input_rows = [], []
    for entry in panel['entries']:
        _, meta = load_pool(Path(args.pools)/(entry['scene_id']+'.npz'))
        data = {m: load_result(args.results, m, entry, meta, panel, manifests[m]) for m in MODEL_IDS}
        require(all(r[2]['result_source']=='fresh_exact_r1' for r in data.values()),
                'New confirmation must never reuse old mini results')
        cache.append((entry, meta, data))
        input_rows.append(dict(scene_id=entry['scene_id'], group=entry['group'],
                               result_files={m:r[2] for m,r in data.items()}))
    rows, selected, directions, contrasts, groups, draws = analyze_cache(panel, cache)
    summary = dict(status='complete', protocol='independent_recording_transfer_confirmation_v1',
        scenes=len(panel['entries']), recording_groups=len(groups),
        full_r1_swaps_per_model=panel['total_r1_swaps'], models=list(MODEL_IDS),
        source=MODEL_IDS[0], targets=list(MODEL_IDS[1:]), panel_signature=panel['signature'],
        source_top_percent=5, cutoff='full eligible pool with original first-seen cap100',
        objective='single or native highest-score ego XY ADE', scene_weight='equal',
        directions=directions, paired_target_contrast=dict(left=MODEL_IDS[1],right=MODEL_IDS[2],
            sign='v2 minus direct on identical valid scenes', measures=contrasts),
        bootstrap_repetitions=BOOTSTRAP_REPETITIONS, bootstrap_seed=panel['selection_seed'],
        training_scope_evidence='User confirmed three models and VAE trained only on mini; exact historical sample manifests unrecovered',
        independence='Distinct parent recordings excluded against all known mini and observed caches',
        model_training=False, model_inference_performed_by_this_summary=False,
        old_exploratory_results_pooled=False,
        interpretation='Fixed-checkpoint, same-dataset independent-recording confirmation. U is actual gain over baseline; E is excess over exact uniform r1. Does not establish a deployable selector or a causal latent-head mechanism.')
    table = []
    for direction, content in directions.items():
        for key, value in content['measures'].items():
            interval = value['descriptive_recording_bootstrap_ci95']
            table.append(dict(direction=direction,measure=key,mean=value['mean'],
                ci95_low=interval[0] if interval else None,ci95_high=interval[1] if interval else None,
                valid_scenes=value['valid_scenes'],excluded_scenes=value['excluded_scenes']))
    destination.mkdir(parents=True, exist_ok=True)
    write_json(destination/'input_audit.json',dict(status='passed',asset_manifest_signature=asset['signature'],
        manifest_records=records, scene_records=input_rows,confirmation_binding_sha256=sha256(Path(args.results)/'confirmation_binding.json')))
    write_json(destination/'bootstrap_plan.json',dict(groups=groups,draws=draws,seed=panel['selection_seed']))
    write_csv(destination/'confirmation_per_scene.csv',rows)
    write_csv(destination/'selected_top5_actions.csv',selected)
    write_csv(destination/'confirmation_summary.csv',table)
    write_json(destination/'summary.json',summary)
    print('Verified shared confirmation scenes:', summary['scenes'], '| independent recordings:', len(groups), flush=True)
    print('Summary:', destination/'summary.json', flush=True)


def progress(args):
    panel = validate_confirmation_panel(args.panel, args.pools)
    for model in MODEL_IDS:
        root = Path(args.results)/model
        manifest_file = root/'run_manifest.json'
        if not manifest_file.exists():
            print(model, 'not started', flush=True)
            continue
        manifest, _ = load_manifest(args.results, model, panel)
        count, swaps = 0, 0
        for entry in panel['entries']:
            if not (root/entry['scene_id']/'result.json').exists():
                continue
            _, meta = load_pool(Path(args.pools)/(entry['scene_id']+'.npz'))
            D, _, _ = load_result(args.results,model,entry,meta,panel,manifest)
            count += 1
            swaps += D.size
        print(model, 'verified complete %d/%d scenes | %d/%d swaps' %
              (count,len(panel['entries']),swaps,panel['total_r1_swaps']), flush=True)
