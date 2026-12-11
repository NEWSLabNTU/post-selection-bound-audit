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
    reason = json.loads(bound(options['restart']).read_bytes()) if flow == 'resume' else None
    archive_recovery = (reason is not None and options['dataset'] == 'womd' and purpose == 'acceptance'
                        and registration['identity'] == 'cl829-womd-241-native'
                        and values['run_identity'] == 'cl829-womd-241-native-native_b_recovery'
                        and reason.get('basis') == 'pc_archive_timeout'
                        and reason.get('original_attempt_id') in registration['attempt_ids']
                        and reason.get('evidence', {}).get('checkpoint_sha256') ==
                            'ecbcec079af67349d58475547f8978e01b4f752a3903327021d4f16f960d9519')
    if (registration['seed'] != values['seed'] or registration['dataset'] != options['dataset']
            or registration['identity'] != options['registered_identity']
            or registration['purpose'] != purpose
            or (values['run_identity'] not in registration['attempt_ids'] and not archive_recovery)):
        raise ValueError('Configuration disagrees with the run registered before launch')
    if flow == 'resume':
        if (reason['identity'] != registration['identity'] or reason['attempt_id'] != values['run_identity']
                or (reason['basis'] not in registration['approved_restart_bases'] and not archive_recovery)
                or not reason['evidence']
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


def publish_replica(checkpoint, ctx):
    options = ctx.mtr
    if options['replica'].get('mode', 'mounted') == 'attached_pc_archive':
        import replica_protocol
        extra = os.environ.get('CL829_ARCHIVE_WAIT_SECONDS')
        if not extra:
            return replica_protocol.publish(checkpoint, ctx, component_digests)
        import signal
        import time
        wait_budget = int(extra)
        replica = ctx.mtr['replica']
        original_timeout = replica['timeout_seconds']
        active_remaining = signal.setitimer(signal.ITIMER_REAL, 0)[0]
        if active_remaining <= 0:
            raise TimeoutError('CL829 active computation budget exhausted before archive')
        start = time.monotonic()
        replica['timeout_seconds'] = wait_budget
        try:
            return replica_protocol.publish(checkpoint, ctx, component_digests)
        finally:
            replica['timeout_seconds'] = original_timeout
            signal.setitimer(signal.ITIMER_REAL, active_remaining)
            print('CL829_ARCHIVE_INTERVAL', json.dumps({'checkpoint': checkpoint, 'seconds': time.monotonic() - start,
                  'separate_wait_limit_seconds': wait_budget, 'compute_seconds_remaining': active_remaining}), flush=True)
    registration = options['registered_identity']
    replica = options['replica']
    mount = mount_identity(replica['mount'])
    root = Path(replica['path'])
    mount_root = Path(replica['mount']['path'])
    if root.resolve(strict=True) != root or not root.is_relative_to(mount_root) or root.stat().st_dev == Path(checkpoint).stat().st_dev:
        raise OSError('Replica is not on the separately bound mounted device')
    original = ctx.torch.load(checkpoint, map_location='cpu', weights_only=False)
    first = component_digests(original, ctx.torch, ctx.np)
    target = root / (Path(checkpoint).name + '.replica')
    with open(checkpoint, 'rb') as src, target.open('xb') as dst:
        shutil.copyfileobj(src, dst, 2**20)
        dst.flush()
        os.fsync(dst.fileno())
    duplicate = ctx.torch.load(target, map_location='cpu', weights_only=False)
    if component_digests(duplicate, ctx.torch, ctx.np) != first or mount_identity(replica['mount']) != mount:
        raise OSError('Checkpoint replica failed the per-tensor readback or mount check')
    receipt = {'checkpoint': checkpoint, 'replica': str(target), 'identity': registration,
               'observed_at': datetime.now(timezone.utc).isoformat(), 'components': first}
    local_report = checkpoint + '.tensor_digests.json'
    ctx.files.write_new(local_report, canonical(receipt))
    with (root / (target.name + '.tensor_digests.json')).open('xb') as handle:
        handle.write(canonical(receipt))
        handle.flush()
        os.fsync(handle.fileno())
    return {'checkpoint_replica': str(target), 'tensor_digest_receipt': local_report}
