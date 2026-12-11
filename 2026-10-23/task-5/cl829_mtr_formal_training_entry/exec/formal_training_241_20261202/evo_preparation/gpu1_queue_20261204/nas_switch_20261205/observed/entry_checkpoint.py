#!/usr/bin/env python3
"""CL v0.94 checkpoint publishing, cross-root resume checks (rulings 23:14, 23:20, 23:24, 23:36; RESUME_STATE_PLAN.md).

Order of one save: budget check, write `<name>.part` through BoundedWriter, hash, rename, re-hash the published file,
post-save accounting, THEN the completion line, then the post-completion accounting of that line and its log rows.  A failure
before the append leaves no line.  A failure after it leaves a line the checker will not accept, because the budget log has
no passing post_complete row for that SHA.  Either way the file stays out of every candidate set.

A custom publisher is chosen so these steps sit in one controlled flow; nothing here shows ModelCheckpoint could not do it.

Hook points: CL92 report section 8 cites the same-SHA 2.6.6 fit_loop.py lines 482-491 (on_train_epoch_end, then the epoch
scheduler update) and training_epoch_loop.py lines 360-362.  Those are source positions only.  What the server really does on
save and resume is for server tests T5 and T6; an actual state that differs from what this file expects stops the run so the
cause can be looked into, whichever side it turns out to be on."""
import hashlib
import json
import os
import random

import lineage_check
import mtr_runtime
import entry_verification
from entry_budget import BudgetStop, save_state_bounded


class ResumeRefused(RuntimeError):
    pass


class SchedulerMisaligned(RuntimeError):
    pass


REQUIRED_STATE_KEYS = ('state_dict', 'optimizer_states', 'lr_schedulers', 'epoch', 'global_step', 'cl89_rng', 'cl89_meta')
BINDING_OUT = ('output_dir', 'write_domain', 'run_identity', 'parent_roots', 'verification_roots', 'approved_verification_rule_version', 'test_application',
               'budget_reservation_bytes', 'budget_save_hard_limit_bytes', 'budget_log_reserve_bytes',
               'budget_recovery_copy_reserve_bytes', 'budget_failure_retention_reserve_bytes',
               'budget_verification_reserve_bytes', 'coverage_declared', 'entry_code_sha256',
               'formal_run_application', 'controlled_stop', 'formal_stage_cap_bytes')  # rev10: approval, stop path and billing of one run, like test_application


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def capture_rng_state(torch, np, generator, cuda_device):
    """Every random source the entry knows of.  torch.cuda is touched only when the trainer's device is cuda."""
    state = {'python': random.getstate(), 'numpy': np.random.get_state(), 'torch': torch.get_rng_state(),
             'loader_generator': generator.get_state()}
    if cuda_device:
        state['cuda'] = torch.cuda.get_rng_state_all()
    return state


def restore_global_rng(state, torch, np, cuda_device):
    """Everything except the loader generator, which is restored earlier (see RESUME_STATE_PLAN.md section 3)."""
    if cuda_device != ('cuda' in state):
        raise ResumeRefused('checkpoint CUDA RNG state does not match the current device')
    random.setstate(state['python'])
    np.random.set_state(state['numpy'])
    torch.set_rng_state(state['torch'])
    if cuda_device:
        torch.cuda.set_rng_state_all(state['cuda'])


def verify_resume_binding(meta, expected):
    """Refuse a checkpoint from another config, data order, code or seed, or one saved away from an epoch boundary."""
    problems = []
    if not isinstance(meta, dict):
        raise ResumeRefused('checkpoint has no cl89_meta')
    if meta.get('at_epoch_boundary') is not True:
        problems.append('checkpoint was not saved at an epoch boundary')
    for key in ('binding_config_sha256', 'manifest_sha256', 'source_sha256', 'seed'):
        if meta.get(key) != expected[key]:
            problems.append('%s differs from this run' % key)
    if problems:
        raise ResumeRefused('; '.join(problems))


