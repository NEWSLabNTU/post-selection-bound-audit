## SCOPE (every tool call, in order)

| # | Tool | Path | Pattern / range |
|---|---|---|---|
| 1 | Read | …\cl117_port_entry\rev11\src\train_entry.py | whole |
| 2 | Read | …\rev11\src\entry_checkpoint.py | whole |
| 3 | Read | …\rev11\src\entry_budget.py | whole |
| 4 | Read | …\rev11\src\entry_determinism.py | whole |
| 5 | Read | …\rev11\src\entry_samples.py | whole |
| 6 | Read | …\rev11\src\entry_stop.py | whole |
| 7 | Read | …\rev11\src\lineage_check.py | whole |
| 8 | Grep | …\rev11\src\ (folder) | `initial_model_state\|initial_state\|listdir\|os\.walk\|scandir\|glob` |
| 9 | Grep | …\rev11\src\entry_config.py | `^def \|^class \|^[A-Z_]+ = \|num_sanity_val_steps\|limit_val\|inference_mode\|precision\|num_workers\|load_num_workers\|train_shuffle\|drop_last\|data_order_seed\|entry_code_sha256` |
| 10 | Read | …\rev11\src\entry_config.py | 216-335 |
| 11 | Read | …\rev11\src\entry_config.py | 535-644 |
| 12 | Grep | …\rev11\src\entry_ledger.py | `def \|kind\|event\|budget_log\|run_events` |
| 13 | Grep | …\rev11\src\ (folder) | `KINDS\|ALLOWED\|whitelist\|WHITELIST\|expected_files\|EXPECTED\|known_files\|allowed_names` |
| 14 | Grep | …\rev11\src\ (folder) | `def check_code\|entry_code_sha256\|CODE_FILES\|ENTRY_FILES` (-A 12) |
| 15 | Read | …\out_r2\241\00000000_04_00.0\cl417-mx-s20261007-v2\job_payload.json | 1-1155 |
| 16 | Read | same | 1500-1573 |
| 17 | Grep | …\cl417_exposure_retraining\launch\job_formal_local.py | `listdir\|os\.walk\|run_events\|budget_log\|initial_model\|coverage\.json\|run_end_record\|step_log\|exposure_rank\|expected\|allowed\|kind` |
| 18 | Read | job_formal_local.py | 530-809 |
| 19 | Grep | job_formal_local.py | `unexpected\|extra\|unknown\|\.pt\b\|unregistered\|list_root\(\|measure\(\|caps\|run_output` |
| 20 | Read | job_formal_local.py | 920-969 |
| 21 | Grep | …\package_my\watch_241_v4.py | `listdir\|os\.walk\|scandir\|\.pt\b\|initial\|run_events\|budget_log\|step_log\|exposure\|expected_files\|names` |
| 22 | Read | watch_241_v4.py | 180-214 |
| 23 | Grep | …\launch\make_payload_cl417.py | `entry_code_sha256\|ENTRY_FILES\|train_entry\.py\|initial_model\|state_dict` |
| 24 | Grep | …\cl128_seed2_launch_241\formal_241_corun\make_formal_payload_241.py | `entry_code_sha256\|ENTRY_FILES\|CODE_FILES\|train_entry\.py` |
| 25 | Grep | …\checks\20261123_cl587\build_replication_cl587_r2.py | `initial_model\|state_dict\|param_bytes\|entry_code\|train_entry` (no matches) |
| 26 | Read | make_payload_cl417.py | 60-134 |
| 27 | Grep | make_formal_payload_241.py | `^SRC\|SRC = \|'rev11'\|def entry_template\|TEMPLATE` (-A 3) |
| 28 | Grep | …\rev11\src\entry_verification.py | `^def \|^class \|^KINDS\|^CURRENT` |
| 29 | Read | …\rev11\src\compare_runs.py | 195-229 |
| 30 | Grep | …\rev11\src\train_entry.py | `\.to\(\|\.cuda\(\|\.cpu\(\|map_location\|random\.\|manual_seed\|\.state_dict\(\|model\b` |

