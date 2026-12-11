"""CL465 supp03 measurement pilot (pilot_wf3.py + several H5 batches; NOT a formal run)
--dataset may be a comma-separated list of product dir names; --h5-from is the common parent of the source products.: Wayformer native model/dataset/collate, batch 128, one H5 batch, ~300 steps.

Mirrors upstream unitraj/train.py (build_model, build_dataset, DataLoader args, Trainer gradient clip) and the AutoBot
formal entry settings on 241 (precision 32-true, float32_matmul_precision 'medium', strict determinism, strategy auto,
no validation loader, no sanity steps, logger off, 4 workers, shuffle off, drop_last False).
Harness-only differences (no model code or training config touched): max_steps cap, h5_path prefix remap (as the
AutoBot entry's h5_path_map), timing/memory callback, nvidia-smi sampler thread, one checkpoint saved at the end.
usage: python -B pilot_wf.py --unitraj-root R --data-root D --dataset NAME --h5-from P --out DIR --steps 300 --tag T --smi-gpu IDX
"""
import argparse, json, math, os, subprocess, sys, threading, time

ap = argparse.ArgumentParser()
ap.add_argument('--unitraj-root', required=True)
ap.add_argument('--data-root', required=True)
ap.add_argument('--dataset', required=True)
ap.add_argument('--h5-from', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--steps', type=int, default=300)
ap.add_argument('--tag', required=True)
ap.add_argument('--smi-gpu', required=True, help='physical GPU index for nvidia-smi sampling')
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--precision', default='32-true')
ap.add_argument('--batch', type=int, default=128)
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--deterministic', choices=('on', 'off'), default='on')
a = ap.parse_args()
assert a.seed not in (20261006, 20261007, 20261008)
os.makedirs(a.out, exist_ok=False)
sys.path.insert(0, a.unitraj_root)

import numpy as np
import torch
import pytorch_lightning as pl
from torch.utils.data import DataLoader
from hydra import initialize_config_dir, compose
from omegaconf import OmegaConf

torch.set_float32_matmul_precision('medium')  # upstream train.py line 4; AutoBot entry value 'medium'
# Route loading (as the CL117 rev11 / CL122 E2 route): register the three packages as empty namespaces so that
# unitraj/__init__, datasets/__init__ and models/__init__ (which pull FMAE -> natten, MTR, SMART) are not executed.
import types
for _name, _rel in (('unitraj', 'unitraj'), ('unitraj.datasets', 'unitraj/datasets'), ('unitraj.models', 'unitraj/models')):
    _m = types.ModuleType(_name); _m.__path__ = [os.path.join(a.unitraj_root, _rel)]; sys.modules[_name] = _m
from unitraj.datasets.wayformer_dataset import WayformerDataset
from unitraj.models.wayformer.wayformer import Wayformer
from unitraj.utils.utils import set_seed


def build_model(config):  # same body as unitraj/models/__init__.py build_model, Wayformer entry only
    assert config.method.model_name == 'wayformer'
    return Wayformer(config=config)


def build_dataset(config, val=False):  # same body as unitraj/datasets/__init__.py build_dataset, Wayformer entry only
    assert config.method.model_name == 'wayformer'
    return WayformerDataset(config=config, is_validation=val)

EV = open(os.path.join(a.out, 'events.jsonl'), 'a', encoding='utf-8')
def ev(**k):
    k['t'] = time.time(); EV.write(json.dumps(k, default=str) + '\n'); EV.flush()

DSETS = a.dataset.split(',')
with initialize_config_dir(version_base=None, config_dir=os.path.join(a.unitraj_root, 'unitraj', 'configs')):
    cfg = compose(config_name='config', overrides=[
        'method=wayformer', 'exp_name=cl464-pilot-%s' % a.tag, 'seed=%d' % a.seed, 'debug=False', 'devices=[0]',
        'load_num_workers=%d' % a.workers, 'use_cache=True', 'cache_path=%s' % a.data_root,
        'train_data_path=[%s]' % ','.join('/' + d for d in DSETS), 'val_data_path=[/%s]' % DSETS[0],
        'max_data_num=[%s]' % ','.join('null' for _ in DSETS), 'starting_frame=[%s]' % ','.join('0' for _ in DSETS)])
OmegaConf.set_struct(cfg, False)
cfg.method.train_batch_size = a.batch  # batch is a pre-launch choice (plan v1.0 :319, :414)
cfg = OmegaConf.merge(cfg, cfg.method)  # upstream train.py line 20
ev(kind='config', cfg=OmegaConf.to_container(cfg, resolve=True))

os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
DET = a.deterministic == 'on'
if DET:
    torch.use_deterministic_algorithms(True, warn_only=False)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
else:  # supp02 ruling 2: strict determinism may be switched off, benchmark may be on
    torch.use_deterministic_algorithms(False)
    torch.backends.cudnn.deterministic = False
    torch.backends.cudnn.benchmark = True
set_seed(cfg.seed)

info = dict(kind='env', python=sys.version, torch=torch.__version__, torch_cuda=torch.version.cuda,
            cudnn=torch.backends.cudnn.version(), cuda_available=torch.cuda.is_available(),
            device_count=torch.cuda.device_count(), arch_list=torch.cuda.get_arch_list(),
            devices=[torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())],
            capability=[torch.cuda.get_device_capability(i) for i in range(torch.cuda.device_count())],
            float32_matmul_precision=torch.get_float32_matmul_precision(),
            matmul_allow_tf32=torch.backends.cuda.matmul.allow_tf32, cudnn_allow_tf32=torch.backends.cudnn.allow_tf32,
            deterministic=torch.are_deterministic_algorithms_enabled(),
            CUDA_VISIBLE_DEVICES=os.environ.get('CUDA_VISIBLE_DEVICES'), CUBLAS_WORKSPACE_CONFIG=os.environ.get('CUBLAS_WORKSPACE_CONFIG'),
            PYTHONBREAKPOINT=os.environ.get('PYTHONBREAKPOINT'), pl=pl.__version__)
