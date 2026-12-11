"""Drive and read back the bounded CL722 Phase C segments on 142."""

import argparse
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

from phase_c_windows import clean_pair, phase_b_boundary, snapshot
from trial_guard import TASK, WF_CACHE, active_wayformer, confined, file_sha, read_bound, resource_free
from trial_guard_r3 import command, require_idle_mig
from trial_run_r5 import (NvidiaPeak, configure_mtr, configure_wayformer, install_route_packages,
                          outputs, require_files, sample_cuda_allocator)


TRAIN = {'C1': (128, 768), 'C2': (256, 256), 'C3': (64, 768)}
EVAL = {f'C4{short}{n}': (model, n) for short, model in (('m', 'MTR'), ('w', 'Wayformer')) for n in (1, 4, 8)}
LABELS = (*TRAIN, *EVAL)
R5_TIMING_SHA = '80a2cc9ac8e392307a1367e0402830b85579d0fa749ad8b70cc99312260c7343'
ALLOCATOR = 'expandable_segments:True'


def trial_file(label, suffix):
    return TASK / f'trial_{label}_{suffix}'


def result_root(label):
    return TASK / f'trial_{label.lower()}'


def formal_and_gpu(plan):
    activity = active_wayformer()
    if activity['pid'] != 1040823:
        raise ValueError(f'Formal Wayformer PID changed since Phase B: {activity!r}')
    gpu = require_idle_mig(plan['mig_uuid'])
    if gpu['nvidia_smi_mig_total_mib'] != plan['mig_total_mib'] or gpu['gpu0_selected_smi'] != plan['gpu0_selected_smi']:
        raise ValueError(f'GPU 0 capacity or selected telemetry changed: {gpu!r}')
    rows = command('nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader')
    gpu1 = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
    entries = [tuple(field.strip() for field in line.split(',')) for line in rows.splitlines() if line.strip()]
    if (gpu1, str(activity['pid'])) not in entries:
        raise ValueError(f'Formal Wayformer PID is absent from GPU 1: {entries!r}')
    return activity, gpu


def task_processes():
    exempt = {os.getpid()}
    parent = os.getppid()
    while parent > 1 and parent not in exempt:
        exempt.add(parent)
        status = (Path('/proc') / str(parent) / 'status').read_text().splitlines()
        parent = int(next(row.split()[1] for row in status if row.startswith('PPid:')))
    found = []
    for entry in Path('/proc').iterdir():
        if not entry.name.isdecimal() or int(entry.name) in exempt:
            continue
        try:
            if entry.stat().st_uid != os.getuid():
                continue
            cwd = (entry / 'cwd').readlink()
        except (FileNotFoundError, PermissionError, ProcessLookupError):
            continue
        if cwd == TASK or TASK in cwd.parents:
            found.append(int(entry.name))
    return sorted(found)


def envelope(plan, label):
    batch, cap = TRAIN[label]
    row, raw = plan['mtr_row_bytes'][str(cap)], plan['mtr_row_bytes']['768']
    # The bound memory_envelope calculation used in Phase A, rescaled for the new batches.
    collated, original = batch * row, batch * raw
    shared = collated * 8 * 2
    host = shared + 8 * (original + collated) + 2 * collated
    observed = resource_free()
    if 2 * shared > observed['shm_free_bytes'] or 2 * host > observed['ram_available_bytes']:
        raise ValueError(f'{label} memory bound refused: shared={shared}, host={host}, free={observed!r}')
    return {**observed, 'shared_tensor_bound_bytes': shared, 'ram_tensor_bound_bytes': host,
            'batch_bytes': collated, 'raw_batch_bytes': original, 'workers': 8, 'prefetch_per_worker': 2}


def page_cache():
    executable = shutil.which('fincore')
    if not executable:
        return {'status': 'unavailable'}
    sample = subprocess.run([executable, '--bytes', '--noheadings', '--raw', '--output', 'RES,SIZE,PAGES',
                             str(TASK / '0.h5')], capture_output=True, text=True, timeout=15)
    match = re.fullmatch(r'\s*(\d+)\s+(\d+)\s+(\d+)\s*', sample.stdout)
    if sample.returncode != 0 or sample.stderr or not match:
        raise ValueError(f'Unexpected fincore response: status={sample.returncode}, stdout={sample.stdout!r}, stderr={sample.stderr!r}')
    resident, size, pages = map(int, match.groups())
    return {'resident_bytes': resident, 'file_bytes': size, 'pages': pages, 'fraction': min(resident, size) / size}


def timing_path(plan, activity):
    root = Path(f'/tmp3/thsxw_wf/train/{activity["run_identity"]}/runs')
    timing = confined(Path(plan['wayformer_timing_path']), root)
    if timing.name != 'timing_rank0.jsonl':
        raise ValueError('Unexpected formal timing path')
    return timing


