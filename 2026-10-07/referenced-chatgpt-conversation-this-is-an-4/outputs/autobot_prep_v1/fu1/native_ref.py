"""Follow-up 1, item 1 (2) and (4)a -- TEST ONLY. The native way of training AutoBot: a pl.Trainer built as UniTraj train.py builds it in non-debug mode
(strategy="ddp", accelerator="gpu", devices=cfg.devices, gradient_clip_val=cfg.grad_clip_norm, profiler="simple"), on the smoke training subset.

  probe : stop when training is about to start (nothing is trained); record the sampler the Trainer really uses and its index sequences for set_epoch(0), (1), (2)
  train : train N epochs and record per-step loss, per-epoch learning rate, per-epoch-end parameters / optimizer state, and the order of every epoch

Launch (all set before the process starts):
  PYTHONHASHSEED=20261013 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled python -B native_ref.py probe|train --spec SPEC --out DIR [--epochs 12]

What is the same as train.py (unitraj/train.py:18-68): set_seed order, model -> train set -> val set, DataLoader(train_set, batch_size=train_batch_size // len(devices),
num_workers=cfg.load_num_workers, drop_last=False, collate_fn=train_set.collate_fn) with NO sampler / shuffle argument, the Trainer arguments named above, trainer.fit().
What differs, and why (none of it touches a repository file):
  * seed and numeric settings are the wrapper's (train_wrapper.set_numeric_state), as the comparison requires identical seed and numeric settings;
  * package initialisation is bypassed with the certified stub (unitraj.models / unitraj.datasets), model and data sets are built directly;
  * the training set is the smoke subset (torch Subset of the AutoBotDataset, collate_fn of the data set);
  * logger=False instead of WandbLogger, no ModelCheckpoint (enable_checkpointing=False), validation and the sanity check are off (limit_val_batches=0,
    num_sanity_val_steps=0), no progress bar / model summary (display callbacks); one recording callback is added;
  * the model class is a test-only subclass of AutoBotEgo whose configure_optimizers calls the ORIGINAL AutoBotEgo.configure_optimizers with the version-compatibility
    adaptation acting on that single call (torch 2.7.1 has no MultiStepLR(verbose=...)). Nothing is rebound for the duration of fit()."""
import os, sys
sys.dont_write_bytecode = True
import argparse, hashlib, json, socket, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; P = HERE.parent; sys.path.insert(0, str(P / 'impl_v2'))
import train_wrapper as tw                                    # asserts the launch environment, installs the certified package stubs, imports AutoBotEgo / AutoBotDataset
import numpy as np, torch, pytorch_lightning as pl
from torch.utils.data import DataLoader, Subset
from torch.optim.lr_scheduler import MultiStepLR as TorchMultiStepLR


class AutoBotEgoCompatForTest(tw.AutoBotEgo):
    """test-only: the adaptation is confined to the one configure_optimizers call made by the Trainer"""
    def configure_optimizers(self):
        module = sys.modules[tw.AutoBotEgo.__module__]; rec = dict(adaptation_needed=not tw.oc.verbose_supported(), calls=0, verbose_passed=None, module=module.__name__, torch=torch.__version__)
        if not rec['adaptation_needed']: ret = tw.AutoBotEgo.configure_optimizers(self)
        else:
            with tw.oc._verbose_dropped(module, rec): ret = tw.AutoBotEgo.configure_optimizers(self)
            assert rec['calls'] == 1
        assert module.__dict__['MultiStepLR'] is TorchMultiStepLR and torch.optim.lr_scheduler.MultiStepLR is TorchMultiStepLR; rec['binding_restored'] = True
        COMPAT.append(rec); return ret
COMPAT = []


class ProbeDone(Exception): pass


def grad_norm(params):
    gs = [p.grad for p in params if p.grad is not None]
    return torch.linalg.vector_norm(torch.stack([torch.linalg.vector_norm(g) for g in gs]))    # same formula as the wrapper's post-clip norm


def loader_desc(trainer, train_ds):
    dl = trainer.train_dataloader; sp = dl.sampler
    return dict(dataloader_type=type(dl).__module__ + '.' + type(dl).__qualname__, sampler=tw.sampler_desc(sp), sampler_epoch_now=sp.epoch, sampler_num_samples=sp.num_samples, sampler_total_size=sp.total_size,
                dataset_len=len(dl.dataset), batch_size=dl.batch_size, loader_drop_last=dl.drop_last, batch_sampler_type=type(dl.batch_sampler).__name__, batch_sampler_drop_last=dl.batch_sampler.drop_last,
                num_workers=dl.num_workers, collate_is_dataset_collate=(getattr(dl.collate_fn, '__func__', None) is type(train_ds).collate_fn and getattr(dl.collate_fn, '__self__', None) is train_ds),
                loader_generator=repr(dl.generator), steps_per_epoch=len(dl))


