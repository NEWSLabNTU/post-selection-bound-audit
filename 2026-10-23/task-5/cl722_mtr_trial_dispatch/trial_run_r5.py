"""CL722 bounded trial driver. Reads only the two named training roots."""
import argparse
import json
import os
import threading
from pathlib import Path

from timing_windows import paired, snapshot
from trial_formal_config import formal_fields
from trial_import_route_r4 import install_route_packages
from trial_guard import (SOURCE, TASK, WF_CACHE, active_wayformer, check_training_product,
                         confined, file_sha, read_bound, require_memory_envelope)
from trial_guard_r3 import command, require_idle_mig


TRAIN_SEGMENTS = ('R1', 'R2', 'R3')
RUN_LABELS = {name + 'r5': name for name in TRAIN_SEGMENTS}


class NvidiaPeak:
    def __init__(self):
        self.finished = threading.Event()
        self.samples_mib = []
        self.error = None
        self.worker = None

    def sample(self):
        try:
            while not self.finished.is_set():
                memory = command('nvidia-smi', '-i', '0', '--query-gpu=memory.used', '--format=csv,noheader,nounits')
                self.samples_mib.append(int(memory.strip()))
                self.finished.wait(1.0)
        except Exception as exc:
            self.error = exc

    def __enter__(self):
        self.worker = threading.Thread(target=self.sample)
        self.worker.start()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.finished.set()
        self.worker.join()

    def result(self):
        if self.error:
            raise RuntimeError('nvidia-smi peak sampler failed') from self.error
        if not self.samples_mib:
            raise RuntimeError('nvidia-smi peak sampler produced no observations')
        return {'nvidia_smi_gpu0_parent_peak_mib': max(self.samples_mib),
                'nvidia_smi_gpu0_parent_samples': self.samples_mib}


def outputs(path, name, values):
    with (path / name).open('x', encoding='utf-8') as result:
        json.dump(values, result, indent=2, sort_keys=True)
        result.write('\n')


def require_files(plan, model):
    # Training bytes were hashed on the receiver. The transfer certificate pins
    # inode, size, mtime and ctime so large inputs need not be reread to warm the cache.
    source_data = plan['products'][model]
    root = TASK if model == 'MTR' else WF_CACHE
    for name in ('0.h5', 'file_list.pkl'):
        selected = confined(root / name, root)
        binding = source_data[name]
        check_training_product(selected, binding['certificate'], binding['expected_sha256'])
    return source_data['file_list.pkl']['expected_sha256']


