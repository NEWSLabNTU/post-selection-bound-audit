"""Previously audited generic result checks, adapted only for package imports."""
from pathlib import Path
import numpy as np
from ._engine.common import align_matrix, digest_json, read_json, sha256

def require(condition, message):
    if not condition:
        raise ValueError(message)


def native_hashes(manifest):
    hashes = manifest.get('code_sha256')
    require(isinstance(hashes, dict) and hashes, 'Missing native code inventory')
    normalized = {k.replace('\\', '/'): v for k, v in hashes.items()}
    require(len(normalized) == len(hashes), 'Duplicate normalized native code paths')
    return normalized


def load_manifest(root, model_id, panel):
    path = Path(root)/model_id/'run_manifest.json'
    manifest = read_json(path)
    # Both original packages attach adapter AFTER signing the provenance.
    signed = {k: v for k, v in manifest.items() if k not in ('signature', 'adapter')}
    require(digest_json(signed) == manifest.get('signature'),
            'Run manifest provenance signature mismatch: ' + str(path))
    require(manifest.get('protocol') == panel['protocol'] and
            manifest.get('panel_signature') == panel['signature'],
            'Run manifest belongs to a different panel: ' + str(path))
    require(manifest.get('seed') == panel['seed'] and
            manifest.get('decision_epsilon_m') == panel['decision_epsilon_m'],
            'Run seed or epsilon differs: ' + str(path))
    spec, adapter = manifest.get('model', {}), manifest.get('adapter', {})
    kind = 'direct_wayformer' if model_id == 'direct_wayformer' else 'skillformer'
    require(spec.get('id') == model_id and spec.get('kind') == kind and
            adapter.get('kind') == kind, 'Run model identity differs: ' + str(path))
    require(isinstance(manifest.get('checkpoint_sha256'), str) and
            len(manifest['checkpoint_sha256']) == 64, 'Missing checkpoint fingerprint')
    native_hashes(manifest)
    config = adapter.get('config', {})
    require(config.get('DIM_T') == 20 and config.get('pred_horizon') == 30,
            'History or prediction horizon differs: ' + str(path))
    flags = adapter.get('native_flags', {})
    require('uses_module_config_history' in flags, 'Missing audited native history flags')
    if flags['uses_module_config_history']:
        require(flags.get('checkpoint_USE_HISTORY') is not None and
                flags.get('active_global_USE_HISTORY') is not None and
                bool(flags['checkpoint_USE_HISTORY']) == bool(flags['active_global_USE_HISTORY']),
                'Native/checkpoint USE_HISTORY mismatch')
    if kind == 'skillformer':
        require(config.get('NUM_AGENTS') == 19 and adapter.get('modes') == 1 and
                adapter.get('prediction_protocol') == 'single_ego_local_xy_ADE',
                'SkillFormer prediction contract differs')
    else:
        require(spec.get('contract_verified') is True and
                spec.get('expected_tensor_agents') == 19 and
                spec.get('output_contract') == 'top_score_singleton_xy' and
                spec.get('predict_kwargs') == {'num_query': 1} and
                spec.get('trajectory_path') == [] and spec.get('xy_channels') == 5,
                'Direct prediction must use the previously verified shared-budget Top-1 contract')
        require(adapter.get('prediction_protocol') == 'top_score_single_ego_local_xy_ADE' and
                adapter.get('expected_tensor_agents') == 19 and
                adapter.get('predict_kwargs') == {'num_query': 1},
                'Direct runtime adapter contract differs')
    return manifest, dict(path=str(path.resolve()), file_sha256=sha256(path),
        run_signature=manifest['signature'], checkpoint_sha256=manifest['checkpoint_sha256'],
        vae_sha256=manifest.get('vae_sha256'), z_stats_sha256=manifest.get('z_stats_sha256'),
        native_code_sha256=native_hashes(manifest), adapter=adapter)


