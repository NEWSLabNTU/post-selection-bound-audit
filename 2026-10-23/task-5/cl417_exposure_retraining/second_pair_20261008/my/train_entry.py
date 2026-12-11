#!/usr/bin/env python3
"""CL v0.94 AutoBot training entry: implementation candidate, DRAFT_NOT_FROZEN, not production-ready.

Modes: train (fresh), resume (from a registered checkpoint in a bound parent root), segment (fixed short run for double-run
comparison), test (local fixtures only; --test-submode picks the flow).  Every mode except test refuses while any required field
is pending, without the launcher, and while the ledger stage is not deployed.  A formal phase is refused outright.

Deviations from upstream train.py are listed in ENTRYPOINT_DEVIATION_REGISTER_v2_DRAFT.md.  No upstream file changes.
The training path has no way to reach validation data: only build_dataset(cfg, val=False), no val loader, nothing passed
as val_dataloaders.

Order of one run: first-line registration; launcher and environment comparison; heavy imports; read-only checks and the data
build, with events held in memory; one reservation; only then the first byte on disk.  One run identity has one fresh root.

--stop-after gives the server test group its stopping points, in segment flow only: imports (T1: registers and prints; the entry writes
and reserves nothing, builds no ledger backend, and on --mode segment takes the minimal configuration path of entry_config.resolve_imports_only;
normal site, the .pth files and third-party imports can still have side effects), trainer (T2: one reservation, builds the real Trainer and publisher, reads no data, never fits), data
(T3: one reservation, the read checks and the manifest, never fits).  A stopped run still settles its reservation.

Run through entry_launcher.py, which starts python -B under normal site.  Exit codes: 0 done; 2 config/arguments refused;
3 formal run refused (ledger stage not deployed or formal phase); 4 resume refused; 5 determinism refused; 6 budget stop;
7 data membership refused; 8 launcher or environment refused; 9 environment not continuable (an environment issue with no exact
approved entry; any real-runtime flow, before reservation, root and training; the whole report is still printed); 10 the
reservation exists but its binding record could not be saved, so it is left open, unsettled, for a person; 1 anything else, including
an unsupported deterministic operation, which is never downgraded.

CL v0.99 rev10, formal branch (run_phase formal with a bound formal run application; entry_config.is_formal_branch): the train and
resume flows run to the fixed 100 epochs, with three terminal states (RULINGS_2026-11-02_1423 part one, points 2-3).  finished: the
target epoch reached.  controlled_stopped, exit 12: an effective stop request (entry_stop) ended the run at a complete epoch
boundary; billing settles as usual, and this is a planned early interruption, not a finished run.  Any other early return, exit 11,
goes down the failure path (hold), as an exception does.  run_end_record.json names the completed epochs and the last complete
checkpoint.  COMMITTED is ledger billing only.  The server_test branch is as in rev9.

CL612 recording-only revision of rev11 (DISPATCH_CL417_MEASURED_INIT_REFIT.md, c245057c...).  In the train flow only (a fresh run,
formal or not; never resume, never segment), the entry records the parameters and buffers of the model object that the first training
forward pass uses, as they are before that pass: at the first call of EntryRecorder.on_train_batch_start, which Lightning makes right
before the first training_step, it reads pl_module.state_dict(), copies each tensor to the CPU, and writes into the run's own reserved
folder runs/<run_id>/: initial_model_state.pt (the CPU copies, through the registered bounded writer and budget guard, as the segment
flow does) and initial_state_record.json (per entry: name, shape, dtype, device and the SHA-256 of the tensor's bytes; param_bytes_sha256
in the format of the 11-22 rebuild; the python, numpy, torch, CUDA and loader-generator random-state digests before and after the
recording; the same digests of the model as built, read just before fit), plus one event row of kind initial_state_recorded.  It draws
no random number, moves nothing, changes no value, dtype, device or data order, and prints nothing; a failure of the recording fails the
run.  Every other line of rev11 is unchanged.
r2 (supersedes the r1 draft in entry_rev11_cl612/, which never ran outside a check): right after that record, a one-shot forward pre-hook
on every submodule digests the model again at the first training forward (the first submodule it calls; the hooks remove themselves
before anything else runs) and writes initial_state_first_forward.json and one event row of kind initial_state_first_forward, so that
"what was recorded is what the first pass uses" is measured inside the run, not inferred; and both records carry the caching
allocator's allocation count around the CPU copies (read, never reset), so a GPU allocation by the recording would be seen.
r3 (supersedes r2 in entry_rev11_cl612_r2/, which ran only in the local test; CL612 review records/review_01): the checks become stops.
After the record and its event are written, the run fails (an exception, the registered failure path) if the recorded object is not the
built model, trainer.lightning_module and trainer.strategy.model, or if a random state moved during the recording; after the first-forward
record and its event are written, it fails if the first forward is not at epoch 1 step 0 or sees other values than the record, or if a
random state moved during that check; and the first on_train_batch_end fails the run if the first-forward check did not fire.  Buffers
that state_dict() leaves out (non-persistent) are digested in both records as well, outside param_bytes_sha256 and the state file.  The
build-point equality and the random state between the record and the first forward stay recorded, not enforced: AutoBot's own forward
may draw before its first submodule call, in every run alike."""
import entry_env  # first statement: entry_env is standard library only, and it must see the process before anything else runs

STARTUP = entry_env.capture_startup()

import argparse  # noqa: E402
import hashlib  # noqa: E402
import importlib  # noqa: E402
import importlib.machinery  # noqa: E402
import importlib.metadata  # noqa: E402
import importlib.util  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import platform  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import uuid  # noqa: E402

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import entry_budget  # noqa: E402
import entry_lr_adapter  # noqa: E402
import entry_checkpoint  # noqa: E402
import entry_config  # noqa: E402
import entry_determinism  # noqa: E402
import entry_samples  # noqa: E402
import entry_stop  # noqa: E402
import entry_verification  # noqa: E402
import lineage_check  # noqa: E402

BASE_DATASET_SHA256 = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
AUTOBOT_MODEL_NAME = 'autobot'
ROUTE_PACKAGES = ('datasets', 'models')
BYPASSED_INIT_SHA256 = {'unitraj/datasets/__init__.py': '0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485',
                        'unitraj/models/__init__.py': 'b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120'}  # CL92 and T0 read these; deliberately not executed
AUTOBOT_CHAIN_FILES = ('unitraj/datasets/autobot_dataset.py', 'unitraj/datasets/base_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/datasets/types.py',
                       'unitraj/models/autobot/autobot.py', 'unitraj/models/base_model/base_model.py', 'unitraj/utils/visualization.py')
PACKAGES = ('torch', 'pytorch-lightning', 'lightning', 'lightning-fabric', 'numpy', 'h5py', 'hydra-core', 'omegaconf',
            'scipy', 'torchmetrics', 'metadrive-simulator', 'scenarionet')
EXIT_CONFIG, EXIT_FORMAL, EXIT_RESUME, EXIT_DETERMINISM, EXIT_BUDGET, EXIT_MEMBERSHIP, EXIT_LAUNCH, EXIT_ENV_STOP, EXIT_BINDING = 2, 3, 4, 5, 6, 7, 8, 9, 10
EXIT_EARLY_RETURN, EXIT_CONTROLLED_STOP = 11, 12  # rev10, formal branch only