def configure_mtr(plan):
    from omegaconf import OmegaConf
    from unitraj.models.mtr.MTR import MotionTransformer

    source = TASK / 'src/unitraj'
    base = source / 'configs/config.yaml'
    method = source / 'configs/method/MTR.yaml'
    for path, expected in ((base, plan['mtr_base_config_sha256']), (method, plan['mtr_method_config_sha256'])):
        actual = file_sha(path)
        if actual != expected:
            raise ValueError(f'MTR YAML SHA-256 expected={expected} observed={actual}')
    origin = OmegaConf.load(base)
    native = OmegaConf.load(method)
    saved = read_bound(TASK / 'mtr_read_config.json', plan['mtr_read_config_sha256'])
    cfg = OmegaConf.to_container(OmegaConf.merge(origin, native), resolve=True)
    for key in ('past_len', 'future_len', 'max_num_agents', 'max_num_roads', 'object_type', 'center_offset_of_map'):
        cfg[key] = saved[key]
    configured = Path(cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'])
    intention = confined(source / configured, source)
    cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'] = str(intention)
    return MotionTransformer, cfg


def configure_wayformer(training_run):
    from omegaconf import OmegaConf
    from unitraj.models.wayformer.wayformer import Wayformer

    config_path = Path(training_run['config'])
    fields = formal_fields(config_path, training_run['config_sha256'])
    if str(WF_CACHE) not in [root['h5_dir'] for root in fields['train_roots']]:
        raise ValueError('wayformer cache is not among the formal training roots')
    layers = []
    for name in ('upstream_config_yaml', 'method_yaml'):
        artifact = fields[name]
        path = confined(Path(artifact['path']), SOURCE)
        if file_sha(path) != artifact['sha256']:
            raise ValueError(f'formal Wayformer source configuration changed: {path}')
        layers.append(OmegaConf.load(path))
    source_paths = ('unitraj/models/wayformer/wayformer.py', 'unitraj/models/wayformer/wayformer_utils.py',
                    'unitraj/models/base_model/base_model.py')
    for relative in source_paths:
        actual = file_sha(TASK / 'src' / relative)
        if actual != fields['bound_source_sha256'][relative]:
            raise ValueError(f'Wayformer formal source digest changed: {relative}')
    cfg = OmegaConf.to_container(OmegaConf.merge(*layers), resolve=True)
    for key in ('seed', 'float32_matmul_precision', 'benchmark', 'deterministic'):
        cfg[key] = fields[key]
    return Wayformer, cfg


def sample_cuda_allocator(torch):
    torch.cuda.reset_peak_memory_stats()
    initial = torch.cuda.memory_allocated()
    tensor = torch.empty(4096, device='cuda:0', dtype=torch.float32)
    torch.cuda.synchronize()
    expected = tensor.numel() * tensor.element_size()
    allocated = torch.cuda.max_memory_allocated() - initial
    if expected != allocated:
        raise ValueError(f'known CUDA allocation peak expected={expected} observed={allocated}')
    del tensor
    return {'expected_bytes': expected, 'measured_bytes': allocated}


def launch(plan, segment, label):
    mode = 'Wayformer' if segment == 'R5' else 'MTR'
    manifest_digest = require_files(plan, mode)
    activity_before = active_wayformer()
    gpu = require_idle_mig(plan['mig_uuid'])
    if gpu['nvidia_smi_mig_total_mib'] != plan['mig_total_mib']:
        raise ValueError('the GPU 0 MIG capacity changed since preflight')
    if gpu['gpu0_selected_smi'] != plan['gpu0_selected_smi']:
        raise ValueError(f'GPU 0 selected status expected={plan["gpu0_selected_smi"]} observed={gpu["gpu0_selected_smi"]}')
    resources = require_memory_envelope(plan['memory'][segment]) if segment in TRAIN_SEGMENTS else None
    os.environ['CUDA_VISIBLE_DEVICES'] = gpu['uuid']
    os.environ['CUDA_DEVICE_ORDER'] = 'PCI_BUS_ID'
    os.environ['WANDB_MODE'] = 'disabled'
    install_route_packages(TASK / 'src')
    import pytorch_lightning as pl
    import torch
    from trial_data import ExistingTrainingCache

    if torch.cuda.device_count() != 1:
        raise ValueError(f'exactly one visible CUDA device required, observed={torch.cuda.device_count()}')
    cls, cfg = configure_mtr(plan) if mode == 'MTR' else configure_wayformer(activity_before)
    capacity = cfg['max_num_roads']
    root = TASK if mode == 'MTR' else WF_CACHE
    data = ExistingTrainingCache(root, manifest_digest, '0.h5', capacity, slice_to=256 if segment == 'R3' else None)
    seed = int(cfg['seed'])
    pl.seed_everything(seed, workers=False)
    torch.set_float32_matmul_precision(cfg.get('float32_matmul_precision', 'medium'))
    if mode == 'Wayformer':
        torch.backends.cudnn.benchmark = cfg['benchmark']
        torch.use_deterministic_algorithms(cfg['deterministic'])
    compiled_model = cls(cfg)
    gpu['torch_mig_total_bytes'] = torch.cuda.get_device_properties(0).total_memory
    timing = confined(Path(plan['wayformer_timing_path']), Path(f'/tmp3/thsxw_wf/train/{activity_before["run_identity"]}/runs'))
    if timing.name != 'timing_rank0.jsonl':
        raise ValueError('unexpected Wayformer timing filename')
    output = TASK / f'trial_{label.lower()}'
    output.mkdir(mode=0o700)
    outputs(output, 'before.json', {'wayformer': activity_before, 'gpu': gpu, 'resources': resources})
    if segment in ('R4', 'R5'):
        from trial_eval import evaluate, preload
        cached = preload(data, 384)
        operation = lambda: evaluate(compiled_model, data, cached, mode, seed)
    else:
        from trial_train_r5 import train
        if segment == 'smoke':
            batch, workers, steps, warmup = 2, 0, 1, 0
        else:
            batch = int(cfg['train_batch_size']) // (2 if segment == 'R2' else 1)
            workers, steps, warmup = resources['workers'], 24, 4
            if resources['batch_bytes'] != batch * plan['mtr_row_bytes'][str(256 if segment == 'R3' else capacity)]:
                raise ValueError('derived batch size disagrees with the bound memory calculation')
        polylines = 256 if segment == 'R3' else capacity
        operation = lambda: train(compiled_model, data, str(output), batch, polylines, workers,
                                  steps, warmup, cfg['grad_clip_norm'], seed)
    began = snapshot(timing) if segment != 'smoke' else None
    try:
        if segment in TRAIN_SEGMENTS:
            allocation = sample_cuda_allocator(torch)
            with NvidiaPeak() as nvidia:
                result = operation()
            result.update(nvidia.result(), allocator_check=allocation)
        else:
            result = operation()
        if segment == 'smoke':
            if result.pop('status') != 'complete':
                raise RuntimeError('batch-two optional smoke did not complete one native step')
            result = {key: result[key] for key in ('batch_size', 'polylines', 'workers', 'native_calls')}
        outputs(output, 'trial_result.json', result)
    finally:
        activity_after = active_wayformer()
        outputs(output, 'after.json', {'wayformer': activity_after})
        if activity_after != activity_before:
            raise RuntimeError('the formal Wayformer process identity changed during the trial')
        if began is not None:
            after = snapshot(timing)
            windows = paired(timing, began, after, include_median=segment in TRAIN_SEGMENTS)
            outputs(output, 'r7_wayformer_timing.json', windows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('segment', choices=tuple(RUN_LABELS))
    ap.add_argument('plan_sha256')
    ap.add_argument('--phase-b-release', type=Path)
    ap.add_argument('--phase-b-release-sha256')
    args = ap.parse_args()
    if TASK.resolve(strict=True) != TASK or Path.cwd() != TASK:
        raise ValueError('trial must run from the canonical task directory')
    if args.segment != 'smoke':
        if not args.phase_b_release or not args.phase_b_release_sha256:
            raise ValueError('R1–R5 require the separate Phase B release')
        release = confined(args.phase_b_release, TASK)
        if file_sha(release) != args.phase_b_release_sha256:
            raise ValueError('Phase B release digest does not match')
        if file_sha(TASK / 'trial_segment_r5.sh') not in release.read_text(encoding='utf-8').lower():
            raise ValueError('Phase B release does not name the segment launcher digest')
    plan = read_bound(TASK / 'trial_input_plan.json', args.plan_sha256)
    launch(plan, RUN_LABELS[args.segment], args.segment)


if __name__ == '__main__':
    main()
