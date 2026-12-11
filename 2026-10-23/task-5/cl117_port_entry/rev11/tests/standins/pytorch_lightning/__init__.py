"""STAND-IN for pytorch_lightning: a small loop whose hook order copies 2.1.4 fit_loop.py lines 258, 323, 337, 341, 372-382.
It is not Lightning and proves nothing about any Lightning version.  Environment switches let tests provoke cases:
CL89_STANDIN_STOP_AFTER_EPOCHS, CL89_STANDIN_STOP_AFTER_STEPS, CL89_STANDIN_PREFETCH, CL89_STANDIN_DROP_SCHEDULER_STEP.
CL v0.99: `should_stop` set in on_train_epoch_end ends the loop before the next epoch, as the same-SHA 2.6.6 fit_loop.py lines
173-198 (done) and 471-500 (on_advance_end) read; CL99_STANDIN_IGNORE_SHOULD_STOP provokes a trainer that does not honour it."""
import os
import random
import types
import warnings

import numpy as np
import torch

from . import callbacks, loggers, plugins  # noqa: F401
from .callbacks import Checkpoint

LAST = {}


def seed_everything(seed, workers=False):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    LAST['seed_everything'] = {'seed': seed, 'workers': workers}
    return seed


class LightningModule(torch.nn.Module):
    @property
    def device(self):
        return torch.device('cpu')


class _Prefetching:
    """Fetches ahead like a prefetching data fetcher, so a batch can be fetched without ever entering a step."""

    def __init__(self, loader, ahead):
        self.it = iter(loader)
        self.ahead = ahead
        self.buffer = []
        self.done = False

    def _fill(self):
        while not self.done and len(self.buffer) < self.ahead + 1:
            try:
                self.buffer.append(next(self.it))
                LAST['fetched_batches'] = LAST.get('fetched_batches', 0) + 1
            except StopIteration:
                self.done = True

    def __next__(self):
        self._fill()
        if not self.buffer:
            raise StopIteration
        return self.buffer.pop(0)


