# ORDER REVIEW PACKET v1 — CL110: training sample order (cross-family consultation)

Section A was written by the forwarding agent. It states facts only, and each fact names its source. Section B holds the attachments. Each heading gives the file path and SHA-256. Excerpts carry the file's line numbers as a `NNNNN| ` prefix on each line; that prefix is the only change made to them. Section C holds the questions.

Path conventions:
- Paths are relative to the project root `task-5/` unless they start with `NL/`.
- `NL/` stands for the local folder that holds the frozen protocol.
- `UNI/` stands for `readonly_consumer_binding_20261026/originals/project/unitraj/`, a local copy of the upstream UniTraj source.

Most source documents are in Chinese and are quoted unchanged.

## A. Background (facts only, each with its source)

### A1. Research question and the predictor's role

- **Question.** The study audits whether post-hoc exact full-outside-swap oracle headroom, under a fixed agent input budget, can be realised by executable policies that use no future ground truth (`NL/EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` lines 10 and 14–15; excerpt B6a).
- **Predictor.** AutoBot is the primary confirmation model, with `K=14` non-target agents and 15 configured slots including the target (V1_2 lines 128 and 135). Upstream `autobot.yaml` sets `max_num_agents: 15` (B3). The implementation is UniTraj; the formal config binds `unitraj_root` and `method_yaml` to a UniTraj source tree (`cl107_formal_v3/FORMAL_CONFIG_v3_DRAFT.json`, fields `unitraj_root` and `method_yaml`).
- **Same frozen predictor.** The predictor is trained, then frozen, and every policy is compared on the same frozen predictor. This is the authors' statement in the CL110 instruction. V1_2 line 51 requires all policies of one model to use the same windows and the same scoring frames.
- **Minimum usability gate.** Each formal checkpoint must pass a minimum usability gate before entering the headroom study (V1_2 lines 143–150; excerpt B6a):
  - repeat-forward stability;
  - on dev matched, Top-1 ADE better than constant velocity, and minADE@6 better than a frozen simple multimodal reference, with the paired vehicle-day bootstrap 95% upper bound < 0.
  - Line 150 says this only excludes clearly failed models.

### A2. Training configuration

All values in this list come from fields of `cl107_formal_v3/FORMAL_CONFIG_v3_DRAFT.json` (SHA-256 b0822be1e99fb0ea86dba1551d7e5060951b62a18a714d1357171d20a50e2f4d):

| Setting | Field | Value |
|---|---|---|
| Card | `devices` | [0] |
| Strategy | `strategy` | `auto` |
| Epochs | `max_epochs` | 100 |
| Batch size | `train_batch_size` | 128 |
| Learning rate | `learning_rate` | 0.00075 (`lr_scale_with_batch` = False) |
| Gradient accumulation | `accumulate_grad_batches` | 1 |
| Precision | `precision` | `32-true` |
| Matmul precision | `float32_matmul_precision` | `medium` |
| Seed | `seed` | 20261006 |
| Follow-up seeds | `seed_policy.required_followups` | [20261007, 20261008] |
| Shuffle | `train_shuffle` | False |
| Workers | `load_num_workers` | 4 |
| Drop last batch | `drop_last` | False |
| Sanity validation steps | `num_sanity_val_steps` | 0 |
| Checkpoint monitor | `checkpoint_monitor` | null |
| Determinism environment | `required_process_env` | `CUBLAS_WORKSPACE_CONFIG=:4096:8`, `PYTHONHASHSEED=20261006` |

The remaining rules come from other files. They are not config fields.

- **No validation during training.** `plan_2026-10-31_first_training/RESEARCH_CLAIM_FRAMEWORK_v1.md` line 55 says training uses no validation ("A1") and dev is not used in training.
- **All 100 checkpoints kept.** `plan_2026-10-31_first_training/RULINGS_2026-11-02_1410_decision_pack_v1.md` line 61 keeps one checkpoint per epoch, with all 100 kept on the main branch.
- **Last epoch is primary.** `plan_2026-10-31_first_training/F_ITEMS_RECOMMENDATION_v0_DRAFT.md` line 61 says the leaf is epoch 100 on the single branch. This file is a draft recommendation; no ruling file stating this rule was found locally.
- **Strict determinism.** `F_ITEMS_RECOMMENDATION_v0_DRAFT.md` line 68 says strict determinism is guaranteed by "D-17", not by the matmul field. D-17 itself is not attached.
- **Learning-rate schedule.** Upstream `configs/method/autobot.yaml` (B3) sets `optimizer: Adam`, `scheduler: multistep` and `learning_rate_sched: [ 10, 20, 30, 40, 50 ]` (lines 16–19). The decay factor (gamma) is not in this file and is **not attached**. The config field `multistep_lr_adapter` is `"drop_verbose_keyword_v1"`.

### A3. Data

