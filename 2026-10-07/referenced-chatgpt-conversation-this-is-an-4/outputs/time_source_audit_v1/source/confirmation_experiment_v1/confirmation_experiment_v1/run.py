"""Three isolated frozen workers, an old-scene replay gate, and exact r1 resume."""
import os
from pathlib import Path
import platform
import subprocess
import sys

from .common import digest_json, read_json, require, sha256, signed, verify_signature, write_json
from .deployment import MODEL_IDS, relative_path, verify_config


def runtime():
    import numpy as np
    import torch
    import pytorch_lightning as pl
    versions = dict(python=platform.python_version(), numpy=np.__version__,
                    torch=str(torch.__version__), lightning=pl.__version__, cuda=torch.version.cuda)
    require(versions == dict(python='3.9.25', numpy='2.0.2', torch='2.7.1+cu118',
                            lightning='2.6.0', cuda='11.8'),
            'Match the audited runtime before inference: ' + str(versions))
    return versions


def compare_identity(current, prior, spec, prior_harness_hash=None):
    """Allow only asset path relocation, never a different prediction contract."""
    require(current.get('kind') == prior.get('kind'), 'Adapter kind changed')
    old = prior.get('config', {})
    new = current.get('config', {})
    added = set(new) - set(old)
    known_logging_additions = {'k_components', 'NUM_HEADS', 'HIDDEN_SIZE',
                              'FUTURE_TIME_HORIZON', 'NUM_FUTURE_POSES'}
    verified_p1_to_p2_logging = (prior_harness_hash ==
        '4bb100cbf5f6409f468c42069ba2e1c26750f3c49b2ca985f9711027c56c9684' and
        sha256(Path(__file__).parent/'_engine'/'adapters.py') ==
        '06bd0e955e53e48f7864b9af33287bd27cea89e1f91c8c9050ebbb926c335ef3')
    require(not (set(old)-set(new)) and (not added or
            (added.issubset(known_logging_additions) and verified_p1_to_p2_logging)),
            'Runtime config snapshot fields changed beyond the audited P1/P2 logging extension')
    for key in old:
        if key in {'vae_weight_path', 'z_stats_path'}:
            # File bytes are separately checked against the exact exported
            # checkpoint/VAE/stats fingerprints. Only path spelling may move.
            value = new[key]
            expected_path = (spec.get('vae_weights') if key=='vae_weight_path' else
                             spec.get('z_stats_source_file') or spec.get('z_stats'))
            active = key=='vae_weight_path' or bool(new.get('use_z_norm'))
            if active and value is not None:
                actual_path = Path(value)
                if not actual_path.is_absolute():actual_path = Path(spec['project_root'])/actual_path
                require(expected_path and actual_path.is_file() and
                        sha256(actual_path)==sha256(expected_path),
                        'Runtime asset path resolves to different file bytes: '+key)
            continue
        require(old[key] == new[key], 'Native config value changed: ' + key)
    for field in ('prediction_protocol', 'modes', 'prediction_method', 'predict_kwargs',
                  'expected_tensor_agents', 'native_NUM_AGENTS'):
        require(current.get(field) == prior.get(field), 'Prediction contract changed: ' + field)
    flags = lambda x: {k: v for k, v in x.get('native_flags', {}).items() if k != 'utils_source'}
    require(flags(current) == flags(prior), 'History flags changed')
    return dict(native_config_equal_except_relocated_asset_paths=True, prediction_contract_equal=True)


def native_sources(spec, expected):
    from ._engine.inference import code_hashes
    hashes = code_hashes(spec['project_root'], include_diagnostics=spec['kind']=='skillformer')
    old = {k.replace('\\', '/'): v for k, v in expected['code_sha256'].items()}
    require(hashes == old, 'Native model/preprocessing source differs from its pilot')


