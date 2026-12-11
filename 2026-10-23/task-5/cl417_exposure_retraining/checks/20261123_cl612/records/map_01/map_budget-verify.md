SCOPE (every tool call; all read-only; no SEALED file was opened, listed or hashed; no folder was listed; no server was contacted; no python was run)
1. Read rev11\src\entry_budget.py (whole)
2. Read rev11\src\entry_checkpoint.py (whole)
3. Read rev11\src\entry_verification.py (whole)
4. Read rev11\src\lineage_check.py (whole)
5. Grep rev11\src\ `before_save|after_save|post_complete|initial_model_state|save_state_bounded|binding_config_sha256|source_sha256|manifest_sha256|BudgetLimits|stop_watch|StopWatch`
6–7. Read rev11\src\train_entry.py 640–939, then 1–640
8. Read out_r2\...\cl417-mx-s20261007-v2\job_payload.json lines 1–1155 (truncated page)
9. Grep launch\job_formal_local.py `budget_reservation_bytes|reservation|local_budget`
10. Grep cl128...\make_formal_payload_241.py `budget_|reservation|local_budget`
11. Grep launch\make_payload_cl417.py, same pattern
12. Read job_formal_local.py 320–399
13. Grep rev11\src\entry_config.py `^def |^FIELDS|^MODES|FIXED_MAX_EPOCHS =|def is_formal_branch|unknown field|not in FIELDS|set\(doc|extra`
14–16. Read entry_config.py 405–554, 1–60, 200–404
17. Grep rev11\src\ `LEDGER_ONLY_FIELDS`
18. Read train_entry.py 939–989
19. Read rev11\src\entry_stop.py 100–162
20. Grep job_formal_local.py `os\.walk|listdir|scandir|budget_log|initial_model_state|run_events|after_save|post_complete|used_allocated|high_water|tree_|du -|glob`
21. Read job_formal_local.py 600–789
22. Grep job_formal_local.py `listing|def identity_problems|def step_problems|def exposure_problems|expected_files|run_record|coverage\.json|reservation\.json`
23. Read job_formal_local.py 515–599
24. Grep checks\20261123_cl587\build_replication_cl587_r2.py `state_dict|optimizer_states|cl89_meta|cl89_rng|loops|callbacks|pytorch-lightning_version|hyper_parameters|initial_model_state|binding_config` (no matches)
25. Grep judge_replication_cl587_r2.py, same pattern
26. Read judge_replication_cl587_r2.py 1–60
27. Grep rev11\src\compare_runs.py `VOLATILE_PATHS|def compare|listdir|os\.walk|initial_model_state|def deep_compare`
28. Read compare_runs.py 105–239
29–30. Read job_formal_local.py 789–838, 930–969
31. Grep rev11\src\ `unregistered_files|lineage_check\.report|checkpoint_dir=|tree_allocated_bytes`
Scope note: greps 5, 17 and 31 ran over the named folder rev11\src. Grep 31's output included two lines from settle_held.py (lines 35 and 133). That file is inside the named folder but is not one of the 14 files listed. I did not open it.

---

## (1) Budget reservation for a formal run

**Values (M_X v2 job_payload.json).** Lines 92–96: `"budget_failure_retention_reserve_bytes": 67108864`, `"budget_log_reserve_bytes": 1342177280`, `"budget_recovery_copy_reserve_bytes": 134217728`, `"budget_save_hard_limit_bytes": 134217728`, `"budget_verification_reserve_bytes": 16777216`. Lines 130–133: `"local_budget": {"free_floor_bytes": 150000000000, "quota_bytes": 4294967296}`. Line 544: `"reservation": 4294967296`. job_formal_local.py:383 writes `budget_reservation_bytes=run['reservation']`. entry_config.py:512–513 refuses the config if `local_budget quota_bytes` differs from `budget_reservation_bytes`. entry_config.py:518 refuses it if `sum(limits[:4]) + 2 * limits[4] > limits[5]`. Here 1,560,281,088 + 268,435,456 ≤ 4,294,967,296, so that check passes.

