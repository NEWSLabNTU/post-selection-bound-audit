import ast
import hashlib
import importlib.util
import json
import shutil
from pathlib import Path

BASE = Path(r'C:\Users\12254\Documents\Codex')
OLD = BASE / '2026-09-24/referenced-chatgpt-conversation-this-is-an-2/outputs'
HANDOFF = BASE / '2026-10-07/referenced-chatgpt-conversation-this-is-an/outputs/research_handoff'
OUT = Path.cwd() / 'outputs/selector_code_context'
OUT.mkdir(parents=True, exist_ok=True)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

manifest = []
for package in ('skill_future_selector_v1_1', 'skill_context_selector_v2'):
    for p in sorted((OLD / package).glob('*.py')):
        dest = OUT / 'source_snapshot' / package / p.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, dest)
        ast.parse(dest.read_text(encoding='utf-8'), feature_version=(3, 9))
        manifest.append(dict(file=dest.relative_to(OUT).as_posix(), source=str(p), sha256=sha(dest),
                             status='local_original_package_copy'))
for name in ('run_rank_final5_v1.py', 'run_future_conflict_ablation.py', 'run_coverage_multiseed_v3.py'):
    p = HANDOFF / 'code' / name
    dest = OUT / 'source_snapshot/ranking' / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(p, dest)
    ast.parse(dest.read_text(encoding='utf-8'), feature_version=(3, 9))
    manifest.append(dict(file=dest.relative_to(OUT).as_posix(), source=str(p), sha256=sha(dest),
                         status='historical_chat_restored_code_not_remote_file_download'))

p = OLD / 'val_r2_three_seed_v1/_engine/adapters.py'
dest = OUT / 'source_snapshot/label_adapter/adapters.py'
dest.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(p, dest)
manifest.append(dict(file=dest.relative_to(OUT).as_posix(), source=str(p), sha256=sha(dest),
                     status='legacy_K18_adapter_reference_not_WF_K19_adapter'))

received = OLD / 'skill_future_selector_analysis_v1_1/received/skill_future_selector_workspace_v1_1'
protocol = json.loads((received / 'protocol.json').read_text(encoding='utf-8'))
code_checks = {name: sha(OLD / 'skill_future_selector_v1_1' / name) == digest
               for name, digest in protocol['code_sha256'].items()}

spec = importlib.util.spec_from_file_location('audited_selector_core', OLD / 'skill_future_selector_v1_1/core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
import numpy as np
rows = []
for folder in sorted((received / 'prepared').iterdir()):
    if not folder.is_dir():
        continue
    inp = core.load_npz(folder / 'inputs.npz')
    gain = core.load_npz(folder / 'gains.npz')
    n = len(inp['pool'])
    shared = core.shared_features(inp['pool'], inp['ego'], inp['present'])
    expected = 18 * (n - 18)
    assert shared.shape == (expected, 120)
    assert gain['D'].shape == (18, n - 18)
    assert np.isfinite(gain['D']).all()
    err = float(np.abs(shared - inp['shared']).max())
    assert err <= 1e-5
    future = core.cv_predictions(inp)
    x = core.selection_features(inp, future)
    desc = core.future_features(inp, future)
    o, i = core.action_axes(n)
    assert np.array_equal(x[:, 120:136], desc[o])
    assert np.array_equal(x[:, 136:152], desc[i])
    assert np.allclose(x[:, 152:168], desc[i] - desc[o])
    assert np.allclose(x[:, 168:184], np.abs(desc[i] - desc[o]))
    no_op, baseline = core.action(np.zeros(expected), n)
    assert no_op is None and baseline == tuple(range(18))
    chosen, subset = core.action(np.arange(expected, dtype=float) + 1, n)
    assert chosen == expected - 1 and len(subset) == len(set(subset)) == 18
    rows.append(dict(scene=folder.name, N=n, actions=expected, shared_reconstruction_error=err))

context = dict(
    date='2026-10-07', research_baseline='184D BCE2RankNet with frozen v2 cross-fit future features',
    architecture=dict(input_dim=184, layers=['LayerNorm(184)', 'Linear(184,64)', 'SiLU',
                                           'Linear(64,32)', 'SiLU', 'Linear(32,1)'], parameters=14321),
    feature_slices=[dict(start=a, end=b, name=c) for a,b,c in [
        (0,5,'action_rank'), (5,69,'history16_pair'), (69,88,'baseline_aggregate19'),
        (88,120,'current8_pair'), (120,136,'future_out16'), (136,152,'future_in16'),
        (152,168,'future_in_minus_out16'), (168,184,'future_absdiff16')]],
    training=dict(seed=20261006, fold_seed='seed+fold', updates=100, optimizer='AdamW',
                  learning_rate=1e-3, weight_decay=1e-4, gradient_clip_norm=5.0,
                  pairs_per_scene_per_update=512, epsilon_m=1e-5,
                  loss='2*BCEWithLogits+within_scene_RankNet', loss_aggregation='scene_equal_mean',
                  train_order='splits.json outer_train order', feature_zscore=False,
                  gain_scaling=False, early_stopping=False, baseline_device='CPU'),
    action_order=dict(K=18, rows='out-major then in-minor', index='out*(N-K)+(in-K)',
                      no_op='max_score<=0', subset_order='sorted original pool ranks', score_unit='logit'),
    assets={key: protocol.get(key) for key in ('model','reference','signature','checkpoint_sha256','vae_sha256','z_stats_sha256')},
    limits=['No live server audit in this chat.', 'Ranking scripts are restored from historical messages.',
            'No ranking model checkpoint saving in historical final5 script.',
            'No frozen v2 motion checkpoint or full X184 cache bundled here.',
            'Real cache audit used corrected v1.1 inputs and CV trajectories, not v2 context futures.'])
(OUT / 'context.json').write_text(json.dumps(context, ensure_ascii=False, indent=2), encoding='utf-8')
audit = dict(original_package_code_matches_bound_protocol=code_checks,
             all_original_package_hashes_match=all(code_checks.values()),
             original_corrected_input_scenes=len(rows), actions=sum(r['actions'] for r in rows),
             maximum_shared_reconstruction_error=max(r['shared_reconstruction_error'] for r in rows),
             audited_features='Shared120 reconstruction + CV184 layout + action/no-op mapping',
             v2_context_feature_reproduction_run=False, downstream_replay_run=False, selector_training_run=False,
             copied_python_files=len(manifest), source_manifest=manifest)
(OUT / 'source_audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({k:v for k,v in audit.items() if k not in ('source_manifest','original_package_code_matches_bound_protocol')}, ensure_ascii=False, indent=2))