- **Size.** There are 20 training roots, from `train-s02-batch-0001` to `train-s02-batch-0020`. Batches 0003 and 0006 are on `-r2` roots. The `h_count` values of `train_roots` in the formal config sum to 705,832 samples.
- **Batch plan.** Batch 1 holds eight complete recordings. After it, recordings are appended whole, in a fixed recording order. A batch closes as soon as its cumulative anchors first reach or exceed 3,500, and no recording is split or reordered. This gives 20 batches (`task_D_v0_5_batch_plan/REPORT_V0_5.md` lines 8–10; excerpt B6c).
- **705,826 versus 705,832.** The same report states 705,826 targets in total (lines 7 and 11). This matches the target sum of `batch_index.csv` in B4. The formal config's `h_count` exceeds the CSV target count by 1 in six roots (0002, 0003-r2, 0005, 0008, 0013, 0019), which gives 705,832. The forwarding agent did not investigate this difference.

### A4. Sample order

- **Upstream DataLoader.** Upstream `train.py` lines 42–44 build the training DataLoader without a `shuffle` argument (B1). Line 58 sets `strategy="auto" if cfg.debug else "ddp"`.
- **Upstream dataset loading.** Upstream `base_dataset.py` loops over `self.data_path` (line 46) and calls `get_data_list` for each path (line 53). `get_data_list` does `np.random.shuffle(data_list)` (line 528) on that path's `file_list` items (B2).
- **This project.** `train_shuffle` is false (A2). The prerun's loader record (`cl107_formal_v3/STATUS_READ_01_REPORT_PRERUN.md` lines 37–41; excerpt B6d) shows:
  - `sampler`: `torch.utils.data.sampler.SequentialSampler`
  - `in_order`: `true`
  - `torch_version`: `2.11.0+cu128`
  - `num_workers`: 4
  - `worker_init_fn`: `null`
- **The authors' reading, which Q3 asks you to check.** Each epoch's order is "root 0001, internally shuffled → root 0002 → … → root 0020", the same in every epoch. Upstream normally has a single nuPlan path, so the effect there is one global shuffle.

### A5. I/O

- **Disk.** The data disk is rotational (ROTA 1), with sequential reads at 240.89 MB/s. The training path read 22.6 samples/s with workers 0 and 29.8 samples/s with workers 2 (`plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md` line 3).
- **Repack.** The 20 roots' H5 files were rewritten in the current deterministic read order.
- **Pilot.** On root 0007 with workers 2, the repacked file read at 146.70 samples/s against 37.30 samples/s for the original (`cl104_repack/REPORT_CL106r2.md` lines 11–14).
- **Prerun.** The prerun measured 159.75 samples/s with workers 2 and 277.85 samples/s with workers 4 (`STATUS_READ_01_REPORT_PRERUN.md` line 52).
- **Authors' expectation, not measured.** If the training order changes, the files' physical order no longer matches the read order and the speed-up is lost.

### A6. First epoch of formal run v2 (old files, workers 2)

From `plan_2026-10-31_first_training/HANDOFF_TO_REVIEWER_2026-11-06.md`; excerpt B5:

- **Size.** Epoch 1 had 5,515 steps and 705,832 samples, with a tail batch of 40.
- **Duration.** From the start of the first batch to the end of the tail batch took 18,178.29 s (5:02:58). This excludes 2,275.89 s from entry start to the first batch (line 458).
- **Data waiting.** Between-batch time totalled 16,519.401 s and within-batch time 1,658.894 s, a split of 90.87% / 9.13% (line 474).
- **What the columns mean.** Between-batch time is the sum of `before_batch_s` (line 467). Line 389 describes between-batch time as "waiting for data". Within-batch time is the batch execution window; no separate pure-GPU kernel timing was found (line 467).

## B. Attachments

### B1. Upstream `train.py` lines 1–80

#### B1. `readonly_consumer_binding_20261026/originals/project/unitraj/train.py` lines 1-72 (file SHA-256 0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3)

The file has only 72 lines; the requested range was cut at line 72.

