set -euo pipefail
set -C
umask 077
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_CACHE_DISABLE=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
cat > trial_data.py <<'SUPP04_STAGE_TRIAL_DATA'
"""Open the existing training caches through the deployed dataset reader."""
import hashlib
import pickle
from pathlib import Path

from unitraj.datasets.MTR_dataset import MTRDataset


MAP_FIELDS = ('map_polylines', 'map_polylines_mask', 'map_polylines_center')


def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            sha.update(block)
    return sha.hexdigest()


class ExistingTrainingCache(MTRDataset):
    def __init__(self, root, file_list_digest, h5_name, capacity, slice_to=None):
        root = Path(root)
        if root.resolve(strict=True) != root:
            raise ValueError(f'noncanonical cache root: {root}')
        manifest = root / 'file_list.pkl'
        actual = digest(manifest)
        if actual != file_list_digest:
            raise ValueError(f'training manifest SHA-256 expected={file_list_digest} observed={actual}')
        with manifest.open('rb') as supplied:
            self.data_loaded = pickle.load(supplied)
        self.data_loaded_keys = list(self.data_loaded)
        h5 = root / h5_name
        if h5.resolve(strict=True) != h5 or not h5.is_file():
            raise ValueError(f'noncanonical HDF5 input: {h5}')
        for record in self.data_loaded.values():
            if Path(record['h5_path']).name != h5_name:
                raise ValueError('manifest row has an unexpected HDF5 basename')
            record['h5_path'] = str(h5)
        self.file_cache = {}
        self.capacity = capacity
        self.slice_to = slice_to

    def __getitem__(self, index):
        record = super().__getitem__(index)
        for field in MAP_FIELDS:
            value = record[field]
            if value.shape[0] != self.capacity:
                raise ValueError(f'{field} polyline count expected={self.capacity} observed={value.shape[0]}')
            if self.slice_to is not None:
                record[field] = value[:self.slice_to]
        return record
SUPP04_STAGE_TRIAL_DATA
printf '%s  %s\n' 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393 trial_data.py | sha256sum -c -
cat > trial_stats.py <<'SUPP04_STAGE_TRIAL_STATS'
"""Phase B measurements and checks shared by the CL722 trial entry points."""
import math
import statistics
import time


NATIVE_STEP = ('training_step', 'forward', 'decoder_loss', 'training_log_info',
               'backward', 'gradient_clip', 'optimizer_step')


def elapsed_seconds(operation, synchronize, clock=time.perf_counter):
    synchronize()
    start = clock()
    value = operation()
    synchronize()
    elapsed = clock() - start
    return value, elapsed


def rate(samples, elapsed):
    if not isinstance(samples, int) or samples <= 0 or not math.isfinite(elapsed) or elapsed <= 0:
        raise ValueError(f'invalid measured numerator or duration: samples={samples} elapsed={elapsed}')
    return samples / elapsed


def summary(values):
    ordered = sorted(values)
    if not ordered or any(not math.isfinite(value) or value < 0 for value in ordered):
        raise ValueError('invalid or empty duration vector')

    def percentile(proportion):
        position = (len(ordered) - 1) * proportion
        left = int(position)
        fraction = position - left
        return ordered[left] + fraction * (ordered[min(left + 1, len(ordered) - 1)] - ordered[left])

    return {'n': len(ordered), 'mean': statistics.mean(ordered), 'p50': percentile(0.5),
            'p90': percentile(0.9), 'p95': percentile(0.95)}


def check_native_step(observed):
    expected = set(NATIVE_STEP)
    actual = set(observed)
    if actual != expected:
        raise ValueError(f'native-step mismatch: missing={sorted(expected - actual)} extra={sorted(actual - expected)}')


def check_trial_dimensions(observed, batch, polylines):
    expected = (batch, polylines)
    if tuple(observed) != expected:
        raise ValueError(f'trial input dimensions expected={expected} observed={tuple(observed)}')


def check_mig(observed, required):
    if observed != required:
        raise ValueError(f'GPU 0 MIG UUID expected={required} observed={observed}')
SUPP04_STAGE_TRIAL_STATS
printf '%s  %s\n' 5556404617f00d9b655f6f4a36ff34365fcb286ad180212c6df83fd37e29ba40 trial_stats.py | sha256sum -c -
cat > trial_import_route_r4.py <<'SUPP04_STAGE_TRIAL_IMPORT_ROUTE_R4'
"""Use the formal entry's selected-module route on the prepared task copy."""
import importlib
import importlib.machinery
import importlib.util
import sys
from pathlib import Path


