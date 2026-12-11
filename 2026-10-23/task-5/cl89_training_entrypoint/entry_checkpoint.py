#!/usr/bin/env python3
"""CL v0.89 checkpoint publishing and resume checks (prompt section 4.4; RESUME_STATE_PLAN.md).

Order of one save: budget check, write `<name>.part` through BoundedWriter, hash, rename, re-hash the published file,
append the lineage line, post-save accounting.  A failure anywhere before the append leaves no lineage line, so the
file on disk stays unregistered and cannot enter an evaluation set.

The hook points are read from pytorch-lightning 2.1.4 source as side evidence only: the server's version is not known
yet (approval note line 24).  Everything that depends on them must be closed by the server resume and milestone tests."""
import hashlib
import json
import os
import random

import lineage_check
from entry_budget import BoundedWriter, BudgetStop


class ResumeRefused(RuntimeError):
    pass


class SchedulerMisaligned(RuntimeError):
    pass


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


def resolve_resume(lineage_path, checkpoint_path, sha256, run_id):
    """Only a registered checkpoint may be resumed, named by path, SHA and run identity; nothing is ever searched for."""
    if not (checkpoint_path and sha256 and run_id):
        raise ResumeRefused('resume needs --resume-checkpoint, --resume-sha256 and --resume-run-id')
    rows = lineage_check.load_lines(lineage_path)
    problems = lineage_check.check_structure(rows)
    if problems:
        raise ResumeRefused('lineage has problems: %s' % '; '.join(problems))
    for row in lineage_check.checkpoints(rows):
        if row['checkpoint_sha256'] == sha256:
            if os.path.normcase(os.path.abspath(row['checkpoint_path'])) != os.path.normcase(os.path.abspath(checkpoint_path)):
                raise ResumeRefused('path differs from the registered line %d' % row['_line'])
            if row['run_id'] != run_id:
                raise ResumeRefused('run identity differs from the registered line %d' % row['_line'])
            if not os.path.exists(checkpoint_path) or lineage_check.sha256_file(checkpoint_path) != sha256:
                raise ResumeRefused('file SHA differs from the registered line %d' % row['_line'])
            return row
    raise ResumeRefused('checkpoint %s is not registered in RUN_LINEAGE' % sha256)


def build_checkpoint_io(base_class, torch, limit_bytes, recheck):
    """Lightning CheckpointIO plugin: every byte goes through BoundedWriter, and deleting is refused."""

    class BoundedCheckpointIO(base_class):
        def save_checkpoint(self, checkpoint, path, storage_options=None):
            if storage_options:
                raise ValueError('storage_options are not supported')
            with BoundedWriter(str(path), limit_bytes, recheck) as writer:
                try:
                    torch.save(checkpoint, writer)
                except Exception:
                    if writer.stop_error is not None:
                        raise writer.stop_error
                    raise

        def load_checkpoint(self, path, map_location=None):
            return torch.load(path, map_location=map_location or 'cpu', weights_only=False)

        def remove_checkpoint(self, path):
            raise BudgetStop('refusing to delete a checkpoint: %s' % path)

    return BoundedCheckpointIO()


class PublishContext:
    """State shared by the publisher and the recorder: identity, bindings and the completed-epoch count."""

    def __init__(self, torch, np, generator, lineage_path, checkpoint_dir, run_id, branch_id, guard, binding, origin, events):
        self.torch, self.np, self.generator = torch, np, generator
        self.lineage_path, self.checkpoint_dir = lineage_path, checkpoint_dir
        self.run_id, self.branch_id, self.guard = run_id, branch_id, guard
        self.binding, self.origin, self.events = binding, origin, events
        self.completed = origin['epoch'] if origin else 0
        self.prev_ref = None
        self.saved_epochs = []
        self.pending_rng = None
        self.resumed = origin is not None


def _cuda_device(pl_module):
    return getattr(getattr(pl_module, 'device', None), 'type', None) == 'cuda'


def _origin_ref(origin):
    return None if origin is None else {'checkpoint_sha256': origin['checkpoint_sha256'], 'epoch': origin['epoch'],
                                        'branch_id': origin['branch_id']}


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
                ctx.binding, run_id=ctx.run_id, branch_id=ctx.branch_id, checkpoint_name=self._name,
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
            # The loader iterator may be created before any later hook (2.1.4 fit_loop.py line 258): restore it now.
            ctx.generator.set_state(rng['loader_generator'])
            ctx.pending_rng = rng

        def on_train_epoch_start(self, trainer, pl_module):
            if ctx.pending_rng is not None:
                restore_global_rng(ctx.pending_rng, ctx.torch, ctx.np, _cuda_device(pl_module))
                ctx.events({'kind': 'rng_restored', 'at_completed_epoch': ctx.completed})
                ctx.pending_rng = None
            elif ctx.resumed and ctx.completed == ctx.origin['epoch']:
                raise ResumeRefused('resumed run reached its first epoch without restoring RNG state')
            # MultiStepLR milestones count scheduler steps.  A lost step would shift them silently, so stop instead.
            for config in trainer.lr_scheduler_configs:
                if config.scheduler.last_epoch != ctx.completed:
                    raise SchedulerMisaligned('scheduler last_epoch %d != completed epochs %d' % (config.scheduler.last_epoch, ctx.completed))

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
                row = {'kind': 'checkpoint_complete', 'run_id': ctx.run_id, 'branch_id': ctx.branch_id, 'epoch': epoch,
                       'global_step': trainer.global_step, 'checkpoint_path': final, 'checkpoint_sha256': digest,
                       'prev_same_branch': ctx.prev_ref, 'resume_origin': _origin_ref(ctx.origin)}
                lineage_check.append_line(ctx.lineage_path, row)
                self._check_prefix()
                ctx.prev_ref = {'checkpoint_sha256': digest, 'epoch': epoch, 'branch_id': ctx.branch_id}
                ctx.saved_epochs.append(epoch)
                ctx.guard.after_save(final, epoch)
            ctx.completed = epoch

        def _check_prefix(self):
            """Only the completed prefix is required here; epoch 1 with 99 still to come is normal (note line 16)."""
            rows = lineage_check.load_lines(ctx.lineage_path)
            problems = lineage_check.check_structure(rows)
            tip = lineage_check.branch_tip(rows, ctx.branch_id)
            problems.extend(lineage_check.check_running_prefix(lineage_check.main_chain(rows, tip['checkpoint_sha256'])))
            if problems:
                raise lineage_check.LineageError('; '.join(problems))

    return EpochPublishCheckpoint()


def binding_config_sha256(values):
    """Config identity for resume and comparison, leaving out where this run writes; the file SHA is recorded as well."""
    kept = {k: v for k, v in values.items() if k not in ('output_dir', 'write_domain')}
    return sha256_bytes(json.dumps(kept, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8'))


def recheck_callback(guard):
    return guard.recheck_during_write
