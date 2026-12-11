"""Read-only profiling of the completed, frozen selector v1.1 experiment.

Requires its original CUDA environment and assets. Python 3.9 compatible.
Only the new --output directory is written. No training or GT scoring occurs.
"""
import sys
from pathlib import Path

# This entry point is named profile.py. Remove its directory from the module
# search path before cProfile imports the standard-library module "profile".
_profile_directory = Path(__file__).resolve().parent
sys.path = [entry for entry in sys.path if Path(entry or '.').resolve() != _profile_directory]
sys.dont_write_bytecode = True

import argparse
import cProfile
import importlib
import json
import os
import platform
import pstats
import subprocess
import time


def parse_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workspace', default='/root/autodl-tmp/skill_future_selector_workspace_v1_1')
    p.add_argument('--package-parent', default='/root/autodl-tmp')
    p.add_argument('--output', default='/root/autodl-tmp/selector_latency_profile_workspace_v1')
    p.add_argument('--device', default='cuda:0')
    p.add_argument('--samples', type=int, default=30)
    p.add_argument('--diagnostic-samples', type=int, default=20)
    p.add_argument('--warmup', type=int, default=5)
    p.add_argument('--cprofile-samples', type=int, default=10)
    p.add_argument('--scene-ids', nargs='*', help='Optional explicit scenes; default original N min/median/max cases.')
    return p.parse_args()


def distribution(np, values):
    a = np.asarray(values, dtype=float)
    return dict(n=len(a), min_ms=float(a.min()), mean_ms=float(a.mean()),
                p50_ms=float(np.quantile(a, .5)), p90_ms=float(np.quantile(a, .9)),
                p95_ms=float(np.quantile(a, .95)), max_ms=float(a.max()),
                samples_ms=a.tolist())


def check_same(np, core, name, observed, expected, atol=1e-6):
    core.require(observed.shape == expected.shape, name+' shape differs')
    core.require(np.allclose(observed, expected, rtol=0, atol=atol), name+' differs from frozen saved inference')
    return float(np.max(np.abs(observed-expected)))


def gpu_snapshot():
    try:
        command = ['nvidia-smi', '--query-gpu=name,uuid,driver_version,pstate,temperature.gpu,utilization.gpu,clocks.current.graphics,clocks.current.memory', '--format=csv,noheader']
        r = subprocess.run(command, check=False, text=True, capture_output=True, timeout=10)
        return dict(command=command, returncode=r.returncode, stdout=r.stdout.strip(), stderr=r.stderr.strip())
    except (OSError, subprocess.TimeoutExpired) as exc:
        return dict(unavailable=str(exc))