def trainer_desc(trainer):
    st = trainer.strategy; ac = trainer._accelerator_connector
    return dict(strategy_type=type(st).__module__ + '.' + type(st).__qualname__, accelerator_type=type(trainer.accelerator).__name__, device_ids=list(trainer.device_ids), num_devices=trainer.num_devices, num_nodes=trainer.num_nodes,
                world_size=trainer.world_size, global_rank=trainer.global_rank, use_distributed_sampler=ac.use_distributed_sampler, is_distributed=ac.is_distributed, distributed_sampler_kwargs=trainer.distributed_sampler_kwargs,
                torch_distributed_initialized=torch.distributed.is_initialized(), PL_GLOBAL_SEED=os.environ.get('PL_GLOBAL_SEED'), gradient_clip_val=trainer.gradient_clip_val, gradient_clip_algorithm=str(trainer.gradient_clip_algorithm),
                max_epochs=trainer.max_epochs, callbacks=[type(c).__module__ + '.' + type(c).__qualname__ for c in trainer.callbacks], logger=repr(trainer.logger), strategy_model_type=type(st.model).__module__ + '.' + type(st.model).__qualname__,
                reload_dataloaders_every_n_epochs=trainer.reload_dataloaders_every_n_epochs, overfit_batches=trainer.overfit_batches, accumulate_grad_batches=trainer.accumulate_grad_batches, precision=str(trainer.precision))


class Probe(pl.Callback):
    def __init__(self, out, train_ds, sub_ids): self.out, self.train_ds, self.sub_ids = out, train_ds, sub_ids
    def on_train_start(self, trainer, pl_module):
        dl = trainer.train_dataloader; sp = dl.sampler; rec = dict(trainer=trainer_desc(trainer), loader=loader_desc(trainer, self.train_ds), epochs={})
        for e in (0, 1, 2):
            sp.set_epoch(e); idx = list(iter(sp)); again = list(iter(sp))
            rec['epochs'][str(e)] = dict(set_epoch=e, n=len(idx), indices=idx, indices_sha256=tw.ints_sha(idx), ids_sha256=hashlib.sha256('|'.join(self.sub_ids[j] for j in idx).encode()).hexdigest(),
                                         is_permutation=sorted(idx) == list(range(len(dl.dataset))), same_when_iterated_twice=idx == again)
        sp.set_epoch(0)
        rec['sequences_differ_between_epochs'] = len({rec['epochs'][k]['indices_sha256'] for k in rec['epochs']}) == 3
        rec['epoch0_is_identity_order'] = rec['epochs']['0']['indices'] == list(range(len(dl.dataset)))
        self.out['probe'] = rec; raise ProbeDone()