```python
    1| import pytorch_lightning as pl
    2| import torch
    3| 
    4| torch.set_float32_matmul_precision('medium')
    5| from pytorch_lightning.loggers import WandbLogger
    6| from torch.utils.data import DataLoader
    7| from models import build_model
    8| from datasets import build_dataset
    9| from utils.utils import set_seed, find_latest_checkpoint
   10| from pytorch_lightning.callbacks import ModelCheckpoint  # Import ModelCheckpoint
   11| import hydra
   12| from omegaconf import OmegaConf
   13| import os
   14| 
   15| 
   16| @hydra.main(version_base=None, config_path="configs", config_name="config")
   17| def train(cfg):
   18|     set_seed(cfg.seed)
   19|     OmegaConf.set_struct(cfg, False)  # Open the struct
   20|     cfg = OmegaConf.merge(cfg, cfg.method)
   21| 
   22|     model = build_model(cfg)
   23| 
   24|     train_set = build_dataset(cfg)
   25|     val_set = build_dataset(cfg, val=True)
   26| 
   27|     train_batch_size = max(cfg.method['train_batch_size'] // len(cfg.devices),  1)
   28|     eval_batch_size = max(cfg.method['eval_batch_size'] // len(cfg.devices), 1)
   29| 
   30|     call_backs = []
   31| 
   32|     checkpoint_callback = ModelCheckpoint(
   33|         monitor='val/brier_fde',  # Replace with your validation metric
   34|         filename='{epoch}-{val/brier_fde:.2f}',
   35|         save_top_k=1,
   36|         mode='min',  # 'min' for loss/error, 'max' for accuracy
   37|         dirpath=f'./unitraj_ckpt/{cfg.exp_name}'
   38|     )
   39| 
   40|     call_backs.append(checkpoint_callback)
   41| 
   42|     train_loader = DataLoader(
   43|         train_set, batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False,
   44|         collate_fn=train_set.collate_fn)
   45| 
   46|     val_loader = DataLoader(
   47|         val_set, batch_size=eval_batch_size, num_workers=cfg.load_num_workers, shuffle=False, drop_last=False,
   48|         collate_fn=train_set.collate_fn)
   49| 
   50|     trainer = pl.Trainer(
   51|         max_epochs=cfg.method.max_epochs,
   52|         logger=None if cfg.debug else WandbLogger(project="unitraj", name=cfg.exp_name, id=cfg.exp_name),
   53|         devices=1 if cfg.debug else cfg.devices,
   54|         gradient_clip_val=cfg.method.grad_clip_norm,
   55|         # accumulate_grad_batches=cfg.method.Trainer.accumulate_grad_batches,
   56|         accelerator="cpu" if cfg.debug else "gpu",
   57|         profiler="simple",
   58|         strategy="auto" if cfg.debug else "ddp",
   59|         callbacks=call_backs
   60|     )
   61| 
   62|     # automatically resume training
   63|     if cfg.ckpt_path is None and not cfg.debug:
   64|         # Pattern to match all .ckpt files in the base_path recursively
   65|         search_pattern = os.path.join('./unitraj', cfg.exp_name, '**', '*.ckpt')
   66|         cfg.ckpt_path = find_latest_checkpoint(search_pattern)
   67| 
   68|     trainer.fit(model=model, train_dataloaders=train_loader, val_dataloaders=val_loader, ckpt_path=cfg.ckpt_path)
   69| 
   70| 
   71| if __name__ == '__main__':
   72|     train()
```

### B2. Upstream `base_dataset.py` lines 30–60 and 515–535

#### B2. `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py` lines 30-60, 515-535 (file SHA-256 c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3)

This copy's SHA-256 equals the bound server file's (c190bd89…).

```python
   30|             self.data_path = config['val_data_path']
   31|         else:
   32|             self.data_path = config['train_data_path']
   33|         self.is_validation = is_validation
   34|         self.config = config
   35|         self.data_loaded_memory = []
   36|         self.file_cache = {}
   37|         self.load_data()
   38| 
   39|     def load_data(self):
   40|         self.data_loaded = {}
   41|         if self.is_validation:
   42|             print('Loading validation data...')
   43|         else:
   44|             print('Loading training data...')
   45| 
   46|         for cnt, data_path in enumerate(self.data_path):
   47|             phase, dataset_name = data_path.split('/')[-2],data_path.split('/')[-1]
   48|             self.cache_path = os.path.join(self.config['cache_path'], dataset_name, phase)
   49| 
   50|             data_usage_this_dataset = self.config['max_data_num'][cnt]
   51|             self.starting_frame = self.config['starting_frame'][cnt]
   52|             if self.config['use_cache'] or is_ddp():
   53|                 file_list = self.get_data_list(data_usage_this_dataset)
   54|             else:
   55|                 if os.path.exists(self.cache_path) and self.config.get('overwrite_cache', False) is False:
   56|                     print('Warning: cache path {} already exists, skip '.format(self.cache_path))
   57|                     file_list = self.get_data_list(data_usage_this_dataset)
   58|                 else:
   59| 
   60|                     _, summary_list, mapping = read_dataset_summary(data_path)
  ...
  515|     def close_files(self):
  516|         for f in self.file_cache.values():
  517|             f.close()
  518|         self.file_cache.clear()
  519| 
  520|     def get_data_list(self, data_usage):
  521|         file_list_path = os.path.join(self.cache_path, 'file_list.pkl')
  522|         if os.path.exists(file_list_path):
  523|             data_loaded = pickle.load(open(file_list_path, 'rb'))
  524|         else:
  525|             raise ValueError('Error: file_list.pkl not found')
  526| 
  527|         data_list = list(data_loaded.items())
  528|         np.random.shuffle(data_list)
  529| 
  530|         if not self.is_validation:
  531|             # randomly sample data_usage number of data
  532|             data_loaded = dict(data_list[:data_usage])
  533|         else:
  534|             data_loaded = dict(data_list)
  535|         return data_loaded
```

### B3. Upstream `configs/method/autobot.yaml` (full text)

#### B3. `readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml` (full text, SHA-256 df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82)

