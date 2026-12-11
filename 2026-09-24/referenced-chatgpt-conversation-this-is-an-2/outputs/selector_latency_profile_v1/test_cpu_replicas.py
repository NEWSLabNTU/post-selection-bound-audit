"""Validate profiler NumPy replicas on actual saved inference arrays, no GPU."""
import argparse
import ast
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import numpy as np


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--received', required=True)
    p.add_argument('--output', required=True)
    args = p.parse_args()
    received = Path(args.received)
    root = received / 'skill_future_selector_workspace_v1_1'
    source = received / 'skill_future_selector_v1_1/core.py'
    spec = importlib.util.spec_from_file_location('frozen_cpu_core', source)
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    profiler = Path(__file__).with_name('profile.py')
    tree = ast.parse(profiler.read_text(encoding='utf-8'), feature_version=(3, 9))
    for sibling in ('local_cpu_analysis.py', 'test_cpu_replicas.py'):
        ast.parse(Path(__file__).with_name(sibling).read_text(encoding='utf-8'), feature_version=(3, 9))
    selected = {r['scene_id']: r for r in core.read(root / 'selected_actions.json')}
    cases = core.read(root / 'tables/replay_latency.json')['timings']
    results = []
    for row in cases:
        sid = row['scene_id']
        inputs = core.load_npz(root / 'prepared' / sid / 'inputs.npz')
        folder = root / 'folds' / str(selected[sid]['fold'])
        future = core.load_npz(folder / 'heldout_motion' / (sid+'.npz'))['predicted']
        namespace = dict(np=np, core=core, inputs=inputs)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name in ('shared_remainder', 'action_matrix'):
                module = ast.Module(body=[node], type_ignores=[])
                ast.fix_missing_locations(module)
                exec(compile(module, str(profiler), 'exec'), namespace)
        history = core.history_features(inputs['pool'], inputs['ego'])
        shared = namespace['shared_remainder'](history)
        features = core.future_features(inputs, future)
        matrix = namespace['action_matrix'](shared, features)
        expected_shared = core.shared_features(inputs['pool'], inputs['ego'], inputs['present'])
        expected_matrix = core.selection_features(inputs, future)
        saved_matrix = core.load_npz(folder / 'features/skill' / (sid+'.npz'))['X']
        assert np.array_equal(shared, expected_shared)
        assert np.array_equal(shared, inputs['shared'])
        assert np.array_equal(matrix, expected_matrix)
        assert np.array_equal(matrix, saved_matrix)
        scores = core.load_npz(folder / 'heldout_scores/skill' / (sid+'.npz'))['predicted_gain']
        choice = core.action(scores, len(inputs['pool']))
        assert choice == (selected[sid]['arms']['skill']['action_index'],
                          tuple(selected[sid]['arms']['skill']['subset']))
        results.append(dict(scene_id=sid, N=len(inputs['pool']),
                            shared_replica_exact=True, shared_saved_exact=True,
                            action_matrix_replica_exact=True, action_matrix_saved_exact=True,
                            saved_decision_exact=True, assertion_count=5))
    result = dict(passed=True, python_3_9_syntax_passed=True, actual_cases=results,
                  numpy_assertions_passed=15, profile_py_sha256=core.sha(profiler),
                  local_numpy=np.__version__,
                  gpu_execution='Not performed locally; CUDA/MLP/VAE/native timing remains unverified until server run.')
    core.write(args.output, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
