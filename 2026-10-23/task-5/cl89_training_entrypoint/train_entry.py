#!/usr/bin/env python3
"""CL v0.89 AutoBot training entry: implementation candidate, DRAFT_NOT_FROZEN, not production-ready.

Modes: train (fresh), resume (from a registered checkpoint), segment (fixed short run for double-run comparison),
test (local fixtures only; --test-submode picks the flow).  Every mode except test refuses while any field is pending
and while the real ledger is not connected, before torch is even imported.

Deviations from upstream train.py are listed in ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md.  No upstream file changes.
The training path has no way to reach validation data: only build_dataset(cfg, val=False), no val loader, nothing passed
as val_dataloaders.

Run with python -B.  Exit codes: 0 done; 2 config/arguments refused; 3 formal run refused (ledger not closed);
4 resume refused; 5 determinism refused; 6 budget stop; 7 data membership refused; 1 anything else, including an
unsupported deterministic operation, which is never downgraded."""
import argparse
import hashlib
import importlib
import importlib.metadata
import json
import os
import platform
import sys
import uuid

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import entry_budget
import entry_checkpoint
import entry_config
import entry_determinism
import entry_samples
import lineage_check

BASE_DATASET_SHA256 = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
PACKAGES = ('torch', 'pytorch-lightning', 'lightning', 'lightning-fabric', 'numpy', 'h5py', 'hydra-core', 'omegaconf',
            'scipy', 'torchmetrics', 'metadrive-simulator', 'scenarionet')
EXIT_CONFIG, EXIT_FORMAL, EXIT_RESUME, EXIT_DETERMINISM, EXIT_BUDGET, EXIT_MEMBERSHIP = 2, 3, 4, 5, 6, 7