def previous_boundary(timing, previous):
    if previous == 'R5':
        path = result_root(previous) / 'r7_wayformer_timing.json'
        report = read_bound(path, R5_TIMING_SHA)
        return phase_b_boundary(timing, report), None
    terminal = trial_file(previous, 'terminal.txt')
    if not terminal.read_text(encoding='ascii').strip().endswith(' rc=0'):
        raise ValueError(f'Unsuccessful predecessor {previous}')
    start_ns = int(trial_file(previous, 'started_ns.txt').read_text(encoding='ascii'))
    end_ns = terminal.stat().st_mtime_ns
    elapsed_ns = end_ns - start_ns
    if elapsed_ns <= 0:
        raise ValueError(f'Invalid launch and terminal times for {previous}')
    required_ns = min(elapsed_ns, 900 * 10**9)
    cooldown = {'previous_launch_to_terminal_s': elapsed_ns / 10**9, 'required_s': required_ns / 10**9,
                'actual_s': (time.time_ns() - end_ns) / 10**9,
                'remaining_s': max(0, (end_ns + required_ns - time.time_ns()) / 10**9)}
    report = json.loads((result_root(previous) / 'r7_wayformer_timing.json').read_bytes())
    return report['after_snapshot'], cooldown


def verify_files(args):
    manifest = read_bound(confined(args.binding, TASK), args.binding_sha)
    release = confined(args.release, TASK)
    if file_sha(release) != args.release_sha or manifest['release_sha256'] != args.release_sha:
        raise ValueError('Phase C addendum binding differs')
    for relative, expected in manifest['files'].items():
        path = confined(TASK / relative, TASK)
        if file_sha(path) != expected:
            raise ValueError(f'Bound Phase C file differs: {relative}')
    if manifest['files']['trial_segment_phase_c.sh'] not in release.read_text(encoding='utf-8'):
        raise ValueError('Phase C addendum omits the launcher digest')
    return read_bound(TASK / 'trial_input_plan.json', args.plan_sha)


def readback(plan, args):
    activity, gpu = formal_and_gpu(plan)
    task_pids = task_processes()
    observed = {'wayformer': activity, 'gpu0': gpu, 'task_pids': task_pids, 'epoch_ns': time.time_ns()}
    print('PHASE_C_STATE', json.dumps(observed, sort_keys=True), flush=True)
    if task_pids:
        raise ValueError(f'Task workload processes remain: {task_pids}')
    label = args.label
    timing = timing_path(plan, activity)
    if args.action == 'pre':
        output = result_root(label)
        candidates = [output, *(trial_file(label, s) for s in ('terminal.txt', 'started_ns.txt', 'stdout.log',
                                                                'stderr.log', 'session.log'))]
        if any(path.exists() or path.is_symlink() for path in candidates):
            raise ValueError(f'Phase C label has already been used: {label}')
        previous, dwell = previous_boundary(timing, args.previous)
        observed.update(previous_end=previous, cooldown=dwell)
        if label in TRAIN:
            observed.update(resources=envelope(plan, label), page_cache=page_cache())
        print('PHASE_C_PRE', label, json.dumps(observed, sort_keys=True))
        return

    terminal = trial_file(label, 'terminal.txt').read_text(encoding='ascii').strip()
    print('PHASE_C_TERMINAL', label, terminal)
    root = result_root(label)
    artifacts = [trial_file(label, s) for s in ('terminal.txt', 'started_ns.txt', 'stdout.log', 'stderr.log', 'session.log')]
    artifacts.extend(root / name for name in ('before.json', 'after.json', 'trial_result.json', 'r7_wayformer_timing.json'))
    core_json = frozenset(path for path in artifacts if path.suffix == '.json')
    if label in EVAL:
        artifacts.extend(path for path in sorted(root.glob('worker_*')) if path.is_file())
        artifacts.extend(path for path in [root / 'go.json', root / 'go_pending.json'] if path.is_file())
    for path in artifacts:
        if not path.is_file():
            print('PHASE_C_MISSING', path.relative_to(TASK))
            continue
        relative = str(path.relative_to(TASK))
        raw = path.read_bytes()
        print('PHASE_C_ARTIFACT', relative, len(raw), file_sha(path))
        if path in core_json:
            print('PHASE_C_JSON', relative, json.dumps(json.loads(raw), separators=(',', ':')))
        elif path.suffix == '.log' and not terminal.endswith(' rc=0'):
            print('PHASE_C_LOG_TAIL', relative, raw.decode('utf-8', errors='replace')[-4500:])


def sampler_fields(sampler):
    try:
        return sampler.result()
    except RuntimeError as exc:
        return {'nvidia_smi_gpu0_parent_samples': sampler.samples_mib,
                'nvidia_smi_gpu0_parent_peak_mib': max(sampler.samples_mib, default=None),
                'nvidia_smi_sampler_error': str(exc.__cause__ or exc)}