def load_result(root, model_id, entry, meta, panel, manifest):
    folder = Path(root)/model_id/entry['scene_id']
    path = folder/'result.json'
    result = read_json(path)
    expected = dict(status='complete', scene_id=entry['scene_id'], model=model_id,
        signature=manifest['signature'], panel_signature=panel['signature'],
        pool_sha256=entry['pool_sha256'], metadata_sha256=entry['metadata_sha256'],
        mode_rule='single_or_highest_model_score')
    for key, value in expected.items():
        require(result.get(key) == value, 'Scene result differs at ' + key + ': ' + str(path))
    matrix_path = folder/'gains.npz'
    matrix_hash = sha256(matrix_path)
    require(matrix_hash == result.get('gains_sha256'), 'Gain NPZ checksum mismatch: ' + str(matrix_path))
    with np.load(matrix_path, allow_pickle=False) as z:
        require({'D', 'out_tokens', 'in_tokens'}.issubset(z.files), 'Missing gain matrix arrays')
        require(z['out_tokens'].ndim == 1 and z['in_tokens'].ndim == 1, 'Token axes must be 1D')
        D = align_matrix(z['D'], z['out_tokens'], z['in_tokens'], meta)
    require(D.shape == (entry['K'], entry['N']-entry['K']) and
            result.get('r1_subsets') == D.size, 'Full r=1 enumeration count differs: ' + str(path))
    epsilon = panel['decision_epsilon_m']
    baseline = result.get('baseline_ADE')
    current = result.get('current_baseline_ADE')
    require(isinstance(baseline, (int, float)) and np.isfinite(baseline) and baseline >= 0,
            'Nonfinite/negative baseline ADE: ' + str(path))
    require(isinstance(current, (int, float)) and np.isfinite(current) and current >= 0 and
            abs(current-baseline) <= epsilon, 'Stored/current baseline discrepancy: ' + str(path))
    require(np.all(baseline-D >= -epsilon), 'Gain matrix implies negative trajectory ADE')
    headroom = max(0., float(D.max()))
    require(np.isclose(result.get('G1', float('nan')), headroom, atol=1e-12, rtol=0),
            'Stored G1 differs from full matrix: ' + str(path))
    action = list(map(int, np.unravel_index(int(D.argmax()), D.shape))) if D.max() > epsilon else None
    # Original inference stores actions in canonical axes; if file axes are permuted,
    # align_matrix restores those axes before checking this action.
    require(result.get('chosen_action') == action, 'Stored oracle action differs from canonical gain matrix')
    audit = result.get('numerical_audit', {})
    worst = audit.get('max_abs_delta')
    require(isinstance(worst, (int, float)) and np.isfinite(worst) and 0 <= worst <= epsilon and
            audit.get('epsilon_m') == epsilon, 'Numerical repeat audit is missing or failed')
    repeats = audit.get('baseline_repeat_J', [])
    interventions = audit.get('intervention_repeats', [])
    require(len(repeats) == 3 and np.isfinite(repeats).all() and np.all(np.asarray(repeats) >= 0) and
            max(abs(j-baseline) for j in repeats) <= epsilon, 'Invalid baseline repeat audit')
    require(bool(interventions), 'Missing intervention repeat audit')
    for row in interventions:
        o, i = row['out_index'], row['in_column']
        require(0 <= o < D.shape[0] and 0 <= i < D.shape[1], 'Invalid repeated action indices')
        values = row.get('J', [])
        require(len(values) == 2 and np.isfinite(values).all() and np.all(np.asarray(values) >= 0) and
                abs(row['stored_J']-(baseline-D[o, i])) <= epsilon and
                max(abs(j-(baseline-D[o, i])) for j in values) <= epsilon,
                'Repeated intervention differs from stored matrix')
    return D, float(baseline), dict(result_path=str(path.resolve()), result_sha256=sha256(path),
        gains_path=str(matrix_path.resolve()), gains_sha256=matrix_hash,
        result_source=result.get('result_source'), numerical_max_abs_delta=worst)