class Refused(RuntimeError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


class Runtime:
    pass


def sha256_file(path):
    return lineage_check.sha256_file(path)


def only_autobot(config):
    name = config.method.model_name
    if name != AUTOBOT_MODEL_NAME:
        raise Refused(EXIT_CONFIG, 'the fixed route only takes model_name %s, found %r' % (AUTOBOT_MODEL_NAME, name))


def check_route_sources(values):
    """Before anything of UniTraj runs.  The two full initialization files are bound by SHA as evidence of what is deliberately not executed; the files that do run must be in the config's bound list."""
    root, bound = values['unitraj_root'], values['bound_source_sha256']
    bypassed, chain = {}, {}
    for rel, want in sorted(BYPASSED_INIT_SHA256.items()):
        full = os.path.join(root, rel)
        got = sha256_file(full) if os.path.exists(full) else None
        if got != want:
            raise Refused(EXIT_CONFIG, 'bypassed %s: expected %s, found %s' % (rel, want, got))
        bypassed[rel] = {'sha256': got, 'executed': False, 'note': 'deliberately not executed'}
    for rel in AUTOBOT_CHAIN_FILES:
        full = os.path.join(root, rel)
        got = sha256_file(full) if os.path.exists(full) else None
        if rel not in bound or got != bound[rel]:
            raise Refused(EXIT_CONFIG, 'bound source %s: expected %s, found %s' % (rel, bound.get(rel), got))
        chain[rel] = got
    return bypassed, chain


def install_route_packages(root):
    """unitraj.datasets and unitraj.models as packages whose only content is a search path into the bound tree.  Their __init__.py files do not run; no missing module is stood in for."""
    if root not in sys.path:
        sys.path.insert(0, root)
    if os.path.lexists(os.path.join(root, 'unitraj', '__init__.py')):  # looked for first: importing would run it
        raise Refused(EXIT_CONFIG, 'unitraj: an initialization file appeared in the bound %s' % os.path.join(root, 'unitraj'))
    unitraj = importlib.import_module('unitraj')
    problem = entry_env.unitraj_package_problem(unitraj, root)
    if problem:
        raise Refused(EXIT_CONFIG, 'unitraj: %s' % problem)
    for short in ROUTE_PACKAGES:
        name, directory = 'unitraj.' + short, os.path.join(root, 'unitraj', short)
        if not entry_env._really_inside(root, directory):
            raise Refused(EXIT_CONFIG, '%s: search path %s is not the bound one: it leads out of the root' % (name, directory))
        module = sys.modules.get(name)
        if module is None:
            spec = importlib.machinery.ModuleSpec(name, None, is_package=True)
            spec.submodule_search_locations = [directory]
            module = importlib.util.module_from_spec(spec)
            sys.modules[name] = module
            setattr(unitraj, short, module)
        problem = entry_env.package_path_problem(module, directory)
        if problem:
            raise Refused(EXIT_CONFIG, '%s: %s' % (name, problem))


def check_route_modules(root, bound):
    """After the imports: every UniTraj module now loaded came from a bound file in this tree, or is a package with one search path inside it.  This is the chain that really ran, with no list to trust."""
    loaded, base = {}, os.path.realpath(root)
    for name, module in sorted(sys.modules.items()):
        if module is None or not (name == 'unitraj' or name.startswith('unitraj.')):
            continue
        path = getattr(module, '__file__', None)
        if not path:
            entries = entry_env._search_path(module) or []
            if len(entries) != 1 or not entry_env._really_inside(root, entries[0]):
                raise Refused(EXIT_CONFIG, 'loaded %s has the search path %s' % (name, entries))
            continue
        real = os.path.realpath(path)
        if not entry_env._really_inside(root, path):
            raise Refused(EXIT_CONFIG, 'loaded %s from %s, outside the bound tree' % (name, path))
        rel = os.path.relpath(real, base).replace(os.sep, '/')
        if rel in BYPASSED_INIT_SHA256:
            raise Refused(EXIT_CONFIG, '%s ran, the route must not execute it' % rel)
        got = sha256_file(real)
        if bound.get(rel) != got:
            raise Refused(EXIT_CONFIG, 'bound source %s: expected %s, found %s, loaded as %s' % (rel, bound.get(rel), got, name))
        loaded[name] = {'file': rel, 'sha256': got}
    return loaded


def load_autobot_route(values):
    """The one way this entry reaches UniTraj, for T1, the later tests and real training alike.  Same dispatch and arguments as the autobot branch of upstream build_dataset and build_model; that is all
    this shows.  Numerics, forward and training are for T2-T4.  A real dependency that is missing still raises ImportError here."""
    root, bound = values['unitraj_root'], values['bound_source_sha256']
    bypassed, chain = check_route_sources(values)
    install_route_packages(root)
    dataset_class = importlib.import_module('unitraj.datasets.autobot_dataset').AutoBotDataset
    autobot_module = importlib.import_module('unitraj.models.autobot.autobot')
    model_class = autobot_module.AutoBotEgo
    loaded = check_route_modules(root, bound)
    try:
        lr_adapter = entry_lr_adapter.install(autobot_module, values.get('multistep_lr_adapter', entry_lr_adapter.ADAPTER_NONE))
    except entry_lr_adapter.AdapterRefused as exc:
        raise Refused(EXIT_CONFIG, str(exc))

    def build_dataset(config, val=False):
        only_autobot(config)
        return dataset_class(config=config, is_validation=val)

    def build_model(config):
        only_autobot(config)
        return model_class(config=config)

    record = {'model_name': AUTOBOT_MODEL_NAME, 'bypassed_init': bypassed, 'chain': chain, 'loaded': loaded, 'lr_adapter': lr_adapter,
              'scope': 'dispatch and constructor arguments match the upstream autobot branch; numerics, forward and training are not shown here'}
    return record, build_dataset, build_model


UPSTREAM_ADAM_EPS, UPSTREAM_SCHEDULER_GAMMA = 0.0001, 0.5  # autobot.py lines 387-388


def _class_name(value):
    return '%s.%s' % (type(value).__module__, type(value).__qualname__)


def optimizer_construction_check(rt, model, cfg):
    """Note 2875e012... point 3, T2 only: one real configure_optimizers(), to find an interface problem before any data read or GPU run.  The objects are
    looked at and dropped, T4 gets its own from Lightning.  Nothing here calls optimizer.step or scheduler.step; the scheduler's constructor makes its own initial
    step, as it does for Lightning, and no weight changes.  Called before the reservation, so a refusal here leaves no root; what comes after still can."""
    try:
        built = model.configure_optimizers()
    except Exception as exc:  # the point of the check: name the failure here, not at T4
        raise Refused(EXIT_CONFIG, 'configure_optimizers failed: %s: %s' % (type(exc).__name__, exc))
    try:
        (optimizer,), (scheduler,) = built
    except (TypeError, ValueError):
        raise Refused(EXIT_CONFIG, 'configure_optimizers did not return one optimizer and one scheduler: %r' % (built,))
    groups = optimizer.param_groups
    milestones = sorted(scheduler.milestones.elements())
    record = {'kind': 'optimizer_construction_check', 'optimizer_type': _class_name(optimizer), 'scheduler_type': _class_name(scheduler),
              'scheduler_bound_to_optimizer': scheduler.optimizer is optimizer, 'param_groups': len(groups),
              'optimizer_settings': {k: repr(v) for g in groups[:1] for k, v in sorted(g.items()) if k != 'params'}, 'lr_hex': [float(g['lr']).hex() for g in groups],
              'milestones': milestones, 'gamma_hex': float(scheduler.gamma).hex(), 'last_epoch': scheduler.last_epoch,
              'base_lrs_hex': [float(x).hex() for x in scheduler.base_lrs], 'optimizer_state_entries': len(optimizer.state),
              'not_called': ['optimizer.step', 'scheduler.step', 'forward', 'backward']}
    problems = []
    if type(optimizer) is not rt.torch.optim.Adam:
        problems.append('optimizer is %s' % record['optimizer_type'])
    if type(scheduler) is not rt.torch.optim.lr_scheduler.MultiStepLR:
        problems.append('scheduler is %s' % record['scheduler_type'])
    if not record['scheduler_bound_to_optimizer']:
        problems.append('the scheduler is tied to another optimizer')
    if len(groups) != 1 or [id(p) for p in groups[0]['params']] != [id(p) for p in model.parameters()]:
        problems.append('the optimizer does not hold exactly the model parameters')
    elif groups[0]['lr'] != cfg['learning_rate'] or groups[0].get('eps') != UPSTREAM_ADAM_EPS:
        problems.append('optimizer lr %r, eps %r' % (groups[0]['lr'], groups[0].get('eps')))
    if milestones != list(cfg['learning_rate_sched']) or scheduler.gamma != UPSTREAM_SCHEDULER_GAMMA:
        problems.append('milestones %r, gamma %r' % (milestones, scheduler.gamma))
    if scheduler.last_epoch != 0 or len(optimizer.state):
        problems.append('last_epoch %r, %d optimizer state entries, on a scheduler nobody stepped' % (scheduler.last_epoch, len(optimizer.state)))
    if problems:
        raise Refused(EXIT_CONFIG, 'optimizer construction check: %s' % '; '.join(problems))
    return dict(record, problems=problems)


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
    rt.route_record, rt.build_dataset, rt.build_model = load_autobot_route(values)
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
    devices = values['devices']
    return max(values['train_batch_size'] // (devices if type(devices) is int else len(devices)), 1)  # upstream train.py line 27; on cpu devices is the count


def build_loader(rt, values, tracking, sample_indices, generator):
    dataset = tracking if sample_indices is None else rt.Subset(tracking, sample_indices)
    # persistent_workers stays off: worker RNG is rebuilt from the generator-drawn base seed at each iterator.
    return rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'],
                         shuffle=values['train_shuffle'], drop_last=values['drop_last'], collate_fn=tracking.collate,
                         generator=generator, persistent_workers=False)


def build_trainer_kwargs(rt, values, callbacks, plugin, max_epochs, run_dir):
    """default_root_dir stays inside the reserved root, so a writer nobody expected would still be measured there."""
    return {'max_epochs': max_epochs, 'logger': False, 'devices': values['devices'], 'accelerator': values['accelerator'],
            'strategy': values['strategy'], 'precision': values['precision'], 'deterministic': True, 'benchmark': False,
            'num_sanity_val_steps': values['num_sanity_val_steps'], 'enable_checkpointing': True, 'callbacks': callbacks,
            'plugins': [plugin], 'profiler': None if values['profiler'] == 'none' else values['profiler'],
            'gradient_clip_val': None, 'accumulate_grad_batches': values['accumulate_grad_batches'], 'default_root_dir': run_dir}


def check_built_trainer(trainer, values, publisher):
    """What the Trainer resolved, against what the application asked for.  precision is not inferred: read it, register it, stop
    if it differs.  Exactly one checkpoint callback may exist, ours; T2 reads the same thing on the real version."""
    actual = {'precision': str(getattr(trainer, 'precision', None)),
              'accumulate_grad_batches': getattr(trainer, 'accumulate_grad_batches', None),
              'checkpoint_callbacks': [type(c).__name__ for c in getattr(trainer, 'checkpoint_callbacks', [])]}
    problems = []
    if actual['precision'] != values['precision']:
        problems.append('precision resolved to %s, the application says %s' % (actual['precision'], values['precision']))
    if actual['accumulate_grad_batches'] != values['accumulate_grad_batches']:
        problems.append('accumulate_grad_batches resolved to %r' % (actual['accumulate_grad_batches'],))
    if list(getattr(trainer, 'checkpoint_callbacks', [])) != [publisher]:
        problems.append('unexpected checkpoint callbacks: %s' % actual['checkpoint_callbacks'])
    return actual, problems


GPU_ALLOCATOR_DEVICE = 0


def apply_gpu_allocator_limit(rt, values, events):
    """T4-T6 draft item 5: the allocator cap of this process, before the first CUDA allocation.  It binds the PyTorch allocator only, not the CUDA context.  Nothing at all on cpu or without a value."""
    limit = values.get('gpu_allocator_limit_mib')
    if values['accelerator'] != 'gpu' or limit is None:
        return
    total = rt.torch.cuda.get_device_properties(GPU_ALLOCATOR_DEVICE).total_memory
    if limit * (1 << 20) > total:
        raise Refused(EXIT_CONFIG, 'gpu_allocator_limit_mib %d over the card total of %d bytes' % (limit, total))
    fraction = limit * (1 << 20) / total
    rt.torch.cuda.set_per_process_memory_fraction(fraction, GPU_ALLOCATOR_DEVICE)
    events({'kind': 'gpu_allocator_limit', 'limit_mib': limit, 'device': GPU_ALLOCATOR_DEVICE, 'total_memory_bytes': total, 'fraction_hex': fraction.hex(), 'scope': 'the PyTorch allocator only, not the CUDA context'})


def check_gpu_bus(rt, values, events):
    """rev11 (CL117 P2): the payload names the card by PCI bus id; logical device 0 must be that card.  Nothing at all when the field is
    null (rev10).  Before the reservation, so a refusal leaves no root; it initializes CUDA, which does not move any random state."""
    want = values.get('gpu_bus_id')
    if values['accelerator'] != 'gpu' or want is None:
        return
    props = rt.torch.cuda.get_device_properties(GPU_ALLOCATOR_DEVICE)
    parts = [getattr(props, name, None) for name in ('pci_domain_id', 'pci_bus_id', 'pci_device_id')]
    if not all(type(p) is int for p in parts):
        raise Refused(EXIT_CONFIG, 'gpu_bus_id %s cannot be confirmed: the device properties carry no PCI ids' % want)
    seen = '%08X:%02X:%02X.0' % tuple(parts)
    events({'kind': 'gpu_bus_checked', 'device': GPU_ALLOCATOR_DEVICE, 'bus_id': seen, 'bound_bus_id': want, 'name': getattr(props, 'name', None)})
    if seen.upper() != want.upper():
        raise Refused(EXIT_CONFIG, 'logical device %d is bus %s, the payload names %s' % (GPU_ALLOCATOR_DEVICE, seen, want))


def record_gpu_peak(rt, values, events):
    """The peaks at the end of the run, also after a failure, whose own error this must not hide.  Nothing at all on cpu; with or without an allocator limit on gpu (T7 has none and keeps these as its second reading)."""
    if values['accelerator'] != 'gpu':
        return
    try:
        row = {'kind': 'gpu_memory_peak', 'device': GPU_ALLOCATOR_DEVICE, 'max_memory_allocated': rt.torch.cuda.max_memory_allocated(GPU_ALLOCATOR_DEVICE), 'max_memory_reserved': rt.torch.cuda.max_memory_reserved(GPU_ALLOCATOR_DEVICE)}
    except Exception as exc:
        row = {'kind': 'gpu_memory_peak', 'device': GPU_ALLOCATOR_DEVICE, 'problem': repr(exc)}
    try:
        events(row)
    except Exception:
        pass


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


def write_run_record(files, run_dir, args, config_sha, binding_sha, values, source_shas, launch, startup, imports, reservation):
    """Identity fields a later registration needs: run identity, seed, manifest SHA in the events, chain in the lineage (section 5)."""
    record = {'schema': 'cl94-run-record-v2', 'status': 'implementation candidate; not a verified environment',
              'mode': args.mode, 'test_submode': args.test_submode, 'argv': list(sys.argv), 'config_file_sha256': config_sha,
              'binding_config_sha256': binding_sha, 'interpreter': sys.executable, 'python_version': sys.version,
              'platform': platform.platform(), 'packages': package_versions(), 'source_sha256': source_shas,
              'env_whitelist': entry_determinism.snapshot_env(), 'launch_record': launch,
              'startup': {k: v for k, v in startup.items() if k != 'launch_record_raw'}, 'import_report': imports,
              'reservation': reservation, 'run_identity': values['run_identity'], 'seed': values['seed'],
              'values': {k: v for k, v in values.items()}}
    data = json.dumps(record, ensure_ascii=False, indent=1, sort_keys=True).encode('utf-8')
    files.write_new(os.path.join(run_dir, 'run_record.json'), data)
    return record


def canonical_state(value):
    """A scheduler state as plain JSON with exact floats: the whole state, comparable step by step; nothing is rounded."""
    if isinstance(value, float):
        return {'float_hex': value.hex()}
    if value is None or isinstance(value, (bool, int, str)):
        return value
    if isinstance(value, dict):  # Counter included, keys sorted by the JSON writer
        return {str(k): canonical_state(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [canonical_state(v) for v in value]
    return {'unsupported_type': type(value).__name__, 'repr': repr(value)}


def scheduler_states(trainer):
    return [canonical_state(c.scheduler.state_dict()) for c in trainer.lr_scheduler_configs]


INITIAL_STATE_FILE = 'initial_model_state.pt'  # CL612: the same name the segment flow uses
INITIAL_RECORD_FILE = 'initial_state_record.json'
INITIAL_RECORD_SCHEMA = 'cl612-initial-state-v1'
FIRST_FORWARD_FILE = 'initial_state_first_forward.json'  # CL612 r2
FIRST_FORWARD_SCHEMA = 'cl612-first-forward-v1'


class InitialStateRecord:
    """CL612: what the one-shot first-pass record needs, and the digests of the model as built (taken just before fit)."""

    def __init__(self, limits, model):
        self.limits = limits
        self.model = model
        self.build_point = None
        self.done = False
        self.batch_start = None  # r2: the batch-start digests, for the first-forward check
        self.forward_done = False


def cuda_allocation_count(rt, cuda):
    """CL612 r2: the caching allocator's count of allocations made so far (read only; nothing is reset).  None off CUDA."""
    if not cuda:
        return None
    return int(rt.torch.cuda.memory_stats().get('allocation.all.allocated', -1))


def state_digests(state):
    """CL612.  Per state_dict entry, in state_dict order: name, shape, dtype, device and the SHA-256 of the tensor's bytes taken as the
    11-22 rebuild takes them (detach, cpu, contiguous, numpy, tobytes); param_bytes_sha256 = SHA-256 of json.dumps({name: sha}, sort_keys=True).
    Also returns the CPU copies in a mapping of the state's own type with its _metadata, for the state file.  Reads only: .cpu() of a CUDA
    tensor makes a new CPU tensor and leaves the source as it is; of a CPU tensor it returns that tensor."""
    copies = type(state)()
    metadata = getattr(state, '_metadata', None)
    if metadata is not None:
        copies._metadata = metadata
    entries = []
    for name, tensor in state.items():
        cpu = tensor.detach().cpu()
        copies[name] = cpu
        entries.append({'name': name, 'shape': list(cpu.shape), 'dtype': str(cpu.dtype), 'device': str(tensor.device),
                        'sha256': hashlib.sha256(cpu.contiguous().numpy().tobytes()).hexdigest()})
    digest = hashlib.sha256(json.dumps({e['name']: e['sha256'] for e in entries}, sort_keys=True).encode()).hexdigest()
    return entries, digest, copies


def non_persistent_digests(pl_module, state_names):
    """CL612 r3: buffers the forward may use that state_dict() leaves out (registered with persistent=False), digested as state_digests
    does, kept apart from param_bytes_sha256 and the state file (the 11-22 rebuild's format covers the state_dict only).  Reads only."""
    out = []
    for name, tensor in pl_module.named_buffers():
        if name not in state_names:
            cpu = tensor.detach().cpu()
            out.append({'name': name, 'shape': list(cpu.shape), 'dtype': str(cpu.dtype), 'device': str(tensor.device),
                        'sha256': hashlib.sha256(cpu.contiguous().numpy().tobytes()).hexdigest()})
    return out


def rng_digests(rt, generator, cuda):
    """CL612: digests of every random source the entry knows of (entry_checkpoint.capture_rng_state's list).  Reads states only."""
    out = {'python_state_sha256': entry_determinism.python_state_sha(), 'numpy_state_sha256': entry_determinism.numpy_state_sha(rt.np),
           'torch_state_sha256': entry_determinism.torch_state_sha(rt.torch),
           'loader_generator_state_sha256': hashlib.sha256(generator.get_state().numpy().tobytes()).hexdigest()}
    if cuda:
        out['cuda_state_sha256'] = hashlib.sha256(b''.join(s.numpy().tobytes() for s in rt.torch.cuda.get_rng_state_all())).hexdigest()
    return out


def record_initial_state(rt, ctx, run_dir, files, initial, trainer, pl_module, batch_idx):
    """CL612, once: the model object the first training forward pass uses, as it is right before that pass."""
    position = {'epoch': ctx.completed + 1, 'batch_idx': batch_idx, 'global_step': trainer.global_step,
                'lightning_current_epoch': trainer.current_epoch}
    if (ctx.completed, batch_idx, trainer.global_step, trainer.current_epoch) != (0, 0, 0, 0) or ctx.resumed:
        raise RuntimeError('CL612: the first recorded batch is not the first batch of a fresh run: %r' % (position,))
    cuda = _on_cuda(pl_module)
    rng_before = rng_digests(rt, ctx.generator, cuda)
    allocations_before = cuda_allocation_count(rt, cuda)
    parameter_names = set(name for name, _ in pl_module.named_parameters())
    entries, digest, copies = state_digests(pl_module.state_dict())
    extra = non_persistent_digests(pl_module, set(e['name'] for e in entries))  # r3
    allocations_after_copy = cuda_allocation_count(rt, cuda)
    for entry in entries:
        entry['kind'] = 'parameter' if entry['name'] in parameter_names else 'buffer'
    path = os.path.join(run_dir, INITIAL_STATE_FILE)
    ctx.guard.before_save('initial_state', needed=initial.limits.save_hard_limit_bytes)
    entry_budget.save_state_bounded(rt.torch, copies, path, initial.limits.save_hard_limit_bytes, entry_checkpoint.recheck_callback(ctx.guard))
    state_sha = lineage_check.sha256_file(path)
    ctx.guard.after_save(path, 'initial_state', state_sha)
    state_bytes = os.path.getsize(path)
    del copies
    rng_after = rng_digests(rt, ctx.generator, cuda)
    build = initial.build_point or {}
    record = {'schema': INITIAL_RECORD_SCHEMA, 'revision': 'rev11 + CL612 initial-state record',
              'where': 'EntryRecorder.on_train_batch_start, first batch of a fresh train flow, before training_step',
              'position': position, 'pid': os.getpid(),
              'objects': {'pl_module_class': type(pl_module).__name__, 'pl_module_is_built_model': pl_module is initial.model,
                          'lightning_module_is_pl_module': getattr(trainer, 'lightning_module', None) is pl_module,
                          'strategy_model_is_pl_module': getattr(getattr(trainer, 'strategy', None), 'model', None) is pl_module,
                          'training_mode': bool(pl_module.training)},
              'param_bytes_sha256': digest, 'entry_count': len(entries), 'entries': entries,
              'non_persistent_buffers': extra,  # r3
              'state_file': {'name': INITIAL_STATE_FILE, 'bytes': state_bytes, 'sha256': state_sha, 'writer': 'entry_budget.save_state_bounded',
                             'limit_bytes': initial.limits.save_hard_limit_bytes},
              'rng_before': rng_before, 'rng_after': rng_after, 'rng_unchanged': rng_before == rng_after,
              'build_point': dict(build, equal_to_first_pass=build.get('param_bytes_sha256') == digest),
              'cuda_allocations': {'before': allocations_before, 'after_copy': allocations_after_copy,
                                   'after_save': cuda_allocation_count(rt, cuda)},
              'enforced': 'r3: the run fails after this record and its event if an objects flag other than training_mode is false, if '
                          'rng_unchanged is false, or if a random state moved while they were written'}
    data = json.dumps(record, ensure_ascii=True, indent=1, sort_keys=True).encode('utf-8')
    files.write_new(os.path.join(run_dir, INITIAL_RECORD_FILE), data)
    ctx.events({'kind': 'initial_state_recorded', 'position': position, 'param_bytes_sha256': digest, 'state_file_sha256': state_sha,
                'record_sha256': hashlib.sha256(data).hexdigest(), 'rng_unchanged': record['rng_unchanged'],
                'build_point_equal': record['build_point']['equal_to_first_pass']})
    initial.batch_start = {'param_bytes_sha256': digest, 'entry_sha256': dict((e['name'], e['sha256']) for e in entries), 'rng_after': rng_after,
                           'non_persistent': dict((e['name'], e['sha256']) for e in extra)}
    initial.done = True
    failed = [k for k in ('pl_module_is_built_model', 'lightning_module_is_pl_module', 'strategy_model_is_pl_module') if record['objects'][k] is not True]
    if not record['rng_unchanged']:
        failed.append('rng_unchanged')
    if rng_digests(rt, ctx.generator, cuda) != rng_after:
        failed.append('a random state moved while the record and its event were written')
    if failed:  # r3: a stop, after the evidence is written
        raise RuntimeError('CL612: the initial-state record fails: %s; %s is written' % ('; '.join(failed), INITIAL_RECORD_FILE))
    arm_first_forward_check(rt, ctx, run_dir, files, initial, trainer, pl_module)


def arm_first_forward_check(rt, ctx, run_dir, files, initial, trainer, pl_module):
    """CL612 r2: a one-shot forward pre-hook on every submodule.  The first one the first training forward calls (BaseModel.training_step
    calls self.forward directly, so a hook on the root would not fire) removes all of them, then digests the model again exactly as the
    batch-start record did and writes the comparison.  It returns None, so the call's arguments are unchanged."""
    names = dict((id(module), name) for name, module in pl_module.named_modules() if name)
    handles = []

    def first_forward(module, args):
        if initial.forward_done:
            return None
        initial.forward_done = True
        for handle in handles:
            handle.remove()
        check_first_forward(rt, ctx, run_dir, files, initial, trainer, pl_module, names.get(id(module)))
        return None

    for name, module in pl_module.named_modules():
        if name:
            handles.append(module.register_forward_pre_hook(first_forward))


def check_first_forward(rt, ctx, run_dir, files, initial, trainer, pl_module, module_name):
    """CL612 r2: the digests of the model at the first training forward, against the batch-start record.  Writes no state file."""
    cuda = _on_cuda(pl_module)
    rng = rng_digests(rt, ctx.generator, cuda)
    allocations_before = cuda_allocation_count(rt, cuda)
    entries, digest, copies = state_digests(pl_module.state_dict())
    del copies
    extra = non_persistent_digests(pl_module, set(e['name'] for e in entries))  # r3
    allocations_after = cuda_allocation_count(rt, cuda)
    start = initial.batch_start
    now = dict((e['name'], e['sha256']) for e in entries)
    differing = sorted(n for n in set(now) | set(start['entry_sha256']) if now.get(n) != start['entry_sha256'].get(n))
    extra_now = dict((e['name'], e['sha256']) for e in extra)
    differing_extra = sorted(n for n in set(extra_now) | set(start['non_persistent']) if extra_now.get(n) != start['non_persistent'].get(n))
    at = (ctx.completed, trainer.global_step, trainer.current_epoch)
    record = {'schema': FIRST_FORWARD_SCHEMA, 'where': 'one-shot forward pre-hook, first submodule called by the first training forward',
              'module': module_name, 'position': {'epoch': ctx.completed + 1, 'global_step': trainer.global_step,
                                                  'lightning_current_epoch': trainer.current_epoch},
              'at_first_step': at == (0, 0, 0),  # r3
              'param_bytes_sha256': digest, 'batch_start_param_bytes_sha256': start['param_bytes_sha256'],
              'equal_to_batch_start': digest == start['param_bytes_sha256'] and not differing and not differing_extra,
              'differing_entries': differing[:50], 'non_persistent_buffers': extra, 'differing_non_persistent': differing_extra[:50],
              'rng': rng, 'rng_equal_to_batch_start_after': rng == start['rng_after'],
              'cuda_allocations': {'before': allocations_before, 'after_copy': allocations_after},
              'enforced': 'r3: the run fails after this record and its event if at_first_step or equal_to_batch_start is false, or if a random '
                          'state moved during this check; rng_equal_to_batch_start_after is recorded only'}
    data = json.dumps(record, ensure_ascii=True, indent=1, sort_keys=True).encode('utf-8')
    files.write_new(os.path.join(run_dir, FIRST_FORWARD_FILE), data)
    ctx.events({'kind': 'initial_state_first_forward', 'module': module_name, 'param_bytes_sha256': digest,
                'equal_to_batch_start': record['equal_to_batch_start'], 'rng_equal_to_batch_start_after': record['rng_equal_to_batch_start_after'],
                'record_sha256': hashlib.sha256(data).hexdigest()})
    failed = []
    if not record['at_first_step']:
        failed.append('the first forward is at %r, not epoch 1 step 0' % (at,))
    if not record['equal_to_batch_start']:
        failed.append('values differ from the batch-start record: %s' % (differing + differing_extra)[:10])
    if rng_digests(rt, ctx.generator, cuda) != rng:
        failed.append('a random state moved during the first-forward check')
    if failed:  # r3: a stop, after the evidence is written
        raise RuntimeError('CL612: the first-forward check fails: %s; %s is written' % ('; '.join(failed), FIRST_FORWARD_FILE))


def build_point_digests(model):
    """CL612: the model object as built, read just before fit (no copy kept)."""
    entries, digest, _copies = state_digests(model.state_dict())
    return {'param_bytes_sha256': digest, 'entry_sha256': dict((e['name'], e['sha256']) for e in entries),
            'devices': sorted(set(e['device'] for e in entries)), 'where': 'train_entry._reserved_run, after assert_strict, right before run_fit'}


def build_recorder(rt, ctx, values, run_dir, files, initial=None):
    """Per-step records, written at on_train_batch_end, so the last row of an epoch shows the lr and scheduler after that epoch's scheduler step: what the step consumed, its exact loss, lr and scheduler state, the sampler actually used, the coverage facts.
    CL612: with `initial` (train flow only), the first on_train_batch_start first records the initial state (record_initial_state)."""

    class EntryRecorder(rt.CallbackBase):
        def __init__(self):
            self.exposure = None
            self.step_path = None
            self.timing_path = None  # gpu only; a file of its own, because the step log is compared row by row and times differ
            self.timing_mark = None
            self.timing_start = None
            self.shapes = set()
            self.tail_sizes = set()
            self.optimizer_first = None
            self.optimizer_was_empty = None

        def on_train_start(self, trainer, pl_module):
            entry_determinism.assert_strict(rt.torch)
            rank = getattr(trainer, 'global_rank', 0)
            self.exposure = entry_samples.ExposureRecorder(run_dir, rank, files)
            self.step_path = os.path.join(run_dir, 'step_log_rank%d.jsonl' % rank)
            if values['accelerator'] == 'gpu':
                self.timing_path = os.path.join(run_dir, 'timing_rank%d.jsonl' % rank)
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

        def on_train_epoch_start(self, trainer, pl_module):
            if self.timing_path:
                self.timing_mark = time.perf_counter()

        def on_train_batch_start(self, trainer, pl_module, batch, batch_idx):
            if initial is not None and not initial.done:  # CL612: once, before anything of the first batch
                record_initial_state(rt, ctx, run_dir, files, initial, trainer, pl_module, batch_idx)
            if self.timing_path:
                self.timing_start = time.perf_counter()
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
            if initial is not None and initial.done and not initial.forward_done:  # CL612 r3: the check must have fired in the first batch
                raise RuntimeError('CL612: the first-forward check did not fire during the first batch')
            loss = outputs['loss'] if isinstance(outputs, dict) else outputs
            data = loss.detach().cpu()
            row = {'epoch': ctx.completed + 1, 'batch_idx': batch_idx, 'global_step': trainer.global_step,
                   'loss_dtype': str(data.dtype), 'loss_hex': data.numpy().tobytes().hex(),
                   'lr_hex': [float(g['lr']).hex() for o in trainer.optimizers for g in o.param_groups],
                   'scheduler_states': scheduler_states(trainer), 'indices_count': len(batch['cl89_sample_indices'])}
            files.append_row(self.step_path, row)
            if self.timing_path:
                now = time.perf_counter()
                files.append_row(self.timing_path, {'epoch': ctx.completed + 1, 'batch_idx': batch_idx, 'samples': len(batch['cl89_sample_indices']), 'before_batch_s': self.timing_start - self.timing_mark, 'batch_s': now - self.timing_start, 'end_s': now})
                self.timing_mark = now
            if self.optimizer_first is None and self.optimizer_was_empty and any(o.state for o in trainer.optimizers):
                self.optimizer_first = {'epoch': ctx.completed + 1, 'batch_idx': batch_idx}

        def on_train_end(self, trainer, pl_module):
            coverage = {'input_shapes': sorted(self.shapes), 'optimizer_state_first_created': self.optimizer_first,
                        'checkpoint_save_restore': {'saved_epochs': ctx.saved_epochs, 'resumed_from_epoch': ctx.origin['epoch'] if ctx.origin else None},
                        'tail_batch': {'sizes': sorted(self.tail_sizes)} if self.tail_sizes else None}
            files.write_new(os.path.join(run_dir, 'coverage.json'), json.dumps(coverage, sort_keys=True).encode('utf-8'))

        def on_exception(self, trainer, pl_module, exception):
            ctx.events({'kind': 'exception', 'type': type(exception).__name__, 'message': str(exception)[:500]}, budget='failure')

    return EntryRecorder()


def _on_cuda(pl_module):
    return getattr(getattr(pl_module, 'device', None), 'type', None) == 'cuda'


def build_data(rt, values, cfg, events):
    """One training dataset, nothing else.  Seeds were set by the caller; the shuffle trace binds the call order."""
    if values['data_order_seed'] != values['seed']:  # rev11, CL117 point 5: only when they differ, right before the build, and nothing after it
        rt.np.random.seed(values['data_order_seed'])
        events({'kind': 'data_order_seeded', 'seed': values['seed'], 'data_order_seed': values['data_order_seed'],
                'numpy_state_sha256': entry_determinism.numpy_state_sha(rt.np)})
    numpy_before = entry_determinism.numpy_state_sha(rt.np)
    with entry_determinism.ShuffleTrace(rt.np) as trace:
        dataset = rt.build_dataset(cfg, val=False)
    expected = [r['h_count'] for r in values['train_roots']]
    problems = entry_determinism.verify_shuffle_trace(trace.calls, expected)
    events({'kind': 'shuffle_trace', 'numpy_state_before_build': numpy_before, 'calls': trace.calls, 'problems': problems})
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'shuffle order not bound: %s' % '; '.join(problems))
    mapped = entry_samples.map_h5_paths(dataset, values['train_roots'], values['h5_path_map'])  # rev11, ruling 1; None on 243
    if mapped is not None:
        events(dict(mapped, kind='h5_path_map'))
        if mapped['problems']:
            raise Refused(EXIT_MEMBERSHIP, 'h5 path map: %s' % '; '.join(mapped['problems'][:20]))
    rows = entry_samples.build_manifest(dataset, values['train_roots'])
    binding = values['frozen_h_manifest']
    if sha256_file(binding['path']) != binding['sha256']:
        raise Refused(EXIT_MEMBERSHIP, 'frozen H manifest SHA differs')
    with open(binding['path'], 'rb') as handle:
        frozen = entry_samples.parse_manifest(handle.read())
    problems = entry_samples.check_membership(rows, frozen, values['train_roots'])
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'membership: %s' % '; '.join(problems[:20]))
    binding = values['frozen_root_record']
    if sha256_file(binding['path']) != binding['sha256']:
        raise Refused(EXIT_MEMBERSHIP, 'frozen root record SHA differs')
    with open(binding['path'], encoding='utf-8') as handle:
        frozen_roots = json.load(handle)['roots']
    problems = entry_samples.check_read_binding(dataset, values['train_roots'], frozen_roots, sha256_file)
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'read binding: %s' % '; '.join(problems[:20]))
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


