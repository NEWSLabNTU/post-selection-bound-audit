"""Run one released MTR loader epoch and retain partial timings on CUDA OOM."""

import contextlib

import pytorch_lightning as pl
import torch

from trial_stats import summary
from trial_train_r5 import TimedDataLoader, TrainingObservation, accept_legacy_scheduler_verbosity


class FullPassObservation(TrainingObservation):
    def __init__(self, batch, polylines, warmup):
        super().__init__(batch, polylines, warmup)
        self.completed = 0
        self.training_started = False
        self.failed_step = None
        self.peaks = {'allocated': {'bytes': 0, 'step': None}, 'reserved': {'bytes': 0, 'step': None}}

    def observe_peaks(self, step):
        current = {'allocated': torch.cuda.max_memory_allocated(), 'reserved': torch.cuda.max_memory_reserved()}
        for name, value in current.items():
            if value > self.peaks[name]['bytes']:
                self.peaks[name] = {'bytes': value, 'step': step}

    def on_train_start(self, trainer, model):
        super().on_train_start(trainer, model)
        self.training_started = True
        self.observe_peaks(None)

    def on_train_batch_end(self, trainer, model, outputs, batch, batch_idx):
        super().on_train_batch_end(trainer, model, outputs, batch, batch_idx)
        self.completed = batch_idx + 1
        self.observe_peaks(batch_idx)

    def on_exception(self, trainer, model, exception):
        super().on_exception(trainer, model, exception)
        if isinstance(exception, torch.cuda.OutOfMemoryError):
            self.failed_step = self.completed if self.training_started else None
            self.observe_peaks(self.failed_step)


def train_full_pass(model, data, root, batch, polylines, workers, warmup, grad_clip, seed):
    records = len(data)
    if records != 15772 or workers != 8 or warmup != 4:
        raise ValueError(f'Unexpected full-pass settings: records={records}, workers={workers}, warmup={warmup}')
    steps, dropped = divmod(records, batch)
    options = {'prefetch_factor': 2, 'num_workers': workers, 'drop_last': True, 'shuffle': False}
    generator = torch.Generator().manual_seed(seed)
    loader = TimedDataLoader(data, batch_size=batch, collate_fn=data.collate_fn, generator=generator, **options)
    observation = FullPassObservation(batch, polylines, warmup)
    trainer = pl.Trainer(accelerator='gpu', devices=1, precision='32-true', max_epochs=1, max_steps=steps,
                         default_root_dir=str(root), gradient_clip_val=grad_clip, gradient_clip_algorithm='norm',
                         logger=False, enable_checkpointing=False, enable_progress_bar=False,
                         enable_model_summary=False, num_sanity_val_steps=0, limit_val_batches=0,
                         callbacks=[observation])
    result = {'batch_size': batch, 'polylines': polylines, 'workers': workers, 'prefetch_per_worker': 2,
              'available_records': records, 'drop_last_tail_records': dropped, 'requested_steps': steps,
              'warmup_steps': warmup, 'precision': '32-true/medium-fp32-matmul',
              'gradient_clip_norm': grad_clip, 'batch_transfer_boundary': 'compute begins after Lightning device transfer',
              'oom_step_index': None, 'step_index_base': 0}
    torch.cuda.reset_peak_memory_stats()
    try:
        with accept_legacy_scheduler_verbosity():
            trainer.fit(model, train_dataloaders=loader)
    except torch.cuda.OutOfMemoryError as exc:
        step = observation.failed_step
        if step is None:
            observation.observe_peaks(None)
        result.update(status='oom', error=str(exc), oom_step_index=step,
                      oom_phase='batch_or_transfer' if step is not None and step < steps else 'setup_or_teardown')
    else:
        observation.observe_peaks(None)
        if observation.completed != steps or len(observation.rows) != steps - warmup:
            raise RuntimeError(f'Expected {steps} steps and {steps - warmup} timings, '
                               f'observed {observation.completed} and {len(observation.rows)}')
        result['status'] = 'complete'
    finally:
        observation.finish_trace()
        if observation.optimizer_hook is not None:
            observation.optimizer_hook.remove()
        with contextlib.suppress(AttributeError):
            data.close_files()
    rows = observation.rows
    result.update(completed_steps=observation.completed, completed_measured_steps=len(rows), rows=rows,
                  native_calls=sorted(observation.calls), peaks=observation.peaks,
                  wait_s=summary([row['wait_s'] for row in rows]) if rows else None,
                  compute_s=summary([row['compute_s'] for row in rows]) if rows else None)
    return result
