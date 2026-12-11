"""Read-only reconciliation of the uploaded scene table and summary."""
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
downloads = Path('C:/Users/12254/Downloads')
summary = json.loads((downloads / 'summary_diagnostic_transfer_structure_v1_1.json').read_text(encoding='utf-8-sig'))
with (downloads / 'structure_per_scene.csv').open(encoding='utf-8-sig', newline='') as stream:
    raw = list(csv.DictReader(stream))
panel = json.loads((root / 'work/transfer_real_validation/panel_verified/panel.json').read_text(encoding='utf-8-sig'))
# The locally regenerated panel contains local input paths in its signature;
# compare its scene membership and reproduce the reported bootstrap draw hash.
groups = sorted({row['group'] for row in raw})
assert groups == summary['bootstrap_groups']
draws = np.random.default_rng(panel['seed']).integers(0, len(groups), (2000, len(groups)))
draw_hash = hashlib.sha256(json.dumps(draws.tolist(), sort_keys=True, ensure_ascii=False, allow_nan=False).encode()).hexdigest()
assert draw_hash == summary['bootstrap_draws_sha256']
targets = ['skillformer_v2', 'direct_wayformer']
tables = {target: {r['scene_id']: r for r in raw if r['target'] == target} for target in targets}
assert len(raw) == 100 and all(len(t) == 50 for t in tables.values())
assert set(tables[targets[0]]) == set(tables[targets[1]])
assert set(tables[targets[0]]) == {entry['scene_id'] for entry in panel['entries']}
assert all(tables[targets[0]][entry['scene_id']]['group'] == entry['group'] for entry in panel['entries'])
assert len(groups) == 40
source_fields = ['group', 'source', 'N', 'K', 'swaps', 'top_count', 'actual_top_fraction',
                 'cutoff_source_gain_m', 'cutoff_exact_tie_total', 'cutoff_exact_tie_selected',
                 'cutoff_splits_exact_tie', 'source_baseline_ADE_m']
for sid, left in tables[targets[0]].items():
    right = tables[targets[1]][sid]
    assert all(left[k] == right[k] for k in source_fields), sid
for row in raw:
    n, k, m, q = [int(row[f]) for f in ['N', 'K', 'swaps', 'top_count']]
    assert k == 18 and m == k * (n-k) and q == max(1, math.ceil(.05*m))
    assert row['normalized_metric_valid'] == 'True'
    assert math.isclose(float(row['actual_top_fraction']), q/m, abs_tol=1e-15)
    gain, uniform, base = [float(row[f]) for f in ['top5_gain_m', 'uniform_gain_m', 'target_baseline_ADE_m']]
    equations = [
        (float(row['top5_excess_over_uniform_m']), gain-uniform),
        (float(row['top5_mean_target_ADE_m']), base-gain),
        (float(row['top5_gain_over_J0']), gain/base),
        (float(row['top5_excess_over_uniform_over_J0']), (gain-uniform)/base),
        (float(row['top1_gain_over_J0']), float(row['top1_gain_m'])/base),
    ]
    assert all(math.isclose(a, b, abs_tol=1e-12) for a, b in equations)
    eps = panel['decision_epsilon_m']
    expected = 'beneficial' if gain > eps else 'harmful' if gain < -eps else 'numerical_tie'
    assert row['top5_category'] == expected
assert sum(int(r['swaps']) for r in tables[targets[0]].values()) == 23094
assert sum(int(r['top_count']) for r in tables[targets[0]].values()) == summary['selected_actions'] == 1177

def estimate(rows, values):
    # Resample complete recording groups, then average all duplicated scenes.
    samples_by_group = [np.array([v for r, v in zip(rows, values) if r['group'] == group]) for group in groups]
    boots = np.array([np.concatenate([samples_by_group[j] for j in draw]).mean() for draw in draws])
    return float(np.mean(values)), np.percentile(boots, [2.5, 97.5]).tolist()

max_mean_error = 0.0
max_ci_error = 0.0
descriptive = {}
for target in targets:
    rows = list(tables[target].values())
    direction = summary['directions']['skillformer_v3->'+target]
    for metric, reported in direction['measures'].items():
        mean, ci = estimate(rows, [float(r[metric]) for r in rows])
        max_mean_error = max(max_mean_error, abs(mean-reported['mean']))
        max_ci_error = max(max_ci_error, max(abs(a-b) for a,b in zip(ci, reported['descriptive_recording_bootstrap_ci95'])))
    base = np.array([float(r['target_baseline_ADE_m']) for r in rows])
    gain = np.array([float(r['top5_gain_m']) for r in rows])
    frac = gain/base
    worst = int(np.argmin(frac))
    descriptive[target] = dict(mean_baseline_ADE_m=float(base.mean()), median_baseline_ADE_m=float(np.median(base)),
        mean_top5_gain_m=float(gain.mean()), median_top5_gain_m=float(np.median(gain)),
        minimum_baseline_ADE_m=float(base.min()), worst_relative_scene=rows[worst]['scene_id'],
        worst_relative_scene_baseline_m=float(base[worst]), worst_relative_scene_gain_m=float(gain[worst]),
        worst_relative_scene_ratio=float(frac[worst]),
        positive_scenes=sum(r['top5_category']=='beneficial' for r in rows),
        harmful_scenes=sum(r['top5_category']=='harmful' for r in rows),
        numerical_tie_scenes=sum(r['top5_category']=='numerical_tie' for r in rows))
for metric, reported in summary['paired_target_contrast']['measures'].items():
    rows = list(tables[targets[0]].values())
    delta = [float(r[metric])-float(tables[targets[1]][r['scene_id']][metric]) for r in rows]
    mean, ci = estimate(rows, delta)
    max_mean_error = max(max_mean_error, abs(mean-reported['mean']))
    max_ci_error = max(max_ci_error, max(abs(a-b) for a,b in zip(ci, reported['descriptive_recording_bootstrap_ci95'])))
assert max_mean_error < 1e-12 and max_ci_error < 1e-12
print(json.dumps(dict(rows=100, shared_scenes=50, recording_groups=40, swaps_per_model=23094,
    selected_source_actions=1177, uploaded_aggregation_checks='pass', locally_regenerated_panel_membership_matches=True,
    bootstrap_plan_hash_matches=True, bootstrap_seed=panel['seed'], decision_epsilon_m=panel['decision_epsilon_m'],
    maximum_mean_error=max_mean_error, maximum_interval_error=max_ci_error, descriptive=descriptive,
    scope='Verified aggregates from scene CSV; raw gain matrices and input_audit.json were not supplied.'), ensure_ascii=False, indent=2))