class EventBuffer:
    """Events are held in memory until the reservation exists, then written in order through the controlled path."""

    def __init__(self):
        self.pending = []
        self.files = None
        self.path = None

    def __call__(self, row, budget='log'):
        if self.files is None:
            self.pending.append(row)
        else:
            self.files.append_row(self.path, row, budget=budget)

    def attach(self, files, path):
        self.files, self.path = files, path
        for row in self.pending:
            files.append_row(path, row)
        self.pending = []


def check_fresh_root(values, flow):
    """Never reopen: the output root must not exist, and must stay clear of every parent root (23:14, 23:20)."""
    output = os.path.abspath(values['output_dir'])
    if os.path.lexists(output):
        raise Refused(EXIT_BUDGET, 'output root already exists, a run never writes into an existing root: %s' % output)
    if flow == 'resume':
        for parent in values['parent_roots']:
            base = os.path.normcase(os.path.abspath(parent['path']))
            if os.path.normcase(output) == base or os.path.normcase(output).startswith(base + os.sep) or base.startswith(os.path.normcase(output) + os.sep):
                raise Refused(EXIT_RESUME, 'output root overlaps parent root %s' % parent['root_id'])


def load_parents(values, args, backend):
    """Read-only.  Settled billing is required and proves nothing further; each checkpoint is judged later on its own."""
    view = lineage_check.load_bound_roots(values['parent_roots'])
    status = backend.status() if hasattr(backend, 'status') else None
    if status is not None:
        import entry_ledger
        for parent in values['parent_roots']:
            entry_ledger.parent_state(status, parent['path'])
    origin = entry_checkpoint.resolve_resume(view, args.resume_root_id, args.resume_checkpoint, args.resume_sha256, args.resume_run_id)
    return view, origin


