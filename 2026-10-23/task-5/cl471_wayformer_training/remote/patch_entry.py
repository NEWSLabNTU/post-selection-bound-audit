"""CL471: derive the Wayformer formal entry from the 241 AutoBot formal entry (task_CL125_formal_s20261007, SHAs = payload
entry_code_sha256).  Every change is an exact string replacement that must match once; the list below is the difference register.
usage: python patch_entry.py ENTRY_DIR"""
import pathlib, sys

D = pathlib.Path(sys.argv[1])
LOG = []


def rep(fname, old, new, tag, count=1):
    p = D / fname
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != count:
        raise SystemExit('%s: %s matched %d times, expected %d' % (fname, tag, n, count))
    with open(p, 'w', encoding='utf-8', newline='\n') as h:  # keep LF, as on 241
        h.write(s.replace(old, new))
    LOG.append((fname, tag))


# ---------------- W1 model identity: wayformer route (train_entry.py) ----------------
rep('train_entry.py', '"""CL v0.94 AutoBot training entry: implementation candidate, DRAFT_NOT_FROZEN, not production-ready.',
    '"""CL471 Wayformer training entry, derived from the 241 AutoBot formal entry (CL v0.94 rev11, train_entry.py a93c6010...).\n'
    'Differences from the AutoBot entry are listed in CL471 ENTRY_DIFFERENCES.md; model identity, data roots, seeds and the\n'
    'RULINGS_2026-11-21_2026 settings (32-true, matmul medium, deterministic False, benchmark True, batch 128, workers 8, pin_memory) only.\n\n'
    'Original header: CL v0.94 AutoBot training entry: implementation candidate, DRAFT_NOT_FROZEN, not production-ready.', 'W0 header')
rep('train_entry.py', "AUTOBOT_MODEL_NAME = 'autobot'", "WAYFORMER_MODEL_NAME = 'wayformer'", 'W1 model name constant')
rep('train_entry.py', """AUTOBOT_CHAIN_FILES = ('unitraj/datasets/autobot_dataset.py', 'unitraj/datasets/base_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/datasets/types.py',
                       'unitraj/models/autobot/autobot.py', 'unitraj/models/base_model/base_model.py', 'unitraj/utils/visualization.py')""",
    """WAYFORMER_CHAIN_FILES = ('unitraj/datasets/wayformer_dataset.py', 'unitraj/datasets/base_dataset.py', 'unitraj/datasets/common_utils.py', 'unitraj/datasets/types.py',
                         'unitraj/models/wayformer/wayformer.py', 'unitraj/models/wayformer/wayformer_utils.py', 'unitraj/models/base_model/base_model.py',
                         'unitraj/utils/visualization.py')""", 'W1 chain files')
rep('train_entry.py', """def only_autobot(config):
    name = config.method.model_name
    if name != AUTOBOT_MODEL_NAME:
        raise Refused(EXIT_CONFIG, 'the fixed route only takes model_name %s, found %r' % (AUTOBOT_MODEL_NAME, name))""",
    """def only_wayformer(config):
    name = config.method.model_name
    if name != WAYFORMER_MODEL_NAME:
        raise Refused(EXIT_CONFIG, 'the fixed route only takes model_name %s, found %r' % (WAYFORMER_MODEL_NAME, name))""", 'W1 only_wayformer')
rep('train_entry.py', "    for rel in AUTOBOT_CHAIN_FILES:", "    for rel in WAYFORMER_CHAIN_FILES:", 'W1 chain loop')
rep('train_entry.py', """def load_autobot_route(values):
    \"\"\"The one way this entry reaches UniTraj, for T1, the later tests and real training alike.  Same dispatch and arguments as the autobot branch of upstream build_dataset and build_model; that is all""",
    """def load_wayformer_route(values):
    \"\"\"The one way this entry reaches UniTraj, for T1, the later tests and real training alike.  Same dispatch and arguments as the wayformer branch of upstream build_dataset and build_model; that is all""", 'W1 route name')