def cuda_setup(plan, mode, activity):
    os.environ.update(CUDA_VISIBLE_DEVICES=plan['mig_uuid'], CUDA_DEVICE_ORDER='PCI_BUS_ID', WANDB_MODE='disabled')
    install_route_packages(TASK / 'src')
    import pytorch_lightning as pl
    import torch

    if torch.cuda.device_count() != 1:
        raise ValueError('Exactly one bound CUDA device is required')
    cls, cfg = configure_mtr(plan) if mode == 'MTR' else configure_wayformer(activity)
    seed = int(cfg['seed'])
    pl.seed_everything(seed, workers=False)
    torch.set_float32_matmul_precision(cfg.get('float32_matmul_precision', 'medium'))
    if mode == 'Wayformer':
        torch.backends.cudnn.benchmark = cfg['benchmark']
        torch.use_deterministic_algorithms(cfg['deterministic'])
    return torch, cls, cfg, seed


def launch(plan, args):
    label = args.label
    training = label in TRAIN
    mode = 'MTR' if training else EVAL[label][0]
    activity, gpu = formal_and_gpu(plan)
    timing = timing_path(plan, activity)
    previous, dwell = previous_boundary(timing, args.previous)
    if dwell is not None and dwell['remaining_s'] > 0:
        raise ValueError(f'Inter-segment wall interval is too short: {dwell!r}')
    resources = envelope(plan, label) if training else None
    manifest = require_files(plan, mode)
    if training and (os.environ.get('PYTORCH_CUDA_ALLOC_CONF') != ALLOCATOR or os.environ.get('PYTORCH_ALLOC_CONF')):
        raise ValueError('Training allocator environment does not match the release')
    os.environ.update(CUDA_VISIBLE_DEVICES=plan['mig_uuid'], CUDA_DEVICE_ORDER='PCI_BUS_ID', WANDB_MODE='disabled')
    if training:
        torch, cls, cfg, seed = cuda_setup(plan, mode, activity)
        capacity = cfg['max_num_roads']
        gpu['torch_mig_total_bytes'] = torch.cuda.get_device_properties(0).total_memory
        if gpu['torch_mig_total_bytes'] != 42406903808:
            raise ValueError(f'Torch device capacity changed: {gpu!r}')
    root = result_root(label)
    root.mkdir(mode=0o700)
    outputs(root, 'before.json', {'wayformer': activity, 'gpu': gpu, 'resources': resources, 'cooldown': dwell})
    before = snapshot(timing)
    try:
        if training:
            from phase_c_train import train_full_pass
            from trial_data import ExistingTrainingCache

            batch, polylines = TRAIN[label]
            if capacity != 768 or batch != int(cfg['train_batch_size']) // {'C1': 2, 'C2': 1, 'C3': 4}[label]:
                raise ValueError('Training dimensions differ from the bound MTR config')
            data = ExistingTrainingCache(TASK, manifest, '0.h5', capacity, slice_to=256 if label == 'C2' else None)
            model = cls(cfg)
            allocation = sample_cuda_allocator(torch)
            before = snapshot(timing)
            with NvidiaPeak() as sampler:
                result = train_full_pass(model, data, root, batch, polylines, 8, 4, cfg['grad_clip_norm'], seed)
            result.update(sampler_fields(sampler), allocator_check=allocation, allocator=ALLOCATOR)
        else:
            from phase_c_eval import concurrent_evaluation

            result, before, ended = concurrent_evaluation(root, mode, EVAL[label][1], args.plan_sha, timing)
        outputs(root, 'trial_result.json', result)
    finally:
        activity_after = active_wayformer()
        outputs(root, 'after.json', {'wayformer': activity_after})
        if activity != activity_after:
            raise RuntimeError('Formal Wayformer identity changed during the segment')
        end = ended if not training and 'ended' in locals() else snapshot(timing)
        windows = clean_pair(timing, previous, before, end, include_median=training)
        outputs(root, 'r7_wayformer_timing.json', windows)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=('pre', 'run', 'post'))
    p.add_argument('label', choices=LABELS)
    p.add_argument('--previous', required=True, choices=('R5', *LABELS))
    p.add_argument('--plan-sha', required=True)
    p.add_argument('--binding', type=Path, required=True)
    p.add_argument('--binding-sha', required=True)
    p.add_argument('--release', type=Path, required=True)
    p.add_argument('--release-sha', required=True)
    args = p.parse_args()
    if Path.cwd() != TASK or TASK.resolve(strict=True) != TASK:
        raise ValueError('Phase C requires the canonical task directory')
    plan = verify_files(args)
    if args.action == 'run':
        launch(plan, args)
    else:
        readback(plan, args)


if __name__ == '__main__':
    main()