def install_route_packages(root):
    root = Path(root)
    package_root = root / 'unitraj'
    initializer = package_root / '__init__.py'
    if package_root.resolve(strict=True) != package_root or not package_root.is_dir():
        raise ValueError('noncanonical UniTraj source root')
    if initializer.exists() or initializer.is_symlink():
        raise ValueError('unexpected UniTraj root initializer')
    path = str(root)
    if path not in sys.path:
        sys.path.insert(0, path)
    unitraj = importlib.import_module('unitraj')
    if unitraj.__spec__.origin is not None or list(unitraj.__path__) != [str(package_root)]:
        raise ValueError(f'unexpected UniTraj namespace sources: {list(unitraj.__path__)}')

    for short in ('datasets', 'models'):
        directory = package_root / short
        if directory.resolve(strict=True) != directory or not directory.is_dir():
            raise ValueError(f'noncanonical UniTraj routed package: {directory}')
        name = 'unitraj.' + short
        module = sys.modules.get(name)
        if module is None:
            spec = importlib.machinery.ModuleSpec(name, None, is_package=True)
            spec.submodule_search_locations = [str(directory)]
            module = importlib.util.module_from_spec(spec)
            sys.modules[name] = module
            setattr(unitraj, short, module)
        if module.__spec__.origin is not None or list(module.__path__) != [str(directory)]:
            raise ValueError(f'unexpected {name} route: {list(module.__path__)}')
SUPP04_STAGE_TRIAL_IMPORT_ROUTE_R4
printf '%s  %s\n' 8310fde5bb6c16aa2c96d73a9ae395bee7a1d769b0537e9fa0b08328160ef0b8 trial_import_route_r4.py | sha256sum -c -
cat > trial_train_r5.py <<'SUPP04_STAGE_TRIAL_TRAIN_R5'
"""Drive the deployed Lightning training step from the prepared training cache."""
import contextlib
import sys
import time
from inspect import signature
from unittest.mock import patch

import pytorch_lightning as pl
import torch
from torch.utils.data import DataLoader

from trial_stats import check_native_step, check_trial_dimensions, summary


@contextlib.contextmanager
def accept_legacy_scheduler_verbosity():
    scheduler = torch.optim.lr_scheduler.LambdaLR
    original = scheduler.__init__
    if 'verbose' in signature(original).parameters:
        yield
        return

    omitted = object()

    def initialize(instance, *args, verbose=omitted, **kwargs):
        if verbose is not omitted and verbose is not True:
            raise TypeError('Unexpected LambdaLR verbose value in the CL722 compatibility adapter')
        return original(instance, *args, **kwargs)

    with patch.object(scheduler, '__init__', initialize):
        yield


class TimedDataLoader(DataLoader):
    def __iter__(self):
        return self.timed_batches(super().__iter__())

    @staticmethod
    def timed_batches(iterator):
        while True:
            start = time.perf_counter()
            try:
                batch = next(iterator)
            except StopIteration:
                return
            batch['cl722_wait_seconds'] = time.perf_counter() - start
            yield batch


class TrainingObservation(pl.Callback):
    def __init__(self, batch_size, polylines, warmup):
        super().__init__()
        self.batch_size = batch_size
        self.polylines = polylines
        self.warmup = warmup
        self.rows = []
        self.calls = set()
        self.watch = {}
        self.original_profile = None
        self.tracing = False
        self.optimizer_hook = None

    def on_train_start(self, trainer, model):
        self.watch = {
            model.training_step.__func__.__code__: 'training_step',
            model.forward.__func__.__code__: 'forward',
            model.motion_decoder.get_loss.__func__.__code__: 'decoder_loss',
            model.log_info.__func__.__code__: 'training_log_info',
            model.clip_gradients.__func__.__code__: 'gradient_clip',
        }
        self.optimizer_hook = trainer.optimizers[0].register_step_post_hook(self.optimizer_called)

    def optimizer_called(self, optimizer, args, kwargs):
        if self.tracing:
            self.calls.add('optimizer_step')

    def profile(self, frame, event, arg):
        if event == 'call' and frame.f_code in self.watch:
            self.calls.add(self.watch[frame.f_code])

    def on_after_backward(self, trainer, model):
        if self.tracing:
            self.calls.add('backward')

    def on_train_batch_start(self, trainer, model, batch, batch_idx):
        maps = batch['input_dict']['map_polylines']
        check_trial_dimensions(maps.shape[:2], self.batch_size, self.polylines)
        torch.cuda.synchronize()
        self.batch_start = time.perf_counter()
        if batch_idx == 0:
            self.original_profile = sys.getprofile()
            self.tracing = True
            sys.setprofile(self.profile)

    def finish_trace(self):
        if self.tracing:
            sys.setprofile(self.original_profile)
            self.tracing = False

    def on_train_batch_end(self, trainer, model, outputs, batch, batch_idx):
        self.finish_trace()
        torch.cuda.synchronize()
        computation = time.perf_counter() - self.batch_start
        if batch_idx == 0:
            check_native_step(self.calls)
        if batch_idx >= self.warmup:
            self.rows.append({'step': batch_idx, 'wait_s': batch['cl722_wait_seconds'], 'compute_s': computation})

    def on_exception(self, trainer, model, exception):
        self.finish_trace()


