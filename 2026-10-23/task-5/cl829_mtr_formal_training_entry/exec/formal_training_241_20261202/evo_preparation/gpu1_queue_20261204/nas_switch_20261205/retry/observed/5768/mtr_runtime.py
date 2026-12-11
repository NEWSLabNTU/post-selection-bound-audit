"""CL829 strategy hooks used by the derived Wayformer training entry."""

import hashlib
import importlib
import inspect
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch


FIXED = {'max_epochs': 40, 'train_batch_size': 64, 'accumulate_grad_batches': 4,
         'train_shuffle': False, 'drop_last': False, 'benchmark': False,
         'precision': '32-true', 'float32_matmul_precision': 'medium', 'learning_rate': 0.0001,
         'lr_scale_with_batch': False}
READ_SETTINGS = {'past_len': 21, 'future_len': 60, 'max_num_agents': 32, 'max_num_roads': 768,
                 'object_type': ['VEHICLE'], 'center_offset_of_map': [30.0, 0.0], 'map_range': 100,
                 'max_points_per_lane': 20, 'num_points_each_polyline': 20, 'only_train_on_ego': False}
SCHEDULE = {'optimizer': 'AdamW', 'scheduler': 'lambdaLR', 'learning_rate_sched': [22, 24, 26, 28],
            'lr_decay': 0.5, 'lr_clip': 0.000001, 'weight_decay': 0.01, 'grad_clip_norm': 1000.0}


class MountLost(OSError):
    pass