class BindingNotSaved(RuntimeError):
    """The reservation exists and its binding record does not.  Nothing settles it: it stays open for a person to rule on."""


def run_inner(args, values, config_sha, flow, backend, startup, launch):
    rt = load_runtime(values)
    source_shas = check_bound_sources(values)
    imports = entry_env.import_report(sys.modules, values['bound_import_sha256'], values['site_pth_bindings']['purelib'],
                                      values['unitraj_root'], rt.torch, values['accelerator'] == 'gpu', startup['heavy_modules_at_first_line'])
    imports['autobot_route'] = rt.route_record
    if imports['sha_problems']:
        raise Refused(EXIT_CONFIG, 'imported files differ from the T0 binding: %s' % '; '.join(imports['sha_problems']))
    environment = entry_env.evaluate_environment(imports['issues'], values['approved_environment_exceptions'])
    imports['environment'] = environment
    reasons = {'unmatched': environment['unmatched']} if environment['unmatched'] else {}
    # Every flow that enters the real runtime, with or without an earlier T1 pass.  Test mode runs on stand-ins, which only its own
    # imports stop point judges; it cannot leave the fixture root or reach the ledger.
    if args.stop_after == 'imports' or (reasons and args.mode != 'test'):
        return {'status': 'not_continuable' if reasons else 'stopped_after_imports', 'not_continuable': bool(reasons), 'stop_reasons': reasons,
                'environment': environment, 'source_sha256': source_shas, 'launch_record': launch, 'import_report': imports,
                'startup': {k: v for k, v in startup.items() if k != 'launch_record_raw'}, 'notice': 'the entry wrote and reserved nothing; site, the four .pth files and third-party imports may have side effects of their own'}
    if args.stop_after != 'trainer':
        check_read_layout(values)
    check_fresh_root(values, flow)
    formal = entry_config.is_formal_branch(values)
    stop_start = None
    reserved_run_id = None
    if formal:  # rev10: both read-only and before the reservation, so a refusal leaves no root; an application mismatch stops as a test application's does
        import entry_ledger
        application = entry_ledger.load_formal_application(values)
        if flow == "train":
            reserved_run_id = application.get("native_run_id")
        try:
            stop_start = entry_stop.check_at_start(values['controlled_stop'], values['output_dir'])
        except entry_stop.StopRefused as exc:
            raise Refused(EXIT_CONFIG, str(exc))
    run_id = uuid.UUID(reserved_run_id).hex if reserved_run_id else uuid.uuid4().hex
    branch_id = 'b' + run_id[:16]
    root_id = values['run_identity']
    output = values['output_dir']
    run_dir = os.path.join(output, 'runs', run_id)
    checkpoint_dir = os.path.join(output, 'checkpoints')
    lineage_path = os.path.join(output, lineage_check.LINEAGE_FILE)
    events = EventBuffer()

    view, origin = None, None
    if flow == 'resume':
        view, origin = load_parents(values, args, backend)
    binding_sha = entry_checkpoint.binding_config_sha256(values)

    entry_determinism.enable_strict_determinism(rt.torch)
    rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
    seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
    events(dict(seeded, kind='seeded'))
    apply_gpu_allocator_limit(rt, values, events)
    check_gpu_bus(rt, values, events)  # rev11

    cfg = resolve_model_config(rt, values)
    model = dataset = None
    rows = []
    if args.stop_after != 'trainer':  # T2 comes before the first data read of the test group
        model = rt.build_model(cfg)
        dataset, rows = build_data(rt, values, cfg, events)
    else:
        events(optimizer_construction_check(rt, rt.build_model(cfg), cfg))
    manifest = entry_samples.manifest_bytes(rows)
    manifest_sha = hashlib.sha256(manifest).hexdigest()
    events({'kind': 'dataset_built', 'manifest_sha256': manifest_sha, 'samples': len(rows)})
    binding = {'binding_config_sha256': binding_sha, 'manifest_sha256': manifest_sha,
               'source_sha256': hashlib.sha256(json.dumps(source_shas, sort_keys=True).encode()).hexdigest(), 'seed': values['seed']}

    short_flow = entry_config.is_short_test_flow(values, flow)
    sample_indices = load_segment_indices(values) if short_flow and args.stop_after != 'trainer' else None
    if sample_indices is not None and max(sample_indices) >= len(rows):
        raise Refused(EXIT_CONFIG, 'segment index beyond the dataset')
    records = entry_verification.load_records(values['verification_roots']) if flow == 'resume' else []
    generator = rt.torch.Generator()
    generator.manual_seed(values['seed'])
    loader = None
    if dataset is not None:
        tracking = entry_samples.IdentityTrackingDataset(dataset)
        loader = build_loader(rt, values, tracking, sample_indices, generator)

    # Every refusal so far left the disk untouched.  From here on a failure leaves a root that must be settled.
    limits = entry_budget.BudgetLimits.from_values(values)
    guard = entry_budget.BudgetGuard(limits, backend, os.path.join(output, 'runs', run_id, 'budget_log.jsonl'))
    files = entry_budget.ControlledFiles(output, guard)
    reservation = guard.open(files)
    state = {'guard': guard, 'reservation': reservation, 'settled': False, 'ctx': None, 'stop_start': stop_start}
    try:
        return _reserved_run(args, values, config_sha, flow, rt, cfg, model, loader, generator, files, guard, events, state, startup, launch, imports,
                             source_shas, binding, binding_sha, manifest, sample_indices, view, origin, records,
                             run_id, branch_id, root_id, output, run_dir, checkpoint_dir, lineage_path, limits)
    except BaseException as exc:
        settled = _settle_failure(backend, events, state, exc)
        if isinstance(exc, Exception):
            exc.settlement = settled
        raise