```yaml
# common
model_name: autobot
num_modes: 6
hidden_size: 128
num_encoder_layers: 2
num_decoder_layers: 2
tx_hidden_size: 384
tx_num_heads: 16
dropout: 0.1
entropy_weight: 40.0
kl_weight: 20.0
use_FDEADE_aux_loss: True

# train
max_epochs: 100 #150 #40
learning_rate: 0.00075 # 0.00075 # 1e-3 for lanegcn
learning_rate_sched: [ 10, 20, 30, 40, 50 ]
optimizer: Adam #According to PyTorch naming
scheduler: multistep # plateau, multistep
ewc_lambda: 2000
train_batch_size: 128 #32 #128
eval_batch_size: 256 #32 #128
grad_clip_norm: 5

# data related
max_num_agents: 15
map_range: 100
max_num_roads: 256
max_points_per_lane: 20 # will be overwritten if manually_split_lane is True
# lane split related params
manually_split_lane: False # if True, lanes will be split with the same number of points and length, else, lanes will be split with the same number of points but varying length
point_sampled_interval: 1 # only used when manually_split_lane is True, the interval of points sampled from the original lane
num_points_each_polyline: 20 # only used when manually_split_lane is True, the number of points in each polyline
vector_break_dist_thresh: 1.0 # only used when manually_split_lane is True, the distance threshold to break the vector to split the lane


```

### B4. Per-root composition table, computed from `batch_index.csv`

Input: `task_D_v0_5_batch_plan/outputs/batch_index.csv`, SHA-256 83f514bcbcc11859317c04856fb2460396f6b0d16f7770c302e7868e19a0362f.

#### B4a. Table (`cl110_order_review/ROOT_COMPOSITION.md`, SHA-256 cfbc99b47b89b9b2aa724a4779bedc9e70771adb2397031ebdac369f3162aa7c)

Source: `task_D_v0_5_batch_plan/outputs/batch_index.csv`, SHA-256 83f514bcbcc11859317c04856fb2460396f6b0d16f7770c302e7868e19a0362f, 564 data rows (one row per recording).
City shares are shares of `target_count` within the batch. Dates are the first 10 characters of `recording_id` (YYYY.MM.DD).

| batch_id | recordings | anchors | targets | boston | las_vegas | pittsburgh | singapore | date min | date max | distinct dates |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|
| train-s02-batch-0001 | 8 | 1416 | 15772 | 35.3% | 50.5% | 8.3% | 5.9% | 2021.06.09 | 2021.10.01 | 8 |
| train-s02-batch-0002 | 24 | 3622 | 37291 | 12.0% | 63.7% | 16.0% | 8.3% | 2021.05.12 | 2021.08.25 | 6 |
| train-s02-batch-0003 | 21 | 3826 | 37193 | 24.2% | 61.1% | 8.8% | 5.9% | 2021.05.17 | 2021.08.30 | 7 |
| train-s02-batch-0004 | 26 | 3501 | 33900 | 9.0% | 69.8% | 12.3% | 8.9% | 2021.05.19 | 2021.09.02 | 7 |
| train-s02-batch-0005 | 25 | 3501 | 34286 | 14.5% | 63.3% | 12.7% | 9.5% | 2021.05.20 | 2021.09.08 | 6 |
| train-s02-batch-0006 | 24 | 3532 | 41600 | 17.0% | 64.0% | 11.9% | 7.2% | 2021.05.21 | 2021.09.10 | 5 |
| train-s02-batch-0007 | 23 | 3605 | 38063 | 19.6% | 62.2% | 11.9% | 6.3% | 2021.05.24 | 2021.09.10 | 4 |
| train-s02-batch-0008 | 21 | 3617 | 33589 | 13.2% | 60.2% | 17.1% | 9.5% | 2021.05.25 | 2021.09.15 | 7 |
| train-s02-batch-0009 | 35 | 3620 | 35485 | 16.8% | 64.9% | 10.5% | 7.7% | 2021.05.26 | 2021.09.23 | 8 |
| train-s02-batch-0010 | 31 | 3538 | 35179 | 17.8% | 63.4% | 11.0% | 7.8% | 2021.06.07 | 2021.09.23 | 6 |
| train-s02-batch-0011 | 27 | 3731 | 34902 | 14.3% | 67.6% | 10.2% | 7.9% | 2021.06.07 | 2021.09.23 | 7 |
| train-s02-batch-0012 | 30 | 3563 | 35005 | 20.0% | 58.2% | 14.6% | 7.1% | 2021.06.08 | 2021.09.27 | 7 |
| train-s02-batch-0013 | 36 | 3509 | 33946 | 17.0% | 60.7% | 15.2% | 7.0% | 2021.06.08 | 2021.09.28 | 6 |
| train-s02-batch-0014 | 43 | 3744 | 35426 | 15.5% | 59.8% | 14.1% | 10.6% | 2021.06.09 | 2021.09.29 | 7 |
| train-s02-batch-0015 | 32 | 3708 | 43764 | 25.0% | 60.1% | 12.4% | 2.5% | 2021.06.14 | 2021.09.30 | 8 |
| train-s02-batch-0016 | 35 | 3605 | 31464 | 14.5% | 61.7% | 15.3% | 8.4% | 2021.06.23 | 2021.10.05 | 8 |
| train-s02-batch-0017 | 28 | 3782 | 42567 | 14.0% | 69.2% | 11.1% | 5.7% | 2021.06.28 | 2021.10.05 | 7 |
| train-s02-batch-0018 | 24 | 3502 | 37754 | 18.3% | 59.2% | 16.2% | 6.3% | 2021.07.16 | 2021.10.07 | 7 |
| train-s02-batch-0019 | 37 | 3538 | 37184 | 16.6% | 66.9% | 10.0% | 6.5% | 2021.07.24 | 2021.10.12 | 7 |
| train-s02-batch-0020 | 34 | 2689 | 31456 | 13.3% | 69.8% | 10.7% | 6.2% | 2021.07.24 | 2021.10.18 | 6 |
| **all** | 564 | 69149 | 705826 | 17.1% | 63.2% | 12.6% | 7.2% | 2021.05.12 | 2021.10.18 | 60 |