Scope note: the folder Greps #8, #13 and #14 ran over the named src folder only. Their output included lines from two files in that folder that are not among the 14 listed: `landlock_shell_candidate.py` and `tpack_compare.py`. Neither file was opened. I listed no folders and saw no file name containing SEALED. I wrote nothing, contacted no server and ran no Python.

Abbreviations. All of these are in rev11\src unless noted: TE=train_entry.py, CK=entry_checkpoint.py, BU=entry_budget.py, DT=entry_determinism.py, SA=entry_samples.py, CF=entry_config.py, LC=lineage_check.py, ST=entry_stop.py. JOB=launch\job_formal_local.py, PAY=M_X v2 job_payload.json, MP=make_payload_cl417.py, BASE=make_formal_payload_241.py.

---

## 0. Formal values that decide the path (M_X v2 payload)

- Mode: `"mode": "train"` (PAY:543). The formal branch runs only the train and resume flows: `if is_formal_branch(values) and flow not in FORMAL_FLOWS` (CF:616), with `FORMAL_FLOWS = ('train', 'resume')` (CF:35). The segment flow can never be formal.
- Trainer settings: `"precision": "32-true"` (PAY:141), `"strategy": "auto"` (159), `"devices": [0]` (532-534).
- Loader settings: `"load_num_workers": 4` (129), `"train_shuffle": false` (160), `"drop_last": false` (100), `"batch": 128` (2).
- Seeds: `"data_order_seed": 20261007` (98) equals `"seed": 20261007` (149).
- Other: `"gpu_allocator_limit_mib": null` (120), `"float32_matmul_precision": "medium"` (118), `"budget_save_hard_limit_bytes": 134217728` (95), and `"local_budget": {"free_floor_bytes": 150000000000, "quota_bytes": 4294967296}` (130-133).

## 1. Line walk, model build to fit

The lines just before the span set the RNG state that the span starts from:
- TE:688 `enable_strict_determinism`. This sets flags only (DT:48-52).
- TE:689 `set_float32_matmul_precision(...)`. This is a numeric mode, not an RNG.
- TE:690 `seed_all`. DT:83-86 runs `random.seed(seed)`, `np.random.seed(seed)`, `torch.manual_seed(seed)` and `pl.seed_everything(seed, workers=True)`.
- TE:692 is a no-op, because the allocator limit is null (TE:371-372).
- TE:693 `check_gpu_bus` initializes CUDA. Its docstring says `it initializes CUDA, which does not move any random state` (TE:383).