class Refused(RuntimeError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class Runtime:
    pass


def sha256_file(path):
    return lineage_check.sha256_file(path)


def load_runtime(values):
    """Heavy imports happen only here, after every configuration refusal has had its chance."""
    root = values['unitraj_root']
    if root not in sys.path:
        sys.path.insert(0, root)
    rt = Runtime()
    rt.np = importlib.import_module('numpy')
    rt.torch = importlib.import_module('torch')
    rt.pl = importlib.import_module('pytorch_lightning')
    rt.OmegaConf = importlib.import_module('omegaconf').OmegaConf
    rt.build_dataset = importlib.import_module('unitraj.datasets').build_dataset
    rt.build_model = importlib.import_module('unitraj.models').build_model
    rt.CheckpointBase = importlib.import_module('pytorch_lightning.callbacks').Checkpoint
    rt.CallbackBase = importlib.import_module('pytorch_lightning.callbacks').Callback
    rt.CheckpointIO = importlib.import_module('pytorch_lightning.plugins.io').CheckpointIO
    rt.DataLoader = importlib.import_module('torch.utils.data').DataLoader
    rt.Subset = importlib.import_module('torch.utils.data').Subset
    return rt


def check_bound_sources(values):
    """base_dataset must be the production-bound file; the other sources must match what the config binds."""
    module = sys.modules.get('unitraj.datasets.base_dataset')
    path = getattr(module, '__file__', None)
    if not path or sha256_file(path) != BASE_DATASET_SHA256:
        raise Refused(EXIT_CONFIG, 'loaded base_dataset is not the bound c190bd89…: %s' % path)
    shas = {'base_dataset.py': BASE_DATASET_SHA256}
    for rel, want in sorted(values['bound_source_sha256'].items()):
        full = os.path.join(values['unitraj_root'], rel)
        got = sha256_file(full) if os.path.exists(full) else None
        if got != want:
            raise Refused(EXIT_CONFIG, 'bound source %s: expected %s, found %s' % (rel, want, got))
        shas[rel] = got
    return shas


def check_read_layout(values):
    """Reads must use the artifact directories as they stand: base_dataset lines 47-48 must land on each bound h5_dir,
    with file_list.pkl already there.  Otherwise lines 62-64 could rebuild a cache; no layout is created or changed."""
    for root in values['train_roots']:
        parts = root['train_data_path'].split('/')
        if len(parts) < 2:
            raise Refused(EXIT_CONFIG, '%s: train_data_path needs at least two segments' % root['root_id'])
        phase, dataset_name = parts[-2], parts[-1]
        resolved = os.path.join(values['cache_path'], dataset_name, phase)
        if os.path.normcase(os.path.normpath(resolved)) != os.path.normcase(os.path.normpath(root['h5_dir'])):
            raise Refused(EXIT_CONFIG, '%s: base_dataset would read %s, bound dir is %s' % (root['root_id'], resolved, root['h5_dir']))
        if not os.path.exists(os.path.join(resolved, 'file_list.pkl')):
            raise Refused(EXIT_CONFIG, '%s: no file_list.pkl in %s; the entry never builds a cache' % (root['root_id'], resolved))


def resolve_model_config(rt, values):
    """Upstream YAML plus the explicit overlay; the validation path is removed so nothing can read it."""
    for name in ('upstream_config_yaml', 'method_yaml'):
        binding = values[name]
        if sha256_file(binding['path']) != binding['sha256']:
            raise Refused(EXIT_CONFIG, '%s SHA differs' % name)
    base = rt.OmegaConf.load(values['upstream_config_yaml']['path'])
    method = rt.OmegaConf.load(values['method_yaml']['path'])
    rt.OmegaConf.set_struct(base, False)
    base.method = method
    cfg = rt.OmegaConf.merge(base, method)
    rt.OmegaConf.set_struct(cfg, False)
    if cfg.method.max_epochs != entry_config.FIXED_MAX_EPOCHS:
        raise Refused(EXIT_CONFIG, 'resolved max_epochs %r != fixed %d' % (cfg.method.max_epochs, entry_config.FIXED_MAX_EPOCHS))
    if cfg.method.model_name != 'autobot':
        raise Refused(EXIT_CONFIG, 'this entry only trains autobot, found %r' % cfg.method.model_name)
    if not values['lr_scale_with_batch'] and float(cfg.method.learning_rate) != values['learning_rate']:
        raise Refused(EXIT_CONFIG, 'learning_rate differs from the upstream value but scaling is declared off')
    for key in ('val_data_path',):
        if key in cfg:
            del cfg[key]
    roots = values['train_roots']
    overlay = {'seed': values['seed'], 'exp_name': values['exp_name'], 'debug': values['debug'], 'devices': values['devices'],
               'ckpt_path': None, 'load_num_workers': values['load_num_workers'], 'cache_path': values['cache_path'],
               'train_data_path': [r['train_data_path'] for r in roots], 'max_data_num': [r['max_data_num'] for r in roots],
               'starting_frame': [r['starting_frame'] for r in roots], 'use_cache': values['use_cache'],
               'overwrite_cache': False, 'remove_outliers': False, 'train_batch_size': values['train_batch_size'],
               'learning_rate': values['learning_rate']}
    for key, value in overlay.items():
        cfg[key] = value
    cfg.method.train_batch_size = values['train_batch_size']
    cfg.method.learning_rate = values['learning_rate']
    return cfg


def per_device_batch(values):
    return max(values['train_batch_size'] // len(values['devices']), 1)  # upstream train.py line 27


def build_loader(rt, values, tracking, sample_indices, generator):
    dataset = tracking if sample_indices is None else rt.Subset(tracking, sample_indices)
    # persistent_workers stays off: worker RNG is rebuilt from the generator-drawn base seed at each iterator.
    return rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'],
                         shuffle=values['train_shuffle'], drop_last=values['drop_last'], collate_fn=tracking.collate,
                         generator=generator, persistent_workers=False)


def build_trainer_kwargs(rt, values, callbacks, plugin, max_epochs, run_dir):
    logger = False
    if values['logger'] == 'csv':
        logger = importlib.import_module('pytorch_lightning.loggers').CSVLogger(run_dir, name='csv')
    return {'max_epochs': max_epochs, 'logger': logger, 'devices': values['devices'], 'accelerator': values['accelerator'],
            'strategy': values['strategy'], 'precision': values['precision'], 'deterministic': True, 'benchmark': False,
            'num_sanity_val_steps': values['num_sanity_val_steps'], 'enable_checkpointing': True, 'callbacks': callbacks,
            'plugins': [plugin], 'profiler': None if values['profiler'] == 'none' else values['profiler'],
            'gradient_clip_val': None}


def run_fit(trainer, model, loader, ckpt_path):
    """No val_dataloaders argument exists on this path."""
    trainer.fit(model=model, train_dataloaders=loader, ckpt_path=ckpt_path)


def package_versions():
    out = {}
    for name in PACKAGES:
        try:
            out[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            out[name] = None
    return out


def write_run_record(run_dir, args, config_sha, binding_sha, values, source_shas):
    record = {'schema': 'cl89-run-record-v1', 'status': 'implementation candidate; not a verified environment',
              'mode': args.mode, 'test_submode': args.test_submode, 'argv': list(sys.argv), 'config_file_sha256': config_sha,
              'binding_config_sha256': binding_sha, 'interpreter': sys.executable, 'python_version': sys.version,
              'platform': platform.platform(), 'packages': package_versions(), 'source_sha256': source_shas,
              'env_whitelist': entry_determinism.snapshot_env(),
              'values': {k: v for k, v in values.items()}}
    with open(os.path.join(run_dir, 'run_record.json'), 'x', encoding='utf-8', newline='\n') as handle:
        json.dump(record, handle, ensure_ascii=False, indent=1, sort_keys=True)
    return record


def build_recorder(rt, ctx, values, run_dir):
    """Per-step records: what the step consumed, its exact loss and lr, the sampler actually used, the coverage facts."""

    class EntryRecorder(rt.CallbackBase):
        def __init__(self):
            self.exposure = None
            self.step_handle = None
            self.shapes = set()
            self.tail_sizes = set()
            self.optimizer_first = None
            self.optimizer_was_empty = None

        def on_train_start(self, trainer, pl_module):
            entry_determinism.assert_strict(rt.torch)
            rank = getattr(trainer, 'global_rank', 0)
            self.exposure = entry_samples.ExposureRecorder(run_dir, rank)
            self.step_handle = open(os.path.join(run_dir, 'step_log_rank%d.jsonl' % rank), 'x', encoding='utf-8', newline='\n')
            loader = trainer.train_dataloader
            ctx.events(dict(entry_samples.describe_sampler(loader), kind='sampler_record', strategy=values['strategy']))
            sampler = getattr(loader, 'sampler', None)
            if callable(getattr(sampler, 'set_epoch', None)):
                real = sampler.set_epoch

                def probe(epoch):
                    ctx.events({'kind': 'set_epoch', 'epoch': epoch})
                    return real(epoch)

                sampler.set_epoch = probe
            ctx.events({'kind': 'optimizer_resolved', 'defaults': [{k: repr(v) for k, v in o.defaults.items()} for o in trainer.optimizers],
                        'optimizer_class': [type(o).__name__ for o in trainer.optimizers]})
            if _on_cuda(pl_module):
                ctx.events({'kind': 'device', 'torch_cuda': rt.torch.version.cuda, 'cudnn': rt.torch.backends.cudnn.version(),
                            'gpu': rt.torch.cuda.get_device_name(pl_module.device)})

        def on_train_batch_start(self, trainer, pl_module, batch, batch_idx):
            indices = batch['cl89_sample_indices']
            self.exposure.record(ctx.completed + 1, batch_idx, trainer.global_step, indices)
            for key, value in batch['input_dict'].items():
                shape = getattr(value, 'shape', None)
                if shape is not None:
                    self.shapes.add('%s:%s' % (key, list(shape)[1:]))
            if len(indices) < per_device_batch(values):
                self.tail_sizes.add(len(indices))
            if self.optimizer_was_empty is None:
                self.optimizer_was_empty = not any(o.state for o in trainer.optimizers)

        def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):
            loss = outputs['loss'] if isinstance(outputs, dict) else outputs
            data = loss.detach().cpu()
            row = {'epoch': ctx.completed + 1, 'batch_idx': batch_idx, 'global_step': trainer.global_step,
                   'loss_dtype': str(data.dtype), 'loss_hex': data.numpy().tobytes().hex(),
                   'lr_hex': [float(g['lr']).hex() for o in trainer.optimizers for g in o.param_groups],
                   'indices_count': len(batch['cl89_sample_indices'])}
            self.step_handle.write(json.dumps(row, separators=(',', ':'), sort_keys=True) + '\n')
            self.step_handle.flush()
            if self.optimizer_first is None and self.optimizer_was_empty and any(o.state for o in trainer.optimizers):
                self.optimizer_first = {'epoch': ctx.completed + 1, 'batch_idx': batch_idx}

        def on_train_end(self, trainer, pl_module):
            coverage = {'input_shapes': sorted(self.shapes), 'optimizer_state_first_created': self.optimizer_first,
                        'checkpoint_save_restore': {'saved_epochs': ctx.saved_epochs, 'resumed_from_epoch': ctx.origin['epoch'] if ctx.origin else None},
                        'tail_batch': {'sizes': sorted(self.tail_sizes)} if self.tail_sizes else None}
            with open(os.path.join(run_dir, 'coverage.json'), 'x', encoding='utf-8', newline='\n') as handle:
                json.dump(coverage, handle, sort_keys=True)
            self.close()

        def on_exception(self, trainer, pl_module, exception):
            ctx.events({'kind': 'exception', 'type': type(exception).__name__, 'message': str(exception)[:500]})
            self.close()

        def close(self):
            if self.exposure is not None:
                self.exposure.close()
            if self.step_handle is not None and not self.step_handle.closed:
                self.step_handle.close()

    return EntryRecorder()


def _on_cuda(pl_module):
    return getattr(getattr(pl_module, 'device', None), 'type', None) == 'cuda'


def build_data(rt, values, cfg, events):
    """One training dataset, nothing else.  Seeds were set by the caller; the shuffle trace binds the call order."""
    numpy_before = entry_determinism.numpy_state_sha(rt.np)
    with entry_determinism.ShuffleTrace(rt.np) as trace:
        dataset = rt.build_dataset(cfg, val=False)
    expected = [r['h_count'] for r in values['train_roots']]
    problems = entry_determinism.verify_shuffle_trace(trace.calls, expected)
    events({'kind': 'shuffle_trace', 'numpy_state_before_build': numpy_before, 'calls': trace.calls, 'problems': problems})
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'shuffle order not bound: %s' % '; '.join(problems))
    rows = entry_samples.build_manifest(dataset, values['train_roots'])
    binding = values['frozen_h_manifest']
    if sha256_file(binding['path']) != binding['sha256']:
        raise Refused(EXIT_MEMBERSHIP, 'frozen H manifest SHA differs')
    with open(binding['path'], 'rb') as handle:
        frozen = entry_samples.parse_manifest(handle.read())
    problems = entry_samples.check_membership(rows, frozen, values['train_roots'])
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'membership: %s' % '; '.join(problems[:20]))
    return dataset, rows