def adapter_factory(config, model_id):
    from ._engine.adapters import create_adapter
    spec = next(m for m in config['models'] if m['id'] == model_id)
    expected = config['expected_models'][model_id]
    native_sources(spec, expected)

    def checked(specification, device, seed):
        model = create_adapter(specification, device, seed)
        compare_identity(model.identity_info, expected['adapter'], spec,
                         expected.get('harness_sha256', {}).get('adapters.py'))
        return model
    return spec, checked


def launch_workers(args, command):
    config, _ = verify_config(args.config)
    require(set(config['expected_models']) == set(MODEL_IDS), 'Missing frozen identity reference')
    env = dict(os.environ)
    env['PYTHONPATH'] = str(Path(__file__).resolve().parents[1]) + os.pathsep + env.get('PYTHONPATH', '')
    for model in MODEL_IDS:
        cmd = [sys.executable, '-u', '-m', 'confirmation_experiment_v1', command,
               '--config', str(Path(args.config).resolve()), '--model', model,
               '--device', args.device, '--output', str(Path(args.output).resolve())]
        if command == 'infer-worker':
            cmd += ['--panel', str(Path(args.panel).resolve()), '--pools', str(Path(args.pools).resolve()),
                    '--replay-gate', str(Path(args.replay_gate).resolve())]
        subprocess.run(cmd, check=True, env=env)


def replay_worker(args):
    import numpy as np
    from ._engine.common import align_matrix, load_pool
    from ._engine.inference import canonical_subset
    from .statistics import top_actions
    config, manifest = verify_config(args.config)
    versions = runtime()
    root = Path(config['assets_root'])
    replay = manifest['replay']
    spec, factory = adapter_factory(config, args.model)
    arrays, meta = load_pool(relative_path(root, replay['pool_rel']))
    ref = replay['references'][args.model]
    result = read_json(relative_path(root, ref['result_rel']))
    gains = relative_path(root, ref['gains_rel'])
    require(result.get('status') == 'complete' and result['pool_sha256'] == sha256(relative_path(root, replay['pool_rel']))
            and result['gains_sha256'] == sha256(gains), 'Replay reference/pool is damaged')
    with np.load(gains, allow_pickle=False) as stored:
        D = align_matrix(stored['D'], stored['out_tokens'], stored['in_tokens'], meta)
    baseline = float(result['baseline_ADE'])
    epsilon = 1e-5
    require(result['r1_subsets'] == D.size and np.isfinite(baseline) and baseline >= 0,
            'Old reference is not a complete finite r1 result')
    model = factory(spec, args.device, 20260930)
    score = model.bind(arrays, meta)
    checks = []
    for _ in range(3):
        checks.append(dict(action='baseline', expected_ADE=baseline,
                           actual_ADE=float(score(tuple(range(18)))['J'])))
    selected, _ = top_actions(D)
    indices = sorted({int(D.argmax()), int(D.argmin()), int(selected[-1])})
    for index in indices:
        row, col = map(int, np.unravel_index(index, D.shape))
        for _ in range(2):
            checks.append(dict(action=[row, col], expected_ADE=baseline-float(D[row, col]),
                actual_ADE=float(score(canonical_subset(18, row, col))['J'])))
    for check in checks:
        check['absolute_error_m'] = abs(check['actual_ADE']-check['expected_ADE'])
        require(np.isfinite(check['actual_ADE']) and check['actual_ADE'] >= 0 and
                check['absolute_error_m'] <= epsilon,
                'Cross-device old-scene replay exceeds 1e-5 m; inspect before new inference')
    import torch
    device = dict(name=torch.cuda.get_device_name(args.device)) if str(args.device).startswith('cuda') else dict(name='cpu')
    output = Path(args.output) / (args.model+'.json')
    write_json(output, signed(dict(status='passed', model=args.model, scene_id=replay['scene_id'],
        config_signature=config['signature'], device=args.device, runtime=versions, hardware=device,
        checks=checks, epsilon_m=epsilon, new_panel_inference_performed=False)))
    print('Old-scene replay passed:', args.model, 'maximum error', max(c['absolute_error_m'] for c in checks), flush=True)