**Backend.** entry_budget.py:485–487:
```
if values.get('local_budget') is not None:
    local = values['local_budget']
    return LocalBudgetBackend(output_dir, local['quota_bytes'], local['free_floor_bytes'], values['write_domain'])
```
- `open_run` (166–177) refuses a root that already exists, and refuses when `free - self.quota_bytes < self.floor_bytes`.
- `used_allocated_bytes` (179–181): `self.high_water = max(self.high_water, tree_allocated_bytes(self.output_root))`. `tree_allocated_bytes` (73–86) uses `os.walk` over the whole output root and counts directories plus every file's `st_blocks*512`. It raises `BudgetStop` on any symlink.
- `authorize` (188–197) refuses when `used + upcoming > self.quota_bytes` or `free - upcoming < self.floor_bytes`.

**Guard setup.** train_entry.py:722–725:
```
limits = entry_budget.BudgetLimits.from_values(values)
guard = entry_budget.BudgetGuard(limits, backend, os.path.join(output, 'runs', run_id, 'budget_log.jsonl'))
files = entry_budget.ControlledFiles(output, guard)
reservation = guard.open(files)
```

**Margins held back.** entry_budget.py:248–254:
```
return (max(limits.log_reserve_bytes - self.spent['log'], 0) + limits.recovery_copy_reserve_bytes
        + max(limits.failure_retention_reserve_bytes - self.spent['failure'], 0)
        + max(limits.verification_reserve_bytes - self.spent['verification'], 0) + granted_not_written)
```
No code in these modules ever spends the recovery-copy reserve. It is held back in full for the whole run.

**`_gates`** (256–271): `remaining = self.limits.reservation_bytes - used - margins`. It refuses when `remaining < needed` or when `free - inflight - needed < floor`. The floor is the backend's `floor_bytes` (273–275), here 150,000,000,000.

**`before_save(self, epoch, needed=None)`** (296–304). There is no `kind` parameter; the first parameter is `epoch`.
```
needed = self.peak_bytes() if needed is None else needed
row = dict(self._gates(needed), event='before_save', epoch=epoch)
if row['reasons']:
    self._log(row, budget='failure')
    raise BudgetStop(...)
self._authorize(row, needed)
self._log(row)
```
`peak_bytes()` (244–246) is `2 * self.limits.save_hard_limit_bytes`, i.e. 268,435,456. The per-epoch publisher calls `ctx.guard.before_save(epoch)` (entry_checkpoint.py:296), so it uses the peak. The existing initial save passes a string label and one hard limit as `needed` (train_entry.py:847): `guard.before_save('initial_state', needed=limits.save_hard_limit_bytes)`.

**`after_save(self, path, epoch, checkpoint_sha256=None)`** (315–331). It writes a row with `'event': 'after_save', 'epoch': epoch, 'path': os.path.basename(path), 'checkpoint_sha256': ...,` logical/allocated bytes, `used_allocated_bytes`, `'over_reservation': used + self.unspent_margins() > self.limits.reservation_bytes` and `'over_hard_limit': logical > self.limits.save_hard_limit_bytes`. In local mode it adds `global_floor_ok` (323–325). `passed` is false if any of these fail, and then it raises `BudgetStop` (326–329).

**`post_complete(epoch, checkpoint_sha256)`** (333–344) runs after the lineage line. Its row is `'event': 'post_complete'` with `passed`.

**Accepted "kind" names.** None are validated. `epoch` is copied into the row as given; for example the segment flow passes `'initial_state'` (train_entry.py:847, 850). The only names that are checked are the sub-reserve budgets, at entry_budget.py:63–64: `{'log': ..., 'verification': ..., 'failure': ...}[budget]`. These are used by `ControlledFiles` and `authorize_small_write`. Any other name raises KeyError. `recovery` is not a budget name.