| Line(s) | Code | Model / params | RNG | Device | Data order |
|---|---|---|---|---|---|
| 696-698 | `model = dataset = None` … `if args.stop_after != 'trainer'` | – | – | – | – (`--stop-after` exists only in the segment flow: TE:952-953) |
| 699 | `model = rt.build_model(cfg)` → `return model_class(config=config)` (TE:188) | **creates** model and params | parameter init consumes RNG. Which generators autobot.py draws from: not found (out of scope) | none: no `.to(`/`.cuda(` anywhere in TE (Grep #30) | – |
| 700 | `dataset, rows = build_data(...)` | – | **numpy** (shuffle under `ShuffleTrace`, TE:553-554). The reseed at TE:548 is skipped because the seeds are equal | – | **sets dataset index order** (base_dataset.py:528 per DT:19-21). `map_h5_paths` rewrites `h5_path` strings in memory (SA:62-64) |
| 701-702 | `optimizer_construction_check(rt, rt.build_model(cfg), cfg)` | second model; T2 path only, not formal | (T2 only) | – | – |
| 703-707 | manifest bytes, SHA, `events(...)` (buffered, TE:604-606), `binding` | – | – | – | – |
| 709-712 | `short_flow = …`, `sample_indices … else None` | – | – | – | `False` for train (CF:600-602), so no subset |
| 713 | `records = … if flow == 'resume' else []` | – | – | – | – |
| 714-715 | `generator = rt.torch.Generator()`; `generator.manual_seed(values['seed'])` | – | **loader generator** (new, separate CPU generator) | – | – |
| 716-719 | `IdentityTrackingDataset(dataset)`; `build_loader(...)` | – | generator passed in, not drawn | – | sequential sampler (`shuffle=False`) |
| 722-725 | `BudgetLimits`, `BudgetGuard`, `ControlledFiles`, `guard.open(files)` → `open_run` (BU:166-177: `disk_usage` only) | – | – | – | – |
| 726-730 | `_reserved_run(... model, loader, generator ...)` | passed through | – | – | – |
| 787-793 | `reservation.json`, directories, `events.attach`, `run_record.json`, `sample_manifest.jsonl` | – | – | – | – |
| 795-803 | resume only | – | – | – | – |
| 805-808 | `PublishContext(rt.torch, rt.np, generator, …)` (CK:208-221 stores references) | – | – | – | – |
| 809-816 | lineage `run_start` line | – | – | – | – |
| 818-819 | `stop_after == 'data'` (segment only) | – | – | – | – |
| 820-829 | `max_epochs`; `StopWatch(...)` (ST:129-135: no I/O); `controlled_stop_bound` event | – | – | – | – |
| 830-836 | `build_checkpoint_io`, `build_recorder`, `build_publisher`, kwargs, `gradient_clip_val`, `trainer_kwargs` event | – | – | – | – |
| 837 | `trainer = rt.pl.Trainer(**kwargs)` | Lightning internals: not in the named files | not in the named files | not in the named files | – |
| 838-842 | `check_built_trainer`, `trainer_resolved` event, `assert_strict` (reads flags) | – | – | – | – |
| 843-850 | the `trainer` stop, then the `if flow == 'segment':` save | **not executed** in the train flow | – | – | – |
| 851-855 | `ckpt_path = … else None`; `run_fit(trainer, model, loader, ckpt_path)`; `record_gpu_peak` in `finally` | fit moves and uses the model (Lightning) | – | – | – |

In the entry's own code, `model` appears only at TE:699, TE:728/784 (passed along), TE:848 (segment only) and TE:853 (Grep #30). RNG is touched only at TE:699, TE:700 and TE:714-715.

## 2. (1) `build_recorder` and the publisher

**`EntryRecorder`**: `class EntryRecorder(rt.CallbackBase)` (TE:461), where `rt.CallbackBase = …('pytorch_lightning.callbacks').Callback` (TE:254). Its hooks:
- `on_train_start` (TE:473-495):
  - Calls `entry_determinism.assert_strict` and creates `ExposureRecorder`.
  - Reads `trainer.train_dataloader`.
  - Writes events `sampler_record`, `optimizer_resolved` and, if `_on_cuda(pl_module)`, `device` (TE:481, 491-495).
  - Wraps `sampler.set_epoch` only `if callable(...)` (TE:483-490).
- `on_train_epoch_start` (TE:497-499): sets a timing mark.
- `on_train_batch_start` (TE:501-513): writes one exposure row (`self.exposure.record(...)` → SA:198-200, `exposure_rank%d.jsonl`), and records `optimizer_was_empty = not any(o.state for o in trainer.optimizers)`.
- `on_train_batch_end` (TE:515-528): `loss.detach().cpu()`, then `files.append_row(self.step_path, row)` (`step_log_rank%d.jsonl`), plus `timing_rank%d.jsonl` on GPU.
- `on_train_end` (TE:530-534): `files.write_new(... 'coverage.json' ...)`.
- `on_exception` (TE:536-537): `ctx.events(..., budget='failure')`.

Every write goes through `ControlledFiles` (`files`) or `ctx.events` (an `EventBuffer`, which also writes through `ControlledFiles`).

**`EpochPublishCheckpoint`**: `class EpochPublishCheckpoint(checkpoint_base)` (CK:236), where `rt.CheckpointBase = …Checkpoint` (TE:253). It sets class attributes `monitor = None`, `save_top_k = -1`, `every_n_epochs = 1`, `save_on_train_epoch_end = True` (CK:237-240). Its `__init__` does not call `super().__init__()` (CK:242-245). Its hooks:
- `on_save_checkpoint` (CK:247-254): adds `cl89_rng` = `capture_rng_state(...)` (CK:45-51: python, numpy, torch, `loader_generator`, and `cuda` when on CUDA), plus `cl89_meta`.
- `on_load_checkpoint` (CK:256-266): resume only. It calls `ctx.generator.set_state(rng['loader_generator'])`.
- `on_train_epoch_start` (CK:268-281): restores a pending RNG state (resume only), then requires `config.scheduler.last_epoch != ctx.completed` to be false.
- `on_train_epoch_end` → `_publish` (CK:283-321):
  - `ctx.guard.before_save(epoch)`, then `trainer.save_checkpoint(part)` through `BoundedCheckpointIO.save_checkpoint` → `save_state_bounded` (CK:190-193).
  - Hash, `os.rename`, re-hash, `guard.after_save`.
  - Writes the lineage `checkpoint_complete` row via `ctx.files.append_row`, then `guard.post_complete`, then `_check_prefix`.

Hooks that run before the first `training_step`:
- Recorder: `on_train_start`, `on_train_epoch_start` and `on_train_batch_start`. SA:191 says the exposure line is `written when the step starts`.
- Publisher: `on_train_epoch_start`, plus `on_load_checkpoint` on resume.
- `on_save_checkpoint` and `on_train_epoch_end` run after the epoch's steps.

Lightning's exact hook order is not in the named files. TE:493-495 does show that by `on_train_start` the code expects `pl_module.device` to be CUDA and `trainer.optimizers` to exist (TE:491).

## 3. (2) `build_trainer_kwargs` and `check_built_trainer`

TE:342-346 builds these kwargs:
- `max_epochs`, `'logger': False`, `devices`, `accelerator`, `strategy`, `precision`
- `'deterministic': True`, `'benchmark': False`
- `'num_sanity_val_steps': values['num_sanity_val_steps']`, fixed to 0 by `_fixed(0)` (CF:248-249)
- `'enable_checkpointing': True`, `'callbacks': callbacks`, `'plugins': [plugin]`
- `'profiler': None if … 'none'`, `'gradient_clip_val': None` (overwritten at TE:835 with `cfg.method.grad_clip_norm`), `accumulate_grad_batches`, `'default_root_dir': run_dir`

The callbacks list is `[recorder, publisher]` (TE:834).

Not set anywhere in the entry (not found): `limit_val_batches`, `inference_mode`, `val_check_interval`, `check_val_every_n_epoch`, `enable_model_summary`, `enable_progress_bar`, `use_distributed_sampler`. Lightning defaults apply, and those are not in the named files.

No validation loader is passed: `trainer.fit(model=model, train_dataloaders=loader, ckpt_path=ckpt_path)` (TE:413), and the docstring says `nothing passed as val_dataloaders` (TE:9-10).

`check_built_trainer` (TE:349-362) compares exactly three things:
1. `str(trainer.precision)` against `values['precision']`
2. `accumulate_grad_batches`
3. `list(getattr(trainer, 'checkpoint_callbacks', [])) != [publisher]`

It does not compare the callbacks list, `num_sanity_val_steps`, `deterministic` or any other kwarg. The `trainer_kwargs` event drops callbacks and plugins: `if k not in ('callbacks', 'plugins')` (TE:836). JOB checks only `trainer_resolved` `problems != []` (JOB:657-658).

What that means for changes:
- **Adding a method to `EntryRecorder`, or to the existing publisher:** none of the three items changes, so the check passes.
- **Adding a separate plain `Callback`:** the check passes only if Lightning's `checkpoint_callbacks` lists `Checkpoint` instances alone. That filter is Lightning code and is not in the named files.
- **Adding a second `Checkpoint` subclass:** this would fail TE:360.

## 4. (3) The segment-flow save (TE:845-850)

```
initial = os.path.join(run_dir, 'initial_model_state.pt')
guard.before_save('initial_state', needed=limits.save_hard_limit_bytes)
entry_budget.save_state_bounded(rt.torch, model.state_dict(), initial, limits.save_hard_limit_bytes, entry_checkpoint.recheck_callback(guard))
guard.after_save(initial, 'initial_state', lineage_check.sha256_file(initial))
```

**`before_save`** (BU:296-304):
- Runs `_gates(needed)`: `remaining = reservation_bytes - used - margins` must be at least `needed`, and the projected free space must stay at or above the floor (BU:256-271).
- Then `_authorize`: the local backend requires `used + upcoming > quota` and `free - upcoming < floor` to be false (BU:188-197).
- Then `_log(row)` writes a budget-log row with `event='before_save', epoch='initial_state'`. On failure it writes a failure row and raises `BudgetStop`.

**`save_state_bounded`** (BU:468-476): `BoundedWriter(str(path), …)` opens the file `'xb'` directly (BU:412), not through `ControlledFiles`. It refuses past the 128 MiB limit (BU:422-424) and rechecks the floor every 64 MiB (BU:411, 427-433).

**`after_save`** (BU:315-331): writes a row with `event 'after_save'`, `epoch 'initial_state'`, `path` basename, `checkpoint_sha256` (the state file's SHA), `logical/allocated_bytes`, `over_reservation`, `over_hard_limit`, `global_floor_ok` and `passed`. It raises if the row does not pass.

The path writes **no** event row, **no** lineage row, **no** verification row (`VerificationStore` exists only for resume, TE:796-798) and **no** `post_complete` row.

Would the same path be accepted when `flow == 'train'`? Check by check:
- **Guard:** it has no flow check and takes any epoch label.
- **`terminal_state` and `_formal_end`** (TE:871-905): they use only `ctx.saved_epochs`, `ctx.last_complete` and `ctx.completed`. They are unaffected.
- **`_settle_stopped`:** it is reachable only through `--stop-after`, which is refused outside segment (TE:952-953).
- **Local `settle_success`** (BU:199-201): reports `used_allocated_bytes`, which would include the file.
- **`lineage_check.publication_problems`** (LC:134): it filters budget rows by `r.get('checkpoint_sha256') == row.get('checkpoint_sha256')`, so `initial_state` rows do not match any checkpoint.
- **JOB `budget_problems`** (JOB:697-704):
  - `after_save` rows must have `passed`. The initial-state row passes, or the run would already have stopped.
  - The epochs set is built only from `post_complete` (`posted = sorted({r.get('epoch') … == 'post_complete'})`), so the string `'initial_state'` never enters it.
  - The maximum `used_allocated_bytes` must not exceed the reservation.
- **JOB `measure`:** counts `.ckpt` only (JOB:727) and is `no pass condition` (JOB:725).
- **JOB `list_root`:** hashes every file (JOB:756-760).

The cost is that the file stays in the root. Every later `before_save` needs `peak_bytes() = 2 * save_hard_limit_bytes` (BU:244-246) of remaining reservation, and `after_save`/`post_complete` compare `used + unspent_margins()` with the reservation (BU:321, 340). So the file reduces headroom for all 100 epochs. The AutoBot `state_dict` size is not found in the named files.

The segment save also runs **before** `run_fit`, on the CPU model, before any Lightning hook. It is not the point at which the first training forward pass uses the parameters.

## 5. (4) The events writer and controlled files

`EventBuffer.__call__` keeps rows in memory until `attach`, then calls `self.files.append_row(self.path, row, budget=budget)` (TE:604-608). One nit: `attach` writes the pending rows with the default budget (TE:612-613).

`ControlledFiles` (BU:347-405):
- `_inside` refuses only paths outside the root (BU:357-362).
- `_charge` takes space from the sub-reserves `log`, `verification` or `failure` (BU:364-377).
- `write_new` creates `'xb'`; `append_row` uses `'ab'` plus `fsync` (BU:388-405).

There is **no whitelist of event kinds or of run-folder file names** in `EventBuffer` or `ControlledFiles`. The whitelists that do exist (Grep #13):
- `LC KINDS = {'run_start', 'checkpoint_complete', 'leaf_decision', 'candidate_freeze'}` (LC:38). `load_lines` raises on any other kind (LC:80-81), but for `RUN_LINEAGE.jsonl` only.
- `entry_verification KINDS = ('verification', 'correction', 'revocation')` (entry_verification.py:16), for verification records.
- `ENV_WHITELIST` for environment variables (DT:13-18), and `ISSUE_KINDS` for environment exceptions (entry_env.py:36).
- `LC.unregistered_files` reports files in the **checkpoints** directory that no lineage line names (LC:388-393, used at LC:424-425). It does not look at `runs/<run_id>/`.

Downstream (JOB:623-626) groups events by kind and mostly reads the first row of each kind. That has three consequences for any new event:
- A new event must not reuse an existing kind name.
- `gpu_memory_peak` must appear exactly once (JOB:662).
- `data_order_seeded` must be absent when the two seeds are equal (JOB:641-642).

The watcher counts only `step_log_rank0.jsonl` and `timing_rank0.jsonl` (watch_241_v4.py:186-209).

## 6. (5) `build_loader` and `build_data`

**Loader generator.** It is created and seeded in the entry: `generator = rt.torch.Generator()` and `generator.manual_seed(values['seed'])` (TE:714-715). That is after `build_model` and `build_data`.

**Loader.** `rt.DataLoader(dataset, batch_size=per_device_batch(values), num_workers=values['load_num_workers'], shuffle=values['train_shuffle'], drop_last=…, collate_fn=tracking.collate, generator=generator, persistent_workers=False)` (TE:335-337). JOB requires the sampler class to end with `SequentialSampler` (JOB:629).

**Comments on worker seeding.** TE:334 says `worker RNG is rebuilt from the generator-drawn base seed at each iterator`. CK:264 says `The loader iterator may be created before any later hook (same-SHA 2.6.6 trainer.py line 1046, then fit_loop.py line 276)`.

**When workers start.** Building the DataLoader at TE:719 starts no workers in entry code. Per the comments above, the iterator, and with it the workers and the base-seed draw from `generator`, is created inside `trainer.fit`. Its exact position relative to `on_train_start` and `on_train_epoch_start` is in Lightning source and is not found in the named files. With `persistent_workers=False` this repeats each epoch (TE:334). By the first `on_train_batch_start` the iterator already exists.

**`build_data`** (TE:546-582):
- The optional reseed (TE:548-551) is skipped because the seeds are equal.
- `numpy_before`, then `ShuffleTrace` wraps `np.random.shuffle` during `build_dataset` (DT:103-119). The trace is verified per root (DT:123-136).
- `map_h5_paths`, `build_manifest`, `check_membership` and `check_read_binding` read and hash files. Only `map_h5_paths` mutates `info['h5_path']` (SA:64).

**Dataset wrapper.** `IdentityTrackingDataset.__getitem__` returns `idx, self.dataset[idx]` (SA:181-182), and `collate` adds `cl89_sample_indices` (SA:184-187).

## 7. Points the CL612 revision will meet

- **Builder hard-wiring.** The payload builder reads entry code only from `base.SRC['rev11']` (MP:79, 121; `SRC = {'rev11': …'rev11','src'), 'rev12': …}` at BASE:52) and writes `'entry_revision': 'rev11'` (MP:95, 105). A revised `train_entry.py` therefore changes the builder input or its SRC choice, not only the digests. The launcher checks each bound file: `got != want` → `LaunchRefused` (entry_launcher.py:95-98).
- **`binding_config_sha256`.** It excludes `entry_code_sha256` (CK:34-38), but it does change with `exp_name`, because `exp_name` is not in `BINDING_OUT`.
- **Where to record.** `on_train_start` (model on device, optimizers built: TE:491-495) or the first `on_train_batch_start` both precede the first step. Only the batch-start point is certain to come after the loader generator has drawn. The existing `capture_rng_state` (CK:45-51) already reads python, numpy, torch, generator and CUDA state without drawing.
- **File placement.** Put the state file under `runs/<run_id>/`, not `checkpoints/`, because LC:388-393 reports unregistered files there. Avoid the `.ckpt` suffix, which JOB:727 counts.
- **Existing comparison tool.** `compare_runs` already loads `initial_model_state.pt` from run directories (compare_runs.py:217-218). It is a segment tool and is not called by the formal path.