def _is_under(root, path):
    base = os.path.normcase(os.path.abspath(root))
    return os.path.normcase(os.path.abspath(path)).startswith(base + os.sep)


def resolve_resume(view, root_id, checkpoint_path, sha256, run_id):
    """Only a checkpoint registered in an explicitly bound parent root, named by root, path, SHA and run identity."""
    if not (root_id and checkpoint_path and sha256 and run_id):
        raise ResumeRefused('resume needs --resume-root-id, --resume-checkpoint, --resume-sha256 and --resume-run-id')
    if root_id not in view['roots']:
        raise ResumeRefused('root %s is not bound as a parent root' % root_id)
    problems = view['problems'] + lineage_check.check_structure(view['rows'])
    if problems:
        raise ResumeRefused('lineage has problems: %s' % '; '.join(problems))
    for row in lineage_check.checkpoints(view['rows']):
        if row['checkpoint_sha256'] == sha256 and row['root_id'] == root_id:
            if os.path.normcase(os.path.abspath(row['checkpoint_path'])) != os.path.normcase(os.path.abspath(checkpoint_path)):
                raise ResumeRefused('path differs from the registered line %d' % row['_line'])
            if row['run_id'] != run_id:
                raise ResumeRefused('run identity differs from the registered line %d' % row['_line'])
            if not os.path.exists(checkpoint_path) or lineage_check.sha256_file(checkpoint_path) != sha256:
                raise ResumeRefused('file SHA differs from the registered line %d' % row['_line'])
            return row
    raise ResumeRefused('checkpoint %s is not registered in RUN_LINEAGE of root %s' % (sha256, root_id))


def qualify_row(view, row, expected, require_state=None):
    """One checkpoint in a settled root, on its own evidence (23:20 point 2).  Returns the problems; empty means qualified.

    Settled billing neither grants nor denies this.  Checked: the actual file SHA, a clean completion line, the training
    identity and configuration binding, the publication and budget evidence, and, for the resume origin, the recovery state."""
    problems = []
    path = row['checkpoint_path']
    root = view['roots'][row['root_id']]['path']
    label = 'epoch %d in root %s' % (row['epoch'], row['root_id'])
    if path.endswith('.part') or not _is_under(root, path):
        problems.append('%s: not a published file of that root' % label)
    if not os.path.exists(path):
        problems.append('%s: file missing' % label)
    elif lineage_check.sha256_file(path) != row['checkpoint_sha256']:
        problems.append('%s: file SHA differs from the completion line' % label)
    problems.extend(lineage_check.publication_problems(row, view['budget_rows']))
    starts = [r for r in view['rows'] if r['kind'] == 'run_start' and r.get('run_id') == row['run_id'] and r.get('root_id') == row['root_id']]
    if len(starts) != 1:
        problems.append('%s: no single run_start line for run %s' % (label, row['run_id']))
    else:
        for key in ('binding_config_sha256', 'manifest_sha256'):
            if starts[0].get(key) != expected.get(key):
                problems.append('%s: %s differs from this run' % (label, key))
    if require_state is not None and not problems:
        problems.extend('%s: %s' % (label, p) for p in require_state(path, row, expected))
    return problems


def recovery_state_problems(load):
    """Bound to a loader so the check itself stays free of torch."""

    def check(path, row, expected):
        state = load(path)
        problems = ['recovery state has no %s' % key for key in REQUIRED_STATE_KEYS if key not in state]
        if not problems:
            try:
                verify_resume_binding(state['cl89_meta'], expected)
            except ResumeRefused as exc:
                problems.append(str(exc))
            meta = state['cl89_meta']
            if meta.get('epoch_completed') != row['epoch'] or meta.get('run_id') != row['run_id']:
                problems.append('checkpoint meta names another epoch or run than the completion line')
        return problems

    return check