def save_binding_record(files, output, state, root_id, run_id):
    """First bytes of the run: <root>/reservation.json, created exclusively through the controlled path, inside the reservation, read back.
    The ledger takes no worker identity, so this file is the only place token, run and worker are tied together."""
    record = dict(state['reservation'], schema='cl94-reservation-binding-v1', run_identity=root_id, run_id=run_id)
    data = json.dumps(record, sort_keys=True).encode('utf-8')
    path = os.path.join(output, 'reservation.json')
    try:
        files.make_root()
        files.write_new(path, data)
        with open(path, 'rb') as handle:
            if handle.read() != data:
                raise OSError('binding record reads back differently')
    except (OSError, entry_budget.BudgetStop) as exc:
        state['settled'] = True  # not settled: nothing may hold or close this reservation on its own
        error = BindingNotSaved('binding record not saved (%s): %s' % (type(exc).__name__, exc))
        error.binding = record
        raise error


def _settle_failure(backend, events, state, exc):
    """Stop rows first, then hold; after the hold nothing more is written, and close_held waits for exit proof from outside."""
    if state['settled']:
        return None
    state['settled'] = True
    row = {'kind': 'run_failed', 'type': type(exc).__name__, 'message': str(exc)[:500]}
    ctx = state.get('ctx')
    if ctx is not None:  # rev10: what was really completed, so a prefix is never read as more
        row.update(completed_epochs=ctx.completed, last_complete_checkpoint=ctx.last_complete)
    try:
        events(row, budget='failure')
    except entry_budget.BudgetStop:
        pass  # the failure reserve is spent; the reason still reaches the ledger and stdout
    try:
        return backend.settle_failure('%s: %s' % (type(exc).__name__, exc))
    except entry_budget.BudgetStop as hold_error:
        return {'state': 'HOLD_REFUSED', 'message': str(hold_error)}