def train(model, data, output_root, batch, polylines, workers, steps, warmup, grad_clip, seed):
    if workers < 0 or batch <= 0 or steps <= warmup:
        raise ValueError('invalid bounded training interval')
    if workers and warmup == 0:
        raise ValueError('native-step observation belongs in the warmup interval')
    options = {'prefetch_factor': 2} if workers else {}
    generator = torch.Generator().manual_seed(seed)
    loader = TimedDataLoader(data, batch_size=batch, num_workers=workers, drop_last=True,
                             collate_fn=data.collate_fn, shuffle=False, generator=generator, **options)
    observation = TrainingObservation(batch, polylines, warmup)
    trainer = pl.Trainer(accelerator='gpu', devices=1, precision='32-true', max_epochs=1, max_steps=steps,
                         default_root_dir=output_root, gradient_clip_val=grad_clip, gradient_clip_algorithm='norm',
                         logger=False, enable_checkpointing=False, enable_progress_bar=False,
                         enable_model_summary=False, num_sanity_val_steps=0, limit_val_batches=0,
                         callbacks=[observation])
    torch.cuda.reset_peak_memory_stats()
    result = {'batch_size': batch, 'polylines': polylines, 'workers': workers,
              'requested_steps': steps, 'warmup_steps': warmup, 'precision': '32-true/medium-fp32-matmul',
              'gradient_clip_norm': grad_clip, 'batch_transfer_boundary': 'compute begins after Lightning device transfer'}
    try:
        with accept_legacy_scheduler_verbosity():
            trainer.fit(model, train_dataloaders=loader)
    except torch.cuda.OutOfMemoryError as exc:
        result.update(status='oom', error=str(exc), completed_measured_steps=len(observation.rows))
    else:
        if len(observation.rows) != steps - warmup:
            raise RuntimeError(f'measured steps expected={steps - warmup} observed={len(observation.rows)}')
        result.update(status='complete', native_calls=sorted(observation.calls), rows=observation.rows,
                      wait_s=summary([row['wait_s'] for row in observation.rows]),
                      compute_s=summary([row['compute_s'] for row in observation.rows]))
    finally:
        observation.finish_trace()
        if observation.optimizer_hook is not None:
            observation.optimizer_hook.remove()
        with contextlib.suppress(AttributeError):
            data.close_files()
    result.update(peak_allocated_bytes=torch.cuda.max_memory_allocated(),
                  peak_reserved_bytes=torch.cuda.max_memory_reserved())
    return result