rep('train_entry.py', """    dataset_class = importlib.import_module('unitraj.datasets.autobot_dataset').AutoBotDataset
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
              'scope': 'dispatch and constructor arguments match the upstream autobot branch; numerics, forward and training are not shown here'}""",
    """    dataset_class = importlib.import_module('unitraj.datasets.wayformer_dataset').WayformerDataset
    wayformer_module = importlib.import_module('unitraj.models.wayformer.wayformer')
    model_class = wayformer_module.Wayformer
    loaded = check_route_modules(root, bound)
    # Wayformer's configure_optimizers builds AdamW + OneCycleLR (no verbose keyword): only adapter none is accepted.
    if values.get('multistep_lr_adapter', entry_lr_adapter.ADAPTER_NONE) != entry_lr_adapter.ADAPTER_NONE:
        raise Refused(EXIT_CONFIG, 'the wayformer route takes multistep_lr_adapter none only')
    lr_adapter = {'mode': entry_lr_adapter.ADAPTER_NONE, 'replaced': False}

    def build_dataset(config, val=False):
        only_wayformer(config)
        return dataset_class(config=config, is_validation=val)

    def build_model(config):
        only_wayformer(config)
        return model_class(config=config)

    record = {'model_name': WAYFORMER_MODEL_NAME, 'bypassed_init': bypassed, 'chain': chain, 'loaded': loaded, 'lr_adapter': lr_adapter,
              'scope': 'dispatch and constructor arguments match the upstream wayformer branch; numerics, forward and training are not shown here'}""", 'W1 route body')
rep('train_entry.py', "    rt.route_record, rt.build_dataset, rt.build_model = load_autobot_route(values)",
    "    rt.route_record, rt.build_dataset, rt.build_model = load_wayformer_route(values)", 'W1 route call')
rep('train_entry.py', "    imports['autobot_route'] = rt.route_record", "    imports['wayformer_route'] = rt.route_record", 'W1 import report key')
rep('train_entry.py', """    if cfg.method.model_name != 'autobot':
        raise Refused(EXIT_CONFIG, 'this entry only trains autobot, found %r' % cfg.method.model_name)""",
    """    if cfg.method.model_name != WAYFORMER_MODEL_NAME:
        raise Refused(EXIT_CONFIG, 'this entry only trains wayformer, found %r' % cfg.method.model_name)""", 'W1 resolved model name')

# ---------------- W2 optimizer construction check (stop-after trainer only): Wayformer's native AdamW + OneCycleLR ----------------
rep('train_entry.py', "UPSTREAM_ADAM_EPS, UPSTREAM_SCHEDULER_GAMMA = 0.0001, 0.5  # autobot.py lines 387-388",
    "UPSTREAM_ADAMW_EPS = 0.0001  # wayformer.py configure_optimizers\nUPSTREAM_ONECYCLE = {'max_lr': 0.0002, 'total_steps': 150, 'pct_start': 0.02, 'div_factor': 100.0, 'final_div_factor': 10}",
    'W2 constants')