class Trainer:
    def __init__(self, **kwargs):
        self.kwargs = kwargs
        LAST['kwargs'] = kwargs
        self.precision = os.environ.get('CL94_STANDIN_PRECISION_RESOLVES_TO') or kwargs.get('precision')
        self.accumulate_grad_batches = kwargs.get('accumulate_grad_batches')
        LAST['fetched_batches'] = 0
        cbs = list(kwargs.get('callbacks') or [])
        self.callbacks = [c for c in cbs if not isinstance(c, Checkpoint)] + [c for c in cbs if isinstance(c, Checkpoint)]
        self.checkpoint_callbacks = [c for c in cbs if isinstance(c, Checkpoint)]
        if os.environ.get('CL94_STANDIN_EXTRA_MODEL_CHECKPOINT'):
            self.checkpoint_callbacks = self.checkpoint_callbacks + [Checkpoint()]
        if self.checkpoint_callbacks and kwargs.get('enable_checkpointing') is False:
            raise ValueError('checkpoint callback with enable_checkpointing=False')
        self.io = (kwargs.get('plugins') or [None])[0]
        self.global_step = 0
        self.should_stop = False
        self.current_epoch = 0
        self.global_rank = 0
        self.is_global_zero = True
        self.optimizers = []
        self.lr_scheduler_configs = []
        self.train_dataloader = None
        self.model = None
        if kwargs.get('deterministic') is True:
            torch.use_deterministic_algorithms(True)
        elif kwargs.get('deterministic') == 'warn':
            torch.use_deterministic_algorithms(True, warn_only=True)

    def _hook(self, name, *args, only=None):
        for cb in self.callbacks:
            if only is None or isinstance(cb, Checkpoint) == only:
                hook = getattr(cb, name, None)
                if hook is not None:
                    hook(self, self.model, *args)

    def save_checkpoint(self, path):
        state = {'epoch': self.current_epoch, 'global_step': self.global_step, 'pytorch-lightning_version': 'standin',
                 'state_dict': self.model.state_dict(), 'loops': {'fit_loop': {'completed_epoch': self.current_epoch}}, 'callbacks': {},
                 'optimizer_states': [o.state_dict() for o in self.optimizers],
                 'lr_schedulers': [c.scheduler.state_dict() for c in self.lr_scheduler_configs]}
        self._hook('on_save_checkpoint', state)
        self.io.save_checkpoint(state, path)

    def _wrap_loader(self, loader):
        if self.kwargs.get('strategy') != 'ddp':
            return loader
        sampler = torch.utils.data.DistributedSampler(loader.dataset, num_replicas=1, rank=0,
                                                      shuffle=not isinstance(loader.sampler, torch.utils.data.SequentialSampler))
        return torch.utils.data.DataLoader(loader.dataset, batch_size=loader.batch_size, sampler=sampler, num_workers=loader.num_workers,
                                           drop_last=loader.drop_last, collate_fn=loader.collate_fn, generator=loader.generator)

    def fit(self, model, train_dataloaders=None, val_dataloaders=None, datamodule=None, ckpt_path=None):
        LAST.update(fit_called=True, val_dataloaders=val_dataloaders, ckpt_path=ckpt_path, datamodule=datamodule)
        self.model = model
        try:
            self._fit(model, train_dataloaders, ckpt_path)
        except BaseException as exc:
            self._hook('on_exception', exc)
            raise

    def _fit(self, model, loader, ckpt_path):
        optimizers, schedulers = model.configure_optimizers()
        self.optimizers = optimizers
        self.lr_scheduler_configs = [types.SimpleNamespace(scheduler=s) for s in schedulers]
        start = 0
        if ckpt_path is not None:
            state = self.io.load_checkpoint(ckpt_path)
            self._hook('on_load_checkpoint', state)
            model.load_state_dict(state['state_dict'])
            for opt, saved in zip(optimizers, state['optimizer_states']):
                opt.load_state_dict(saved)
            for cfg, saved in zip(self.lr_scheduler_configs, state['lr_schedulers']):
                cfg.scheduler.load_state_dict(saved)
            self.global_step = state['global_step']
            start = state['epoch'] + 1
            if os.environ.get('CL89_STANDIN_DROP_SCHEDULER_STEP'):
                # A checkpoint whose scheduler is one step behind: bound source order saves after the step (see below).
                # What real Lightning does on restart is what the server milestone test must find out; this is not evidence about it.
                for cfg in self.lr_scheduler_configs:
                    cfg.scheduler.last_epoch -= 1
        loader = self._wrap_loader(loader)
        self.train_dataloader = loader
        ahead = int(os.environ.get('CL89_STANDIN_PREFETCH', '1'))
        it = _Prefetching(loader, ahead)  # setup_data creates the iterator before on_train_start
        self._hook('on_train_start')
        stop_epochs = os.environ.get('CL89_STANDIN_STOP_AFTER_EPOCHS')
        last = min(self.kwargs['max_epochs'], int(stop_epochs)) if stop_epochs else self.kwargs['max_epochs']
        stop_steps = os.environ.get('CL89_STANDIN_STOP_AFTER_STEPS')
        clip = self.kwargs.get('gradient_clip_val')
        for epoch in range(start, last):
            self.current_epoch = epoch
            sampler = getattr(self.train_dataloader, 'sampler', None)
            if callable(getattr(sampler, 'set_epoch', None)):
                sampler.set_epoch(epoch)
            self._hook('on_train_epoch_start')
            if epoch > start:
                it = _Prefetching(loader, ahead)
            batch_idx = 0
            while True:
                try:
                    batch = next(it)
                except StopIteration:
                    break
                self._hook('on_train_batch_start', batch, batch_idx)
                loss = model.training_step(batch, batch_idx)
                for opt in optimizers:
                    opt.zero_grad()
                loss.backward()
                if clip:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), clip)
                for opt in optimizers:
                    opt.step()
                self.global_step += 1
                if batch_idx + 1 == len(loader):
                    # Order of the bound 2.6.6 training_epoch_loop.py lines 360-362 before line 375: the epoch-interval step comes first.
                    for cfg in self.lr_scheduler_configs:
                        cfg.scheduler.step()
                self._hook('on_train_batch_end', {'loss': loss.detach()}, batch, batch_idx)
                batch_idx += 1
                if stop_steps and self.global_step >= int(stop_steps):
                    self._hook('on_train_end')
                    return
            self._hook('on_train_epoch_end', only=False)
            self._hook('on_train_epoch_end', only=True)
            if self.should_stop and not os.environ.get('CL99_STANDIN_IGNORE_SHOULD_STOP'):
                break
        self._hook('on_train_end')