**Writers.**
- `save_state_bounded` (468–476) uses `BoundedWriter`, which opens the final path with `'xb'` (412). There is no `.part` and no rename.
- Writing past the limit raises `SaveLimitExceeded` (422–424).
- The mid-write recheck runs only after every `1 << 26` bytes (411, 427–433), so an ~18 MB file never triggers it.
- Small files go through `ControlledFiles.write_new/append_row` (398–405). They are charged `len(data)` plus `ALLOCATION_QUANTUM_BYTES` (4096) for a new file (389–390) against a sub-reserve; the default is `'log'`.
- `authorize_small_write` (285–294) only appends to `self.history` (290). On success it writes no budget-log row.

**Would an extra ~18 MB state file plus a small JSON be accepted in a formal run?**
- **At the save itself: yes, by the code.** Derived from `_gates` and `unspent_margins`:
  `remaining ≈ R − L − C − F − V − (bytes of BoundedWriter files) = 4,294,967,296 − 1,560,281,088 − … = 2,734,686,208 − (checkpoints + init file)`.
  Directory quanta and block rounding are ignored here. Small files are paid out of the log reserve, which is already held back, so they leave this figure unchanged. At start-up `remaining ≫ 134,217,728`. 18 MB is below the hard limit, `over_reservation` is false, and the floor check passes if the disk has more than 150 GB plus `needed` free.
- **Later accounting.** The init file's allocated bytes stay in `used_allocated_bytes` (the high-water mark) for the rest of the run. So every later `before_save`, `after_save` and `post_complete` row, and the settlement (`used_allocated_bytes`, 199–201), is higher by about 18 MB. Each `remaining_reservation_bytes` and `projected_free_bytes` value is lower by the same amount.
- **Headroom condition for epoch 100.** The epoch-100 `before_save` needs `remaining ≥ 268,435,456`, i.e. `Σ(checkpoints 1..99) + init ≤ 2,466,250,752`. I did not find actual checkpoint sizes in scope. Compare this against v2's own epoch-100 `before_save` `remaining_reservation_bytes`, which must exceed 268,435,456 plus the init file's allocated size.
- **Small JSON.** No budget-log row is written. If a new 1 MiB grant is needed, it is in-memory history only.

**Accounting rows that a later check compares** (job_formal_local.py:693–709, the registered job):
```
if [r for r in rows if r.get('event') in ('after_save', 'post_complete') and r.get('passed') is not True]:
posted = sorted({r.get('epoch') for r in rows if r.get('event') == 'post_complete'})
if posted != list(range(first, last + 1)):
used = [r['used_allocated_bytes'] for r in rows if type(r.get('used_allocated_bytes')) is int]
if used and max(used) > run['reservation']:
```
- An extra `after_save` row for the init file must have `passed: True`.
- Calling `post_complete` for it would break `posted`: a string label mixed with ints makes `sorted` raise TypeError. That is caught at line 789 as "not read", which is a failure.
- `before_save` rows are not checked.

In lineage_check.py:134–139, `publication_problems` keeps only budget rows whose `checkpoint_sha256` equals the checkpoint's SHA, and requires exactly one passing `after_save` and one passing `post_complete`. An init row carries the init file's SHA, so it does not collide with a checkpoint row.

## (2) Checks that list, count or hash files in the output, or check row kinds