rep('train_entry.py', """    groups = optimizer.param_groups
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
    if scheduler.last_epoch != 0 or len(optimizer.state):""",
    """    groups = optimizer.param_groups
    record = {'kind': 'optimizer_construction_check', 'optimizer_type': _class_name(optimizer), 'scheduler_type': _class_name(scheduler),
              'scheduler_bound_to_optimizer': scheduler.optimizer is optimizer, 'param_groups': len(groups),
              'optimizer_settings': {k: repr(v) for g in groups[:1] for k, v in sorted(g.items()) if k != 'params'}, 'lr_hex': [float(g['lr']).hex() for g in groups],
              'total_steps': getattr(scheduler, 'total_steps', None), 'last_epoch': scheduler.last_epoch,
              'max_lrs_hex': [float(g.get('max_lr', float('nan'))).hex() for g in groups],
              'initial_lrs_hex': [float(g.get('initial_lr', float('nan'))).hex() for g in groups],
              'min_lrs_hex': [float(g.get('min_lr', float('nan'))).hex() for g in groups], 'optimizer_state_entries': len(optimizer.state),
              'not_called': ['optimizer.step', 'scheduler.step', 'forward', 'backward']}
    problems = []
    if type(optimizer) is not rt.torch.optim.AdamW:
        problems.append('optimizer is %s' % record['optimizer_type'])
    if type(scheduler) is not rt.torch.optim.lr_scheduler.OneCycleLR:
        problems.append('scheduler is %s' % record['scheduler_type'])
    if not record['scheduler_bound_to_optimizer']:
        problems.append('the scheduler is tied to another optimizer')
    if len(groups) != 1 or [id(p) for p in groups[0]['params']] != [id(p) for p in model.parameters()]:
        problems.append('the optimizer does not hold exactly the model parameters')
    elif groups[0].get('eps') != UPSTREAM_ADAMW_EPS:
        problems.append('optimizer eps %r' % (groups[0].get('eps'),))
    else:
        c = UPSTREAM_ONECYCLE
        if (groups[0].get('max_lr') != c['max_lr'] or groups[0].get('initial_lr') != c['max_lr'] / c['div_factor']
                or groups[0].get('min_lr') != c['max_lr'] / c['div_factor'] / c['final_div_factor'] or getattr(scheduler, 'total_steps', None) != c['total_steps']):
            problems.append('OneCycleLR max_lr %r initial_lr %r min_lr %r total_steps %r' % (groups[0].get('max_lr'), groups[0].get('initial_lr'), groups[0].get('min_lr'), getattr(scheduler, 'total_steps', None)))
        if c['total_steps'] != entry_config.FIXED_MAX_EPOCHS:
            problems.append('OneCycleLR total_steps %r is not the fixed %d epochs' % (c['total_steps'], entry_config.FIXED_MAX_EPOCHS))
    if scheduler.last_epoch != 0 or len(optimizer.state):""", 'W2 check body')

# ---------------- W3 ruling settings: determinism mode, benchmark, pin_memory ----------------
rep('train_entry.py', """    return rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'],
                         shuffle=values['train_shuffle'], drop_last=values['drop_last'], collate_fn=tracking.collate,
                         generator=generator, persistent_workers=False)""",
    """    return rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'],
                         shuffle=values['train_shuffle'], drop_last=values['drop_last'], collate_fn=tracking.collate,
                         generator=generator, persistent_workers=False, pin_memory=values['pin_memory'])  # CL471: pin_memory per ruling""", 'W3 pin_memory')
rep('train_entry.py', "            'strategy': values['strategy'], 'precision': values['precision'], 'deterministic': True, 'benchmark': False,",
    "            'strategy': values['strategy'], 'precision': values['precision'], 'deterministic': values['deterministic'], 'benchmark': values['benchmark'],",
    'W3 trainer deterministic/benchmark')
rep('train_entry.py', "            entry_determinism.assert_strict(rt.torch)\n            rank = getattr(trainer, 'global_rank', 0)",
    "            entry_determinism.assert_mode(rt.torch, values['deterministic'], values['benchmark'])\n            rank = getattr(trainer, 'global_rank', 0)", 'W3 recorder assert')
rep('train_entry.py', "    entry_determinism.enable_strict_determinism(rt.torch)\n    rt.torch.set_float32_matmul_precision",
    "    entry_determinism.apply_mode(rt.torch, values['deterministic'], values['benchmark'])\n    rt.torch.set_float32_matmul_precision", 'W3 apply mode')
rep('train_entry.py', "    entry_determinism.assert_strict(rt.torch)\n    if args.stop_after == 'trainer':",
    "    entry_determinism.assert_mode(rt.torch, values['deterministic'], values['benchmark'])\n    if args.stop_after == 'trainer':", 'W3 assert after trainer')
rep('train_entry.py', "        record_gpu_peak(rt, values, events)\n    entry_determinism.assert_strict(rt.torch)",
    "        record_gpu_peak(rt, values, events)\n    entry_determinism.assert_mode(rt.torch, values['deterministic'], values['benchmark'])", 'W3 assert after fit')