SUPP04_STAGE_TRIAL_TRAIN_R5
printf '%s  %s\n' 4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a trial_train_r5.py | sha256sum -c -
cat > supp04_train_241.py <<'SUPP04_STAGE_SUPP04_TRAIN_241'
"""Bound native MTR timing on the free 241 GPU and the verified 1024-row subset."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from trial_import_route_r4 import install_route_packages


ROOT = Path('/home/thsxw/cl722_supp04_20261129')
CARD = 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'


def file_sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda: stream.read(4 * 2**20), b''):
            digest.update(data)
    return digest.hexdigest()


def smi(*args):
    result = subprocess.run(['nvidia-smi', *args], capture_output=True, text=True, check=True, timeout=10)
    if result.stderr:
        raise ValueError('Unexpected nvidia-smi diagnostic')
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def gpu_state():
    rows = smi('--query-gpu=index,uuid,memory.total,memory.used', '--format=csv,noheader,nounits')
    target = next(tuple(x.strip() for x in row.split(',')) for row in rows if row.startswith('0,'))
    if target[:3] != ('0', CARD, '32607'):
        raise ValueError('241 GPU 0 identity changed')
    apps = [tuple(x.strip() for x in row.split(',')) for row in smi('--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader')]
    if any(uuid == CARD for uuid, _ in apps):
        raise ValueError('241 GPU 0 currently has one or more compute applications')
    return {'target': target, 'non_target_apps': sorted(apps)}


class Cycle:
    def __init__(self, source, count):
        self.source = source
        self.count = count
        self.collate_fn = source.collate_fn

    def __len__(self):
        return self.count

    def __getitem__(self, index):
        return self.source[index % len(self.source)]

    def close_files(self):
        self.source.close_files()


def main():
    if Path.cwd() != ROOT or os.environ.get('PYTORCH_CUDA_ALLOC_CONF') != 'expandable_segments:True':
        raise ValueError('241 task or allocator binding differs')
    mode, encoded = sys.argv[1:]
    batch, cap = {'768': (64, 768), '256': (128, 256)}[mode]
    named = json.loads(encoded)
    data_root = ROOT / 'sample1024'
    for name, fact in named.items():
        p = data_root / name
        if p.resolve(strict=True) != p or p.stat().st_size != fact['bytes'] or file_sha(p) != fact['sha256']:
            raise ValueError('Subset identity differs')
    shm = shutil.disk_usage('/dev/shm').free
    with open('/proc/meminfo') as f:
        ram = next(int(line.split()[1]) * 1024 for line in f if line.startswith('MemAvailable:'))
    row = 1957464 if cap == 768 else 753240
    bound = batch * row * 8 * 2
    host = bound + 8 * batch * (1957464 + row) + 2 * batch * row
    if 2 * bound > shm or 2 * host > ram:
        raise ValueError('Eight-worker shared/host memory bound refused')
    before = gpu_state()
    print('SUPP04_241_GPU_BEFORE', json.dumps(before, sort_keys=True), flush=True)
    os.environ['CUDA_VISIBLE_DEVICES'] = CARD
    os.environ['CUDA_DEVICE_ORDER'] = 'PCI_BUS_ID'
    source = ROOT / 'src'
    install_route_packages(source)
    from omegaconf import OmegaConf
    import pytorch_lightning as pl
    import torch
    from unitraj.models.mtr.MTR import MotionTransformer
    from trial_data import ExistingTrainingCache
    from trial_train_r5 import train

    if torch.cuda.device_count() != 1:
        raise ValueError('Only the guarded GPU may be visible')
    base, method = (source / 'unitraj/configs' / p for p in ('config.yaml', 'method/MTR.yaml'))
    if file_sha(base) != 'd26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b' or file_sha(method) != '19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74':
        raise ValueError('MTR configuration layer differs')
    cfg = OmegaConf.to_container(OmegaConf.merge(OmegaConf.load(base), OmegaConf.load(method)), resolve=True)
    saved = ROOT / 'mtr_read_config.json'
    if file_sha(saved) != 'c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b':
        raise ValueError('MTR read config differs')
    settings = json.loads(saved.read_bytes())
    for key in ('past_len', 'future_len', 'max_num_agents', 'max_num_roads', 'object_type', 'center_offset_of_map'):
        cfg[key] = settings[key]
    intention = (source / 'unitraj' / cfg['MOTION_DECODER']['INTENTION_POINTS_FILE']).resolve(strict=True)
    if source not in intention.parents:
        raise ValueError('Native MTR anchor escaped the bound source copy')
    cfg['MOTION_DECODER']['INTENTION_POINTS_FILE'] = str(intention)
    seed = int(cfg['seed'])
    pl.seed_everything(seed, workers=False)
    torch.set_float32_matmul_precision(cfg.get('float32_matmul_precision', 'medium'))
    real_input = ExistingTrainingCache(data_root, named['file_list.pkl']['sha256'], '0.h5', 768,
                                       slice_to=256 if cap == 256 else None)
    if len(real_input) != 1024:
        raise ValueError('Subset count differs')
    output = ROOT / f'train_{mode}'
    output.mkdir(mode=0o700)
    total = torch.cuda.get_device_properties(0).total_memory
    result = train(MotionTransformer(cfg), Cycle(real_input, 24 * batch), str(output), batch, cap, 8, 24, 4,
                   cfg['grad_clip_norm'], seed)
    result.update(gpu_total_bytes=total, before=before, workload='cyclic 1024-row manifest order',
                  shared_bound_bytes=bound, host_bound_bytes=host)
    with (output / 'trial_result.json').open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
    print('SUPP04_241_TRAIN_RESULT', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
SUPP04_STAGE_SUPP04_TRAIN_241
printf '%s  %s\n' 39c9b266edcc027cb038bd2a6c0adfafcee0c123188c9f7c2bbcb2601f20a850 supp04_train_241.py | sha256sum -c -
cat > supp04_gpu_guard_241.py <<'SUPP04_STAGE_SUPP04_GPU_GUARD_241'
"""Observe GPU occupancy and stop only the owned bounded timing group on drift."""

import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

from supp04_train_241 import CARD, gpu_state, smi


def applications():
    rows = smi('--query-compute-apps=gpu_uuid,pid,used_gpu_memory', '--format=csv,noheader,nounits')
    result = []
    for raw in rows:
        uuid, pid, used = (field.strip() for field in raw.split(','))
        owner = subprocess.run(['ps', '-p', pid, '-o', 'user:28='], capture_output=True, text=True, timeout=5)
        if owner.returncode or owner.stderr or not owner.stdout.strip():
            raise ValueError(f'GPU application owner unavailable for PID {pid}')
        result.append({'uuid': uuid, 'pid': int(pid), 'used_mib': used, 'owner': owner.stdout.strip()})
    return result


def log(name, value):
    print(name, json.dumps(value, sort_keys=True), flush=True)


def verify_apps(rows, other, leader):
    observed = {(r['uuid'], r['pid']) for r in rows if r['uuid'] != CARD}
    if observed != other:
        raise ValueError('Non-target compute process identities changed')
    if any(r['uuid'] == CARD and os.getpgid(r['pid']) != leader for r in rows):
        raise ValueError('A foreign compute process appeared on the target card')


def run():
    mode, info = sys.argv[1:]
    before = gpu_state()
    seen = applications()
    other = {(r['uuid'], r['pid']) for r in seen if r['uuid'] != CARD}
    verify_apps(seen, other, None)
    log('SUPP04_241_SEGMENT_BEFORE', {'gpu': before, 'apps': seen, 'mode': mode})
    if shutil.which('fincore'):
        cache = subprocess.run(['fincore', '--bytes', '--noheadings', '--output', 'RES,SIZE', 'sample1024/0.h5'],
                               capture_output=True, text=True, timeout=8)
        log('SUPP04_241_CACHE_BEFORE', {'code': cache.returncode, 'output': cache.stdout.strip(),
                                       'error': cache.stderr.strip()})
    else:
        log('SUPP04_241_CACHE_BEFORE', {'status': 'fincore absent'})
    process = subprocess.Popen([sys.executable, '-B', 'supp04_train_241.py', mode, info],
                               stdin=subprocess.DEVNULL, start_new_session=True)
    try:
        end = time.monotonic() + 1180
        while process.poll() is None:
            if time.monotonic() > end:
                raise TimeoutError('Bounded training process exceeded 1180 seconds')
            verify_apps(applications(), other, process.pid)
            time.sleep(1)
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=8)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait(timeout=8)
        after = gpu_state()
        final_apps = applications()
        log('SUPP04_241_SEGMENT_AFTER', {'gpu': after, 'apps': final_apps, 'mode': mode, 'child_exit': process.returncode})
        verify_apps(final_apps, other, None)
    if process.returncode:
        raise SystemExit(process.returncode)
    output = Path(f'train_{mode}/trial_result.json')
    if not output.is_file():
        raise ValueError('Bounded training did not produce its result')
    subprocess.run(['sha256sum', str(output)], check=True)


if __name__ == '__main__':
    run()
SUPP04_STAGE_SUPP04_GPU_GUARD_241
printf '%s  %s\n' e5d98106ab37cf9eee3dc796434c1d42ac4a91d34a1b9440b7cf692680317f47 supp04_gpu_guard_241.py | sha256sum -c -
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import json
from pathlib import Path
from supp04_gpu_guard_241 import applications
from trial_import_route_r4 import install_route_packages
install_route_packages(Path.cwd() / 'src')
from unitraj.models.mtr.MTR import MotionTransformer
from trial_data import ExistingTrainingCache
from trial_train_r5 import train
print('SUPP04_241_NATIVE_IMPORT_PASS', json.dumps(applications(), sort_keys=True))
PY
sha256sum src/unitraj/configs/config.yaml src/unitraj/configs/method/MTR.yaml mtr_read_config.json
date -Ins
