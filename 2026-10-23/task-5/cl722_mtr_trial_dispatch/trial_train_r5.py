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