# ---------------- W4 gate runs only (segment flow): optional step cap and one final checkpoint ----------------
rep('train_entry.py', "    kwargs = build_trainer_kwargs(rt, values, [recorder, publisher], plugin, max_epochs, run_dir)\n",
    "    kwargs = build_trainer_kwargs(rt, values, [recorder, publisher], plugin, max_epochs, run_dir)\n"
    "    if short_flow and isinstance(values.get('segment'), dict) and values['segment'].get('max_steps'):  # CL471 gate runs only\n"
    "        kwargs['max_steps'] = values['segment']['max_steps']\n", 'W4 max_steps')
rep('train_entry.py', """    try:
        run_fit(trainer, model, loader, ckpt_path)
    finally:
        record_gpu_peak(rt, values, events)""",
    """    try:
        run_fit(trainer, model, loader, ckpt_path)
    finally:
        record_gpu_peak(rt, values, events)
    final_name = values['segment'].get('final_checkpoint_name') if short_flow and isinstance(values.get('segment'), dict) else None
    if final_name:  # CL471 gate runs only: the state at the step cap, saved by the trainer like the CL465 pilot's trainer.save_checkpoint
        final = os.path.join(run_dir, final_name)
        guard.before_save('final_state', needed=limits.save_hard_limit_bytes)
        trainer.save_checkpoint(final)
        guard.after_save(final, 'final_state', lineage_check.sha256_file(final))
        events({'kind': 'final_checkpoint', 'path': final, 'sha256': lineage_check.sha256_file(final), 'global_step': trainer.global_step})""", 'W4 final checkpoint')

# ---------------- entry_determinism: the mode functions ----------------
rep('entry_determinism.py', "def numpy_state_sha(np):",
    '''def apply_mode(torch, strict, benchmark):
    """CL471 (RULINGS_2026-11-21_2026): strict True is the AutoBot entry's enable_strict_determinism; strict False switches it off and
    sets cudnn.benchmark as given.  Either way the flags are read back."""
    if strict:
        enable_strict_determinism(torch)
        if benchmark:
            raise DeterminismRefused('benchmark must be false with strict determinism')
        return
    torch.use_deterministic_algorithms(False)
    torch.backends.cudnn.deterministic = False
    torch.backends.cudnn.benchmark = bool(benchmark)
    assert_mode(torch, strict, benchmark)


def assert_mode(torch, strict, benchmark):
    if strict:
        assert_strict(torch)
        return
    if torch.are_deterministic_algorithms_enabled():
        raise DeterminismRefused('deterministic algorithms are on, the ruling says off')
    if torch.backends.cudnn.benchmark != bool(benchmark):
        raise DeterminismRefused('cudnn.benchmark is %r, the ruling says %r' % (torch.backends.cudnn.benchmark, bool(benchmark)))


def numpy_state_sha(np):''', 'D1 apply_mode/assert_mode')

# ---------------- entry_config: 150 epochs, stage, seeds, new fields, segment keys ----------------
rep('entry_config.py', "FIXED_MAX_EPOCHS = 100", "FIXED_MAX_EPOCHS = 150  # CL471: Wayformer plan v1.0 line 319 (150 epochs, native OneCycleLR epochs=150)", 'C1 150 epochs')
rep('entry_config.py', "STAGE_NAME = 'autobot_training'  # 13:38 point 1", "STAGE_NAME = 'wayformer_training'  # CL471 (was autobot_training)", 'C2 stage name')
rep('entry_config.py', "LOCKED_SEEDS = (20261006, 20261007, 20261008)",
    "LOCKED_SEEDS = (20261006, 20261007, 20261008)\nGATE_SEEDS = (1, 2)  # CL471: gate runs only, server_test phase only (never formal)", 'C3 gate seeds')
rep('entry_config.py', """def _check_seed(v):
    return None if v in LOCKED_SEEDS and type(v) is int else 'seed must be one of %s' % (LOCKED_SEEDS,)""",
    """def _check_seed(v):
    return None if v in LOCKED_SEEDS + GATE_SEEDS and type(v) is int else 'seed must be one of %s (gate seeds %s in server_test only)' % (LOCKED_SEEDS, GATE_SEEDS)""", 'C3 seed validator')
