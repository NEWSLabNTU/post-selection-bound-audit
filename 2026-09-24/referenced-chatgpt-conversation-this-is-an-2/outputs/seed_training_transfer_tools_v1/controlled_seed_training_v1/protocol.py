"""CPU-only data/source binding. No checkpoint is used to initialize the predictor."""
import math
from pathlib import Path
import numpy as np
from .common import (array_record, checked, code_hashes, digest, fresh_output,
                     load, relative_path, require, save, sha, signed)

SPLIT_SALT = '20261003|mini-seed-train-dev-v1|'
SEEDS = (20261003, 20261004)


def split_parents(rows):
    parents = sorted({r['parent'] for r in rows})
    ranked = sorted(parents, key=lambda p: (digest_string(SPLIT_SALT + p), p))
    dev = set(ranked[:math.ceil(.2 * len(parents))])
    return {'train': sorted(set(parents) - dev), 'dev': sorted(dev)}


def digest_string(text):
    import hashlib
    return hashlib.sha256(text.encode()).hexdigest()


def transform(arrays):
    require(set(arrays) == {'agents', 'matrix', 'labels'}, 'Unexpected sample fields')
    a, m, y = (np.asarray(arrays[k]) for k in ('agents', 'matrix', 'labels'))
    require(a.ndim == 3 and a.shape[0] >= 1 and a.shape[1:] == (20, 9), 'Invalid agents shape')
    require(m.ndim == 3 and m.shape[0] >= 1 and m.shape[1:] == (20, 32), 'Invalid map shape')
    require(y.shape == (30, 3), 'Invalid labels shape')
    # Explicit cache-prefix intervention; no claim of restored native nearest-rank identities.
    return {'agents': np.ascontiguousarray(a[:19]), 'matrix': np.ascontiguousarray(m),
            'labels': np.ascontiguousarray(y)}


def read_sample(root, row):
    path = relative_path(root, row['sample_file'])
    require(sha(path) == row['sample_file_sha256'], 'Sample file changed: ' + row['sample_file'])
    with np.load(path, allow_pickle=False) as data:
        raw = {k: data[k].copy() for k in data.files}
    require({k: array_record(v) for k, v in raw.items()} == row['arrays'],
            'Sample arrays differ from audited cache')
    return transform(raw)


def source_binding(models_path, reference):
    config = checked(load(models_path))
    candidates = [m for m in config['models'] if m['id'] == 'skillformer_v3' and m['enabled']]
    require(len(candidates) == 1, 'Expected the frozen v3 native source asset')
    model = candidates[0]
    project = Path(model['project_root']).resolve()
    hashes = reference['skillformer_v3_source_sha256']
    for name, fingerprint in hashes.items():
        path = relative_path(project, name)
        require(path.is_file() and sha(path) == fingerprint, 'Frozen native source changed: ' + name)
    vae = Path(model['vae_weights']).resolve()
    z_stats = Path(model['z_stats_source_file']).resolve()
    require(sha(vae) == reference['frozen_vae_sha256'], 'Frozen VAE differs')
    require(sha(z_stats) == reference['frozen_z_stats_sha256'], 'Frozen z statistics differ')
    return {'project': str(project), 'code_sha256': hashes, 'vae': str(vae),
            'vae_sha256': sha(vae), 'z_stats': str(z_stats), 'z_stats_sha256': sha(z_stats),
            'models_config_sha256': sha(models_path)}