def load_segment_indices(values):
    binding = values['segment']['sample_indices_file']
    if sha256_file(binding['path']) != binding['sha256']:
        raise Refused(EXIT_CONFIG, 'segment sample_indices_file SHA differs')
    with open(binding['path'], encoding='utf-8') as handle:
        indices = json.load(handle)
    if not isinstance(indices, list) or not indices or not all(type(i) is int and i >= 0 for i in indices):
        raise Refused(EXIT_CONFIG, 'segment indices must be a nonempty list of dataset indices')
    return indices


def run_inner(args, values, config_sha, flow, backend):
    rt = load_runtime(values)
    source_shas = check_bound_sources(values)
    check_read_layout(values)
    run_id = uuid.uuid4().hex
    branch_id = 'b' + run_id[:16]
    output = values['output_dir']
    run_dir = os.path.join(output, 'runs', run_id)
    checkpoint_dir = os.path.join(output, 'checkpoints')
    os.makedirs(run_dir)
    os.makedirs(checkpoint_dir, exist_ok=True)
    lineage_path = os.path.join(output, 'RUN_LINEAGE.jsonl')
    events_path = os.path.join(run_dir, 'run_events.jsonl')

    def events(row):
        with open(events_path, 'a', encoding='utf-8', newline='\n') as handle:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n')

    origin = None
    if flow == 'resume':
        origin = entry_checkpoint.resolve_resume(lineage_path, args.resume_checkpoint, args.resume_sha256, args.resume_run_id)
    binding_sha = entry_checkpoint.binding_config_sha256(values)
    write_run_record(run_dir, args, config_sha, binding_sha, values, source_shas)

    entry_determinism.check_required_env(values['required_process_env'])
    entry_determinism.enable_strict_determinism(rt.torch)
    rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
    events(dict(seeded, kind='seeded'))

    cfg = resolve_model_config(rt, values)
    model = rt.build_model(cfg)
    dataset, rows = build_data(rt, values, cfg, events)
    manifest = entry_samples.manifest_bytes(rows)
    manifest_sha = hashlib.sha256(manifest).hexdigest()
    with open(os.path.join(run_dir, 'sample_manifest.jsonl'), 'xb') as handle:
        handle.write(manifest)
    events({'kind': 'dataset_built', 'manifest_sha256': manifest_sha, 'samples': len(rows)})

    sample_indices = load_segment_indices(values) if flow == 'segment' else None
    if sample_indices is not None and max(sample_indices) >= len(rows):
        raise Refused(EXIT_CONFIG, 'segment index beyond the dataset')
    generator = rt.torch.Generator()
    generator.manual_seed(values['seed'])
    tracking = entry_samples.IdentityTrackingDataset(dataset)
    loader = build_loader(rt, values, tracking, sample_indices, generator)

    limits = entry_budget.BudgetLimits.from_values(values)
    guard = entry_budget.BudgetGuard(limits, backend, os.path.join(run_dir, 'budget_log.jsonl'))
    binding = {'binding_config_sha256': binding_sha, 'manifest_sha256': manifest_sha,
               'source_sha256': hashlib.sha256(json.dumps(source_shas, sort_keys=True).encode()).hexdigest(), 'seed': values['seed']}
    ctx = entry_checkpoint.PublishContext(rt.torch, rt.np, generator, lineage_path, checkpoint_dir, run_id, branch_id, guard,
                                          binding, origin, events)
    existing = lineage_check.load_lines(lineage_path)
    first_reasons = lineage_check.registered_reasons(existing)
    if existing and first_reasons != values['preregistered_recovery_reasons']:
        raise Refused(EXIT_CONFIG, 'preregistered recovery reasons differ from the first run_start line')
    lineage_check.append_line(lineage_path, {
        'kind': 'run_start', 'schema': 'cl89-run-lineage-v1', 'run_id': run_id, 'branch_id': branch_id, 'mode': args.mode,
        'resume_origin': entry_checkpoint._origin_ref(origin), 'recovery_reasons': values['preregistered_recovery_reasons'],
        'binding_config_sha256': binding_sha, 'manifest_sha256': manifest_sha})

    max_epochs = values['segment']['max_epochs'] if flow == 'segment' else cfg.method.max_epochs
    plugin = entry_checkpoint.build_checkpoint_io(rt.CheckpointIO, rt.torch, limits.save_hard_limit_bytes,
                                                  entry_checkpoint.recheck_callback(guard))
    recorder = build_recorder(rt, ctx, values, run_dir)
    publisher = entry_checkpoint.build_publisher(rt.CheckpointBase, ctx)
    kwargs = build_trainer_kwargs(rt, values, [recorder, publisher], plugin, max_epochs, run_dir)
    kwargs['gradient_clip_val'] = cfg.method.grad_clip_norm
    events({'kind': 'trainer_kwargs', 'kwargs': {k: repr(v) for k, v in kwargs.items() if k not in ('callbacks', 'plugins')}})
    trainer = rt.pl.Trainer(**kwargs)
    entry_determinism.assert_strict(rt.torch)
    if flow == 'segment':
        with entry_budget.BoundedWriter(os.path.join(run_dir, 'initial_model_state.pt'), limits.save_hard_limit_bytes) as writer:
            rt.torch.save(model.state_dict(), writer)
    ckpt_path = origin['checkpoint_path'] if origin else None  # a fresh run passes None explicitly (1357 line 15)
    run_fit(trainer, model, loader, ckpt_path)
    entry_determinism.assert_strict(rt.torch)
    events({'kind': 'run_end', 'completed_epochs': ctx.completed, 'saved_epochs': ctx.saved_epochs})
    return {'status': 'finished', 'run_id': run_id, 'branch_id': branch_id, 'run_dir': run_dir, 'lineage': lineage_path,
            'completed_epochs': ctx.completed, 'notice': 'finishing a run is not a verified environment'}