Note: in `batch_index.csv`, `batch_id` identifies the batch. Training roots 0003 and 0006 are the `-r2` roots of those batches. Per-root `h_count` in the formal config equals the table's `targets`, except that it is 1 higher for 0002, 0003, 0005, 0008, 0013 and 0019 (see A3).

#### B4b. Script that computed the table. `cl110_order_review/make_root_composition.py` (full text, SHA-256 5b0ede2e079f6ddc308da508a5dc02f7e43569ac4f34a5bb55481951c3d0d11b)

```python
"""Per-root composition table from task_D_v0_5_batch_plan/outputs/batch_index.csv.

Read-only on the input. Writes ROOT_COMPOSITION.md and ROOT_COMPOSITION.csv next to this script.
Usage: python -I make_root_composition.py <path to batch_index.csv>
"""
import csv, hashlib, os, sys
from collections import OrderedDict

src = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
src_sha = hashlib.sha256(open(src, "rb").read()).hexdigest()
CITIES = ["boston", "las_vegas", "pittsburgh", "singapore"]

rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
by = OrderedDict()
for r in rows:
    by.setdefault(r["batch_id"], []).append(r)

def date_of(rec):  # recording_id starts with YYYY.MM.DD.
    return rec["recording_id"][:10]

out = []
tot_city = {c: 0 for c in CITIES}
tot_t = tot_a = 0
for bid, rs in by.items():
    t = sum(int(r["target_count"]) for r in rs)
    a = sum(int(r["anchor_count"]) for r in rs)
    ct = {c: sum(int(r["target_count"]) for r in rs if r["city"] == c) for c in CITIES}
    other = t - sum(ct.values())
    if other:
        sys.exit("unexpected city in %s" % bid)
    dates = sorted({date_of(r) for r in rs})
    recs = {r["recording_id"] for r in rs}
    if len(recs) != len(rs):
        sys.exit("a recording repeats in %s" % bid)
    out.append(OrderedDict([
        ("batch_id", bid), ("recordings", len(rs)), ("anchors", a), ("targets", t),
        *[("share_" + c, ct[c] / t) for c in CITIES],
        ("date_min", dates[0]), ("date_max", dates[-1]), ("distinct_dates", len(dates)),
    ]))
    for c in CITIES:
        tot_city[c] += ct[c]
    tot_t += t
    tot_a += a

all_dates = sorted({date_of(r) for r in rows})
with open(os.path.join(here, "ROOT_COMPOSITION.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(list(out[0].keys()))
    for o in out:
        w.writerow([("%.4f" % v) if isinstance(v, float) else v for v in o.values()])

lines = []
lines.append("Source: `task_D_v0_5_batch_plan/outputs/batch_index.csv`, SHA-256 %s, %d data rows (one row per recording)." % (src_sha, len(rows)))
lines.append("City shares are shares of `target_count` within the batch. Dates are the first 10 characters of `recording_id` (YYYY.MM.DD).")
lines.append("")
lines.append("| batch_id | recordings | anchors | targets | boston | las_vegas | pittsburgh | singapore | date min | date max | distinct dates |")
lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|")
for o in out:
    lines.append("| %s | %d | %d | %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %s | %s | %d |" % (
        o["batch_id"], o["recordings"], o["anchors"], o["targets"],
        *[100 * o["share_" + c] for c in CITIES], o["date_min"], o["date_max"], o["distinct_dates"]))
lines.append("| **all** | %d | %d | %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %s | %s | %d |" % (
    len(rows), tot_a, tot_t, *[100 * tot_city[c] / tot_t for c in CITIES], all_dates[0], all_dates[-1], len(all_dates)))
lines.append("")
with open(os.path.join(here, "ROOT_COMPOSITION.md"), "w", newline="\n", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\n".join(lines))
```

### B5. Formal run v2, epoch 1 facts

#### B5. `plan_2026-10-31_first_training/HANDOFF_TO_REVIEWER_2026-11-06.md` lines 389, 458, 465-475 (file SHA-256 7c02b2a0c0a76e67a94944aa3a098a2b1da02ed4ed86730f929d30c49674fbf1)