**In the four modules**
- **entry_budget.py:73–86 `tree_allocated_bytes`.** Walks the whole output root and counts every file and directory; refuses symlinks. Any new file raises `used_allocated_bytes` (180).
- **lineage_check.py:38 and 80–81.** `KINDS = {'run_start', 'checkpoint_complete', 'leaf_decision', 'candidate_freeze'}`; then `if not isinstance(row, dict) or row.get('kind') not in KINDS: raise LineageError('line %d has unknown kind' % number)`. A new kind in RUN_LINEAGE.jsonl would make the per-epoch `_check_prefix` fail (entry_checkpoint.py:325 `lineage_check.load_lines(ctx.lineage_path)`), and the run would fail at epoch 1.
- **lineage_check.py:196–209 `check_structure`.**
  - It refuses `FORBIDDEN_FIELDS` (37) on any row.
  - Checkpoint lines must carry every key in `CHECKPOINT_KEYS` (42–43). Only missing keys are flagged (`missing = CHECKPOINT_KEYS - set(row)`); extra keys are not.
- **lineage_check.py:97–125 `load_bound_roots`.** It opens only `<root>/RUN_LINEAGE.jsonl` and `<root>/runs/<run_id>/budget_log.jsonl` ("nothing else is opened and no directory is listed", 100–101). It hashes RUN_LINEAGE against its bound SHA (109–110).
- **lineage_check.py:377–385 `verify_files`.** Hashes each chain checkpoint file.
- **lineage_check.py:388–393 `unregistered_files`.** Runs `os.listdir(directory)` on the checkpoint directory and reports names that no lineage line names. It is used only via `report(..., checkpoint_dir=...)` (424–425); `main` calls `report` without it (520). Grep found no other caller in rev11\src. A file in `runs/<run_id>/` is never listed by it; a file put in `checkpoints/` would be reported when this is called.
- **lineage_check.py:128–140 `publication_problems`.** Requires exactly one passing `after_save` and one passing `post_complete` per checkpoint SHA (see 1).
- **entry_checkpoint.py:105–130 `qualify_row`.** Hashes the checkpoint (118). Requires a single `run_start` per run and root (121–123), with matching `binding_config_sha256` and `manifest_sha256` (125–127). This runs in the resume flow only.
- **entry_verification.py.** `_shape_problems` (36–59) requires the exact `RECORD_KEYS` and `KINDS = ('verification', 'correction', 'revocation')` (16). This applies to verification_records.jsonl, which is written only in the resume flow (train_entry.py:796–801). `load_records` (127–139) reads only bound files.
- **run_events.jsonl kinds.** I found no check in these four modules. `EventBuffer` (train_entry.py:596–614) writes any kind.

**Outside the four modules, in the named files** (for completeness)
- **job_formal_local.py:753–762 `list_root`.** Uses `os.walk` over the output and records name, size and SHA of every file in a `run_tree` event. `measure` (724–727) counts `.ckpt` names (`checkpoint_count`, `checkpoint_bytes_total`) and `tree_bytes`. These are informational, not pass conditions (725). A `.pt`/`.json` name leaves `checkpoint_count` unchanged; a `.ckpt` name would change it.
- **job_formal_local.py:621–664 `event_problems`.** Groups events by kind and reads the first row of `sampler_record`, `shuffle_trace`, `seeded`, `dataset_built`, `run_end`, `trainer_resolved`, `controlled_stop_accepted`, `gpu_allocator_limit` and `gpu_memory_peak`. It requires `len(peaks) != 1` to be false, i.e. exactly one `gpu_memory_peak`. Unknown kinds are ignored; reusing one of these kinds would be noticed.
- **job_formal_local.py:667–690 `lineage_problems`.** Requires exactly one `run_start` and `checkpoint_complete` lines exactly at `(e, e*per_epoch)`.
- **compare_runs.py:217–218.** Loads `initial_model_state.pt` by name from each run dir. `deep_compare` excludes only `VOLATILE_PATHS` (23): run_id, branch_id, root_id, checkpoint_name, resume_origin.
- **judge_replication_cl587_r2.py:16.** `ALLOWED_E5_PRIME = ('$.cl89_meta.binding_config_sha256',)`.
- **job_formal_local.py:826–831.** Accepts only `entry_revision` 'rev11' or 'rev12'. rev12 requires `cpu_numerics_env`; rev11 forbids it. A new revision label would be refused by the registered job.