class Recorder(pl.Callback):
    def __init__(self, run, train_ds, sub_ids, meta): self.run, self.train_ds, self.sub_ids, self.meta = run, train_ds, sub_ids, meta; self.recs = []; self.read_ids = []; self.order = None; self.lr_now = None
    def on_train_start(self, trainer, pl_module):
        opt = trainer.optimizers[0]; sc = trainer.lr_scheduler_configs[0]; assert len(trainer.optimizers) == 1 and len(trainer.lr_scheduler_configs) == 1
        self.meta.update(numeric_state_at_train_start=tw.numeric_state(), trainer=trainer_desc(trainer), loader=loader_desc(trainer, self.train_ds), optim=tw.oc.describe(opt, sc.scheduler, sc.interval, sc.frequency),
                         optim_compat=COMPAT, model_training_mode=pl_module.training, parameters=sum(p.numel() for p in pl_module.parameters()), steps_per_epoch=len(trainer.train_dataloader))
        (self.run / 'run_meta.json').write_text(json.dumps(self.meta, indent=1, default=str))
    def on_train_epoch_start(self, trainer, pl_module):
        sp = trainer.train_dataloader.sampler; self.sampler_epoch = sp.epoch; self.order = list(iter(sp))            # pure function of (n, seed, epoch): reading it does not disturb anything
        self.recs = []; self.read_ids = []; self.lr_now = [g['lr'] for g in trainer.optimizers[0].param_groups]; assert pl_module.training
    def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):
        loss = outputs['loss']; self.read_ids += [str(x) for x in batch['input_dict']['scenario_id']]
        self.recs.append(dict(epoch=trainer.current_epoch + 1, global_step=trainer.global_step, batch=int(batch['batch_size']), loss_hex=tw.f32hex(loss.item()),
                              grad_norm_post_hex=tw.f32hex(grad_norm(list(pl_module.parameters())).item()), lr=self.lr_now))
    def on_train_epoch_end(self, trainer, pl_module):
        epoch = trainer.current_epoch + 1; opt = trainer.optimizers[0]; sched = trainer.lr_scheduler_configs[0].scheduler; m_sha, o_sha = tw.state_sha(pl_module, opt)
        assert self.read_ids == [self.sub_ids[j] for j in self.order], 'samples were not read in the sampler order'
        with (self.run / 'steps.jsonl').open('a') as f: [f.write(json.dumps(r) + '\n') for r in self.recs]
        with (self.run / 'order.jsonl').open('a') as f: f.write(json.dumps(dict(epoch=epoch, sampler_set_epoch=self.sampler_epoch, n=len(self.order), indices=self.order)) + '\n')
        with (self.run / 'epochs.jsonl').open('a') as f: f.write(json.dumps(dict(epoch=epoch, sampler_set_epoch=self.sampler_epoch, order_indices_sha256=tw.ints_sha(self.order), order_ids_sha256=hashlib.sha256('|'.join(self.read_ids).encode()).hexdigest(),
                                                                              model_sha256=m_sha, optimizer_state_sha256=o_sha, lr_during=self.lr_now, lr_after_scheduler_step=[g['lr'] for g in opt.param_groups],
                                                                              scheduler_last_epoch=int(sched.last_epoch), scheduler_step_count=int(sched._step_count), param_groups=len(opt.param_groups),
                                                                              optimizer_state_devices=tw.optimizer_state_devices(opt))) + '\n')
        tw.save_checkpoint(dict(epoch=epoch, model=pl_module.state_dict(), optimizer=opt.state_dict(), scheduler=sched.state_dict(), rng=tw.rng_state()), self.run / f'state_epoch_{epoch:03d}.pt')


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('mode', choices=['probe', 'train']); ap.add_argument('--spec', required=True); ap.add_argument('--out', required=True); ap.add_argument('--epochs', type=int, default=None); a = ap.parse_args()
    run = Path(a.out); run.mkdir(parents=True, exist_ok=False); spec = json.loads(Path(a.spec).read_text()); t0 = time.time()
    assert not torch.cuda.is_initialized(); tw.set_numeric_state(); state0 = tw.numeric_state()
    cfg, diff = tw.build_cfg(spec, 'autobot', None)
    model = AutoBotEgoCompatForTest(cfg)                                                             # train.py: set_seed -> build_model -> train set -> val set
    cwd = os.getcwd(); os.chdir(run)
    train_ds = tw.AutoBotDataset(config=cfg, is_validation=False); val_ds = tw.AutoBotDataset(config=cfg, is_validation=True); os.chdir(cwd)
    tr_ids = [train_ds[i]['scenario_id'] for i in range(len(train_ds))]; [val_ds[i]['scenario_id'] for i in range(len(val_ds))]       # the wrapper reads every record once as well
    keep = set(spec['train_subset_ids']); tr_idx = [i for i, s in enumerate(tr_ids) if s in keep]; assert len(tr_idx) == len(keep); sub_ids = [tr_ids[i] for i in tr_idx]
    order_sha = hashlib.sha256('|'.join(sub_ids).encode()).hexdigest()
    devices = list(cfg.devices); train_batch_size = max(int(cfg['train_batch_size']) // len(devices), 1)                             # train.py:27
    train_loader = DataLoader(Subset(train_ds, tr_idx), batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False, collate_fn=train_ds.collate_fn)   # train.py:42-44
    loader_before = dict(sampler_type=type(train_loader.sampler).__name__, batch_size=train_loader.batch_size, drop_last=train_loader.drop_last)
    meta = dict(mode=a.mode, model='autobot', numeric_state_before_build=state0, order_sha=order_sha, train_samples=len(tr_idx), config_diff_vs_cert=diff, cfg_devices=devices, train_batch_size=train_batch_size,
                loader_as_built_by_train_py=loader_before, torch=torch.__version__, lightning=pl.__version__, code_sha256=dict(tw.code_sha256(a.spec), **{'native_ref.py': tw.file_sha(__file__)}),
                machine_fields=dict(hostname=socket.gethostname(), pid=os.getpid(), run_dir=str(run), started_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), argv=sys.argv))
    out = {}
    cb = Probe(out, train_ds, sub_ids) if a.mode == 'probe' else Recorder(run, train_ds, sub_ids, meta)
    trainer = pl.Trainer(max_epochs=(int(cfg['max_epochs']) if a.mode == 'probe' else a.epochs), logger=False, devices=devices, gradient_clip_val=cfg['grad_clip_norm'], accelerator='gpu', profiler='simple', strategy='ddp',
                         callbacks=[cb], enable_checkpointing=False, num_sanity_val_steps=0, limit_val_batches=0, enable_progress_bar=False, enable_model_summary=False)
    try:
        trainer.fit(model=model, train_dataloaders=train_loader)
        assert a.mode == 'train'
    except ProbeDone:
        assert a.mode == 'probe'
    if a.mode == 'probe':
        meta.update(out['probe'], numeric_state_after=tw.numeric_state(), optim_compat=COMPAT, trained_steps=int(trainer.global_step), dataset_base_order_first8=sub_ids[:8])
        (run / 'native_sampler_probe.json').write_text(json.dumps(meta, indent=1, default=str)); print('PROBE_DONE steps', trainer.global_step, json.dumps(meta['loader']), flush=True)
    else:
        (run / 'timing.json').write_text(json.dumps(dict(total_seconds=time.time() - t0, finished_epoch=int(trainer.current_epoch), global_step=int(trainer.global_step), peak_gpu_MiB=torch.cuda.max_memory_allocated() / 2 ** 20), indent=1))
        print('DONE native epochs', trainer.current_epoch, 'steps', trainer.global_step, flush=True)


if __name__ == '__main__': main()