def prepare(args):
    root = Path(args.samples).resolve()
    reference = load(Path(__file__).with_name('reference.json'))
    package = checked(load(root / 'package_manifest.json'))
    verification = checked(load(root / 'verification.json'))
    samples = checked(load(root / 'samples.json'))
    audit = checked(load(root / 'audit.json'))
    require(package['protocol'] == 'controlled_seed_mini_numeric_assets_v1', 'Wrong staging protocol')
    require(package['audit_signature'] == audit['signature'] == reference['audit_signature'], 'Wrong source audit')
    require(samples['cache_sha256'] == reference['selected_cache_sha256'], 'Wrong selected cache')
    require(verification['manifest_signature'] == package['signature'], 'Wrong server verification binding')
    require(verification['verified_samples'] == 1195 and verification['verified_mini_parents'] == 42
            and verification['confirmation_parent_overlap'] == 0, 'Server sample verification differs')
    panel = checked(load(args.panel))
    exclusions = checked(package['exclusion_contract'])
    require(exclusions['signature'] == reference['exclusion_contract_signature']
            and panel['signature'] == reference['confirmation_panel_signature'], 'Confirmation exclusion differs')
    require(sorted(e['group'] for e in panel['entries']) == exclusions['excluded_parents']
            and len(panel['entries']) == 100, 'Expected all 100 excluded parent recordings')
    # Package verification is repeated, including source snapshots; generated verification.json is separate.
    for name, fingerprint in package['filehashes'].items():
        require(sha(relative_path(root, name)) == fingerprint, 'Staged input changed: ' + name)
    require(set(package['filehashes']) | {'package_manifest.json', 'verification.json'}
            == {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()},
            'Staged sample file inventory differs')
    rows = samples['samples']
    selected = [x for x in audit['caches'] if x.get('sha256') == reference['selected_cache_sha256']
                and x['path'] == samples['cache_path']]
    require(len(selected) == 1 and selected[0]['portable_samples_ready'], 'Selected cache audit differs')
    require([{k: v for k, v in r.items() if k not in ('sample_file', 'sample_file_sha256')} for r in rows]
            == selected[0]['rows'], 'Sample records differ from the bound local audit')
    require(len(rows) == 1195 and len({r['sample_id'] for r in rows}) == 1195, 'Sample count/identities differ')
    require(not {r['parent'] for r in rows} & set(exclusions['excluded_parents']), 'Excluded parent in samples')
    groups = split_parents(rows)
    require(groups == reference['parent_roles'], 'Frozen outcome-blind split differs')
    native = source_binding(args.models, reference)
    template = root / 'source_snapshot' / 'config' / 'wayformer.1.json'
    require(sha(template) == reference['template_config_sha256'], 'Template JSON differs')
    records = []
    for i, row in enumerate(rows):
        if i == 0 or (i + 1) % 100 == 0:
            print('Prepare numeric training contract %s/1195' % (i + 1), flush=True)
        data = read_sample(root, row)
        records.append({k: row[k] for k in ('index', 'sample_id', 'scenario_token', 'iteration',
                                          'timestamp_us', 'parent', 'sample_file', 'sample_file_sha256', 'arrays')})
        records[-1].update(role='dev' if row['parent'] in groups['dev'] else 'train',
                           transformed_arrays={k: array_record(v) for k, v in data.items()},
                           clipped_agent_rows=max(0, row['arrays']['agents']['shape'][0] - 19))
    counts = {role: sum(r['role'] == role for r in records) for role in groups}
    require(counts == {'train': 888, 'dev': 307}, 'Frozen split counts differ')
    require(sum(r['clipped_agent_rows'] > 0 for r in records) == 997, 'Agent-prefix transform count differs')
    out = fresh_output(args.output, [root, native['project'], Path(args.panel).parent])
    data_manifest = signed({'schema': 1, 'sample_root': str(root), 'staging_manifest_signature': package['signature'],
                            'samples_json_signature': samples['signature'], 'parent_roles': groups,
                            'exclusion_signature': exclusions['signature'], 'samples': records, 'counts': counts})
    save(out / 'data_manifest.json', data_manifest)
    contract = signed({
        'schema': 1, 'protocol': 'controlled_predictor_seed_mini_v1', 'workspace': str(out),
        'data_manifest_signature': data_manifest['signature'], 'native': native,
        'template_config': str(template), 'template_config_sha256': sha(template),
        'harness_sha256': code_hashes(), 'seeds': list(SEEDS),
        'training': {'epochs': 70, 'batch_size': 16, 'drop_last': False, 'updates_per_epoch': 56,
                     'total_updates': 3920, 'workers': 0, 'precision': 'FP32',
                     'learning_rate': .0003, 'weight_decay': .0001, 'adam_eps': .0001,
                     'clip_grad_norm': 5., 'trajectory_loss_weight': 2., 'smooth_l1_beta': 1.,
                     'use_z_norm': True, 'scheduler': 'native_epoch_stepped_OneCycleLR',
                     'scheduler_kwargs': {'max_lr': .0006, 'steps_per_epoch': 1, 'epochs': 70,
                                          'pct_start': .1, 'div_factor': 25., 'final_div_factor': 100.},
                     'shuffle': 'independent torch.Generator per run; seed equals run seed; one permutation per epoch',
                     'initialization': 'native WayformerPL fresh predictor initialization, no old predictor weights',
                     'primary_checkpoint': 'final_epoch_070.ckpt', 'early_stopping': False,
                     'deterministic_algorithms': True, 'cudnn_benchmark': False, 'TF32': False},
        'input': {'agents': 'ego row0 + first18 cached neighbor rows; preserve order; no synthetic row padding',
                  'NUM_AGENTS': 19, 'USE_HISTORY': False, 'NUM_HEADS': 2, 'DIM_T': 20, 'pred_horizon': 30,
                  'clipped_samples': 997, 'matrix_and_labels': 'unchanged cached arrays'},
        'runtime_expected': {'python_major_minor': '3.9', 'numpy': '2.0.2', 'torch': '2.7.1+cu118',
                             'lightning': '2.6.0', 'cuda_runtime': '11.8'},
        'confirmation': {'panel_signature': panel['signature'], 'excluded_parents': exclusions['excluded_parents'],
                         'usage': 'evaluation-only observed follow-up; never training/development/tuning'},
        'limitations': ['This is a new controlled training protocol, not a reconstruction of old v2/v3 training.',
                        'Shared frozen mini-trained VAE/z may include mini development trajectories.',
                        'All1195 extraction iterations/anchor timestamps remain unknown; exact cached tensors are used.',
                        'Two new runs assess this seed pair, not a distribution of seed effects or a causal account of old transfer failure.'],
        'GPU_training_started': False})
    save(out / 'training_contract.json', contract)
    print('Frozen parent split: train 888/33 parents | development 307/9 parents', flush=True)
    print('Both seeds: fresh predictor; frozen VAE/z; 70 epochs / 3920 updates; final checkpoint primary', flush=True)
    print('Contract: ' + str(out / 'training_contract.json'), flush=True)
    print('CPU preparation complete. GPU smoke test is required before production training.', flush=True)