def verify_parent_chain(view, origin, expected, records, approved_rule, store, check_state):
    """Every chain row up to the origin is judged on its own.  Records are appended only where none exists yet, so an old
    revocation or a conflict still blocks; a failing row gets a fail record and refuses the resume."""
    chain = lineage_check.main_chain(view['rows'], origin['checkpoint_sha256'])
    gaps = lineage_check.check_running_prefix(chain)
    if gaps:
        raise ResumeRefused('; '.join(gaps))
    if approved_rule != entry_verification.CURRENT_RULE_VERSION:
        raise ResumeRefused('verification rule %r is not the rule this code implements' % (approved_rule,))
    written = []
    all_records = list(records)
    for row in chain:
        state = check_state if row['checkpoint_sha256'] == origin['checkpoint_sha256'] else None
        existing = entry_verification.current_result(all_records, row['root_id'], row['checkpoint_sha256'], approved_rule)
        if existing['state'] != 'none':
            if not existing['usable']:
                raise ResumeRefused('epoch %d in root %s: no usable pass (%s) %s' % (row['epoch'], row['root_id'], existing['state'], existing['problems']))
            if state is None:
                continue
        problems = qualify_row(view, row, expected, state)
        if existing['state'] == 'none':
            record = entry_verification.make_record(
                'v-%s-%s' % (row['root_id'], row['checkpoint_sha256'][:16]), 'verification', row['root_id'], row['checkpoint_sha256'],
                approved_rule, 'fail' if problems else 'pass',
                {'lineage_line': row['_line'], 'lineage_sha256': view['roots'][row['root_id']]['lineage_sha256'],
                 'budget_log_run_id': row['run_id'], 'file_sha256_checked': True, 'problems': problems})
            all_records.append(dict(store.append(record)))
            written.append(record['record_id'])
        if problems:
            raise ResumeRefused('; '.join(problems))
    return {'chain_epochs': [r['epoch'] for r in chain], 'records_written': written,
            'chain_roots': sorted({r['root_id'] for r in chain})}


def build_checkpoint_io(base_class, torch, limit_bytes, recheck):
    """Lightning CheckpointIO plugin: every byte goes through BoundedWriter, and deleting is refused."""

    class BoundedCheckpointIO(base_class):
        def save_checkpoint(self, checkpoint, path, storage_options=None):
            if storage_options:
                raise ValueError('storage_options are not supported')
            save_state_bounded(torch, checkpoint, path, limit_bytes, recheck)

        def load_checkpoint(self, path, map_location=None, weights_only=None):
            # Same-SHA 2.6.6 trainer.py line 1046 carries a weights_only argument; the RNG state always needs a full load.
            return torch.load(path, map_location=map_location or 'cpu', weights_only=False)

        def remove_checkpoint(self, path):
            raise BudgetStop('refusing to delete a checkpoint: %s' % path)

    return BoundedCheckpointIO()


class PublishContext:
    """State shared by the publisher and the recorder: identity, bindings and the completed-epoch count."""

    def __init__(self, torch, np, generator, lineage_path, checkpoint_dir, run_id, branch_id, guard, binding, origin, events, files, root_id):
        self.torch, self.np, self.generator = torch, np, generator
        self.lineage_path, self.checkpoint_dir = lineage_path, checkpoint_dir
        self.run_id, self.branch_id, self.guard = run_id, branch_id, guard
        self.files, self.root_id = files, root_id
        self.binding, self.origin, self.events = binding, origin, events
        self.completed = origin['epoch'] if origin else 0
        self.prev_ref = None
        self.saved_epochs = []
        self.pending_rng = None
        self.resumed = origin is not None
        self.parent_rows = []
        self.stop_watch = None  # rev10, formal branch only: entry_stop.StopWatch
        self.last_complete = None


def _cuda_device(pl_module):
    return getattr(getattr(pl_module, 'device', None), 'type', None) == 'cuda'


def _origin_ref(origin):
    return None if origin is None else {'checkpoint_sha256': origin['checkpoint_sha256'], 'epoch': origin['epoch'],
                                        'branch_id': origin['branch_id'], 'run_id': origin['run_id'], 'root_id': origin['root_id']}