## (3) How cl89_meta is built

entry_checkpoint.py:249–254:
```
checkpoint['cl89_meta'] = dict(
    ctx.binding, run_id=ctx.run_id, branch_id=ctx.branch_id, root_id=ctx.root_id, checkpoint_name=self._name,
    resume_origin=_origin_ref(ctx.origin), epoch_completed=self._epoch, at_epoch_boundary=self._in_publish,
    global_step=trainer.global_step, lightning_current_epoch=trainer.current_epoch,
    scheduler_last_epoch=[c.scheduler.last_epoch for c in trainer.lr_scheduler_configs],
    lr_hex=[float(g['lr']).hex() for o in trainer.optimizers for g in o.param_groups])
```

`ctx.binding` (train_entry.py:686, 703–707):
```
binding_sha = entry_checkpoint.binding_config_sha256(values)
manifest_sha = hashlib.sha256(manifest).hexdigest()      # manifest = entry_samples.manifest_bytes(rows)
binding = {'binding_config_sha256': binding_sha, 'manifest_sha256': manifest_sha,
           'source_sha256': hashlib.sha256(json.dumps(source_shas, sort_keys=True).encode()).hexdigest(), 'seed': values['seed']}
```
- `source_shas` (train_entry.py:261–274) is `{'base_dataset.py': BASE_DATASET_SHA256}` plus each `values['bound_source_sha256']` entry, after a file re-hash. It does not include the entry code SHAs.
- Identity fields (674–676): `run_id = uuid.uuid4().hex`, `branch_id = 'b' + run_id[:16]`, `root_id = values['run_identity']`.

`binding_config_sha256` (entry_checkpoint.py:336–343):
```
kept = {k: v for k, v in values.items() if k not in BINDING_OUT}
if isinstance(kept.get('segment'), dict):
    kept['segment'] = {'sample_indices_file': kept['segment']['sample_indices_file']}
return sha256_bytes(json.dumps(kept, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8'))
```

`BINDING_OUT` (34–38): output_dir, write_domain, run_identity, parent_roots, verification_roots, approved_verification_rule_version, test_application, the six budget_* fields, coverage_declared, entry_code_sha256, formal_run_application, controlled_stop, formal_stage_cap_bytes.

**Which fields are in `values` for a formal train run.** `values` is the output of `entry_config.resolve(doc, 'train')` (train_entry.py:950), derived from entry_config.py:443–496:
- The formal fields enter `values` through 452–456 and 469–470.
- ledger_endpoint and test_application are null in local mode (457–462).
- Resume-only and segment-only fields are skipped at 469–471.

**ENTER `binding_config_sha256`:** run_phase, stage_name, stage_test_cap_bytes, accumulate_grad_batches, approved_environment_exceptions, ledger_endpoint (null), interpreter_path, site_pth_bindings, bound_import_sha256, frozen_root_record (path+SHA), max_epochs, remove_outliers, num_sanity_val_steps, checkpoint_monitor, seed_policy, seed, first_seed_lineage_sha256, **exp_name**, debug, accelerator, devices, strategy, train_shuffle, drop_last, use_cache, **cache_path**, **train_roots** (including h5_dir), **frozen_h_manifest** (path+SHA), load_num_workers, logger, profiler, precision, float32_matmul_precision, multistep_lr_adapter, gpu_allocator_limit_mib, lr_scale_with_batch, learning_rate, train_batch_size, **required_process_env**, upstream_config_yaml, method_yaml, unitraj_root, bound_source_sha256, preregistered_recovery_reasons, data_order_seed, **h5_path_map**, **local_budget**, gpu_bus_id.

**EXCLUDED:**
- Via BINDING_OUT: run_identity, test_application, entry_code_sha256, budget_* (6), formal_stage_cap_bytes, formal_run_application, controlled_stop, output_dir, write_domain.
- Not in `values` for train: approved_verification_rule_version, parent_roots, verification_roots, segment, coverage_declared.