def _settle_stopped(guard, state, events, lineage_path, run_id, root_id, run_dir, where):
    events({'kind': 'run_end', 'stopped_after': where})
    settlement = guard.backend.settle_success(lineage_check.sha256_file(lineage_path))
    state['settled'] = True
    return {'status': 'stopped_after_' + where, 'run_id': run_id, 'root_id': root_id, 'run_dir': run_dir, 'lineage': lineage_path,
            'settlement': settlement, 'notice': 'a stopping point is no verified environment and no trained run'}


def _reserved_run(args, values, config_sha, flow, rt, cfg, model, loader, generator, files, guard, events, state, startup, launch, imports,
                  source_shas, binding, binding_sha, manifest, sample_indices, view, origin, records,
                  run_id, branch_id, root_id, output, run_dir, checkpoint_dir, lineage_path, limits):
    save_binding_record(files, output, state, root_id, run_id)
    files.makedirs(os.path.join(output, 'runs'))
    files.makedirs(run_dir)
    files.makedirs(checkpoint_dir)
    events.attach(files, os.path.join(run_dir, 'run_events.jsonl'))
    write_run_record(files, run_dir, args, config_sha, binding_sha, values, source_shas, launch, startup, imports, state['reservation'])
    files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), manifest)

    parent_rows = []
    if flow == 'resume':
        store = entry_verification.VerificationStore(os.path.join(output, 'verification_records.jsonl'), files,
                                                     [p['path'] for p in values['parent_roots']])
        check_state = entry_checkpoint.recovery_state_problems(
            lambda path: rt.torch.load(path, map_location='cpu', weights_only=False))
        verified = entry_checkpoint.verify_parent_chain(view, origin, binding, records, values['approved_verification_rule_version'], store, check_state)
        events(dict(verified, kind='parent_chain_verified'))
        parent_rows = [{k: v for k, v in r.items() if k not in ('_line', '_root_id')} for r in view['rows']]

    ctx = entry_checkpoint.PublishContext(rt.torch, rt.np, generator, lineage_path, checkpoint_dir, run_id, branch_id, guard,
                                          binding, origin, events, files, root_id)
    ctx.parent_rows = parent_rows
    state['ctx'] = ctx
    if parent_rows:
        first_reasons = lineage_check.registered_reasons(parent_rows)
        if first_reasons != values['preregistered_recovery_reasons']:
            raise Refused(EXIT_CONFIG, 'preregistered recovery reasons differ from the first run_start line')
    files.append_row(lineage_path, {
        'kind': 'run_start', 'schema': 'cl94-run-lineage-v2', 'run_id': run_id, 'root_id': root_id, 'branch_id': branch_id, 'mode': args.mode,
        'resume_origin': entry_checkpoint._origin_ref(origin), 'recovery_reasons': values['preregistered_recovery_reasons'],
        'binding_config_sha256': binding_sha, 'manifest_sha256': binding['manifest_sha256']})

    if args.stop_after == 'data':
        return _settle_stopped(guard, state, events, lineage_path, run_id, root_id, run_dir, 'data')
    short_flow = entry_config.is_short_test_flow(values, flow)
    max_epochs = values['segment']['max_epochs'] if short_flow else cfg.method.max_epochs
    formal = entry_config.is_formal_branch(values)
    if formal:
        if short_flow or max_epochs != entry_config.FIXED_MAX_EPOCHS:
            raise Refused(EXIT_CONFIG, 'the formal branch runs to %d epochs, found %r' % (entry_config.FIXED_MAX_EPOCHS, max_epochs))
        ctx.stop_watch = entry_stop.StopWatch(values['controlled_stop'], {'run_identity': root_id, 'run_id': run_id, 'branch_id': branch_id},
                                              events, max_epochs)
        events(dict(state['stop_start'], kind='controlled_stop_bound', run_identity=root_id, run_id=run_id, branch_id=branch_id,
                    note='read only at complete epoch boundaries; the entry never writes or removes it'))
    plugin = entry_checkpoint.build_checkpoint_io(rt.CheckpointIO, rt.torch, limits.save_hard_limit_bytes,
                                                  entry_checkpoint.recheck_callback(guard))
    initial_record = InitialStateRecord(limits, model) if flow == 'train' else None  # CL612: fresh train flow only
    recorder = build_recorder(rt, ctx, values, run_dir, files, initial_record)
    publisher = entry_checkpoint.build_publisher(rt.CheckpointBase, ctx)
    kwargs = build_trainer_kwargs(rt, values, [recorder, publisher], plugin, max_epochs, run_dir)
    kwargs['gradient_clip_val'] = cfg.method.grad_clip_norm
    events({'kind': 'trainer_kwargs', 'kwargs': {k: repr(v) for k, v in kwargs.items() if k not in ('callbacks', 'plugins')}})
    trainer = rt.pl.Trainer(**kwargs)
    resolved, problems = check_built_trainer(trainer, values, publisher)
    events(dict(resolved, kind='trainer_resolved', problems=problems))
    if problems:
        raise Refused(EXIT_CONFIG, 'trainer differs from the application: %s' % '; '.join(problems))
    entry_determinism.assert_strict(rt.torch)
    if args.stop_after == 'trainer':
        return _settle_stopped(guard, state, events, lineage_path, run_id, root_id, run_dir, 'trainer')
    if flow == 'segment':
        initial = os.path.join(run_dir, 'initial_model_state.pt')
        guard.before_save('initial_state', needed=limits.save_hard_limit_bytes)
        entry_budget.save_state_bounded(rt.torch, model.state_dict(), initial, limits.save_hard_limit_bytes,
                                        entry_checkpoint.recheck_callback(guard))
        guard.after_save(initial, 'initial_state', lineage_check.sha256_file(initial))
    if initial_record is not None:  # CL612: the model object as built, read right before fit; the first-pass record compares with it
        initial_record.build_point = build_point_digests(model)
    ckpt_path = origin['checkpoint_path'] if origin else None  # a fresh run passes None explicitly (1357 line 15)
    try:
        run_fit(trainer, model, loader, ckpt_path)
    finally:
        record_gpu_peak(rt, values, events)
    entry_determinism.assert_strict(rt.torch)
    if formal:
        return _formal_end(values, files, guard, state, events, ctx, lineage_path, run_id, branch_id, root_id, run_dir, max_epochs)
    events({'kind': 'run_end', 'completed_epochs': ctx.completed, 'saved_epochs': ctx.saved_epochs})
    # Last on purpose: nothing more is written after the commit, and COMMITTED is billing, not acceptance of anything inside.
    settlement = guard.backend.settle_success(lineage_check.sha256_file(lineage_path))
    state['settled'] = True
    return {'status': 'finished', 'run_id': run_id, 'branch_id': branch_id, 'root_id': root_id, 'run_dir': run_dir, 'lineage': lineage_path,
            'completed_epochs': ctx.completed, 'settlement': settlement, 'notice': 'finishing a run is not a verified environment'}