def build_publisher(checkpoint_base, ctx):
    """Subclass Lightning's public Checkpoint base, so it runs last in on_train_epoch_end; no monitor, nothing culled."""

    class EpochPublishCheckpoint(checkpoint_base):
        monitor = None
        save_top_k = -1
        every_n_epochs = 1
        save_on_train_epoch_end = True

        def __init__(self):
            self._in_publish = False
            self._epoch = None
            self._name = None

        def on_save_checkpoint(self, trainer, pl_module, checkpoint):
            checkpoint['cl89_rng'] = capture_rng_state(ctx.torch, ctx.np, ctx.generator, _cuda_device(pl_module))
            checkpoint['cl89_meta'] = dict(
                ctx.binding, run_id=ctx.run_id, branch_id=ctx.branch_id, root_id=ctx.root_id, checkpoint_name=self._name,
                resume_origin=_origin_ref(ctx.origin), epoch_completed=self._epoch, at_epoch_boundary=self._in_publish,
                global_step=trainer.global_step, lightning_current_epoch=trainer.current_epoch,
                scheduler_last_epoch=[c.scheduler.last_epoch for c in trainer.lr_scheduler_configs],
                lr_hex=[float(g['lr']).hex() for o in trainer.optimizers for g in o.param_groups])

        def on_load_checkpoint(self, trainer, pl_module, checkpoint):
            verify_resume_binding(checkpoint.get('cl89_meta'), ctx.binding)
            meta = checkpoint['cl89_meta']
            if ctx.origin is None or meta['epoch_completed'] != ctx.origin['epoch'] or meta['run_id'] != ctx.origin['run_id']:
                raise ResumeRefused('checkpoint meta does not match the registered resume origin')
            rng = checkpoint.get('cl89_rng')
            if not isinstance(rng, dict):
                raise ResumeRefused('checkpoint has no RNG state')
            # The loader iterator may be created before any later hook (same-SHA 2.6.6 trainer.py line 1046, then fit_loop.py line 276): restore it now.
            ctx.generator.set_state(rng['loader_generator'])
            ctx.pending_rng = rng

        def on_train_epoch_start(self, trainer, pl_module):
            if ctx.stop_watch is not None and ctx.stop_watch.accepted is not None:  # rev10: Lightning should have stopped; a further epoch is a failure
                raise RuntimeError('the trainer began epoch %d after an accepted stop request at epoch %d' % (ctx.completed + 1, ctx.stop_watch.accepted['epoch']))
            if ctx.pending_rng is not None:
                restore_global_rng(ctx.pending_rng, ctx.torch, ctx.np, _cuda_device(pl_module))
                ctx.events({'kind': 'rng_restored', 'at_completed_epoch': ctx.completed})
                ctx.pending_rng = None
            elif ctx.resumed and ctx.completed == ctx.origin['epoch']:
                raise ResumeRefused('resumed run reached its first epoch without restoring RNG state')
            # MultiStepLR milestones count scheduler steps.  An actual state other than expected stops the run so the cause
            # can be looked into: this file's reading of epochs and hooks may be the wrong side.  No step is ever added here.
            for config in trainer.lr_scheduler_configs:
                if config.scheduler.last_epoch != ctx.completed:
                    raise SchedulerMisaligned('actual scheduler last_epoch %d differs from what the entry expects, %d completed epochs; stopping to look into the cause' % (config.scheduler.last_epoch, ctx.completed))

        def on_train_epoch_end(self, trainer, pl_module):
            self._publish(trainer)

        def _publish(self, trainer):
            epoch = ctx.completed + 1
            self._epoch = epoch
            self._name = 'epoch=%03d-%s.ckpt' % (epoch, ctx.branch_id)
            final = os.path.join(ctx.checkpoint_dir, self._name)
            part = final + '.part'
            if os.path.exists(final) or os.path.exists(part):
                raise BudgetStop('refusing to overwrite %s' % final)
            top = getattr(trainer, 'is_global_zero', True)
            if top:
                ctx.guard.before_save(epoch)
            self._in_publish = True
            try:
                trainer.save_checkpoint(part)
            finally:
                self._in_publish = False
            if top:
                digest = lineage_check.sha256_file(part)
                os.rename(part, final)
                if lineage_check.sha256_file(final) != digest:
                    raise BudgetStop('published checkpoint SHA differs from the temporary file: %s' % final)
                replica = mtr_runtime.publish_replica(final, ctx)
                after = ctx.guard.after_save(final, epoch, digest)
                row = {'kind': 'checkpoint_complete', 'run_id': ctx.run_id, 'root_id': ctx.root_id, 'branch_id': ctx.branch_id, 'epoch': epoch,
                       'global_step': trainer.global_step, 'checkpoint_path': final, 'checkpoint_sha256': digest,
                       'prev_same_branch': ctx.prev_ref, 'resume_origin': _origin_ref(ctx.origin),
                       'publication': {'sha_readback': True, 'logical_bytes': after['logical_bytes'], 'allocated_bytes': after['allocated_bytes']}}
                ctx.files.append_row(ctx.lineage_path, row)
                ctx.events({'kind': 'checkpoint_replica', 'epoch': epoch, **replica})
                ctx.guard.post_complete(epoch, digest)
                self._check_prefix()
                ctx.prev_ref = {'checkpoint_sha256': digest, 'epoch': epoch, 'branch_id': ctx.branch_id}
                ctx.saved_epochs.append(epoch)
                ctx.last_complete = {'epoch': epoch, 'checkpoint_path': final, 'checkpoint_sha256': digest, 'global_step': trainer.global_step}
            ctx.completed = epoch
            # rev10: the only place a stop request is read, after save, SHA read-back and the lineage line with its accounting (14:23 point 1).
            if top and ctx.stop_watch is not None and ctx.stop_watch.at_epoch_boundary(epoch):
                trainer.should_stop = True

        def _check_prefix(self):
            """Only the completed prefix is required here; epoch 1 with 99 still to come is normal (note line 16)."""
            rows = ctx.parent_rows + lineage_check.load_lines(ctx.lineage_path)
            rows = [dict(r, _line=i + 1) for i, r in enumerate(rows)]
            problems = lineage_check.check_structure(rows)
            tip = lineage_check.branch_tip(rows, ctx.branch_id)
            problems.extend(lineage_check.check_running_prefix(lineage_check.main_chain(rows, tip['checkpoint_sha256'])))
            if problems:
                raise lineage_check.LineageError('; '.join(problems))

    return EpochPublishCheckpoint()


def binding_config_sha256(values):
    """Config identity for resume and comparison.  Left out: where and under which reservation this run writes, because a
    resume has a new identity, root and reservation, and how long this segment runs, because a stopped run and its
    continuation differ only there.  The whole config file's SHA is recorded as well."""
    kept = {k: v for k, v in values.items() if k not in BINDING_OUT}
    if isinstance(kept.get('mtr'), dict):
        kept['mtr'] = {k: v for k, v in kept['mtr'].items() if k not in ('restart', 'mount_status_path')}
        restart = values['mtr'].get('restart')
        if restart is not None:
            record = json.loads(mtr_runtime.bound(restart).read_bytes())
            migration = record.get('replica_migration')
            if migration is not None:
                if kept['mtr']['replica'] != migration['to']:
                    raise ResumeRefused('Replica migration does not describe the configured destination')
                kept['mtr']['replica'] = migration['from']
    if isinstance(kept.get('segment'), dict):
        kept['segment'] = {'sample_indices_file': kept['segment']['sample_indices_file']}
    return sha256_bytes(json.dumps(kept, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8'))


def recheck_callback(guard):
    return guard.recheck_during_write