def verify_prepared(workspace):
    workspace = Path(workspace).resolve()
    c = checked(load(workspace / 'training_contract.json'))
    d = checked(load(workspace / 'data_manifest.json'))
    require(c['protocol'] == 'controlled_predictor_seed_mini_v1' and c['workspace'] == str(workspace), 'Wrong contract workspace')
    require(c['data_manifest_signature'] == d['signature'] and c['harness_sha256'] == code_hashes(),
            'Frozen data contract or training implementation changed')
    reference = load(Path(__file__).with_name('reference.json'))
    require(c['seeds'] == list(SEEDS) and d['parent_roles'] == reference['parent_roles'], 'Changed seed/split protocol')
    require(sha(c['template_config']) == c['template_config_sha256'], 'Template changed')
    n = c['native']
    for name, fingerprint in n['code_sha256'].items():
        require(sha(relative_path(n['project'], name)) == fingerprint, 'Native source changed: ' + name)
    require(sha(n['vae']) == n['vae_sha256'] and sha(n['z_stats']) == n['z_stats_sha256'], 'Shared frozen asset changed')
    data = {'train': [], 'dev': []}
    for i, row in enumerate(d['samples']):
        if i == 0 or (i + 1) % 300 == 0:
            print('Load verified cached tensors %s/1195' % (i + 1), flush=True)
        values = read_sample(d['sample_root'], row)
        require({k: array_record(v) for k, v in values.items()} == row['transformed_arrays'], 'Transformed sample differs')
        require(row['parent'] not in c['confirmation']['excluded_parents'], 'Excluded confirmation parent')
        require(row['parent'] in d['parent_roles'][row['role']], 'Sample role inconsistent')
        data[row['role']].append(dict(values, token=row['scenario_token']))
    require({k: len(v) for k, v in data.items()} == d['counts'] == {'train': 888, 'dev': 307}, 'Role counts differ')
    return c, d, data