class EarlyReturn(RuntimeError):
    """rev10: the trainer came back before the target with no effective stop request.  Never settled as a success."""


def terminal_state(ctx, target, start_epoch):
    """finished, controlled_stopped, or the reason it is neither.  Every epoch from the start to the end must have its own complete checkpoint."""
    expected = list(range(start_epoch + 1, ctx.completed + 1))
    if ctx.saved_epochs != expected or (ctx.last_complete or {}).get('epoch') != (ctx.completed if expected else None):
        return None, 'saved epochs %r, last complete %r, completed %d' % (ctx.saved_epochs, ctx.last_complete, ctx.completed)
    accepted = ctx.stop_watch.accepted if ctx.stop_watch is not None else None
    if ctx.completed == target:
        return 'finished', None
    if accepted is not None and accepted['epoch'] == ctx.completed and ctx.completed < target:
        return 'controlled_stopped', None
    if accepted is not None:
        return None, 'an accepted stop at epoch %d, the trainer ended at %d' % (accepted['epoch'], ctx.completed)
    return None, 'the trainer returned at epoch %d of %d without an effective stop request' % (ctx.completed, target)


def _formal_end(values, files, guard, state, events, ctx, lineage_path, run_id, branch_id, root_id, run_dir, target):
    """Three terminal states.  Only finished and controlled_stopped settle; anything else raises into the failure path (14:23 point 3)."""
    start_epoch = ctx.origin['epoch'] if ctx.origin else 0
    state_name, why = terminal_state(ctx, target, start_epoch)
    if state_name is None:
        raise EarlyReturn(why)
    accepted = ctx.stop_watch.accepted if ctx.stop_watch is not None else None
    record = {'schema': 'cl99-run-end-record-v1', 'terminal_state': state_name, 'target_epochs': target, 'start_epoch': start_epoch,
              'completed_epochs': ctx.completed, 'saved_epochs': ctx.saved_epochs, 'last_complete_checkpoint': ctx.last_complete,
              'controlled_stop': accepted, 'run_id': run_id, 'branch_id': branch_id, 'run_identity': root_id,
              'notice': ('the target epoch was reached' if state_name == 'finished' else
                         'a planned early interruption at a complete epoch boundary: %d of %d epochs, not a finished run; the stop request grants no resume' % (ctx.completed, target)) +
                        '; COMMITTED is ledger billing, not training completion'}
    files.write_new(os.path.join(run_dir, 'run_end_record.json'), json.dumps(record, ensure_ascii=False, indent=1, sort_keys=True).encode('utf-8'))
    events({'kind': 'run_end', 'completed_epochs': ctx.completed, 'saved_epochs': ctx.saved_epochs, 'terminal_state': state_name})
    settlement = guard.backend.settle_success(lineage_check.sha256_file(lineage_path))
    state['settled'] = True
    return {'status': state_name, 'run_id': run_id, 'branch_id': branch_id, 'root_id': root_id, 'run_dir': run_dir, 'lineage': lineage_path,
            'target_epochs': target, 'completed_epochs': ctx.completed, 'last_complete_checkpoint': ctx.last_complete, 'controlled_stop': accepted,
            'settlement': settlement, 'notice': record['notice']}