```markdown
  389| 6. **计时分解。** 如果已经从 timing 文件统计过「批次间（等数据）」和「批次内（GPU 计算）」的耗时，写出每个 epoch 的中位数和占比，以及有共卡和无共卡分段的数字，并给出统计脚本和输出文件的路径。没统计过，就写「未统计」。
  ...
  458| - [已核] epoch 1（read_05 可逐项回看）：5,515 步、705,832 样本，尾批 40；首批开始至尾批结束 18,178.294519 s（5:02:58.295），不含入口启动至首批的 2,275.889100 s 和保存间隔。epoch=001-bbdd7bd7001924031.ckpt，逻辑 18,228,455 B、分配 18,231,296 B，登记 sha_readback=true，SHA-256 c38437d8db3f2e5f8cd6e467df1e0a446fc868b4b3987dab237e332738b6d2a3；read_05 读的是登记、预算日志，未独立读取该 checkpoint。其后已完成 epoch 的逐轮时长、文件名、大小及 SHA 值未找到。D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_05/attempt_01/files/394a466ee9934059_RUN_LINEAGE.jsonl:2；D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_05/attempt_01/files/348654f60ca7cbc5_budget_log.jsonl:1–3；C:/Users/12254/.codex/sessions/2026/11/04/rollout-2026-11-04T13-59-52-01a1a524-7485-7b41-9997-8d57874ca741.jsonl:665、678。
  ...
  465| ## 6. 计时分解
  466| 
  467| [已核] 历史统计使用 timing_rank0.jsonl 中的 before_batch_s（去掉每个窗口的首批之前）和 batch_s。后者为批次执行窗口，未找到独立的纯 GPU 内核计时。下表是历史脚本已统计的合计；占比以这两项合计为分母表示。中位数及有共卡／无共卡的配对分段均未统计，独立统计脚本、输出文件未找到；内联脚本和输出的原始会话行列在表中。
  468| 
  469| | 读取／窗口 | 批次间合计 | 批次内合计 | 占比（间／内） | 原始 timing 与脚本、输出 |
  470| |---|---:|---:|---:|---|
  471| | read_02／epoch 1 前 2,104 步 | 5,320.901 s | 617.626 s | 89.60%／10.40% | D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_02/attempt_01/files/f6604dc9b966af8e_timing_rank0.jsonl；C:/Users/12254/.codex/sessions/2026/11/04/rollout-2026-11-04T13-59-52-01a1a524-7485-7b41-9997-8d57874ca741.jsonl:476、479 |
  472| | read_03／epoch 1 前 3,578 步 | 10,018.459 s | 1,036.624 s | 90.62%／9.38% | D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_03/attempt_01/files/f6604dc9b966af8e_timing_rank0.jsonl；C:/Users/12254/.codex/sessions/2026/11/04/rollout-2026-11-04T13-59-52-01a1a524-7485-7b41-9997-8d57874ca741.jsonl:535、538 |
  473| | read_04／epoch 1 前 4,701 步 | 13,881.634 s | 1,401.322 s | 90.83%／9.17% | D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_04/attempt_01/files/f6604dc9b966af8e_timing_rank0.jsonl；C:/Users/12254/.codex/sessions/2026/11/04/rollout-2026-11-04T13-59-52-01a1a524-7485-7b41-9997-8d57874ca741.jsonl:608、611 |
  474| | read_05／完整 epoch 1（5,515 步） | 16,519.401 s | 1,658.894 s | 90.87%／9.13% | D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_05/attempt_01/files/f6604dc9b966af8e_timing_rank0.jsonl:1–5515；C:/Users/12254/.codex/sessions/2026/11/04/rollout-2026-11-04T13-59-52-01a1a524-7485-7b41-9997-8d57874ca741.jsonl:662、665 |
  475| | read_05／epoch 2 前 269 步 | 782.647 s | 82.817 s | 90.43%／9.57% | D:/Codex/2026-10-23/task-5/cl98_server_test_d0_tools/cl99_formal/evidence/formal_status/read_05/attempt_01/files/f6604dc9b966af8e_timing_rank0.jsonl:5516–5784；C:/Users/12254/.codex/sessions/2026/11/04/rollout-2026-11-04T13-59-52-01a1a524-7485-7b41-9997-8d57874ca741.jsonl:662、665 |
```

### B6. Source excerpts for Section A

#### B6a. `NL/EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` lines 10-18, 51, 128, 135, 143-150 (file SHA-256 9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583)