def parse_args(argv):
    parser = argparse.ArgumentParser(description='CL v0.89 training entry (candidate)')
    parser.add_argument('--mode', required=True, choices=entry_config.MODES)
    parser.add_argument('--config', required=True)
    parser.add_argument('--config-sha256', required=True)
    parser.add_argument('--test-submode', choices=('train', 'resume', 'segment'))
    parser.add_argument('--resume-checkpoint')
    parser.add_argument('--resume-sha256')
    parser.add_argument('--resume-run-id')
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    code, payload = 1, {}
    try:
        flow = args.test_submode if args.mode == 'test' else args.mode
        if args.mode == 'test' and not flow:
            raise Refused(EXIT_CONFIG, 'test mode needs --test-submode')
        if args.mode != 'test' and args.test_submode:
            raise Refused(EXIT_CONFIG, '--test-submode is only for test mode')
        supplied = [args.resume_checkpoint, args.resume_sha256, args.resume_run_id]
        if flow == 'resume' and not all(supplied):
            raise Refused(EXIT_RESUME, 'resume needs --resume-checkpoint, --resume-sha256 and --resume-run-id')
        if flow != 'resume' and any(supplied):
            raise Refused(EXIT_CONFIG, 'resume arguments are only for resume')
        config_sha = sha256_file(args.config)
        if config_sha != args.config_sha256:
            raise Refused(EXIT_CONFIG, 'config SHA %s differs from --config-sha256' % config_sha)
        with open(args.config, encoding='utf-8') as handle:
            doc = json.load(handle)
        values = entry_config.resolve(doc, args.mode)
        fixture = (doc.get('synthetic_test_values') or {}).get('fixture_budget') if args.mode == 'test' else None
        if args.mode == 'test' and not os.path.isdir(values['output_dir']):
            os.makedirs(values['output_dir'])
        backend = entry_budget.backend_for(args.mode, values, values['output_dir'], fixture)
        payload = run_inner(args, values, config_sha, flow, backend)
        code = 0
    except entry_config.ConfigRefused as exc:
        code, payload = EXIT_CONFIG, {'refused': exc.problems}
    except entry_budget.LedgerNotClosed as exc:
        code, payload = EXIT_FORMAL, {'refused': str(exc)}
    except Refused as exc:
        code, payload = exc.code, {'refused': str(exc)}
    except entry_checkpoint.ResumeRefused as exc:
        code, payload = EXIT_RESUME, {'refused': str(exc)}
    except entry_determinism.DeterminismRefused as exc:
        code, payload = EXIT_DETERMINISM, {'refused': str(exc)}
    except entry_budget.BudgetStop as exc:
        code, payload = EXIT_BUDGET, {'stopped': str(exc)}
    print(json.dumps(dict(payload, exit_code=code), ensure_ascii=False, sort_keys=True))
    return code


if __name__ == '__main__':
    sys.exit(main())