def canonical(row):
    return (json.dumps(row, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode()


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def bound(binding):
    path = Path(binding['path'])
    if not path.is_absolute() or path.resolve(strict=True) != path or file_sha256(path) != binding['sha256']:
        raise ValueError(f'Path or digest differs from binding: {path}')
    return path


def mount_identity(required):
    if required is None:
        return None
    path, fstype, source = (required[key] for key in ('path', 'fstype', 'source'))
    for line in Path('/proc/self/mountinfo').read_text().splitlines():
        mount, fs = line.split(' - ', 1)
        fields, descriptor = mount.split(), fs.split()
        if fields[4] == path and descriptor[:2] == [fstype, source]:
            return fields[0]
    raise MountLost(f'lab drive mount unavailable: {path}')


def check_options(values, options, flow, startup):
    if not isinstance(options, dict):
        raise ValueError('mtr options are required')
    formal = values['run_phase'] == 'formal'
    for key, expected in FIXED.items():
        if values[key] != expected or type(values[key]) is not type(expected):
            raise ValueError(f'{key}: expected {expected!r}, observed {values[key]!r}')
    if values['data_order_seed'] != values['seed']:
        raise ValueError('MTR data_order_seed must equal seed')
    if values['multistep_lr_adapter'] != 'drop_verbose_keyword_v1':
        raise ValueError('Expected the registered MTR LambdaLR verbose adapter')
    if values['required_process_env']['PYTHONHASHSEED'] != str(values['seed']):
        raise ValueError('PYTHONHASHSEED differs from the bound MTR seed')
    if values['required_process_env'].get('CUBLAS_WORKSPACE_CONFIG') not in (':4096:8', ':16:8'):
        raise ValueError('Deterministic CUDA workspace policy absent')
    purpose = options['purpose']
    if not values['deterministic'] and (formal or purpose != 'timing_non_strict'):
        raise ValueError('Strict determinism is required outside the paired timing test')
    if (formal or purpose == 'timing_non_strict') and options['reference_backward']:
        raise ValueError('This configuration must use the native attention backwards')
    if formal and purpose != 'formal':
        raise ValueError('Formal entry needs its registered purpose')

    registration = json.loads(bound(options['registration']).read_bytes())
    if flow == 'resume':
        restart_record = json.loads(bound(options['restart']).read_bytes())
        continuation = json.loads(bound(restart_record['evidence']['attempt_registration']).read_bytes())
        if ({key: value for key, value in continuation.items() if key != 'attempt_ids'}
                != {key: value for key, value in registration.items() if key != 'attempt_ids'}
                or continuation['attempt_ids'][:len(registration['attempt_ids'])] != registration['attempt_ids']
                or continuation['attempt_ids'][-1] != values['run_identity']
                or len(continuation['attempt_ids']) != len(set(continuation['attempt_ids']))):
            raise ValueError('Resume registration must append this attempt to the unchanged scientific registration')
        registration = continuation
    if (registration['seed'] != values['seed'] or registration['dataset'] != options['dataset']
            or registration['identity'] != options['registered_identity']
            or registration['purpose'] != purpose
            or values['run_identity'] not in registration['attempt_ids']):
        raise ValueError('Configuration disagrees with the run registered before launch')
    if flow == 'resume':
        reason = json.loads(bound(options['restart']).read_bytes())
        if (reason['identity'] != registration['identity'] or reason['attempt_id'] != values['run_identity']
                or reason['basis'] not in registration['approved_restart_bases'] or not reason['evidence']
                or reason['training_curve_used'] is not False):
            raise ValueError('Resume needs a bound prior restart reason independent of training curves')
    elif options.get('restart') is not None:
        raise ValueError('A restart record belongs only to a resume invocation')
    if options['mount'] is not None:
        mount_identity(options['mount'])
    code_names = values['entry_code_sha256']
    required = {'train_entry.py', 'mtr_runtime.py', 'mtr_ordered_data.py', 'attention_reference.py'}
    if not required <= code_names.keys():
        raise ValueError('The full MTR entry hook chain must be bound')
    replica = options.get('replica')
    if not isinstance(replica, dict):
        raise ValueError('MTR needs an explicit checkpoint replica strategy')
    mode = replica.get('mode', 'mounted')
    if mode == 'attached_pc_archive':
        import replica_protocol
        replica_protocol.validate(values, options)
    elif mode != 'mounted':
        raise ValueError('Unknown MTR checkpoint replica strategy')
    return options


def verify_model_config(cfg, options):
    for key, expected in SCHEDULE.items():
        got = cfg.method[key]
        if key == 'learning_rate_sched':
            got = list(got)
        if got != expected:
            raise ValueError(f'{key}: expected {expected!r}, observed {got!r}')
    for key, value in READ_SETTINGS.items():
        cfg[key] = value
        cfg.method[key] = value
    anchors = str(bound(options['anchors']))
    cfg.MOTION_DECODER.INTENTION_POINTS_FILE = anchors
    cfg.method.MOTION_DECODER.INTENTION_POINTS_FILE = anchors
    return cfg


def bind_route(values, install_route_packages, check_route_modules):
    root = Path(values['unitraj_root'])
    chain = values['bound_source_sha256']
    ops = ('unitraj/models/mtr/ops/attention', 'unitraj/models/mtr/ops/knn')
    for name in ops:
        if not any(item.startswith(name + '/src/') and item.endswith('.cu') for item in chain):
            raise ValueError(f'Missing CUDA source bindings for {name}')
        if sum(item.startswith(name + '/') and item.endswith('.so') for item in chain) != 1:
            raise ValueError(f'Expected one compiled extension binding for {name}')
    for name, digest in sorted(chain.items()):
        path = root / name
        if not path.resolve(strict=True).is_relative_to(root.resolve(strict=True)) or file_sha256(path) != digest:
            raise ValueError(f'MTR source digest differs: {path}')
    install_route_packages(str(root))
    dataset = importlib.import_module('unitraj.datasets.MTR_dataset').MTRDataset
    native = importlib.import_module('unitraj.models.mtr.MTR').MotionTransformer
    loaded = check_route_modules(str(root), chain)
    torch = importlib.import_module('torch')
    scheduler = torch.optim.lr_scheduler.LambdaLR

    class MotionTransformer(native):
        def configure_optimizers(self):
            original = scheduler.__init__
            if 'verbose' in inspect.signature(original).parameters:
                return super().configure_optimizers()

            def initialize(instance, *args, verbose, **kwargs):
                if verbose is not True:
                    raise ValueError('Unexpected LambdaLR verbose setting')
                return original(instance, *args, **kwargs)

            with patch.object(scheduler, '__init__', initialize):
                return super().configure_optimizers()

    def build_model(config):
        if config.method.model_name != 'MTR':
            raise ValueError('The bound configuration does not select MTR')
        model = MotionTransformer(config)
        versions = [module.attention_version for module in model.modules() if hasattr(module, 'attention_version')]
        if not versions or set(versions) != {'v2'}:
            raise ValueError(f'MTR attention v2 required. Observed {versions!r}')
        return model

    return {'model_name': 'MTR', 'loaded': loaded, 'chain': chain}, dataset, build_model


def check_optimizer(model, torch):
    (optimizer,), (scheduler,) = model.configure_optimizers()
    if type(optimizer) is not torch.optim.AdamW or type(scheduler) is not torch.optim.lr_scheduler.LambdaLR:
        raise ValueError('MTR requires AdamW and LambdaLR')
    if scheduler.optimizer is not optimizer or scheduler.last_epoch != 0 or optimizer.state:
        raise ValueError('Unexpected fresh MTR optimizer or scheduler state')
    return {'kind': 'optimizer_construction_check', 'optimizer': 'AdamW', 'scheduler': 'LambdaLR'}


def component_digests(state, torch, np):
    """Canonical bit digests of every tensor and scalar in the four resume components."""
    result = {}

    def visit(value, path):
        if isinstance(value, torch.Tensor):
            exact = value.detach().cpu().contiguous().reshape(-1).view(torch.uint8).numpy().tobytes()
            result[path] = {'dtype': str(value.dtype), 'shape': tuple(value.shape),
                            'sha256': hashlib.sha256(exact).hexdigest()}
        elif isinstance(value, np.ndarray):
            exact = np.ascontiguousarray(value)
            result[path] = {'dtype': exact.dtype.str, 'shape': tuple(exact.shape),
                            'sha256': hashlib.sha256(exact.tobytes()).hexdigest()}
        elif isinstance(value, dict):
            for key, item in value.items():
                visit(item, path + '/' + json.dumps(key, ensure_ascii=False).replace('/', '~1'))
            if not value:
                result[path] = {'empty': 'dict'}
        elif isinstance(value, (tuple, list)):
            result[path] = {'sequence': type(value).__name__, 'length': len(value)}
            for index, item in enumerate(value):
                visit(item, f'{path}/{index}')
        elif isinstance(value, (str, int, bool)) or value is None:
            result[path] = {'value': value}
        elif isinstance(value, float):
            result[path] = {'float_hex': value.hex()}
        else:
            raise ValueError(f'Unsupported checkpoint state at {path}: {type(value).__name__}')

    for name in ('state_dict', 'optimizer_states', 'lr_schedulers', 'cl89_rng', 'epoch', 'global_step'):
        visit(state[name], name)
    return result


class ReplicaMismatch(ValueError):
    pass


def _replica_receipt(path, raw):
    """Receipt writes may be revisited after an interrupted archival attempt."""
    if path.exists():
        if path.read_bytes() != raw:
            raise ReplicaMismatch('Existing replica receipt differs: ' + str(path))
        return
    part = Path(str(path) + '.part')
    with part.open('wb') as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    os.rename(part, path)


def _mounted_replica_attempt(checkpoint, ctx, first, digest):
    replica = ctx.mtr['replica']
    mount = mount_identity(replica['mount'])
    root = Path(replica['path'])
    if (root.resolve(strict=True) != root or not root.is_relative_to(Path(replica['mount']['path']))
            or root.stat().st_dev == Path(checkpoint).stat().st_dev):
        raise MountLost('Replica is not on the separately bound mounted device')
    target = root / (Path(checkpoint).name + '.replica')
    part = Path(str(target) + '.part')
    resumed_bytes = 0
    if not target.exists():
        # Reopen both files; a stale NAS descriptor is never reused after an error.
        # Verify the retained prefix before appending, including a failed fsync's tail.
        with open(checkpoint, 'rb') as src, part.open('a+b') as dst:
            dst.seek(0)
            while True:
                block = dst.read(2**20)
                if not block:
                    break
                if block != src.read(len(block)):
                    raise ReplicaMismatch('Retained NAS partial differs from source: ' + str(part))
                resumed_bytes += len(block)
            dst.seek(0, os.SEEK_END)
            shutil.copyfileobj(src, dst, 2**20)
            dst.flush()
            os.fsync(dst.fileno())
        if file_sha256(part) != digest:
            raise ReplicaMismatch('NAS partial failed the full-file SHA readback: ' + str(part))
        os.rename(part, target)
    if file_sha256(target) != digest:
        raise ReplicaMismatch('NAS replica failed the full-file SHA readback: ' + str(target))
    duplicate = ctx.torch.load(target, map_location='cpu', weights_only=False)
    if component_digests(duplicate, ctx.torch, ctx.np) != first:
        raise ReplicaMismatch('NAS replica failed the per-tensor readback')
    if mount_identity(replica['mount']) != mount:
        raise MountLost('NAS mount changed during replica verification')
    local_report = Path(checkpoint + '.tensor_digests.json')
    if local_report.exists():
        raw = local_report.read_bytes()
        receipt = json.loads(raw)
        if (receipt['checkpoint'] != checkpoint or receipt['replica'] != str(target)
                or receipt['identity'] != ctx.mtr['registered_identity']
                or canonical(receipt['components']) != canonical(first)):
            raise ReplicaMismatch('Existing local tensor receipt differs')
    else:
        receipt = {'checkpoint': checkpoint, 'replica': str(target),
                   'identity': ctx.mtr['registered_identity'],
                   'observed_at': datetime.now(timezone.utc).isoformat(), 'components': first}
        raw = canonical(receipt)
        ctx.files.write_new(str(local_report), raw)
    _replica_receipt(Path(str(target) + '.tensor_digests.json'), raw)
    return {'checkpoint_replica': str(target), 'tensor_digest_receipt': str(local_report),
            'resumed_bytes': resumed_bytes}


def publish_replica(checkpoint, ctx):
    if ctx.mtr['replica'].get('mode', 'mounted') == 'attached_pc_archive':
        import replica_protocol
        return replica_protocol.publish(checkpoint, ctx, component_digests)
    import errno
    import math
    import signal
    import time

    original = ctx.torch.load(checkpoint, map_location='cpu', weights_only=False)
    first = component_digests(original, ctx.torch, ctx.np)
    del original
    digest = file_sha256(checkpoint)
    size = Path(checkpoint).stat().st_size
    # The owner authorized a separate, byte/rate-derived archival wait budget.
    # This is a retry window, never a training or epoch-compute deadline.
    seconds = max(7200, math.ceil(2 * size / (128 * 1024)) + 600)
    transient = {errno.EIO, errno.ETIMEDOUT, errno.ECONNRESET, errno.ECONNABORTED,
                 errno.EHOSTUNREACH, errno.ENETUNREACH, errno.ENOTCONN, errno.EPIPE,
                 errno.EINTR, errno.ESTALE, errno.ECONNREFUSED, errno.ENODEV, errno.ENOENT}
    started = time.monotonic()
    attempt = 0

    def timeout(signum, frame):
        raise TimeoutError(errno.ETIMEDOUT, 'NAS archival attempt exceeded its wait window')

    while True:
        attempt += 1
        before = time.monotonic()
        ctx.events({'kind': 'nas_archive_attempt', 'checkpoint': checkpoint, 'attempt': attempt,
                    'source_bytes': size, 'attempt_wait_seconds': seconds,
                    'planning_bytes_per_second': 128 * 1024,
                    'total_archive_seconds': before - started})
        previous_handler = signal.signal(signal.SIGALRM, timeout)
        previous_timer = signal.setitimer(signal.ITIMER_REAL, seconds)
        if previous_timer[0] or previous_timer[1]:
            signal.setitimer(signal.ITIMER_REAL, *previous_timer)
            signal.signal(signal.SIGALRM, previous_handler)
            raise RuntimeError('NAS archive cannot replace an active process timer')
        try:
            result = _mounted_replica_attempt(checkpoint, ctx, first, digest)
        except OSError as exc:
            if not isinstance(exc, (MountLost, TimeoutError)) and exc.errno not in transient:
                raise
            error = {'type': type(exc).__name__, 'errno': exc.errno, 'message': str(exc)}
        except RuntimeError as exc:
            # PyTorch wraps some interrupted ZIP/file reads in RuntimeError.
            if not any(text in str(exc) for text in ('PytorchStreamReader', 'file read failed', 'unexpected EOF')):
                raise
            error = {'type': type(exc).__name__, 'message': str(exc)}
        except EOFError as exc:
            error = {'type': type(exc).__name__, 'message': str(exc)}
        else:
            signal.setitimer(signal.ITIMER_REAL, 0)
            ctx.events({'kind': 'nas_archive_complete', 'checkpoint': checkpoint,
                        'attempts': attempt, 'source_bytes': size,
                        'archive_seconds': time.monotonic() - started, **result})
            return result
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, previous_handler)
        delay = min(300, 60 * 2**min(attempt - 1, 3))
        ctx.events({'kind': 'nas_archive_wait', 'checkpoint': checkpoint, 'attempt': attempt,
                    'attempt_seconds': time.monotonic() - before,
                    'total_archive_seconds': time.monotonic() - started,
                    'retry_after_seconds': delay, 'error': error,
                    'source_retained': True, 'training_epoch_recomputed': False})
        time.sleep(delay)
