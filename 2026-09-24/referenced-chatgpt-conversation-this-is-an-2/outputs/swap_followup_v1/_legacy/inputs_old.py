"""Read-only checks for the actual persisted P1/P2 schemas; no model imports."""
import json
from pathlib import Path
import numpy as np

from .common import (align_matrix, digest_json, load_pool, read_json,
                     sha256, validate_panel)
from .statistics import top_actions

SOURCE = 'skillformer_v3'
TARGETS = ('skillformer_v2', 'direct_wayformer')
# Verified against the actual previously delivered P1/P2 adapter sources.
# P2 broadened logging only; these extra fields were never recorded by P1.
P1_ADAPTER_SHA256 = '4bb100cbf5f6409f468c42069ba2e1c26750f3c49b2ca985f9711027c56c9684'
P2_ADAPTER_SHA256 = '06bd0e955e53e48f7864b9af33287bd27cea89e1f91c8c9050ebbb926c335ef3'
P2_ADDED_CONFIG_FIELDS = frozenset(('k_components', 'NUM_HEADS', 'HIDDEN_SIZE',
                                  'FUTURE_TIME_HORIZON', 'NUM_FUTURE_POSES'))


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


def compare_source_configs(first, second):
    """Distinguish changed values from known P2-only snapshot coverage.

    Same-checkpoint/native-code/assets checks precede this function in the
    manifest comparison. Never silently intersect arbitrary config mappings.
    """
    a, b = first['adapter']['config'], second['adapter']['config']
    differences = []
    for key in sorted(set(a) | set(b)):
        if key not in a or key not in b or a[key] != b[key]:
            differences.append(dict(field=key, P1_present=key in a, P2_present=key in b,
                P1_value=a.get(key), P2_value=b.get(key)))
    if not differences:
        return dict(status='equal', common_fields=sorted(a), snapshot_differences=[])
    expected_schema_extension = all(not d['P1_present'] and d['P2_present'] and
        d['field'] in P2_ADDED_CONFIG_FIELDS for d in differences)
    old_hash = first.get('harness_sha256', {}).get('adapters.py')
    new_hash = second.get('harness_sha256', {}).get('adapters.py')
    audited_recorders = old_hash == P1_ADAPTER_SHA256 and new_hash == P2_ADAPTER_SHA256
    if not (expected_schema_extension and audited_recorders):
        raise ValueError('P1/P2 v3 config differs beyond the verified recorder schema extension: ' +
            json.dumps(dict(differences=differences, P1_adapter_sha256=old_hash,
                P2_adapter_sha256=new_hash, known_recorder_pair=audited_recorders),
                ensure_ascii=False, sort_keys=True))
    return dict(status='verified_P2_logging_extension',
        common_fields=sorted(set(a) & set(b)), snapshot_differences=differences,
        P1_adapter_sha256=old_hash, P2_adapter_sha256=new_hash,
        reason='P1 _config_fields never logged these five possible keys; P2 added them. '
               'All shared field values, source assets/native code and subsequent source matrices must match.')


def compare_source_manifests(first, second):
    for key in ('checkpoint_sha256', 'vae_sha256', 'z_stats_sha256', 'seed', 'decision_epsilon_m'):
        require(first.get(key) == second.get(key), 'P1/P2 v3 source provenance differs: ' + key)
    require(native_hashes(first) == native_hashes(second), 'P1/P2 v3 native code inventory differs')
    # File locations, harness inventories and hardware may legitimately differ.
    config_audit = compare_source_configs(first, second)
    for key in ('prediction_protocol', 'modes'):
        require(first['adapter'].get(key) == second['adapter'].get(key),
                'P1/P2 v3 runtime semantics differ: ' + key)
    flags_a = {k: v for k, v in first['adapter']['native_flags'].items() if k != 'utils_source'}
    flags_b = {k: v for k, v in second['adapter']['native_flags'].items() if k != 'utils_source'}
    require(flags_a == flags_b, 'P1/P2 v3 native history flags differ')
    return config_audit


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


def compare_source_data(A, B, ja, jb, epsilon):
    require(A.shape == B.shape, 'P1/P2 source gain domains differ')
    delta = float(np.max(np.abs(A-B)))
    require(delta <= epsilon and abs(ja-jb) <= epsilon,
            'P1/P2 v3 gain/baseline discrepancy exceeds fixed numerical tolerance')
    sa, _ = top_actions(A)
    sb, _ = top_actions(B)
    same_set = np.array_equal(np.sort(sa), np.sort(sb))
    require(same_set, 'P1/P2 v3 Top-5% membership differs; audit source results before analysis')
    return dict(exact_gain_equality=bool(np.array_equal(A, B)), max_abs_gain_delta_m=delta,
        exact_baseline_equality=ja == jb, abs_baseline_delta_m=abs(ja-jb),
        top5_membership_equal=same_set, common_source='P1 skillformer_v3, never averaged')


def audit_inputs(panel_path, pools, p1_results, p2_results):
    panel = validate_panel(panel_path, pools)
    entries = panel['entries']
    groups = sorted({e['group'] for e in entries})
    require(len(entries) == 50 and len(groups) == 40,
            'Use the unchanged 50-scene / 40-recording pilot panel')
    require(panel.get('size') == 50 and panel.get('total_r1_swaps') == 23094 and
            sum(e['K']*(e['N']-e['K']) for e in entries) == 23094,
            'Shared-panel cardinality/action count changed')
    require(panel.get('decision_epsilon_m') == 1e-5, 'Use original epsilon=1e-5 m')
    roots = {'v3_p1': (p1_results, SOURCE), 'v2': (p1_results, TARGETS[0]),
             'v3_p2': (p2_results, SOURCE), 'direct': (p2_results, TARGETS[1])}
    manifests, records = {}, {}
    for key, (root, model) in roots.items():
        manifests[key], records[key] = load_manifest(root, model, panel)
    config_audit = compare_source_manifests(manifests['v3_p1'], manifests['v3_p2'])
    cache, scenes = [], []
    for entry in entries:
        _, meta = load_pool(Path(pools)/(entry['scene_id']+'.npz'))
        data = {key: load_result(root, model, entry, meta, panel, manifests[key])
                for key, (root, model) in roots.items()}
        common = compare_source_data(data['v3_p1'][0], data['v3_p2'][0],
                                     data['v3_p1'][1], data['v3_p2'][1], panel['decision_epsilon_m'])
        cache.append((entry, meta, data))
        scenes.append(dict(scene_id=entry['scene_id'], group=entry['group'],
            pool_sha256=entry['pool_sha256'], metadata_sha256=entry['metadata_sha256'],
            source_comparison=common, result_files={key: value[2] for key, value in data.items()}))
    audit = dict(status='passed', panel_signature=panel['signature'],
        panel_path=str(Path(panel_path).resolve()), panel_file_sha256=sha256(panel_path),
        scenes=50, recording_groups=40, full_r1_swaps_per_model=23094,
        common_source='P1 skillformer_v3', input_manifests=records, input_scenes=scenes,
        source_config_snapshot_audit=config_audit,
        model_inference_performed=False, checkpoint_files_loaded=False,
        signature_note='Existing run signatures exclude adapter; semantic adapter checks are also recorded.',
        note='Hashes verify persisted provenance/files; this is not a fresh inference or GT audit.')
    return panel, cache, audit