rep('entry_config.py', """def check_seed(values):
    seed, evidence = values.get('seed'), values.get('first_seed_lineage_sha256')
    if seed == FIRST_SEED and evidence is not None:
        return ['first_seed_lineage_sha256 must be null for the first seed']
    if seed in LOCKED_SEEDS and seed != FIRST_SEED and evidence is None:
        return ['seed %s needs first_seed_lineage_sha256: 20261006 goes first (1859 line 45)' % seed]
    return []""",
    """def check_seed(values):
    \"\"\"CL471: RULINGS_2026-11-21_2026 starts 20261006 and 20261007 together, so a follow-up seed no longer needs the first seed's lineage
    (the field stays and may name it when it exists).  Gate seeds only in server_test.\"\"\"
    seed, evidence = values.get('seed'), values.get('first_seed_lineage_sha256')
    if seed == FIRST_SEED and evidence is not None:
        return ['first_seed_lineage_sha256 must be null for the first seed']
    if seed in GATE_SEEDS and values.get('run_phase') != 'server_test':
        return ['gate seed %s is for server_test runs only' % seed]
    return []""", 'C3 check_seed')
rep('entry_config.py', """def _check_segment(v):
    need = {'max_epochs', 'sample_indices_file', 'compare_checkpoint_epochs'}
    if not isinstance(v, dict) or set(v) != need:
        return 'needs exactly %s' % sorted(need)""",
    """def _check_segment(v):
    need = {'max_epochs', 'sample_indices_file', 'compare_checkpoint_epochs'}
    optional = {'max_steps', 'final_checkpoint_name'}  # CL471 gate runs
    if not isinstance(v, dict) or not need <= set(v) or set(v) - need - optional:
        return 'needs exactly %s (optional %s)' % (sorted(need), sorted(optional))
    if 'max_steps' in v and not _pos_int(v['max_steps']):
        return 'max_steps must be a positive int'
    if 'final_checkpoint_name' in v and not (isinstance(v['final_checkpoint_name'], str) and v['final_checkpoint_name'].endswith('.ckpt') and '/' not in v['final_checkpoint_name']):
        return 'final_checkpoint_name must be a plain *.ckpt file name'""", 'C4 segment keys')
rep('entry_config.py', """    'gpu_bus_id': (PENDING,""", """    # CL471 (RULINGS_2026-11-21_2026): three settings written explicitly
    'deterministic': (PENDING, 'CL471 裁定：deterministic=False（AutoBot 入口为严格确定性）', 'entry_determinism.apply_mode；train_entry.build_trainer_kwargs', [], _bool, ALL),
    'benchmark': (PENDING, 'CL471 裁定：benchmark=True（AutoBot 入口为 False）', 'entry_determinism.apply_mode；train_entry.build_trainer_kwargs', [], _bool, ALL),
    'pin_memory': (PENDING, 'CL471：按第三节第 2 项的 300 步检查决定', 'train_entry.build_loader', [], _bool, ALL),
    'gpu_bus_id': (PENDING,""", 'C5 new fields')
rep('entry_config.py', "             'data_order_seed', 'h5_path_map', 'local_budget', 'gpu_bus_id')  # rev11: the last four",
    "             'data_order_seed', 'h5_path_map', 'local_budget', 'gpu_bus_id', 'deterministic', 'benchmark', 'pin_memory')  # rev11: four; CL471: three", 'C5 stage list')

# ---------------- lineage / ledger stage ----------------
rep('lineage_check.py', "REQUIRED_EPOCHS = 100", "REQUIRED_EPOCHS = 150  # CL471", 'L1 150 epochs')
rep('entry_ledger.py', "STAGE_NAME = 'autobot_training'", "STAGE_NAME = 'wayformer_training'  # CL471", 'L2 stage name')

for f, t in LOG:
    print('%-22s %s' % (f, t))
print('applied', len(LOG))