So a new `exp_name`, inputs path (cache_path, h5_dir, h5_path_map.to_prefix) or deploy dir (frozen_*.path = `DDIR + '/frozen/...'`, job_formal_local.py:381, 385) changes `binding_config_sha256` relative to v2. A new train_entry.py does not, because entry_code_sha256 is excluded.

**Would a new config field enter it?**
- An undeclared field is refused: entry_config.py:431–433 `unknown = set(fields) - set(FIELDS)` → 'unknown fields'.
- The job also writes `doc['fields'][name]['value']` (job_formal_local.py:392–393), which fails with KeyError if the template lacks the field.
- If the field is added to `FIELDS` for train mode, it enters `values`. It then enters `binding_config_sha256` unless it is also added to `BINDING_OUT` in entry_checkpoint.py. It is always written into run_record.json (`'values': {k: v for k, v in values.items()}`, train_entry.py:435).

## (4) Checkpoint publisher

**When it publishes.** entry_checkpoint.py:236–240 sets `monitor = None`, `save_top_k = -1`, `every_n_epochs = 1`, `save_on_train_epoch_end = True`. `on_train_epoch_end` calls `self._publish(trainer)` (283–284). The order inside `_publish` (286–321) is:
1. `name = 'epoch=%03d-%s.ckpt' % (epoch, ctx.branch_id)`.
2. Refuse if the final file or `.part` exists (292–293).
3. `ctx.guard.before_save(epoch)` (296).
4. `trainer.save_checkpoint(part)` with `_in_publish=True` (297–301).
5. SHA of the part, `os.rename`, re-hash of the final file (303–306).
6. `after_save` (307).
7. Append the `checkpoint_complete` lineage row (308–312).
8. `post_complete` (313), then `_check_prefix` (314).
9. Update `prev_ref`, `saved_epochs` and `last_complete` (315–317).
10. `ctx.completed = epoch` (318).

Steps 3 and 5–9 run only when `trainer.is_global_zero`. The bytes go through `BoundedCheckpointIO.save_checkpoint` → `save_state_bounded` (190–193); deletes are refused (199–200).

**Where the stop request is read.** entry_checkpoint.py:319–321:
```
# rev10: the only place a stop request is read, after save, SHA read-back and the lineage line with its accounting (14:23 point 1).
if top and ctx.stop_watch is not None and ctx.stop_watch.at_epoch_boundary(epoch):
    trainer.should_stop = True
```
- `StopWatch.at_epoch_boundary` (entry_stop.py:137–161) calls `read_request(self.path)` on `control['control_path']`. It emits `controlled_stop_seen` or `controlled_stop_accepted` events, and ignores a request at the target epoch (154–156).
- `on_train_epoch_start` (entry_checkpoint.py:269–270) raises if an epoch starts after an accepted stop.
- At start-up, `entry_stop.check_at_start` (train_entry.py:671) refuses a run when a request is already present.
- StopWatch is created only for the formal branch (train_entry.py:823–827).

**Checkpoint dict top-level keys.**
- The entry adds `cl89_rng` (248; `capture_rng_state` 45–51 gives keys python, numpy, torch, loader_generator, plus cuda only on a cuda device) and `cl89_meta` (249–254).
- The entry requires `REQUIRED_STATE_KEYS = ('state_dict', 'optimizer_states', 'lr_schedulers', 'epoch', 'global_step', 'cl89_rng', 'cl89_meta')` (33), checked in `recovery_state_problems` (138).
- The other top-level keys come from Lightning's `trainer.save_checkpoint`. That source is not in scope, so the complete key list was **not found**.

**Observation relevant to CL612.** The existing segment-only initial save (train_entry.py:845–850) sits after `assert_strict` and before `run_fit`, so it records the model as built at line 699, before Lightning's fit starts.