```markdown
   10| 本协议把后续正式研究限定为：在固定 agent 输入预算下，审计事后 exact full-outside swap oracle headroom 能否被无未来真值的可执行策略兑现、兑现机制是什么、代价是多少。
   11| 
   12| 三个预先问题：
   13| 
   14| 1. 强预测模型上是否仍存在稳定的 fixed-K full-outside-swap oracle headroom？
   15| 2. oracle headroom 与严格OOF策略收益在vehicle-day层面有什么关联，策略能兑现多少绝对收益？此处的headroom事后可得；它不是部署时可直接读取的输入，关联也不等于独立预测效度。
   16| 3. 收益主要来自分数变化导致的 Top-1 原始槽位切换，还是同一原始槽位轨迹几何变化？
   17| 
   18| 响应感知（signed-response）选择器是待证伪的候选方法，不预设其有效，也不把广义 agent importance、interaction selection 或 counterfactual response 宣称为原创。兑现率指标借鉴已有 oracle-realization 思路；由既有 1% ADE SESOI 派生模型特定兑现率要求，是本协议的问题特定代数推导，不作为算法原创性主张。
  ...
   51| 所有模型共享原始锚点清单；模型自身过滤造成的差异另表登记。同模型的各策略必须使用同一窗口及同一评分帧。评估要求+0.1至+3.0秒的30个10Hz评分时刻有效；不能通过减少评分帧提高个别动作表现。模型的实际输出时间戳必须支持该共同网格，否则先解决时间接口，不临时插值或改变指标。
  ...
  128| - AutoBot：主确认模型。
  ...
  135| - AutoBot：`K=14` 个非目标 agent（配置总槽位15，含目标）。
  ...
  143| 每个正式 checkpoint 在进入 headroom 研究前必须：
  144| 
  145| 1. 训练、checkpoint、恢复续训和确定性评估链路通过；
  146| 2. 相同输入重复前向：轨迹坐标最大差 `≤1e-5 m`，模态分数最大差 `≤1e-6`，Top-1槽位完全相同；
  147| 3. 开发matched上Top-1 ADE优于常速度参照；多模态模型的minADE@6优于冻结的简单多模态参照。配对vehicle-day bootstrap 95%区间上界必须`<0`；
  148| 4. 未通过时，该模型不得用于证明“没有headroom”；允许报告为训练失败或弱模型，不得用其否定研究假说。
  149| 
  150| 这只是排除明显失效模型的最低门槛。优于常速度并不能证明模型接近公开最佳水平；即使通过，也只对具体训练配置下的架构作结论。不存在headroom的宽泛否定需要更强的训练充分性证据。
```

#### B6b. `plan_2026-10-31_first_training/RESEARCH_CLAIM_FRAMEWORK_v1.md` lines 55 (file SHA-256 71277e0a0df0a2e14c66b65f3e20d2b5a0f73bfc39f2eb6080899b90cb979150)

```markdown
   55|   - A1 无验证训练，dev 不进训练。
```

#### B6c. `task_D_v0_5_batch_plan/REPORT_V0_5.md` lines 7-11 (file SHA-256 f700c743ec7a458a4b9d75ce28ce26e88c26326a621a89f8ace0f6126b876819)

```markdown
    7| - Frozen A 2-second manifest: SHA-256 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`; 69,149 unique anchors, 564 recordings, 705,826 targets per model.
    8| - Batch 1 is unchanged: eight complete recordings, 1,416 anchors, 15,772 targets, and a 5,005,726,208-byte scenario-file point estimate. Production approval is `false`; it was not launched.
    9| - The post-first-batch recording order is unchanged. Ordinary batching appends each next complete recording and closes immediately when cumulative anchors first reach or exceed 3,500. The final non-empty tail closes at EOF. No recording is split or reordered.
   10| - Recalculation yields 20 total batches: one first batch plus 19 ordinary batches. Ordinary batches contain 21–43 recordings and 2,689–3,826 anchors. The only ordinary batch below 3,500 is the 2,689-anchor final tail.
   11| - Closure PASS: pairwise disjoint, exact union with A, 69,149/69,149 identities, zero missing/extra/duplicate excess, and 705,826 total targets.
```

#### B6d. `cl107_formal_v3/STATUS_READ_01_REPORT_PRERUN.md` lines 37-41, 50-56 (file SHA-256 c3df356b50e2f2eb5a4cecf42629ed5b24c322785aff3b5d84034ea0cfca1fe6)

```markdown
   37| {"batch_sampler": "torch.utils.data.sampler.BatchSampler", "batch_size": 128, "collate_fn": "entry_samples.IdentityTrackingDataset.collate",
   38|  "dataset_mro": ["unitraj.datasets.autobot_dataset.AutoBotDataset", "unitraj.datasets.base_dataset.BaseDataset", "torch.utils.data.dataset.Dataset", "typing.Generic", "builtins.object"],
   39|  "in_order": true, "note": "judged by loader_order_problems before identity_passed is written (r6, review v7 R3)", "num_workers": 4,
   40|  "sampler": "torch.utils.data.sampler.SequentialSampler", "torch_version": "2.11.0+cu128",
   41|  "tracking_mro": ["entry_samples.IdentityTrackingDataset", "builtins.object"], "train_shuffle": false, "worker_init_fn": null}
  ...
   50| | | workers 2 | workers 4 |
   51| |---|---|---|
   52| | samples/s | 159.75 | 277.85 |
   53| | wall_s | 125.199 | 71.981 |
   54| | 样本数 / 是否按请求顺序 | 20000 / 是 | 20000 / 是 |
   55| | 单样本 p50 / p90 (s) | 0.00657 / 0.03089 | 0.00256 / 0.03953 |
   56| | 计时开始时驻留比例 | 0.0 | 0.01579（97,986 / 6,204,497 页） |