def main():
    args = parse_args()
    if args.samples < 20 or args.diagnostic_samples < 10 or args.cprofile_samples < 1 or args.warmup < 1:
        raise ValueError('Use samples >=20, diagnostic-samples >=10 and positive warmup/cprofile counts.')
    workspace = Path(args.workspace).resolve()
    parent = Path(args.package_parent).resolve()
    out = Path(args.output).resolve()
    source = parent / 'skill_future_selector_v1_1'
    for protected in (workspace, source):
        if out == protected or protected in out.parents or out in protected.parents:
            raise ValueError('Profiling output must be disjoint from frozen workspace/package: '+str(protected))
    if out.exists():
        raise FileExistsError('Preserve existing profiling output; choose a new --output: '+str(out))
    sys.path.insert(0, str(parent))
    import numpy as np
    core = importlib.import_module('skill_future_selector_v1_1.core')
    data = importlib.import_module('skill_future_selector_v1_1.data')
    learning = importlib.import_module('skill_future_selector_v1_1.learning')
    workflow = importlib.import_module('skill_future_selector_v1_1.workflow')
    core.require(Path(core.__file__).resolve().parent == source,
                 'Loaded selector source from unexpected package path')
    # These original gates verify frozen code/assets/prepared files and every fitted fold.
    # Targets/gains are hashed by the gate but their arrays are never loaded for inference.
    config = data.verified(workspace)
    previous = Path(config['correction_source']['previous']).resolve()
    if out == previous or previous in out.parents or out in previous.parents:
        raise ValueError('Profiling output must also be disjoint from preserved v1 workspace')
    decisions = workflow.fit_gate(workspace, config)
    torch, runtime = learning.runtime(args.device)
    fit_runtime = core.read(workspace / 'fit_complete.json')['runtime']
    core.require(runtime == fit_runtime, 'Original GPU/torch/numpy/CUDA/device runtime differs; stop')
    reference = importlib.import_module('val_r2_three_seed_v1.workflow')
    original_config, panel, models = reference.verify(config['reference'])
    native = reference.adapter(original_config, models, core.MODEL)
    # adapter sets original native thread count to 8, exactly as frozen replay does.
    core.require(runtime == core.read(workspace / 'tables/replay_latency.json')['runtime'],
                 'Archived replay runtime differs')
    byid = {e['scene_id']: e for e in panel['entries']}
    bydecision = {r['scene_id']: r for r in decisions}
    if args.scene_ids:
        core.require(len(args.scene_ids) == len(set(args.scene_ids)), 'Duplicate scene IDs')
        rows = [bydecision[sid] for sid in args.scene_ids]
        selection = 'Explicit scene IDs; no outcome-dependent filtering.'
    else:
        ordered = sorted(decisions, key=lambda r: (byid[r['scene_id']]['N'], r['scene_id']))
        rows = [ordered[0], ordered[len(ordered)//2], ordered[-1]]
        selection = 'Original metadata-only minimum, median, maximum candidate count selection.'
    out.mkdir(parents=True, exist_ok=False)
    metadata = dict(version=1, signature=config['signature'], workspace=str(workspace),
                    package_parent=str(parent), output=str(out), runtime=runtime,
                    python=platform.python_version(), numpy=np.__version__,
                    torch_threads=torch.get_num_threads(), seed=core.SEED,
                    source_sha256=core.code_hashes(), profile_sha256=core.sha(__file__),
                    asset_sha256={key: config[key] for key in ('vae_sha256', 'z_stats_sha256', 'checkpoint_sha256')},
                    model_project_source_sha256=config['model']['source_sha256'],
                    original_fit_actions_sha256=core.sha(workspace / 'selected_actions.json'),
                    original_protocol_sha256=core.sha(workspace / 'protocol.json'),
                    original_replay_latency_sha256=core.sha(workspace / 'tables/replay_latency.json'),
                    samples=args.samples, diagnostic_samples=args.diagnostic_samples,
                    cprofile_samples=args.cprofile_samples, warmup=args.warmup,
                    case_selection=selection, nvidia_smi_before=gpu_snapshot(),
                    scope='Warm cached-input inference; excludes DB/sensor acquisition, disk loading, model loading, integrity gates and training.',
                    ground_truth='No GT/labels/gains are supplied to timed inference. Integrity gates only hash existing target/gain files.',
                    timing_policy='Authoritative totals call the original uninstrumented frozen functions. Component diagnostics run separately with synchronization around each GPU stage.',
                    caveat='Component synchronization changes scheduling; component quantiles are not additive and must not replace the uninstrumented total.')
    core.write(out / 'metadata.json', metadata)
    cases = []
    for row in rows:
        sid = row['scene_id']
        fold = row['fold']
        folder = workspace / 'folds' / str(fold)
        motion = learning.load_motion(folder / 'motion_final.pt', config, args.device)
        scorer = learning.load_selector(folder / 'skill.pt', args.device)
        motion_meta = core.read(folder / 'motion_final.json')
        scorer_meta = core.read(folder / 'skill.json')
        core.require(sid not in motion_meta['contract']['train_ids'], 'Motion model trained on selected scene')
        core.require(sid not in scorer_meta['contract']['train_ids'], 'Selector trained on selected scene')
        loaded, _ = reference.load_pool(Path(original_config['pools']) / (sid+'.npz'))
        # Strip labels and any other diagnostic fields before entering prediction.
        arrays = {name: loaded[name] for name in ('ego', 'pool', 'matrix')}
        del loaded
        inputs = data.scene_inputs(workspace, sid)
        expected_future = core.load_npz(folder / 'heldout_motion' / (sid+'.npz'))['predicted']
        expected_scores = core.load_npz(folder / 'heldout_scores/skill' / (sid+'.npz'))['predicted_gain']
        expected_features = core.load_npz(folder / 'features/skill' / (sid+'.npz'))['X']
        expected_choice = (row['arms']['skill']['action_index'], tuple(row['arms']['skill']['subset']))
        rebuilt = dict(inputs)
        rebuilt['motion'] = core.motion_inputs(inputs['pool'], inputs['present'], inputs['history_times'])
        rebuilt['shared'] = core.shared_features(inputs['pool'], inputs['ego'], inputs['present'])
        consistency = dict(
            rebuilt_motion_max_abs=check_same(np, core, 'motion input', rebuilt['motion'], inputs['motion'], 0),
            rebuilt_shared_max_abs=check_same(np, core, 'shared input', rebuilt['shared'], inputs['shared'], 0))
        frozen_future = learning.motion_predict(motion, rebuilt)
        frozen_features = core.selection_features(rebuilt, frozen_future)
        frozen_scores = learning.selector_predict(scorer, frozen_features)
        frozen_choice = core.action(frozen_scores, len(inputs['pool']))
        core.require(frozen_choice == expected_choice, 'Live decision differs from saved held-out decision')
        consistency.update(
            frozen_future_max_abs_m=check_same(np, core, 'future', frozen_future, expected_future),
            frozen_features_max_abs=check_same(np, core, 'features', frozen_features, expected_features),
            frozen_scores_max_abs_m=check_same(np, core, 'score', frozen_scores, expected_scores),
            saved_decision_exact=True, motion_and_selector_scene_held_out=True)
        with torch.inference_mode():
            expected_native = workflow.native_prediction(native, arrays, expected_choice[1]).detach().clone()

        def baseline():
            return workflow.native_prediction(native, arrays, tuple(range(18)))

        def chosen_native():
            return workflow.native_prediction(native, arrays, expected_choice[1])

        def full():
            live = dict(inputs)
            live['motion'] = core.motion_inputs(inputs['pool'], inputs['present'], inputs['history_times'])
            live['shared'] = core.shared_features(inputs['pool'], inputs['ego'], inputs['present'])
            ix, subset, _ = learning.deploy_select(motion, scorer, live, 'skill')
            core.require((ix, subset) == expected_choice, 'Live selection differs from saved action')
            return workflow.native_prediction(native, arrays, subset)

        observed_native = full()
        torch.cuda.synchronize(args.device)
        native_error = float((observed_native-expected_native).abs().max().cpu())
        core.require(native_error <= 1e-6, 'Native prediction differs for same frozen chosen subset')
        consistency['native_prediction_max_abs_m'] = native_error
        for _ in range(args.warmup):
            baseline()
            full()
        base_samples, total_samples = [], []
        for _ in range(args.samples):
            torch.cuda.synchronize(args.device)
            start = time.perf_counter()
            baseline()
            torch.cuda.synchronize(args.device)
            base_samples.append((time.perf_counter()-start)*1000)
            start = time.perf_counter()
            full()
            torch.cuda.synchronize(args.device)
            total_samples.append((time.perf_counter()-start)*1000)
        # A separate pass isolates native subset effects without inserting work
        # between the authoritative baseline/pipeline pairs above.
        for _ in range(args.warmup):
            chosen_native()
        chosen_native_samples = []
        for _ in range(args.samples):
            torch.cuda.synchronize(args.device)
            start = time.perf_counter()
            chosen_native()
            torch.cuda.synchronize(args.device)
            chosen_native_samples.append((time.perf_counter()-start)*1000)
        authoritative = dict(baseline=distribution(np, base_samples),
                             skill_pipeline=distribution(np, total_samples),
                             chosen_native_separate_pass=distribution(np, chosen_native_samples),
                             interleaved_order='baseline then pipeline, as original replay',
                             component_instrumentation=False)
        authoritative['p95_relative_overhead'] = (authoritative['skill_pipeline']['p95_ms'] /
                                                  authoritative['baseline']['p95_ms'] - 1)
        stage_samples, event_samples = {}, {}

        def cpu_stage(name, fn):
            start = time.perf_counter()
            value = fn()
            stage_samples.setdefault(name, []).append((time.perf_counter()-start)*1000)
            return value

        def gpu_stage(name, fn, events=True):
            torch.cuda.synchronize(args.device)
            before = torch.cuda.Event(enable_timing=True) if events else None
            after = torch.cuda.Event(enable_timing=True) if events else None
            start = time.perf_counter()
            if events:
                before.record()
            value = fn()
            if events:
                after.record()
            torch.cuda.synchronize(args.device)
            stage_samples.setdefault(name, []).append((time.perf_counter()-start)*1000)
            if events:
                event_samples.setdefault(name, []).append(float(before.elapsed_time(after)))
            return value

        def shared_remainder(history):
            p = inputs['present']
            q = np.column_stack([p[:, :2], p[:, 3:5], np.sin(p[:, 2]),
                                 np.cos(p[:, 2]), p[:, 5:7]])
            x = np.column_stack([history, core.pairs(q)])
            core.require(x.shape[1] == 120 and np.isfinite(x).all(), 'Bad shared features')
            return x.astype(np.float32)

        def action_matrix(shared, features):
            x = np.column_stack([shared, core.pairs(features)])
            core.require(x.shape[1] == 184 and np.isfinite(x).all(), 'Bad selector features')
            return x.astype(np.float32)

        mask = inputs['skill_eligible']
        core.require(mask.any(), 'Diagnostic selected case has no eligible motion rows')
        for iteration in range(args.diagnostic_samples):
            live = dict(inputs)
            live['motion'] = cpu_stage('motion_features_cpu', lambda: core.motion_inputs(
                inputs['pool'], inputs['present'], inputs['history_times']))
            history = cpu_stage('history_features_cpu', lambda: core.history_features(inputs['pool'], inputs['ego']))
            live['shared'] = cpu_stage('shared_present_pairs_and_join_cpu', lambda: shared_remainder(history))
            predicted = cpu_stage('cv_fallback_initialization_cpu', lambda: core.cv_predictions(live).astype(np.float32))
            with torch.no_grad():
                xt = gpu_stage('motion_h2d_with_cpu_mask', lambda: learning.tensor(live['motion'][mask], args.device))
                q = gpu_stage('history_mlp_gpu_with_normalization', lambda: motion['model']((xt-motion['mean'])/motion['std']))
                local_gpu = gpu_stage('frozen_vae_decode_gpu_with_latent_denormalization',
                                      lambda: motion['vae'].decode(q*motion['zstd']+motion['zmean']))
                local = gpu_stage('motion_d2h_and_numpy', lambda: local_gpu.cpu().numpy(), events=False)

            def world_and_assign():
                core.require(np.isfinite(local).all(), 'Nonfinite skill future')
                predicted[mask] = core.skill_to_world(local, inputs['present'][mask])
                return predicted

            predicted = cpu_stage('agent_local_to_scene_and_assignment_cpu', world_and_assign)
            features = cpu_stage('future_features_cpu', lambda: core.future_features(live, predicted))
            x = cpu_stage('future_action_pairs_and_matrix_cpu', lambda: action_matrix(live['shared'], features))
            with torch.no_grad():
                xt = gpu_stage('scorer_h2d', lambda: learning.tensor(x, args.device))
                score_gpu = gpu_stage('scorer_gpu_with_normalization_and_gain_scale',
                    lambda: scorer['model']((xt-scorer['mean'])/scorer['std']).squeeze(1)*core.PROTOCOL['gain_scale_m'])
                scores = gpu_stage('scorer_d2h_and_numpy', lambda: score_gpu.cpu().numpy(), events=False)
            chosen = cpu_stage('decision_and_subset_cpu', lambda: core.action(scores, len(inputs['pool'])))
            y = gpu_stage('native_skillformer_including_subset_mapping',
                          lambda: workflow.native_prediction(native, arrays, chosen[1]), events=False)
            # Equality checks stay outside component timers.
            core.require(chosen == expected_choice, 'Diagnostic action differs')
            check_same(np, core, 'diagnostic future', predicted, frozen_future)
            check_same(np, core, 'diagnostic matrix', x, frozen_features)
            check_same(np, core, 'diagnostic scores', scores, frozen_scores)
            core.require(float((y-expected_native).abs().max().cpu()) <= 1e-6, 'Diagnostic native prediction differs')
        diagnostic = dict(synchronized_wall={k: distribution(np, v) for k, v in stage_samples.items()},
                          cuda_event_elapsed={k: distribution(np, v) for k, v in event_samples.items()},
                          event_caveat='CUDA event intervals include stream/dispatch gaps; they are diagnostic elapsed intervals, not pure kernel sums.',
                          all_diagnostic_iterations_matched_frozen_predictions=True,
                          percentile_warning='Do not add P50/P90/P95 across components. Synchronization overhead changes the diagnostic path.')
        prof = cProfile.Profile()
        prof.enable()
        for _ in range(args.cprofile_samples):
            full()
            torch.cuda.synchronize(args.device)
        prof.disable()
        prof.dump_stats(str(out / (sid+'.cprofile')))
        profile_rows = []
        for (filename, line, name), (primitive, total, self_s, cumulative_s, _) in pstats.Stats(prof).stats.items():
            if Path(filename).name in ('core.py', 'learning.py', 'workflow.py') or name in ('meshgrid', 'column_stack') or 'copy' in name or 'astype' in name:
                profile_rows.append(dict(function=name, filename=filename, line=line,
                                         primitive_calls=primitive, total_calls=total,
                                         self_ms=self_s*1000, cumulative_ms=cumulative_s*1000))
        profile_rows.sort(key=lambda r: -r['cumulative_ms'])
        axes = [r for r in profile_rows if r['function']=='action_axes' and Path(r['filename']).parent==source]
        core.require(len(axes)==1 and axes[0]['total_calls']==4*args.cprofile_samples,
                     'Frozen action_axes call count differs from expected four/full pipeline')
        case = dict(scene_id=sid, fold=fold, N=len(inputs['pool']),
                    eligible_vehicles=int(mask.sum()), actions=18*(len(inputs['pool'])-18),
                    motion_checkpoint_sha256=core.sha(folder / 'motion_final.pt'),
                    scorer_checkpoint_sha256=core.sha(folder / 'skill.pt'),
                    consistency=consistency, authoritative=authoritative, diagnostic=diagnostic,
                    cprofile=dict(iterations=args.cprofile_samples, action_axes_calls_per_pipeline=4,
                                  rows=profile_rows,
                                  caveat='CPU/Python profile includes waits in CUDA calls and NumPy copies; not GPU kernel timing.'))
        cases.append(case)
        core.write(out / (sid+'.json'), case)
        print('N=%d actions=%d baseline P95 %.3f ms pipeline P95 %.3f ms overhead %.1f%%; diagnostics matched.' %
              (case['N'], case['actions'], authoritative['baseline']['p95_ms'],
               authoritative['skill_pipeline']['p95_ms'], authoritative['p95_relative_overhead']*100), flush=True)
        del motion, scorer
    metadata['nvidia_smi_after'] = gpu_snapshot()
    # Verify protected immutable gates again before accepting profiling output.
    data.verified(workspace)
    workflow.fit_gate(workspace, config)
    metadata['frozen_gates_rechecked_after_profile'] = True
    core.write(out / 'metadata.json', metadata)
    core.write(out / 'profile_results.json', dict(metadata=metadata, cases=cases, passed=True))
    print('Completed independent profiling output: '+str(out / 'profile_results.json'), flush=True)


if __name__ == '__main__':
    main()
