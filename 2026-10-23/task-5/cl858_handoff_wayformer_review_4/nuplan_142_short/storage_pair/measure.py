"""One 142 MIG benchmark, using the deployed MTR model and existing nuPlan reader."""
import hashlib
import json
import os
import random
import sys
import time
from pathlib import Path

root = Path('/tmp3/thsxw_mtr_formal')
trial = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
entry = root / 'nuplan_short_20261202_a/entry'
control = root / 'control/cl829-mtr-nuplan-s20261006'
local = trial / 'sample1024'
nas = Path('/home/thsxw/labdrive_home/cl820_sample1024')
seed = 20261006
config = control / 'MTR_NUPLAN_S20261006_NAS_A0002.json'
assert hashlib.sha256(config.read_bytes()).hexdigest() == '844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24'
doc = json.loads(config.read_bytes())
values = {k: item['value'] for k, item in doc['fields'].items()}
values['mtr'] = doc['mtr']
sys.path[:0] = [str(entry), str(trial)]
import train_entry as formal
import entry_determinism

which, visit = sys.argv[1:]
source = {'local': local, 'nas': nas}[which]
rt = formal.load_runtime(values)
from trial_data import ExistingTrainingCache
torch = rt.torch
assert torch.cuda.device_count() == 1
cfg = formal.resolve_model_config(rt, values)
entry_determinism.apply_mode(torch, values['deterministic'], values['benchmark'])
torch.set_float32_matmul_precision(values['float32_matmul_precision'])
entry_determinism.seed_all(seed, torch, rt.np, rt.pl)
dataset = ExistingTrainingCache(source, 'f3ef008b1b0f48c9badf42ed1460cff2c93f42f66d71671c37541fc84f840756', '0.h5', 768)
assert len(dataset) == 1024
order = list(range(len(dataset)))
random.Random(seed).shuffle(order)
model = rt.build_model(cfg)
initial = hashlib.sha256()
for tensor in model.state_dict().values():
    initial.update(tensor.detach().cpu().contiguous().numpy().tobytes())
loader = rt.DataLoader(rt.Subset(dataset, order * 2), batch_size=64, num_workers=8, pin_memory=values['pin_memory'],
                       collate_fn=dataset.collate_fn, generator=torch.Generator().manual_seed(seed))
class Clock(rt.pl.Callback):
    def on_train_start(self, trainer, module):
        torch.cuda.synchronize()
        self.t = [time.monotonic()]
    def on_train_batch_end(self, trainer, module, outputs, batch, batch_idx):
        torch.cuda.synchronize()
        self.t.append(time.monotonic())

clock = Clock()
trainer = rt.pl.Trainer(accelerator='gpu', devices=1, max_epochs=1, precision=values['precision'],
                        accumulate_grad_batches=4, deterministic=True, benchmark=False,
                        gradient_clip_val=cfg.method.grad_clip_norm, logger=False, enable_checkpointing=False,
                        enable_progress_bar=False, enable_model_summary=False, num_sanity_val_steps=0, limit_val_batches=0,
                        callbacks=[clock], default_root_dir=os.environ['TMPDIR'])
if visit == 'first':
    with (source / '0.h5').open('rb') as f:
        os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
trainer.fit(model, train_dataloaders=loader)
assert len(clock.t) == 33 and trainer.global_step == 8
print('PAIR', json.dumps(dict(source=which,visit=visit,initial=initial.hexdigest(),order=hashlib.sha256(str(order).encode()).hexdigest(),
      seconds=[b-a for a,b in zip(clock.t,clock.t[1:])], samples_s=28*64/(clock.t[-1]-clock.t[4]),
      all_s=2048/(clock.t[-1]-clock.t[0]))), flush=True)
