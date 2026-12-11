"""Local NumPy-only diagnostics; these numbers are not server GPU latency."""
import sys
from pathlib import Path

# Keep sibling profile.py from shadowing Python's standard-library profile.
_analysis_directory = Path(__file__).resolve().parent
sys.path = [entry for entry in sys.path if Path(entry or '.').resolve() != _analysis_directory]
sys.dont_write_bytecode = True

import argparse
import cProfile
import importlib.util
import json
import platform
import pstats
import time
import numpy as np


def stats(samples):
    a = np.asarray(samples, dtype=float)
    return dict(n=len(a), min_ms=float(a.min()), mean_ms=float(a.mean()),
                p50_ms=float(np.quantile(a, .50)), p90_ms=float(np.quantile(a, .90)),
                p95_ms=float(np.quantile(a, .95)), max_ms=float(a.max()),
                samples_ms=a.tolist())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--received', required=True)
    parser.add_argument('--old-workspace', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--repeats', type=int, default=200)
    args = parser.parse_args()
    received = Path(args.received)
    root = received / 'skill_future_selector_workspace_v1_1'
    source = received / 'skill_future_selector_v1_1/core.py'
    spec = importlib.util.spec_from_file_location('profile_frozen_core', source)
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    protocol = core.read(root / 'protocol.json')
    assert all(core.sha(source.parent / name) == expected
               for name, expected in protocol['code_sha256'].items())
    old = core.read(Path(args.old_workspace) / 'tables/replay_latency.json')
    new = core.read(root / 'tables/replay_latency.json')
    selected = {r['scene_id']: r for r in core.read(root / 'selected_actions.json')}
    comparison = []
    for version, result in [('v1', old), ('v1_1', new)]:
        for row in result['timings']:
            baseline = stats(row['baseline_samples_ms'])
            pipeline = stats(row['pipeline_samples_ms'])
            comparison.append(dict(version=version, scene_id=row['scene_id'], N=row['N'],
                                   baseline=baseline, pipeline=pipeline,
                                   quantile_difference_ms={q: pipeline[q]-baseline[q]
                                                          for q in ('p50_ms', 'p90_ms', 'p95_ms')},
                                   note='Differences of marginal quantiles; not component timing or causal hardware comparison.'))
    cases = []
    for case in new['timings']:
        sid = case['scene_id']
        fold = selected[sid]['fold']
        inp = core.load_npz(root / 'prepared' / sid / 'inputs.npz')
        future = core.load_npz(root / 'folds' / str(fold) / 'heldout_motion' / (sid+'.npz'))['predicted']
        scores = core.load_npz(root / 'folds' / str(fold) / 'heldout_scores/skill' / (sid+'.npz'))['predicted_gain']
        mask = inp['skill_eligible']
        present = inp['present'][mask]
        # Derive a CPU representation of the saved inference prediction, never load GT.
        local = np.stack([core.rotate(y-p[:2], np.pi/2-p[2])
                          for y, p in zip(future[mask], present)])
        local = local.astype(np.float32)
        roundtrip = core.skill_to_world(local, present)
        assert np.allclose(roundtrip, future[mask], rtol=0, atol=2e-5)
        motion = core.motion_inputs(inp['pool'], inp['present'], inp['history_times'])
        shared = core.shared_features(inp['pool'], inp['ego'], inp['present'])
        assert np.array_equal(motion, inp['motion'])
        assert np.array_equal(shared, inp['shared'])
        decision = core.action(scores, len(inp['pool']))
        assert decision == (selected[sid]['arms']['skill']['action_index'],
                            tuple(selected[sid]['arms']['skill']['subset']))

        def cpu_path():
            live = dict(inp)
            live['motion'] = core.motion_inputs(inp['pool'], inp['present'], inp['history_times'])
            live['shared'] = core.shared_features(inp['pool'], inp['ego'], inp['present'])
            predicted = core.cv_predictions(live).astype(np.float32)
            predicted[mask] = core.skill_to_world(local, present)
            x = core.selection_features(live, predicted)
            choice = core.action(scores, len(inp['pool']))
            return x, choice

        stages = {
            'motion_inputs_cpu': lambda: core.motion_inputs(inp['pool'], inp['present'], inp['history_times']),
            'history_features_cpu': lambda: core.history_features(inp['pool'], inp['ego']),
            'shared_features_cpu_includes_history': lambda: core.shared_features(inp['pool'], inp['ego'], inp['present']),
            'cv_prediction_cpu': lambda: core.cv_predictions(inp).astype(np.float32),
            'agent_local_to_scene_cpu': lambda: core.skill_to_world(local, present),
            'future_features_cpu': lambda: core.future_features(inp, future),
            'selection_features_cpu_includes_future_and_action_matrix': lambda: core.selection_features(inp, future),
            'action_axes_cpu': lambda: core.action_axes(len(inp['pool'])),
            'decision_cpu': lambda: core.action(scores, len(inp['pool'])),
            'cpu_path_with_saved_predictions_and_scores': cpu_path,
        }
        timings = {}
        for name, fn in stages.items():
            for _ in range(20):
                fn()
            samples = []
            for _ in range(args.repeats):
                start = time.perf_counter()
                fn()
                samples.append((time.perf_counter()-start)*1000)
            timings[name] = stats(samples)
        prof = cProfile.Profile()
        prof.enable()
        for _ in range(40):
            cpu_path()
        prof.disable()
        detail = []
        for (filename, lineno, name), (primitive, total, self_s, cumulative_s, _) in pstats.Stats(prof).stats.items():
            if Path(filename).name == 'core.py' or name in ('copy', 'astype', 'column_stack', 'meshgrid'):
                detail.append(dict(function=name, filename=filename, line=lineno,
                                   primitive_calls=primitive, total_calls=total,
                                   self_ms=self_s*1000, cumulative_ms=cumulative_s*1000))
        detail.sort(key=lambda r: -r['cumulative_ms'])
        n = len(inp['pool'])
        x = core.selection_features(inp, future)
        cases.append(dict(scene_id=sid, fold=fold, N=n, eligible_vehicles=int(mask.sum()),
                          action_count=18*(n-18), selector_shape=list(x.shape),
                          selector_float32_bytes=x.nbytes, shared_float32_bytes=shared.nbytes,
                          raw_action_future_pairs_float32_bytes=18*(n-18)*64*4,
                          consistency=dict(rebuilt_motion_exact=True, rebuilt_shared_exact=True,
                                           saved_decision_exact=True,
                                           world_roundtrip_max_abs_m=float(np.max(np.abs(roundtrip-future[mask])))),
                          stage_timings=timings, cprofile_iterations=40, cprofile=detail,
                          action_axes_calls_per_cpu_path=next(r['total_calls']/40 for r in detail
                                                              if r['function']=='action_axes')))
    result = dict(scope='Local Windows CPU NumPy-only diagnostics on actual v1.1 arrays; not server/GPU measurements.',
                  runtime=dict(python=sys.version, platform=platform.platform(), processor=platform.processor(), numpy=np.__version__),
                  frozen_source_sha256=protocol['code_sha256'], signature=protocol['signature'],
                  measured_components='CPU only. Saved held-out inference predictions/scores replace unmeasured GPU work.',
                  stage_overlap='history is included in shared; future features are included in selection. Percentiles are not additive.',
                  comparison_caveat='Both archived runs report the same GPU/software runtime, but were not paired controlled timing reruns. Quantile changes do not establish a fix-induced latency effect.',
                  archived_runtime_v1=old['runtime'], archived_runtime_v1_1=new['runtime'],
                  archived_quantile_comparison=comparison, local_cpu_cases=cases)
    core.write(args.output, result)
    for case in cases:
        print('N=%d eligible=%d actions=%d motion P50 %.3f shared P50 %.3f world P50 %.3f selection P50 %.3f CPU path P50 %.3f ms; action_axes calls=%.0f' %
              (case['N'], case['eligible_vehicles'], case['action_count'],
               case['stage_timings']['motion_inputs_cpu']['p50_ms'],
               case['stage_timings']['shared_features_cpu_includes_history']['p50_ms'],
               case['stage_timings']['agent_local_to_scene_cpu']['p50_ms'],
               case['stage_timings']['selection_features_cpu_includes_future_and_action_matrix']['p50_ms'],
               case['stage_timings']['cpu_path_with_saved_predictions_and_scores']['p50_ms'],
               case['action_axes_calls_per_cpu_path']))


if __name__ == '__main__':
    main()