info['loaded_unitraj_modules'] = sorted(k for k in sys.modules if k.startswith('unitraj'))
info['natten_loaded'] = 'natten' in sys.modules
ev(**info); print(json.dumps(info), flush=True)

model = build_model(cfg)
train_set = build_dataset(cfg)
remapped = 0
for k, v in train_set.data_loaded.items():
    p = v['h5_path']
    if p.startswith(a.h5_from):
        prod = os.path.basename(os.path.dirname(p)); assert prod in DSETS, p
        v['h5_path'] = os.path.join(a.data_root, prod, os.path.basename(p)); remapped += 1
ev(kind='dataset', n=len(train_set), remapped=remapped, example=next(iter(train_set.data_loaded.values())))
train_batch_size = max(cfg.method['train_batch_size'] // len(cfg.devices), 1)
train_loader = DataLoader(train_set, batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False,
                          collate_fn=train_set.collate_fn)
ev(kind='loader', batch_size=train_batch_size, workers=cfg.load_num_workers, steps_per_epoch=len(train_loader),
   params=sum(p.numel() for p in model.parameters()))

smi = []
stop = threading.Event()
def sampler():
    q = ['nvidia-smi', '-i', a.smi_gpu, '--query-gpu=timestamp,memory.used,utilization.gpu', '--format=csv,noheader,nounits']
    while not stop.is_set():
        try:
            smi.append(subprocess.run(q, capture_output=True, text=True, timeout=10).stdout.strip())
        except Exception as e:
            smi.append('ERR %r' % e)
        stop.wait(1.0)
th = threading.Thread(target=sampler, daemon=True); th.start()


class Meter(pl.Callback):
    def __init__(self):
        self.rows, self.t_end, self.t0 = [], None, None
        self.gnorm = None
    def on_before_optimizer_step(self, trainer, pl_module, optimizer):
        gs = [p.grad.detach().float().norm() for p in pl_module.parameters() if p.grad is not None]
        self.gnorm = float(torch.norm(torch.stack(gs))) if gs else None
    def on_train_batch_start(self, trainer, pl_module, batch, batch_idx):
        torch.cuda.synchronize(); self.t0 = time.perf_counter()
        self.wait = (self.t0 - self.t_end) if self.t_end is not None else None
    def on_train_batch_end(self, trainer, pl_module, outputs, batch, batch_idx):
        torch.cuda.synchronize(); t = time.perf_counter()
        loss = outputs['loss'] if isinstance(outputs, dict) else outputs
        lv = float(loss.detach().cpu())
        r = dict(step=trainer.global_step, batch_idx=batch_idx, epoch=trainer.current_epoch, compute_s=t - self.t0,
                 data_wait_s=self.wait, loss=lv, finite=math.isfinite(lv), bs=int(batch['batch_size']),
                 max_alloc=torch.cuda.max_memory_allocated(), max_reserved=torch.cuda.max_memory_reserved(),
                 lr=trainer.optimizers[0].param_groups[0]['lr'], grad_norm_preclip=self.gnorm,
                 grad_finite=(self.gnorm is not None and math.isfinite(self.gnorm)))
        self.rows.append(r); self.t_end = t
        if len(self.rows) % 25 == 0 or len(self.rows) <= 3:
            print(json.dumps(r), flush=True)


meter = Meter()
trainer = pl.Trainer(max_epochs=cfg.method.max_epochs, max_steps=a.steps, logger=False, devices=cfg.devices,
                     accelerator='gpu', strategy='auto', precision=a.precision, deterministic=DET, benchmark=not DET,
                     gradient_clip_val=cfg.method.grad_clip_norm, num_sanity_val_steps=0, enable_checkpointing=False,
                     limit_val_batches=0, callbacks=[meter], enable_progress_bar=False)
ev(kind='trainer', matmul_allow_tf32=torch.backends.cuda.matmul.allow_tf32, cudnn_allow_tf32=torch.backends.cudnn.allow_tf32,
   deterministic=torch.are_deterministic_algorithms_enabled())
t_fit = time.perf_counter()
status = 'ok'
try:
    trainer.fit(model=model, train_dataloaders=train_loader)
except Exception as e:
    status = 'error: %r' % e
    import traceback; traceback.print_exc()
wall = time.perf_counter() - t_fit
stop.set(); th.join(timeout=5)

with open(os.path.join(a.out, 'steps.jsonl'), 'w', encoding='utf-8') as f:
    for r in meter.rows: f.write(json.dumps(r) + '\n')
with open(os.path.join(a.out, 'nvidia_smi_samples.csv'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(smi) + '\n')
ck = os.path.join(a.out, 'pilot_last.ckpt')
try:
    trainer.save_checkpoint(ck)
except Exception as e:
    ck = 'save failed: %r' % e

rows = meter.rows
tail = rows[20:]
def mean(x): return sum(x) / len(x) if x else None
iters = [r['compute_s'] + (r['data_wait_s'] or 0) for r in tail]
mem_smi = []
util = []
for s in smi:
    parts = [p.strip() for p in s.split(',')]
    if len(parts) == 3:
        try: mem_smi.append(float(parts[1]))
        except ValueError: pass
        try: util.append(float(parts[2]))
        except ValueError: pass
summ = dict(kind='summary', tag=a.tag, status=status, steps=len(rows), wall_fit_s=wall,
            mean_iter_s_after20=mean(iters), mean_compute_s_after20=mean([r['compute_s'] for r in tail]),
            mean_data_wait_s_after20=mean([r['data_wait_s'] for r in tail if r['data_wait_s'] is not None]),
            median_iter_s_after20=sorted(iters)[len(iters) // 2] if iters else None,
            max_memory_allocated=torch.cuda.max_memory_allocated(), max_memory_reserved=torch.cuda.max_memory_reserved(),
            nvidia_smi_peak_mib=max(mem_smi) if mem_smi else None, nvidia_smi_samples=len(smi),
            gpu_util_mean=mean(util), gpu_util_samples=len(util),
            all_loss_finite=all(r['finite'] for r in rows), all_grad_finite=all(r['grad_finite'] for r in rows),
            waits_over_0p5=sum(1 for r in tail if (r['data_wait_s'] or 0) > 0.5), waits_over_0p5_sum_s=sum((r['data_wait_s'] or 0) for r in tail if (r['data_wait_s'] or 0) > 0.5),
            precision=a.precision, batch=a.batch, workers=a.workers, deterministic=a.deterministic, loss_step300=rows[299]['loss'] if len(rows) >= 300 else None, steps_per_epoch=len(train_loader), first_loss=rows[0]['loss'] if rows else None,
            last_loss=rows[-1]['loss'] if rows else None, checkpoint=ck,
            matmul_allow_tf32=torch.backends.cuda.matmul.allow_tf32, cudnn_allow_tf32=torch.backends.cudnn.allow_tf32,
            float32_matmul_precision=torch.get_float32_matmul_precision())
ev(**summ)
with open(os.path.join(a.out, 'summary.json'), 'w', encoding='utf-8') as f: json.dump(summ, f, indent=1)
print('SUMMARY ' + json.dumps(summ), flush=True)