```

#### B6e. `cl104_repack/REPORT_CL106r2.md` lines 9-17 (file SHA-256 895b9b271d1431473e5ad82de7a57f4f5622ec4b879c608f723b602c44e35753)

```markdown
    9| | 项 | 数值 |
   10| |---|---|
   11| | 新文件读取速度 | 146.70 样本/s（20,000 / 20,000 样本，136.34 s） |
   12| | 原文件读取速度 | 37.30 样本/s（20,000 / 20,000 样本，536.13 s） |
   13| | 计时前驻留比例（新 / 原） | 0.0049 %（311 页） / 0 %；上限 10 % |
   14| | 读取设置 | workers 2，batch 128，按请求顺序读取 |
   15| | 写入（账本计量） | 25,958,170,624 B；上限 26,586,595,328 B；R 26,855,030,784 B |
   16| | 关闭时增量 | 0：`u_before_close` = `u_after_close` = 25,938,993,152 B，`final_over_limit` 为 false |
   17| | 核对 | `--root` rc 0，0 个问题，38,063 样本；`--order-only` 通过（705,832 行） |
```

#### B6f. `plan_2026-10-31_first_training/RULINGS_2026-11-02_1410_decision_pack_v1.md` lines 61 (file SHA-256 9c4fc84cc090c74da2ae581ab2eb49cdbd9a2a87763ae7547bf4c0aa14ecfe8d)

```markdown
   61| checkpoint 留存采用现行每 epoch 一份、主分支 100 份全部保留，不新增删除或“按 dev 最优保留”的规则。预算还须包含日志、验证文件、失败残留和获批恢复分支，不能只乘 100 个 checkpoint 大小。
```

#### B6g. `plan_2026-10-31_first_training/F_ITEMS_RECOMMENDATION_v0_DRAFT.md` lines 61, 68 (file SHA-256 7ed2cd32382a5a2acd296e10b0d66fa49ec4a0c9244ba71baa95d13a0a8e8e12)

This file is a draft recommendation.

```markdown
   61| 不允许的理由：任何 dev 或 confirmation 分数、损失曲线形状、训练时长。叶子取唯一分支上的 epoch 100；改选必须写明属于上述哪一条，并附证据。
  ...
   68| - 选 medium，即上游 train.py 第 4 行的值。理由：沿用上游可以少登记一项偏离；严格确定性由 D-17 保证，不靠这个字段。
```

#### B6h. `plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md` lines 3 (file SHA-256 cca4c20341a177d267362f0cacffa664644600b3c62d0a0ad312b73ed1edddd1)

```markdown
    3| - 背景：I/O 诊断（cl102_postrun/IO_DIAG_FETCH_REPORT_02.md）：/mnt/disk1 为机械盘（ROTA 1）；顺序读 240.89 MB/s；训练路径随机取样 22.6（w0）/29.8（w2）样本/秒。审查方提出四点：①按训练顺序重写 H5（样本、顺序、字节不变）；②从头跑；③恢复账本服务并为新数据申请 H5 额度；④逐 group/dataset 字节等价核对并补冻结等价登记。
```

### B7. Not attached

- The decay factor (gamma) of the MultiStepLR schedule is not in `autobot.yaml`. The forwarding agent did not trace where it is set.
- "D-17" (the strict-determinism item cited in B6g) is not attached.
- No ruling file stating the last-epoch-primary rule was found. Only the draft lines in B6g state it.

## C. Questions

> You are an independent reviewer from a different model family. We may be missing considerations; be concrete and cite the attached material.
> Q1. Is the root-blocked, fixed-per-epoch sample order a material risk to (a) the predictor passing a minimum usability gate, and (b) the validity of the research claims, given that all policies are compared on the same frozen predictor? Distinguish effects on predictor quality from effects on policy comparisons. Consider recency effects at epoch ends under the learning-rate schedule, within-batch correlation (each batch drawn from ~30 recordings of one root), the mild date drift across roots, and the last-epoch-primary checkpoint rule.
> Q2. Compare: (A) keep the order and register it as a deviation from upstream single-path global shuffling, with the composition table; (B) change to global shuffling (requires an entry-code change and loses the I/O speed-up; estimated +1–2 days per training run, three seeds). Is there a middle option we have not considered that keeps sequential reads (e.g. any way to reduce blocking without random access)? State costs and residual risks for each.
> Q3. Is our reading of upstream behaviour correct: upstream with a single data path ⇒ one global shuffle, then a fixed order every epoch; upstream under DDP in Lightning ⇒ is the training sampler reshuffled per epoch or not? If uncertain, say what must be checked in which file.
> Q4. If we choose A, what exactly should the deviation registration say, and what cheap post-hoc diagnostics (if any) should be pre-specified now, before training, so they cannot be chosen after seeing results?
> End with a recommendation (A / B / other) and one paragraph of reasons.