def parse_args(argv):
    parser = argparse.ArgumentParser(description='CL v0.94 training entry (candidate)')
    parser.add_argument('--mode', required=True, choices=entry_config.MODES)
    parser.add_argument('--config', required=True)
    parser.add_argument('--config-sha256', required=True)
    parser.add_argument('--test-submode', choices=('train', 'resume', 'segment'))
    parser.add_argument('--resume-checkpoint')
    parser.add_argument('--resume-sha256')
    parser.add_argument('--resume-run-id')
    parser.add_argument('--resume-root-id')
    parser.add_argument('--stop-after', choices=('imports', 'trainer', 'data'))
    return parser.parse_args(argv)


def _with_settlement(payload, exc):
    settlement = getattr(exc, 'settlement', None)
    return dict(payload, settlement=settlement) if settlement else payload


def main(argv=None):
    args = parse_args(argv)
    code, payload = 1, {}
    try:
        flow = args.test_submode if args.mode == 'test' else args.mode
        if args.mode == 'test' and not flow:
            raise Refused(EXIT_CONFIG, 'test mode needs --test-submode')
        if args.mode != 'test' and args.test_submode:
            raise Refused(EXIT_CONFIG, '--test-submode is only for test mode')
        supplied = [args.resume_checkpoint, args.resume_sha256, args.resume_run_id, args.resume_root_id]
        if flow == 'resume' and not all(supplied):
            raise Refused(EXIT_RESUME, 'resume needs --resume-checkpoint, --resume-sha256, --resume-run-id and --resume-root-id')
        if flow != 'resume' and any(supplied):
            raise Refused(EXIT_CONFIG, 'resume arguments are only for resume')
        config_sha = sha256_file(args.config)
        if config_sha != args.config_sha256:
            raise Refused(EXIT_CONFIG, 'config SHA %s differs from --config-sha256' % config_sha)
        with open(args.config, encoding='utf-8') as handle:
            doc = json.load(handle)
        imports_only = args.mode == 'segment' and args.stop_after == 'imports'  # 18:11 point 3: only what T1 really uses; T2 onward stays on the full path
        if imports_only:
            values = entry_config.resolve_imports_only(doc)
        else:
            values = entry_config.resolve(doc, args.mode)
            entry_config.check_flow(values, flow, args.mode)
        if args.stop_after and flow != 'segment':
            raise Refused(EXIT_CONFIG, '--stop-after is only for the segment flow')
        # Launcher and environment come before every heavy import; run_inner holds the first one (13:20 point 4).
        launch = {'state': 'not_used: test mode without the launcher'}
        if args.mode != 'test' or STARTUP['launch_record_raw'] is not None:
            launch = entry_env.check_startup(STARTUP, config_sha, values['required_process_env'], args.mode)
        entry_determinism.check_required_env(values['required_process_env'])
        fixture = (doc.get('synthetic_test_values') or {}).get('fixture_budget') if args.mode == 'test' else None
        backend = None if imports_only else entry_budget.backend_for(args.mode, values, values['output_dir'], fixture)  # run_inner stops before it would use one
        payload = run_inner(args, values, config_sha, flow, backend, STARTUP, launch)
        code = EXIT_ENV_STOP if payload.get('not_continuable') else EXIT_CONTROLLED_STOP if payload.get('status') == 'controlled_stopped' else 0
    except entry_config.FormalRefused as exc:
        code, payload = EXIT_FORMAL, {'refused': exc.problems}
    except entry_config.ConfigRefused as exc:
        code, payload = EXIT_CONFIG, {'refused': exc.problems}
    except entry_env.LauncherMismatch as exc:
        code, payload = EXIT_LAUNCH, {'refused': exc.problems}
    except BindingNotSaved as exc:
        code, payload = EXIT_BINDING, {'stopped': str(exc), 'binding': exc.binding, 'settlement': 'none: the reservation is left open and unsettled'}
    except entry_budget.LedgerNotClosed as exc:
        code, payload = EXIT_FORMAL, {'refused': str(exc)}
    except Refused as exc:
        code, payload = exc.code, _with_settlement({'refused': str(exc)}, exc)
    except (entry_checkpoint.ResumeRefused, lineage_check.LineageError, entry_verification.VerificationRefused) as exc:
        code, payload = EXIT_RESUME, _with_settlement({'refused': str(exc)}, exc)
    except entry_determinism.DeterminismRefused as exc:
        code, payload = EXIT_DETERMINISM, _with_settlement({'refused': str(exc)}, exc)
    except entry_budget.BudgetStop as exc:
        code, payload = EXIT_BUDGET, _with_settlement({'stopped': str(exc)}, exc)
    except EarlyReturn as exc:
        code, payload = EXIT_EARLY_RETURN, _with_settlement({'failed': str(exc), 'notice': 'an early return without an effective stop request is a failure, not a finished run'}, exc)
    print(json.dumps(dict(payload, exit_code=code), ensure_ascii=False, sort_keys=True))
    return code


if __name__ == '__main__':
    sys.exit(main())
