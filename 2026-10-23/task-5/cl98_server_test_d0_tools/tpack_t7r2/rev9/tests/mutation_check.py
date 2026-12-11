#!/usr/bin/env python3
"""CL94 version.  Do the tests bite?  Apply one deliberate fault at a time to a throwaway copy of the code and run the tests that should
catch it.  A fault no test catches is reported as SURVIVED.  The working files are never changed.

run: python -B tests/mutation_check.py WORKDIR OUT.json [LABEL|LABEL]"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.dirname(HERE)
MUTATIONS = [
    ('lineage: crossing to resume_origin too early (skips intermediate epochs)', 'lineage_check.py',
     "ref = node['prev_same_branch'] if node['prev_same_branch'] is not None else node['resume_origin']",
     "ref = node['resume_origin'] if node['resume_origin'] is not None else node['prev_same_branch']", 'test_lineage'),
    ('lineage: final check accepts an incomplete chain', 'lineage_check.py', "    if missing:\n        problems.append('chain incomplete", "    if False:\n        problems.append('chain incomplete", 'test_lineage'),
    ('lineage: leaf change needs no registered reason', 'lineage_check.py', "if row.get('basis') != 'recovery' or row.get('reason_code') not in reasons:", "if False:", 'test_lineage'),
    ('lineage: junction epoch not checked', 'lineage_check.py', "if epoch != source['epoch'] + 1:", "if False:", 'test_lineage'),
    ('budget: peak counts one copy', 'entry_budget.py', "return 2 * self.limits.save_hard_limit_bytes", "return self.limits.save_hard_limit_bytes", 'test_samples_config_budget'),
    ('budget: global floor ignored', 'entry_budget.py', "if projected < FOUR_TB_FLOOR:", "if False:", 'test_samples_config_budget'),
    ('budget: writer does not enforce the limit', 'entry_budget.py', "if self.written + size > self.limit:", "if False:", 'test_samples_config_budget'),
    ('config: pending allowed in formal modes', 'entry_config.py', "problems.append('field still pending a decision: %s (%s)' % (name, spec[1]))\n                continue", "continue", 'test_samples_config_budget'),
    ('config: synthetic values accepted in formal modes', 'entry_config.py', "elif fixture is not None or synthetic is not None:", "elif False:", 'test_samples_config_budget'),
    ('env: whole environment exported', 'entry_determinism.py', "    for name in ENV_WHITELIST:\n        out[name] =", "    for name in list(ENV_WHITELIST) + list(environ):\n        out[name] =", 'test_samples_config_budget'),
    ('determinism: warn_only accepted', 'entry_determinism.py', "if torch.is_deterministic_algorithms_warn_only_enabled():", "if False:", 'test_flow_standin'),
    ('samples: membership compares totals only', 'entry_samples.py', "        if missing:\n            problems.append('%s: %d missing", "        if False:\n            problems.append('%s: %d missing", 'test_samples_config_budget'),
    ('samples: duplicates tolerated', 'entry_samples.py', "repeated = [k for k, n in actual.items() if n > 1]", "repeated = []", 'test_samples_config_budget'),
    ('samples: padding omitted from the distributed rule', 'entry_samples.py', "            padded.extend(order[:total - len(padded)])", "            break", 'test_samples_config_budget'),
    ('checkpoint: loader generator not restored on resume', 'entry_checkpoint.py', "ctx.generator.set_state(rng['loader_generator'])", "pass", 'test_flow_standin'),
    ('checkpoint: global RNG not restored on resume', 'entry_checkpoint.py', "restore_global_rng(ctx.pending_rng, ctx.torch, ctx.np, _cuda_device(pl_module))", "pass", 'test_flow_standin'),
    ('checkpoint: published file not read back', 'entry_checkpoint.py', "if lineage_check.sha256_file(final) != digest:", "if False:", 'test_budget_writes'),
    ('checkpoint: scheduler misalignment ignored', 'entry_checkpoint.py', "if config.scheduler.last_epoch != ctx.completed:", "if False:", 'test_flow_standin'),
    ('checkpoint: resume binding not checked', 'entry_checkpoint.py', "verify_resume_binding(checkpoint.get('cl89_meta'), ctx.binding)", "pass", 'test_flow_standin.ResumeTests.test_load_hook_checks_binding_on_its_own'),
    ('checkpoint: unregistered file accepted for resume', 'entry_checkpoint.py', "raise ResumeRefused('checkpoint %s is not registered in RUN_LINEAGE of root %s' % (sha256, root_id))", "return {'checkpoint_path': checkpoint_path, 'checkpoint_sha256': sha256, 'epoch': 1, 'branch_id': 'x', 'run_id': run_id, 'root_id': root_id}", 'test_flow_standin test_cross_root'),
    ('entry: validation dataset also built', 'train_entry.py', "dataset = rt.build_dataset(cfg, val=False)", "dataset = rt.build_dataset(cfg, val=False); rt.build_dataset(cfg, val=True)", 'test_flow_standin test_static_checks'),
    ('entry: tail batch not recorded', 'train_entry.py', "if len(indices) < per_device_batch(values):", "if False:", 'test_flow_standin'),
    ('entry: exposure also counts batches that never entered a step', 'tests/standins/pytorch_lightning/__init__.py', "                self._hook('on_train_batch_start', batch, batch_idx)\n", "                self._hook('on_train_batch_start', batch, batch_idx)\n                [self._hook('on_train_batch_start', b, batch_idx) for b in it.buffer]\n", 'test_flow_standin'),
    ('entry: sanity steps left at default', 'train_entry.py', "'num_sanity_val_steps': values['num_sanity_val_steps'], ", "", 'test_flow_standin'),
    ('entry: read layout not checked', 'train_entry.py', "    check_read_layout(values)\n", "", 'test_flow_standin'),
    ('entry: shuffle trace not verified', 'train_entry.py', "    problems = entry_determinism.verify_shuffle_trace(trace.calls, expected)", "    problems = []", 'test_flow_standin'),
    ('compare: tensor bits ignored', 'compare_runs.py', "if sa[:2] == sb[:2] and sa[2] != sb[2]:", "if False:", 'test_compare'),
    ('compare: unknown type skipped', 'compare_runs.py', "out.append({'path': path, 'what': 'unsupported type, not skipped', 'type': type(a).__name__})", "pass", 'test_compare'),
    ('compare: float compared by value', 'compare_runs.py', "if struct.pack('<d', a) != struct.pack('<d', b):", "if a != b:", 'test_compare'),
    ('landlock: common parent allowed', 'landlock_shell_candidate.py', "if _is_at_or_under(root, path):", "if False:", 'test_landlock_candidate'),
    # CL94 section 4.1
    ('4.1 completion line written before the post-save check', 'entry_checkpoint.py', "                after = ctx.guard.after_save(final, epoch, digest)\n", "                after = {'logical_bytes': 0, 'allocated_bytes': 0}\n", 'test_budget_writes'),
    ('4.1 post-completion check dropped', 'entry_checkpoint.py', "                ctx.guard.post_complete(epoch, digest)\n", "", 'test_budget_writes test_cross_root'),
    ('4.1 candidate takes a completion line without evidence', 'lineage_check.py', "    if stage == 'final':\n        problems.extend(candidate_problems(chain, budget_rows, verification))\n", "", 'test_budget_writes test_cross_root'),
    ('4.1 budget evidence ignored on one event', 'lineage_check.py', "if len(matching) != 1 or matching[0].get('passed') is not True:", "if False:", 'test_budget_writes'),
    ('4.1 resume ignores publication evidence', 'entry_checkpoint.py', "    problems.extend(lineage_check.publication_problems(row, view['budget_rows']))\n", "", 'test_budget_writes'),
    ('4.1 run record written before the reservation', 'train_entry.py', "    reservation = guard.open(files)\n", "    os.makedirs(os.path.dirname(guard.log_path)); reservation = guard.open(files)\n", 'test_budget_writes'),
    ('4.1 initial state saved without pre-save gate', 'train_entry.py', "        guard.before_save('initial_state', needed=limits.save_hard_limit_bytes)\n", "", 'test_budget_writes'),
    ('4.1 initial state saved without mid-write recheck', 'train_entry.py', "entry_budget.save_state_bounded(rt.torch, model.state_dict(), initial, limits.save_hard_limit_bytes,\n                                        entry_checkpoint.recheck_callback(guard))", "entry_budget.save_state_bounded(rt.torch, model.state_dict(), initial, limits.save_hard_limit_bytes, None)", 'test_budget_writes'),
    ('4.1 small writes not charged', 'entry_budget.py', "        self._charge(len(data) + extra, budget)\n", "", 'test_budget_writes'),
    ('4.1 sub-reserve limit not enforced', 'entry_budget.py', "            if left + self._ready[budget] < size:\n", "            if False:\n", 'test_budget_writes test_cross_root'),
    ('4.1 write outside the root allowed', 'entry_budget.py', "            raise BudgetStop('write outside the reserved root refused: %s' % path)\n", "            pass\n", 'test_budget_writes'),
    ('4.1 granted space not held back', 'entry_budget.py', "+ max(limits.verification_reserve_bytes - self.spent['verification'], 0) + granted_not_written)", "+ max(limits.verification_reserve_bytes - self.spent['verification'], 0))", 'test_budget_writes'),
    ('4.1 existing root reused', 'train_entry.py', "    if os.path.lexists(output):\n        raise Refused(EXIT_BUDGET, 'output root already exists, a run never writes into an existing root: %s' % output)\n", "", 'test_budget_writes'),
    # CL94 P1 ledger side
    ('P1 stage cap not checked', 'entry_ledger.py', "    if stage.get('cap_bytes') != cap_bytes:\n", "    if False:\n", 'test_ledger_contract'),
    ('P1 undeployed stage passes', 'entry_ledger.py', "    if stage is None:\n", "    if False:\n", 'test_ledger_contract'),
    ('P1 shared cap ignores approved runs not started', 'entry_ledger.py', "    total = stage['committed_bytes'] + stage['reserved_bytes'] + stage.get('fixed_overhead_bytes', 0) + not_started\n", "    total = stage['committed_bytes'] + stage['reserved_bytes'] + stage.get('fixed_overhead_bytes', 0)\n", 'test_ledger_contract'),
    ('P1 shared cap ignores billing', 'entry_ledger.py', "    total = stage['committed_bytes'] + stage['reserved_bytes'] + stage.get('fixed_overhead_bytes', 0) + not_started\n", "    total = stage['reserved_bytes'] + not_started\n", 'test_ledger_contract'),
    ('P1 parent state not checked', 'entry_ledger.py', "    if len(states) != 1 or states[0] not in TERMINAL_STATES:\n", "    if False:\n", 'test_ledger_contract'),
    ('P1 application row not compared', 'entry_ledger.py', "    check_application_row(application, values)\n", "", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('P1 tree measure omits directories', 'entry_budget.py', "        total += _allocated(base)\n", "", 'test_ledger_contract.BoundLedgerSemanticsTests.test_tree_measure_counts_directories_on_any_platform'),
    # CL94 section 4.2 and 4.3
    ('4.2 origin root identity not compared', 'lineage_check.py', "    if keys is ORIGIN_KEYS and (target['run_id'] != ref['run_id'] or target['root_id'] != ref['root_id']):\n", "    if False:\n", 'test_cross_root'),
    ('4.2 parent chain not verified', 'train_entry.py', "        verified = entry_checkpoint.verify_parent_chain(view, origin, binding, records, values['approved_verification_rule_version'], store, check_state)\n", "        verified = {}\n", 'test_cross_root'),
    ('4.2 file SHA not checked for ancestors', 'entry_checkpoint.py', "    elif lineage_check.sha256_file(path) != row['checkpoint_sha256']:\n", "    elif False:\n", 'test_cross_root'),
    ('4.2 lineage SHA of a bound root not checked', 'lineage_check.py', "        if not os.path.exists(path) or sha256_file(path) != binding['lineage_sha256']:\n", "        if not os.path.exists(path):\n", 'test_cross_root'),
    ('4.2 overlap with a parent root allowed', 'train_entry.py', "                raise Refused(EXIT_RESUME, 'output root overlaps parent root %s' % parent['root_id'])\n", "                pass\n", 'test_cross_root'),
    ('4.3 fork not blocked', 'entry_verification.py', "    if len(ends) != 1:\n", "    if not ends:\n", 'test_cross_root'),
    ('4.3 fork reference not reported', 'entry_verification.py', "        if len(sources) > 1:\n", "        if False:\n", 'test_cross_root'),
    ('4.3 revocation counted as pass', 'entry_verification.py', "    if end['kind'] == 'revocation':\n        out['state'] = 'revoked'\n    elif end['rule_version'] != approved_rule_version:", "    if end['rule_version'] != approved_rule_version:", 'test_cross_root'),
    ('4.3 old rule version carried over', 'entry_verification.py', "    elif end['rule_version'] != approved_rule_version:\n        out['state'] = 'rule_version_differs'\n", "", 'test_cross_root'),
    ('4.3 cross-object reference allowed', 'entry_verification.py', "            if ref[key] != record[key] or target[key] != record[key]:\n", "            if False:\n", 'test_cross_root'),
    ('4.3 reference content SHA not compared', 'entry_verification.py', "        if ref['content_sha256'] != content_sha256(target):\n", "        if False:\n", 'test_cross_root'),
    ('4.3 cycle not detected', 'entry_verification.py', "            if rid in seen:\n                problems.append('circular reference through record %s' % rid)\n                break\n", "            if rid in seen:\n                break\n", 'test_cross_root'),
    ('4.3 record written into an old root', 'entry_verification.py', "                raise VerificationRefused('a verification record may not be written into an old root: %s' % path)\n", "                pass\n", 'test_cross_root'),
    ('4.3 record written with no budget', 'entry_verification.py', "        if files is None:\n", "        if False:\n", 'test_cross_root'),
    ('4.3 verification path ignores existing records', 'entry_checkpoint.py', "            if not existing['usable']:\n", "            if False:\n", 'test_cross_root'),
    ('4.3 chain final check skips verification', 'lineage_check.py', "        if not result['usable']:\n", "        if False:\n", 'test_cross_root'),
    # CL94 sections 4.4-4.10
    ('4.4 milestone compare skips scheduler state', 'compare_runs.py', "        for key in ('lr_hex', 'scheduler_states'):\n", "        for key in ('lr_hex',):\n", 'test_launcher_spec.MilestoneCompareTests'),
    ('4.4 step log loses scheduler state', 'train_entry.py', "'scheduler_states': scheduler_states(trainer), ", "", 'test_launcher_spec.MilestoneCompareTests'),
    ('4.5 unexpected checkpoint callback tolerated', 'train_entry.py', "    if list(getattr(trainer, 'checkpoint_callbacks', [])) != [publisher]:\n", "    if False:\n", 'test_launcher_spec.SegmentSpecTests'),
    ('4.6 bytes on disk not hashed', 'entry_samples.py', "        elif sha256_file(expected) != frozen.get('artifact_sha256'):\n", "        elif False:\n", 'test_launcher_spec.ReadBindingTests'),
    ('4.6 acceptance state not checked', 'entry_samples.py', "        if acceptance.get('state') not in ACCEPTED_ROOT_STATES:\n", "        if False:\n", 'test_launcher_spec.ReadBindingTests'),
    ('4.6 read binding not called', 'train_entry.py', "    problems = entry_samples.check_read_binding(dataset, values['train_roots'], frozen_roots, sha256_file)\n", "    problems = []\n", 'test_launcher_spec.ReadBindingTests'),
    ('4.8 launcher absence tolerated', 'entry_env.py', "        raise LauncherMismatch(['the launcher did not run: %s is unset' % RECORD_VARIABLE])\n", "        return {}\n", 'test_launcher_spec.StartupCheckTests'),
    ('4.8 variable change tolerated', 'entry_env.py', "        if seen.get('value') != value:\n", "        if False:\n", 'test_launcher_spec.StartupCheckTests'),
    ('4.8 -S tolerated', 'entry_env.py', "    for name in ('no_site', 'isolated', 'ignore_environment'):\n", "    for name in ():\n", 'test_launcher_spec.StartupCheckTests'),
    ('4.8 extra interpreter argument tolerated', 'entry_env.py', "    if orig is not None:", "    if False:", 'test_launcher_spec.StartupCheckTests'),
    ('4.8 launcher overwrites a conflicting variable', 'entry_launcher.py', "            raise LaunchRefused('environment variable %s is already set to another value' % name)\n", "            child[name] = value\n", 'test_launcher_spec.LauncherBuildTests'),
    ('4.8 fifth .pth tolerated', 'entry_launcher.py', "    if found != sorted(ACCEPTED_PTH):\n", "    if False:\n", 'test_launcher_spec.LauncherBuildTests'),
    ('4.8 .pth SHA not compared', 'entry_launcher.py', "        if got != want:\n            raise LaunchRefused('%s: expected %s, found %s' % (name, want, got))\n", "", 'test_launcher_spec.LauncherBuildTests'),
    ('4.8 launcher starts with -S', 'entry_launcher.py', "INTERPRETER_ARGS = ('-B',)", "INTERPRETER_ARGS = ('-B', '-S')", 'test_launcher_spec.LauncherBuildTests'),
    ('4.8 non-test mode skips the comparison', 'train_entry.py', "        if args.mode != 'test' or STARTUP['launch_record_raw'] is not None:\n", "        if STARTUP['launch_record_raw'] is not None:\n", 'test_launcher_spec.LauncherBuildTests test_launcher_spec.ServerPhaseFlowTests'),
    ('4.9 imported file SHA problem does not stop', 'train_entry.py', "    if imports['sha_problems']:\n", "    if False:\n", 'test_launcher_spec.ImportReportTests'),
    ('4.9 version conflict not reported', 'entry_env.py', "            report['conflicts'].append('%s: version attribute %s, metadata %s' % (name, attribute, metadata))\n", "            pass\n", 'test_launcher_spec.ImportReportTests'),
    ('4.10 devices count not enforced', 'entry_config.py', "        elif not (isinstance(devices, list) and len(devices) == 1):\n", "        elif False:\n", 'test_launcher_spec.SegmentSpecTests'),
    ('4.10 batch size not enforced', 'entry_config.py', "        if values.get('train_batch_size') not in ((1,) if values.get('accelerator') == 'cpu' else SEGMENT_GPU_BATCH_SIZES):\n", "        if False:\n", 'test_launcher_spec.SegmentSpecTests'),
    ('4.10 accumulation not enforced', 'entry_config.py', "        if values.get('accumulate_grad_batches') != 1:\n", "        if False:\n", 'test_launcher_spec.SegmentSpecTests'),
    ('4.10 accumulation not passed to the Trainer', 'train_entry.py', "'accumulate_grad_batches': values['accumulate_grad_batches'], 'default_root_dir'", "'default_root_dir'", 'test_launcher_spec.SegmentSpecTests'),
    ('4.10 lr scaling not refused', 'entry_config.py', "        if values.get('lr_scale_with_batch') is not False:\n", "        if False:\n", 'test_launcher_spec.SegmentSpecTests'),
    ('T1 stop point writes anyway', 'train_entry.py', "    if args.stop_after == 'imports' or (reasons and args.mode != 'test'):\n", "    if reasons and args.mode != 'test':\n", 'test_launcher_spec.T1MachineStopTests'),
    ('r3 adapter keeps verbose', 'entry_lr_adapter.py', "        kwargs.pop('verbose', None)\n", "", 'test_lr_adapter'),
    ('r3 adapter drops every keyword', 'entry_lr_adapter.py', "        kwargs.pop('verbose', None)\n", "        kwargs = {}\n", 'test_lr_adapter'),
    ('r3 adapter swallows argument errors', 'entry_lr_adapter.py', "        return real_class(optimizer, *args, **kwargs)\n", "        try:\n            return real_class(optimizer, *args, **kwargs)\n        except TypeError:\n            return real_class(optimizer, [10, 20, 30, 40, 50], 0.5)\n", 'test_lr_adapter'),
    ('r3 adapter fixes gamma', 'entry_lr_adapter.py', "        return real_class(optimizer, *args, **kwargs)\n", "        kwargs['gamma'] = 0.25\n        return real_class(optimizer, *args[:1], **kwargs)\n", 'test_lr_adapter'),
    ('r3 adapter drops positional arguments', 'entry_lr_adapter.py', "        return real_class(optimizer, *args, **kwargs)\n", "        return real_class(optimizer, *args[:1], **kwargs)\n", 'test_lr_adapter'),
    ('r3 adapter returns a wrapper object', 'entry_lr_adapter.py', "        return real_class(optimizer, *args, **kwargs)\n", "        return type('Sub', (real_class,), {})(optimizer, *args, **kwargs)\n", 'test_lr_adapter'),
    ('r3 adapter replaces the torch class', 'entry_lr_adapter.py', "        autobot_module.MultiStepLR = drop_verbose_keyword(real_class)\n", "        autobot_module.MultiStepLR = drop_verbose_keyword(real_class)\n        importlib.import_module(LR_SCHEDULER_MODULE).MultiStepLR = autobot_module.MultiStepLR\n", 'test_lr_adapter'),
    ('r3 adapter takes any name', 'entry_lr_adapter.py', "    elif getattr(current, 'adapts', None) is not real_class:", "    elif False:", 'test_lr_adapter'),
    ('r3 adapter not installed by the route', 'train_entry.py', "    try:\n        lr_adapter = entry_lr_adapter.install(autobot_module, values.get('multistep_lr_adapter', entry_lr_adapter.ADAPTER_NONE))\n", "    try:\n        lr_adapter = entry_lr_adapter.install(autobot_module, entry_lr_adapter.ADAPTER_NONE)\n", 'test_flow_standin'),
    ('r3 config takes any adapter', 'entry_config.py', "_enum('none', 'drop_verbose_keyword_v1')", "_str", 'test_samples_config_budget'),
    ('r3 T2 skips the optimizer check', 'train_entry.py', "        events(optimizer_construction_check(rt, rt.build_model(cfg), cfg))\n", "        pass\n", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('r3 optimizer check steps the scheduler', 'train_entry.py', "    groups = optimizer.param_groups\n", "    groups = optimizer.param_groups\n    optimizer.step()\n    scheduler.step()\n", 'test_lr_adapter'),
    ('r3 optimizer failure not named', 'train_entry.py', "        raise Refused(EXIT_CONFIG, 'configure_optimizers failed: %s: %s' % (type(exc).__name__, exc))\n", "        raise\n", 'test_lr_adapter'),
    ('r3 optimizer class not checked', 'train_entry.py', "    if type(optimizer) is not rt.torch.optim.Adam:\n", "    if False:\n", 'test_lr_adapter'),
    ('r3 scheduler class not checked', 'train_entry.py', "    if type(scheduler) is not rt.torch.optim.lr_scheduler.MultiStepLR:\n", "    if False:\n", 'test_lr_adapter'),
    ('r3 scheduler tie not checked', 'train_entry.py', "    if not record['scheduler_bound_to_optimizer']:\n", "    if False:\n", 'test_lr_adapter'),
    ('r3 parameters not checked', 'train_entry.py', "    if len(groups) != 1 or [id(p) for p in groups[0]['params']] != [id(p) for p in model.parameters()]:\n", "    if len(groups) != 1:\n", 'test_lr_adapter'),
    ('r3 milestones not checked', 'train_entry.py', "    if milestones != list(cfg['learning_rate_sched']) or scheduler.gamma != UPSTREAM_SCHEDULER_GAMMA:\n", "    if False:\n", 'test_lr_adapter'),
    ('compare: the binding field left out of the comparison', 'compare_runs.py', "VOLATILE_PATHS = ('$.cl89_meta.run_id',", "VOLATILE_PATHS = ('$.cl89_meta.binding_config_sha256', '$.cl89_meta.run_id',", 'test_exp_name_fixed'),
    ('resume: the binding not compared', 'entry_checkpoint.py', "    for key in ('binding_config_sha256', 'manifest_sha256', 'source_sha256', 'seed'):\n", "    for key in ('manifest_sha256', 'source_sha256', 'seed'):\n", 'test_exp_name_fixed'),
    ('binding: identity kept in', 'entry_checkpoint.py', "BINDING_OUT = ('output_dir', 'write_domain', 'run_identity', ", "BINDING_OUT = ('output_dir', 'write_domain', ", 'test_exp_name_fixed'),
    ('binding: root kept in', 'entry_checkpoint.py', "BINDING_OUT = ('output_dir', 'write_domain', 'run_identity', ", "BINDING_OUT = ('write_domain', 'run_identity', ", 'test_exp_name_fixed'),
    ('rev8 limit not applied', 'train_entry.py', "    apply_gpu_allocator_limit(rt, values, events)\n", "", 'test_gpu_allocator'),
    ('rev8 limit applied after the fit', 'train_entry.py', "    try:\n        run_fit(trainer, model, loader, ckpt_path)\n    finally:\n", "    try:\n        run_fit(trainer, model, loader, ckpt_path)\n        apply_gpu_allocator_limit(rt, values, events)\n    finally:\n", 'test_gpu_allocator'),
    ('rev8 limit on cpu too', 'train_entry.py', "    if values['accelerator'] != 'gpu' or limit is None:\n        return\n", "    if limit is None:\n        return\n", 'test_gpu_allocator'),
    ('rev8 limit without a value', 'train_entry.py', "    if values['accelerator'] != 'gpu' or limit is None:\n        return\n", "    if values['accelerator'] != 'gpu':\n        return\n", 'test_gpu_allocator'),
    ('rev8 fraction not of the total', 'train_entry.py', "    fraction = limit * (1 << 20) / total\n", "    fraction = limit / 32607\n", 'test_gpu_allocator'),
    ('rev8 limit over the card passes', 'train_entry.py', "    if limit * (1 << 20) > total:\n", "    if False:\n", 'test_gpu_allocator'),
    ('rev8 peak not recorded', 'train_entry.py', "    finally:\n        record_gpu_peak(rt, values, events)\n", "    finally:\n        pass\n", 'test_gpu_allocator'),
    ('rev8 peak only after a good fit', 'train_entry.py', "    try:\n        run_fit(trainer, model, loader, ckpt_path)\n    finally:\n        record_gpu_peak(rt, values, events)\n", "    run_fit(trainer, model, loader, ckpt_path)\n    record_gpu_peak(rt, values, events)\n", 'test_gpu_allocator'),
    ('rev8 peak on cpu too', 'train_entry.py', "def record_gpu_peak(rt, values, events):\n    \"\"\"", "def record_gpu_peak(rt, values, events):\n    values = dict(values, accelerator='gpu')\n    \"\"\"", 'test_gpu_allocator'),
    ('rev9 peak again only with a limit', 'train_entry.py', "    if values['accelerator'] != 'gpu':\n        return\n    try:\n", "    if values['accelerator'] != 'gpu' or values.get('gpu_allocator_limit_mib') is None:\n        return\n    try:\n", 'test_gpu_allocator test_t7_entry'),
    ('rev9 a third batch passes on gpu', 'entry_config.py', "SEGMENT_GPU_BATCH_SIZES = (1, 64, 128)", "SEGMENT_GPU_BATCH_SIZES = (1, 64, 128, 256)", 'test_t7_entry.BatchRule'),
    ('rev9 only one candidate passes', 'entry_config.py', "SEGMENT_GPU_BATCH_SIZES = (1, 64, 128)", "SEGMENT_GPU_BATCH_SIZES = (1, 128)", 'test_t7_entry.BatchRule'),
    ('rev9 the candidates pass on cpu too', 'entry_config.py', "not in ((1,) if values.get('accelerator') == 'cpu' else SEGMENT_GPU_BATCH_SIZES):", "not in SEGMENT_GPU_BATCH_SIZES:", 'test_t7_entry.BatchRule'),
    ('rev9 timing on cpu too', 'train_entry.py', "                self.timing_path = os.path.join(run_dir, 'timing_rank%d.jsonl' % rank)\n", "                self.timing_path = os.path.join(run_dir, 'timing_rank%d.jsonl' % rank)\n            self.timing_path = os.path.join(run_dir, 'timing_rank%d.jsonl' % rank)\n", 'test_t7_entry.CpuUnchanged'),
    ('rev9 no timing file', 'train_entry.py', "                self.timing_path = os.path.join(run_dir, 'timing_rank%d.jsonl' % rank)\n", "                pass\n", 'test_t7_entry.AtTheBatchSizes'),
    ('rev9 samples in timing are the batch size', 'train_entry.py', "'samples': len(batch['cl89_sample_indices']), 'before_batch_s'", "'samples': values['train_batch_size'], 'before_batch_s'", 'test_t7_entry.AtTheBatchSizes'),
    ('rev9 times in the compared step log', 'train_entry.py', "'indices_count': len(batch['cl89_sample_indices'])}", "'indices_count': len(batch['cl89_sample_indices']), 'batch_s': time.perf_counter()}", 'test_t7_entry.AtTheBatchSizes'),
    ('rev8 a failed peak read raises', 'train_entry.py', "    except Exception as exc:\n        row = {'kind': 'gpu_memory_peak', 'device': GPU_ALLOCATOR_DEVICE, 'problem': repr(exc)}\n", "    except ZeroDivisionError as exc:\n        row = {'kind': 'gpu_memory_peak', 'device': GPU_ALLOCATOR_DEVICE, 'problem': repr(exc)}\n", 'test_gpu_allocator'),
    ('rev8 a failed peak event hides the error', 'train_entry.py', "    try:\n        events(row)\n    except Exception:\n        pass\n", "    events(row)\n", 'test_gpu_allocator'),
    ('rev8 a value on cpu passes', 'entry_config.py', "    if values.get('accelerator') == 'cpu' and values.get('gpu_allocator_limit_mib') is not None:\n", "    if False:\n", 'test_gpu_allocator'),
    ('rev8 any value passes the field', 'entry_config.py', "_typed(lambda v: v is None or (type(v) is int and v > 0), 'must be null or a positive integer')", "_typed(lambda v: True, 'x')", 'test_gpu_allocator'),
    ('rev8 training path changed', 'train_entry.py', "def run_fit(trainer, model, loader, ckpt_path):\n    \"\"\"No val_dataloaders argument exists on this path.\"\"\"\n    trainer.fit(model=model, train_dataloaders=loader, ckpt_path=ckpt_path)\n", "def run_fit(trainer, model, loader, ckpt_path):\n    \"\"\"No val_dataloaders argument exists on this path.\"\"\"\n    trainer.fit(model=model, train_dataloaders=loader, ckpt_path=ckpt_path)\n    trainer.kwargs\n", 'test_gpu_allocator'),
    ('T2 stop point goes on to fit', 'train_entry.py', "    if args.stop_after == 'trainer':\n        return _settle_stopped", "    if False:\n        return _settle_stopped", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('T3 stop point goes on to fit', 'train_entry.py', "    if args.stop_after == 'data':\n", "    if False:\n", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('rev1 T1 exit stays zero', 'train_entry.py', "code = EXIT_ENV_STOP if payload.get('not_continuable') else 0", "code = 0", 'test_launcher_spec.T1MachineStopTests'),
    ('rev1 L2 ACTIVE tolerated', 'ledger_migration_l2.py', "            if active:\n", "            if False:\n", 'test_ledger_migration'),
    ('rev1 L2 HELD refused', 'ledger_migration_l2.py', "if r['state'] == 'ACTIVE')", "if r['state'] in ('ACTIVE', 'HELD'))", 'test_ledger_migration'),
    ('rev1 L2 no rollback on failure', 'ledger_migration_l2.py', "                raise MigrationRefused('; '.join(problems))\n            conn.execute('COMMIT')\n        except BaseException:\n            conn.execute('ROLLBACK')\n", "                raise MigrationRefused('; '.join(problems))\n            conn.execute('COMMIT')\n        except BaseException:\n            conn.execute('COMMIT')\n", 'test_ledger_migration'),
    ('supp1 restore no rollback on failure', 'ledger_migration_l2.py', "                raise MigrationRefused('restored records differ from the backup')\n            conn.execute('COMMIT')\n        except BaseException:\n            conn.execute('ROLLBACK')\n", "                raise MigrationRefused('restored records differ from the backup')\n            conn.execute('COMMIT')\n        except BaseException:\n            conn.execute('COMMIT')\n", 'test_ledger_migration'),
    ('rev1 L2 config not updated', 'ledger_migration_l2.py', "            conn.execute(\"UPDATE metadata SET value=? WHERE key='config_json'\", (new_config_json,))\n", "", 'test_ledger_migration'),
    ('rev1 L2 extra change passes the diff', 'ledger_migration_l2.py', "        if row['table'] != 'metadata' or row['key'] != _canonical(['config_json']):\n", "        if False:\n", 'test_ledger_migration'),
    ('rev1 L2 removed row passes the diff', 'ledger_migration_l2.py', "    for row in diff['removed']:\n", "    for row in []:\n", 'test_ledger_migration'),
    ('rev1 L2 new identity may change anything', 'ledger_migration_l2.py', "    check_config_change(current, new_config_json, fixed_overhead_bytes)\n", "    pass\n", 'test_ledger_migration'),
    ('rev1 L2 restore never refused', 'ledger_migration_l2.py', "            if problems:\n                raise MigrationRefused('restore refused", "            if False:\n                raise MigrationRefused('restore refused", 'test_ledger_migration'),
    ('supp1 restore accepts another identity', 'ledger_migration_l2.py', "            if diff['changed'] and value != registered_new_config_json:\n", "            if False:\n", 'test_ledger_migration'),
    ('supp1 restore accepts another budget row', 'ledger_migration_l2.py', "                if added['row'] != row:\n", "                if False:\n", 'test_ledger_migration'),
    ('supp1 restore without the service stopped', 'ledger_migration_l2.py', "    if service_stopped is not True:\n", "    if False:\n", 'test_ledger_migration'),
    ('supp1 restore lets writers in between', 'ledger_migration_l2.py', "        conn.execute('BEGIN EXCLUSIVE')\n        try:\n            current = logical_snapshot(conn)\n", "        try:\n            current = logical_snapshot(conn)\n            conn.execute('BEGIN')\n", 'test_ledger_migration'),
    ('supp1 env check only at T1', 'train_entry.py', "    if args.stop_after == 'imports' or (reasons and args.mode != 'test'):\n", "    if args.stop_after == 'imports':\n", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('supp2 identity read after the reservation', 'entry_ledger.py', "        worker = (self.identity_reader or read_worker_identity)()  # this process, the worker, ahead of the reservation\n", "        worker = {}\n", 'test_ledger_contract.WorkerIdentityTests'),
    ('supp2 unreadable start identity tolerated', 'entry_ledger.py', "        raise IdentityUnavailable('start identity unreadable: %s' % type(exc).__name__)\n", "        ticks = None\n", 'test_ledger_contract.WorkerIdentityTests'),
    ('supp2 unreadable namespace tolerated', 'entry_ledger.py', "        raise IdentityUnavailable('boot or PID namespace identity unreadable: %s' % type(exc).__name__)\n", "        return {'boot_id': None, 'pid_namespace': None}\n", 'test_ledger_contract.WorkerIdentityTests'),
    ('supp2 malformed identity tolerated', 'entry_ledger.py', "    if not BOOT_ID_RE.match(boot_id) or not NAMESPACE_RE.match(namespace):\n", "    if False:\n", 'test_ledger_contract.WorkerIdentityTests'),
    ('supp2 binding failure settles anyway', 'train_entry.py', "        state['settled'] = True  # not settled: nothing may hold or close this reservation on its own\n", "", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('supp2 binding record not saved', 'train_entry.py', "        files.write_new(path, data)\n", "        pass\n", 'test_launcher_spec.ServerPhaseFlowTests'),
    ('supp2 settle ignores other boot', 'settle_held.py', "    if here.get('boot_id') != record['worker_boot_id'] or here.get('pid_namespace') != record['worker_pid_namespace']:\n", "    if here.get('pid_namespace') != record['worker_pid_namespace']:\n", 'test_settle_held'),
    ('supp2 settle ignores other namespace', 'settle_held.py', "    if here.get('boot_id') != record['worker_boot_id'] or here.get('pid_namespace') != record['worker_pid_namespace']:\n", "    if here.get('boot_id') != record['worker_boot_id']:\n", 'test_settle_held'),
    ('supp2 settle tolerates a record with no identity', 'settle_held.py', "    if not record.get('worker_boot_id') or not record.get('worker_pid_namespace'):\n        raise SettleRefused('worker is %s (the run recorded no boot or PID namespace identity): not settled' % UNKNOWN)\n    if here.get('boot_id') != record['worker_boot_id'] or here.get('pid_namespace') != record['worker_pid_namespace']:\n", "    if record.get('worker_boot_id') and here.get('boot_id') != record['worker_boot_id'] or record.get('worker_pid_namespace') and here.get('pid_namespace') != record['worker_pid_namespace']:\n", 'test_settle_held'),
    ('supp2 settle unreadable identity read as fine', 'settle_held.py', "        raise SettleRefused('worker is %s (%s): not settled' % (UNKNOWN, exc))\n", "        here = {'boot_id': record.get('worker_boot_id'), 'pid_namespace': record.get('worker_pid_namespace')}\n", 'test_settle_held'),
    ('supp2 close falls back to the unbound path', 'settle_held.py', "                 worker_pid=pid, worker_start_ticks=start_ticks)\n", "                 )\n", 'test_settle_held'),
    ('rev1 settle unreadable read as exited', 'settle_held.py', "        return UNKNOWN, 'stat could not be parsed'\n", "        return EXITED, 'stat could not be parsed'\n", 'test_settle_held'),
    ('rev1 settle unreadable file read as exited', 'settle_held.py', "        return UNKNOWN, 'stat unreadable: %s' % type(exc).__name__\n", "        return EXITED, 'x'\n", 'test_settle_held'),
    ('rev1 settle missing /proc read as exited', 'settle_held.py', "        return UNKNOWN, '%s is not available' % proc_root\n", "        return EXITED, 'x'\n", 'test_settle_held'),
    ('rev1 settle alive read as exited', 'settle_held.py', "        return ALIVE, 'same start identity %d' % observed\n", "        return EXITED, 'x'\n", 'test_settle_held'),
    ('rev1 settle reuse read as alive', 'settle_held.py', "    return EXITED, 'pid reused: start identity %d, bound %d' % (observed, start_ticks)\n", "    return ALIVE, 'x'\n", 'test_settle_held'),
    ('rev1 settle exit proof skipped on close', 'settle_held.py', "        raise SettleRefused('reservation is %s, close_held needs HELD' % row['state'])\n    proof = require_exited(record, pid, start_ticks, proc_root, host_identity)\n", "        raise SettleRefused('reservation is %s, close_held needs HELD' % row['state'])\n    proof = {}\n", 'test_settle_held'),
    ('rev1 settle exit proof skipped on hold', 'settle_held.py', "        raise SettleRefused('reservation is %s, hold needs ACTIVE' % row['state'])\n    proof = require_exited(record, pid, start_ticks, proc_root, host_identity)\n", "        raise SettleRefused('reservation is %s, hold needs ACTIVE' % row['state'])\n    proof = {}\n", 'test_settle_held'),
    ('rev1 settle task not compared', 'settle_held.py', "    if row.get('task_id') != task:\n", "    if False:\n", 'test_settle_held'),
    ('rev1 settle root not compared', 'settle_held.py', "    if not _same_path(row.get('output_root'), root):\n", "    if False:\n", 'test_settle_held'),
    ('rev1 settle pid not compared', 'settle_held.py', "    if record.get('worker_pid') != pid:\n", "    if False:\n", 'test_settle_held'),
    ('rev1 settle start identity not compared', 'settle_held.py', "    if record.get('worker_start_ticks') != start_ticks:\n", "    if False:\n", 'test_settle_held'),
    ('rev1 settle takes over another stage', 'settle_held.py', "    if row.get('stage') != entry_ledger.STAGE_NAME:\n", "    if False:\n", 'test_settle_held'),
    ('rev2 raw issues judged instead of unmatched: table ignored', 'train_entry.py', "    reasons = {'unmatched': environment['unmatched']} if environment['unmatched'] else {}\n", "    reasons = {'unmatched': environment['raw_issues']} if environment['raw_issues'] else {}\n", 'test_launcher_spec.T1MachineStopTests'),
    ('rev2 nothing stops', 'train_entry.py', "    reasons = {'unmatched': environment['unmatched']} if environment['unmatched'] else {}\n", '    reasons = {}\n', 'test_launcher_spec.T1MachineStopTests'),
    ('rev2 match ignores kind', 'entry_env.py', "MATCH_FIELDS = ('kind', 'module', 'real_path', 'sha256')", "MATCH_FIELDS = ('module', 'real_path', 'sha256')", 'test_env_approvals'),
    ('rev2 match ignores module', 'entry_env.py', "MATCH_FIELDS = ('kind', 'module', 'real_path', 'sha256')", "MATCH_FIELDS = ('kind', 'real_path', 'sha256')", 'test_env_approvals'),
    ('rev2 match ignores path', 'entry_env.py', "MATCH_FIELDS = ('kind', 'module', 'real_path', 'sha256')", "MATCH_FIELDS = ('kind', 'module', 'sha256')", 'test_env_approvals'),
    ('rev2 match ignores SHA', 'entry_env.py', "MATCH_FIELDS = ('kind', 'module', 'real_path', 'sha256')", "MATCH_FIELDS = ('kind', 'module', 'real_path')", 'test_env_approvals'),
    ('rev2 match ignores attribute', 'entry_env.py', "VERSION_MATCH_FIELDS = ('version_attribute', 'metadata_version')", "VERSION_MATCH_FIELDS = ('metadata_version',)", 'test_env_approvals'),
    ('rev2 match ignores metadata', 'entry_env.py', "VERSION_MATCH_FIELDS = ('version_attribute', 'metadata_version')", "VERSION_MATCH_FIELDS = ('version_attribute',)", 'test_env_approvals'),
    ('rev2 version fields never compared', 'entry_env.py', "    fields = MATCH_FIELDS + (VERSION_MATCH_FIELDS if row['kind'] in VERSION_KINDS else ())\n", '    fields = MATCH_FIELDS\n', 'test_env_approvals'),
    ('rev2 missing evidence may pass', 'entry_env.py', '        if gaps:\n', '        if False:\n', 'test_env_approvals'),
    ('rev2 unused entry offsets an issue', 'entry_env.py', '        elif key in entries:\n', '        elif entries:\n', 'test_env_approvals'),
    ('rev2 raw issues dropped when matched', 'entry_env.py', "    return {'raw_issues': list(issues), 'matched'", "    return {'raw_issues': [dict(u) for u in unmatched], 'matched'", 'test_env_approvals'),
    ('rev2 wildcard path accepted', 'entry_env.py', '        if not isinstance(path, str) or WILDCARD_RE.search(path) or not (posixpath.isabs(path) or ntpath.isabs(path)):\n', '        if not isinstance(path, str):\n', 'test_env_approvals'),
    ('rev2 any module name accepted', 'entry_env.py', "        if not isinstance(module, str) or not MODULE_RE.match(module) or module not in KEY_MODULES and module not in HEAVY_MODULES and module != 'unitraj':\n", '        if not isinstance(module, str):\n', 'test_env_approvals'),
    ('rev2 partial entry accepted', 'entry_env.py', '        if set(entry) != set(MATCH_FIELDS) | (set(VERSION_MATCH_FIELDS) if version else set()):\n', '        if False:\n', 'test_env_approvals'),
    ('rev2 short SHA accepted', 'entry_env.py', '        if not isinstance(sha, str) or not SHA_RE.match(sha):\n', '        if not isinstance(sha, str):\n', 'test_env_approvals'),
    ('rev2 table may be a non-list', 'entry_env.py', "    if not isinstance(table, list):\n        return 'must be a list of exact entries; an empty list means none are approved'\n", '    if not isinstance(table, list):\n        return None\n', 'test_env_approvals'),
    ('rev2 table not validated', 'entry_config.py', '_typed(lambda v: entry_env.approved_entry_problem(v) is None,', '_typed(lambda v: True,', 'test_env_approvals'),
    ('rev2 table left out of the binding', 'entry_checkpoint.py', "BINDING_OUT = ('output_dir',", "BINDING_OUT = ('approved_environment_exceptions', 'output_dir',", 'test_env_approvals'),
    ('rev2 metadata missing not recorded', 'entry_env.py', "                report['issues'].append(make_issue(METADATA_MISSING, name, module, attribute, metadata))\n", '                pass\n', 'test_env_approvals'),
    ('rev2 attribute missing not recorded', 'entry_env.py', "                report['issues'].append(make_issue(VERSION_ATTRIBUTE_MISSING, name, module, attribute, metadata))\n", '                pass\n', 'test_env_approvals'),
    ('rev2 conflict not recorded', 'entry_env.py', "            report['issues'].append(make_issue(VERSION_CONFLICT, name, module, attribute, metadata))\n", '', 'test_env_approvals'),
    ('rev2 outside purelib not recorded', 'entry_env.py', "            report['issues'].append(make_issue(OUTSIDE_PURELIB, name, module, attribute, metadata))\n", '', 'test_env_approvals'),
    ('rev2 outside unitraj root not recorded', 'entry_env.py', "        report['issues'].append(make_issue(OUTSIDE_UNITRAJ_ROOT, 'unitraj', unitraj))\n", '', 'test_env_approvals'),
    ('rev2 early import not recorded', 'entry_env.py', "        report['issues'].append(make_issue(EARLY_HEAVY_IMPORT, name, modules.get(name)))\n", '        pass\n', 'test_env_approvals'),
    ('rev2 link leading out of the root missed', 'entry_env.py', '    return _inside(base, path) and _inside(os.path.realpath(base), os.path.realpath(path))\n', '    return _inside(base, path)\n', 'test_env_approvals'),
    ('rev2 table reaches integrity errors', 'train_entry.py', "    if imports['sha_problems']:\n", "    if imports['sha_problems'] and not values['approved_environment_exceptions']:\n", 'test_env_approvals'),
    ('section 2 precision not compared', 'train_entry.py', "    if actual['precision'] != values['precision']:\n", "    if False:\n", 'test_launcher_spec.SegmentSpecTests'),
    ('section 2 formal phase accepted', 'entry_config.py', "    if mode != 'test' and phase == 'formal':\n", "    if False:\n", 'test_flow_standin'),
    ('section 2 F field may be filled in a test config', 'entry_config.py', "            if isinstance(entry, dict) and entry.get('value') != PENDING:\n", "            if False:\n", 'test_launcher_spec.PhaseAndStageTests'),
    ('section 2 stage name not fixed', 'entry_config.py', "_fixed(STAGE_NAME), ALL),", "_str, ALL),", 'test_launcher_spec.PhaseAndStageTests'),
    ('section 2 stage cap not fixed', 'entry_config.py', "_fixed(STAGE_TEST_CAP_BYTES), ALL),", "_bytes, ALL),", 'test_launcher_spec.PhaseAndStageTests'),
]


def main(workdir, out_path):
    results = []
    # The server-test copies of the tests resolve the CL89 tool directory and bound ledger relative to the delivery, so name them.
    os.environ.setdefault('CL94_BOUND_LEDGER', os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(DELIVERY))), 'task_D_v0_49_memory_tensor_compare', 'delivery', 'package', 'C', 'cross_stage_ledger.py'))
    env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1')
    only = set(sys.argv[3].split('|')) if len(sys.argv) > 3 else None
    for number, (label, name, old, new, tests) in enumerate(MUTATIONS):
        if only is not None and label not in only:
            continue
        copy = os.path.join(workdir, 'm%02d' % number)
        os.makedirs(copy)
        shutil.copytree(os.path.join(DELIVERY, 'src'), os.path.join(copy, 'src'), ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copytree(os.path.join(DELIVERY, 'tests'), os.path.join(copy, 'tests'), ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copy(os.path.join(DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), copy)
        path = os.path.join(copy, name if name.startswith('tests/') else os.path.join('src', name))
        with open(path, encoding='utf-8', newline='') as handle:
            text = handle.read()
        if text.count(old) != 1:
            results.append({'label': label, 'status': 'NOT_APPLIED', 'occurrences': text.count(old)})
            shutil.rmtree(copy)
            continue
        with open(path, 'w', encoding='utf-8', newline='') as handle:
            handle.write(text.replace(old, new))
        done = subprocess.run([sys.executable, '-B', '-W', 'ignore', '-m', 'unittest'] + tests.split(), cwd=os.path.join(copy, 'tests'),
                              capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=900)
        caught = done.returncode != 0
        failing = [line.split()[1] for line in done.stderr.splitlines() if line.startswith(('FAIL:', 'ERROR:'))]
        results.append({'label': label, 'status': 'CAUGHT' if caught else 'SURVIVED', 'failing': failing[:5]})
        shutil.rmtree(copy)
    summary = {'total': len(results), 'caught': sum(r['status'] == 'CAUGHT' for r in results),
               'survived': [r['label'] for r in results if r['status'] == 'SURVIVED'],
               'not_applied': [r['label'] for r in results if r['status'] == 'NOT_APPLIED'], 'results': results}
    with open(out_path, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=1)
    return 0 if not summary['survived'] and not summary['not_applied'] else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