def replay(args):
    launch_workers(args, 'replay-worker')
    config, _ = verify_config(args.config)
    records = {m: verify_signature(read_json(Path(args.output)/(m+'.json'))) for m in MODEL_IDS}
    write_json(Path(args.output)/'replay_gate.json', signed(dict(status='passed',
        config_signature=config['signature'], device=args.device,
        records={m: sha256(Path(args.output)/(m+'.json')) for m in MODEL_IDS},
        runtime=records[MODEL_IDS[0]]['runtime'], hardware=records[MODEL_IDS[0]]['hardware'],
        numerical_epsilon_m=1e-5, new_panel_inference_performed=False)))
    print('All three models passed. Gate:', Path(args.output)/'replay_gate.json', flush=True)


def verify_gate(path, config, device):
    gate = verify_signature(read_json(path))
    require(gate.get('status') == 'passed' and gate.get('config_signature') == config['signature']
            and gate.get('device') == device, 'Missing/different cloud replay gate')
    for model in MODEL_IDS:
        p = Path(path).parent/(model+'.json')
        require(sha256(p) == gate['records'].get(model), 'Replay gate record changed')
        row = verify_signature(read_json(p))
        require(row['config_signature'] == config['signature'] and row['status'] == 'passed'
                and row['device'] == device and row['model']==model and
                row['runtime']==gate['runtime'] and row['hardware']==gate['hardware'],
                'Replay model/runtime/hardware result mismatch')
    return gate


def code_fingerprints():
    return {str(p.relative_to(Path(__file__).parent)).replace('\\','/'):sha256(p)
            for p in sorted(Path(__file__).parent.rglob('*.py'))}


def validate_confirmation_panel(path, pools):
    from ._engine.common import validate_panel
    panel = validate_panel(path, pools)
    require(panel.get('confirmation_protocol') == 'independent_recording_transfer_confirmation_v1'
            and panel.get('seed') == 20260930 and panel.get('decision_epsilon_m') == 1e-5,
            'Use the fixed confirmation panel/model seed/tolerance')
    require(panel['size'] == 100 and len(panel['entries']) == 100 and
            len({e['group'] for e in panel['entries']}) == 100,
            'Require the locked 100-scene, one-per-new-recording panel')
    require(panel.get('model_inference_performed') is False, 'Panel must be frozen before model inference')
    excluded = set(panel['excluded_recordings'])
    require(not excluded.intersection(e['group'] for e in panel['entries']), 'Panel overlaps excluded recordings')
    return panel


def infer_worker(args):
    from ._engine import adapters, inference
    config, _ = verify_config(args.config)
    validate_confirmation_panel(args.panel, args.pools)
    gate = verify_gate(args.replay_gate, config, args.device)
    require(runtime() == gate['runtime'], 'Runtime changed since replay')
    if str(args.device).startswith('cuda'):
        import torch
        require(torch.cuda.get_device_name(args.device) == gate['hardware']['name'], 'GPU changed since replay')
    _, checked = adapter_factory(config, args.model)
    adapters.create_adapter = checked
    # The original source-isolated, exact r1 implementation is unchanged.
    inference.infer(args)


def run(args):
    config, _ = verify_config(args.config)
    panel = validate_confirmation_panel(args.panel, args.pools)
    verify_gate(args.replay_gate, config, args.device)
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    binding = signed(dict(config_signature=config['signature'], panel_signature=panel['signature'],
        config_file_sha256=sha256(args.config), panel_file_sha256=sha256(args.panel),
        replay_gate_sha256=sha256(args.replay_gate), device=args.device,
        code_sha256=code_fingerprints()))
    lock = output/'confirmation_binding.json'
    if lock.exists():
        require(read_json(lock) == binding, 'Run inputs/replay/code changed; use a separate output directory')
    else:
        write_json(lock, binding)
    print('Fresh exact r1; swaps/model:', panel['total_r1_swaps'],
          '| all three models:', 3*panel['total_r1_swaps'], flush=True)
    launch_workers(args, 'infer-worker')
    print('All three model workers completed; summarize next.', flush=True)
