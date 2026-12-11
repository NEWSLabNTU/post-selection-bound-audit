SCOPE (all 79 tool calls I made; read-only; no python; no server contact; no file whose name contains SEALED was opened, listed or hashed, and none showed up in any listing)

- Out-of-folder read, stated so the reviewer can decide whether it needs registering: Read `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md`. This is the one file the relayed user request names. I read it once as a single named file and ran no search on it.
- Glob (3): LIB `**/*.py`; ENTRY `*.py`; MODEL `**/*.py`.
- Read ENTRY (8): train_entry.py (whole file); entry_budget.py; entry_checkpoint.py; entry_lr_adapter.py; entry_determinism.py; lineage_check.py 96-155; entry_config.py 500-544; entry_launcher.py 80-124.
- Read MODEL (4): autobot\autobot.py; base_model\base_model.py; autobot\__init__.py (empty); base_model\__init__.py (empty).
- Read LIB (22):
  - trainer.py 380-499, 560-639, 995-1144
  - single_device.py; strategy.py 50-499; pl precision.py 84-173
  - accelerator_connector.py 395-594; training_epoch_loop.py 236-375
  - fit_loop.py 205-284, 410-479; call.py 36-235
  - device_dtype_mixin.py 40-129; torch module.py 931-1020, 1338-1382, 2144-2283
  - model_summary.py 315-374; callback_connector.py 53-267; automatic.py 125-329
  - adam.py 214-233; fabric seed.py 85-119; serialization.py 1280-1319; checkpoint_connector.py 67-132
- Grep on single files in LIB (34). Each line is file: pattern summary.
  - trainer.py: fit/_run/connect/setup hooks
  - strategy.py: connect/setup/model/training_step
  - pl precision.py: convert_module/connect/optimizer_step
  - fabric precision.py: convert_module/convert_input/forward_context
  - accelerator_connector.py: SingleDeviceStrategy/_set_torch_flags/CUBLAS
  - accelerator_connector.py: "auto"/plugins
  - training_epoch_loop.py: on_train_batch_start/batch_to_device
  - fit_loop.py: setup_data/iter/on_train_start
  - call.py: _call_*_hooks
  - core/module.py: state_dict/hooks/_apply/to
  - device_dtype_mixin.py: `def `
  - torch module.py: _apply/__future__/state_dict/_non_persistent
  - torch module.py: __eq__/__hash__/zero_grad
  - model_summary.py: example_input_array/hooks
  - callback_connector.py: callbacks/defaults/reorder
  - automatic.py: closure/zero_grad/training_step
  - adam.py: step/closure
  - fabric seed.py: worker init/seed
  - dataloader.py: base_seed/in_order/Process
  - torch/__future__.py: flags
  - pl accelerators/cuda.py: setup/empty_cache
  - fabric accelerators/cuda.py: matmul precision/_clear_cuda_memory
  - trainer/setup.py: profiler
  - core/optimizer.py: step/toggle
  - serialization.py: _save/cpu/pinned
  - checkpoint_connector.py: ckpt path/hpc/restore
  - fabric apply_func.py: non_blocking
  - utilities/compile.py: _maybe_unwrap_optimized
  - data_connector.py: distributed sampler/worker_init
- Grep on directories in LIB (3):
  - `LIB\pytorch_lightning\`: `def on_train_batch_start`
  - `LIB\pytorch_lightning\`: in-place param writes / load_state_dict
  - `LIB\pytorch_lightning\core\`: get_extra_state / register_buffer / state_dict hooks
- Grep on files and directories in ENTRY and MODEL (10):
  - ENTRY src dir:
    - stdout|stderr|perf_counter|time.*|timing
    - budget_log|initial_model_state|initial_state
    - formal_stage_cap_bytes
    - entry_code_sha256
    - set_overwrite…|set_swap…|set_default_dtype|register_forward…
  - lineage_check.py:
    - publication_problems/budget rows
    - listdir/walk/checkpoint_dir
  - entry_samples.py: ExposureRecorder/collate/random
  - MODEL dir: register_buffer|persistent|register_parameter|nn.Parameter|Lazy|get_extra_state|hooks

No search left the named folders.

# Verdict

The claim as worded is **refuted**. "Cannot change any later number of the run" is false: budget-log numbers, the timing row, run-identity hashes and possibly the run's survival all change (sections 9-12).

The narrower claim mostly holds within the code I could read. That narrower claim is that the parameters read in `EntryRecorder.on_train_batch_start` at batch 0 are the objects and values the first `training_step` forward uses. Two things are still open: torch built-in module sources and some callbacks were not fetched (sections 4-5).

"Bit-equal to the model as built at :699" is an inference, not a measurement. The formal flow records nothing at :699, and the exactness of the CPU-to-GPU copy is in ATen C++, which is not in LIB (section 13).

# 1. A wrapper used by the forward instead of pl_module: not real

- `strategy='auto'` with one device gives SingleDeviceStrategy:
  - accelerator_connector.py:151-152 `if self._strategy_flag == "auto": self._strategy_flag = self._choose_strategy()`
  - :411-419 `if len(self._parallel_devices) <= 1: ... return SingleDeviceStrategy(device=device)`
- fit binds the module itself: trainer.py:577-578 `model = _maybe_unwrap_optimized(model)` / `self.strategy._lightning_module = model`; strategy.py:115-116 `self._lightning_module = model` / `self.model = model`.
- Setup returns the same object:
  - strategy.py:154 `self.model = self.precision_plugin.convert_module(self.model)`, with fabric precision.py:48-54 `return module`
  - strategy.py:253-256 `_setup_model ... return model`
  - pl precision.py:40-44 `connect ... return model, optimizers, lr_schedulers`
- The training step goes straight to the module: strategy.py:389-391 `if self.model != self.lightning_module: return self._forward_redirection(...)` / `return self.lightning_module.training_step(*args, **kwargs)`. torch module.py defines no `__eq__` (grep hit only zero_grad at :2949), so the comparison is by identity.
- Callbacks get the same object: call.py:228 `fn(trainer, trainer.lightning_module, *args, **kwargs)`.
- base_model.py:52 `prediction, loss = self.forward(batch)`.

# 2. Precision conversion: not real

- accelerator_connector.py:469-470 `if self._precision_flag == "32-true": return Precision()`.
- fabric precision.py:72-79 `convert_input ... return data`; :68-70 `forward_context ... return nullcontext()`.
- The entry refuses a mismatch: train_entry.py:356-357 `if actual['precision'] != values['precision']: problems.append(...)`.

# 3. Lightning setup changing values (between :699 and batch 0): not real in LIB code

- Order: trainer.py:1022 connect → 1039 `_call_setup_hook` → 1041 `_call_configure_model` → 1046 restore → 1053 `strategy.setup` → 1057-1058 on_fit_start → 1070 restore_training_state → 1113 `self.lightning_module.zero_grad()`.
- Restore is a no-op with `ckpt_path=None`: checkpoint_connector.py:77-79 `if not checkpoint_path: ... return`.
- The SLURM "hpc" auto-resume (:121 `if ckpt_path is None and SLURMEnvironment.detect() and self._hpc_resume_path is not None`) needs an `hpc_ckpt_*` file in `default_root_dir`. That is `run_dir` inside a root that must not exist beforehand (train_entry.py:620-621), so it cannot fire.
- The device move: single_device.py:79 `self.model.to(self.root_device)` → module.py:1370-1374 `t.to(device, dtype if ... else None, non_blocking)` (dtype None, so a device-only copy) → :996 `param.data = param_applied`. Both `__future__` flags are False (torch/__future__.py:1-2).
- Optimizers are built after the move (strategy.py:155 then 159), so Adam holds the module's own Parameter objects.
- The only parameter-loading paths in LIB are the checkpoint loads (strategy.py:372; directory grep). MODEL has no `configure_model`, `setup` or `example_input_array`, so ModelSummary runs no forward (model_summary.py:327-328 `if self._model.example_input_array is not None: self._forward_example_input()`).
- Caveat: that `.to()` gives bit-exact values is not provable from LIB (ATen copy kernels are not fetched).

# 4. Anything between the hook and the forward: not real in fetched code; open for unfetched callbacks

- Order at batch 0: training_epoch_loop.py:334-336 runs callbacks, then the module hook, then the strategy hook, then :352 `automatic_optimization.run`.
- The module and strategy hooks are no-ops: hooks.py:68-78 has an empty body; strategy.py:578-580 `pass`.
- The forward comes before any update:
  - LightningModule.optimizer_step → precision optimizer_step, pl precision.py:122-123 `optimizer.step(closure=closure)`
  - adam.py:225-227 `if closure is not None: with torch.enable_grad(): loss = closure()` runs before the parameter loop at :229
  - inside the closure, automatic.py:131 `step_output = self._step_fn()` (the forward) runs before :137 zero_grad and :140 backward
- Callback order: callback_connector.py:265 `return tuner_callbacks + other_callbacks + checkpoint_callbacks`, so EntryRecorder runs before the progress bar, ModelSummary and external callbacks.
- No fetched Lightning callback defines `on_train_batch_start` (directory grep: only callback.py:76, hooks.py:68, strategy.py:578).
- **Open**: `RichProgressBar` and `RichModelSummary` are chosen when rich is installed (callback_connector.py:129, :154). Not fetched: `pytorch_lightning/callbacks/progress/rich_progress.py`, `pytorch_lightning/callbacks/rich_model_summary.py`.
- **Open**: callbacks from installed entry points are added at callback_connector.py:84 `self.trainer.callbacks.extend(_load_external_callbacks("pytorch_lightning.callbacks_factory"))`. The installed entry-point metadata was not fetched.
- `check_built_trainer` checks only checkpoint callbacks (train_entry.py:360), not the rest of the callback list.

# 5. Parameters or buffers missing from state_dict: none in MODEL; torch built-ins open

- state_dict takes every non-None parameter and persistent buffer of every registered submodule:
  - module.py:2159-2164 `destination[prefix + name] = param if keep_vars else param.detach()` ... `if buf is not None and name not in self._non_persistent_buffers_set`
  - :2268-2274 recurses through submodules
- MODEL registers no buffers (directory grep: only autobot.py:126, 212, 229).
- `pe` is a frozen Parameter, so it is included: autobot.py:126 `self.register_parameter('pe', nn.Parameter(pe, requires_grad=False))`.
- Lightning registers no state_dict hooks or extra state (grep of `LIB\pytorch_lightning\core\` found nothing).
- **Open, not fetched**: `torch/nn/modules/activation.py` (MultiheadAttention), `torch/nn/modules/transformer.py`, `torch/nn/modules/linear.py`, `torch/nn/modules/normalization.py`, `torch/nn/modules/dropout.py`. From LIB I cannot rule out non-persistent buffers, extra state, or extra registered submodules (for example a kept template layer) in these modules.
- Scope caveat: the forward also reads state that is not a parameter or buffer:
  - the train/eval flag (dropout is active)
  - the CUDA RNG (dropout masks)
  - config weights (autobot.py:450-452)
  - masks built on each call (autobot.py:244, 328)
  - `min_stdev` (:148)

  state_dict records none of these.

# 6. Parameters created lazily during forward: not real in MODEL

There are no Lazy modules, and every `nn.Parameter` and submodule is created in `__init__` (autobot.py:190-237). `KLDivLoss` is created on each call but holds no parameters and is not registered (:494). Torch built-ins: see section 5.

# 7. Gradient state: not real

At batch 0 grads are None (trainer.py:1113; module.py:2949 `zero_grad(self, set_to_none: bool = True)`) and the optimizer state is empty (train_entry.py:512-513 records this). Reading with `keep_vars=False` returns `param.detach()` (module.py:2161), which creates no graph.

Caution: on a tensor already on the CPU, `.cpu()` returns the same tensor, not a copy. All parameters are on cuda:0 here, but `clone()` would make the copy explicit.

# 8. The forward bypasses `Module.__call__`: not relevant to this hook

`self.forward(batch)` (base_model.py:52) means hooks registered on the top module never fire. This matters for the reviewer's one-shot fallback (ANSWER item 4): the hook would have to sit on a submodule called through `__call__`, for example `self.agents_dynamic_encoder(...)` at autobot.py:311.

# 9. Budget guard and controlled files: real (numbers change) and a possible stop

- The extra bytes stay in the tree and enter every later measurement: entry_budget.py:179-181 `self.high_water = max(self.high_water, tree_allocated_bytes(self.output_root))`.
- So these later numbers shift:
  - every later `before_save` row (`used_allocated_bytes`, `remaining_reservation_bytes`, `projected_free_bytes`, :269-271)
  - every `after_save` and `post_complete` row (:319-322, :338-340)
  - the local backend check `if used + upcoming > self.quota_bytes` (:192)
- Possible stop: each epoch needs `remaining >= 2*save_hard_limit` (:244-246, :265-266). The config only checks `sum(limits[:4]) + 2 * limits[4] > limits[5]` (entry_config.py:518-519). It never checks room for 100 checkpoints plus an extra file, so a reservation sized tightly could fail at a late epoch with `BudgetStop` (exit 6). The reservation values are not in my scope, so I cannot rule this out.
- Gap: the mid-write recheck runs only every 64 MiB (entry_budget.py:411 `recheck_every_bytes=1 << 26`, :427). An ~18 MB file therefore gets no floor check while it is written.
- If `save_state_bounded` is called without `guard.before_save`/`after_save` (the segment pattern at train_entry.py:847-850), the bytes are counted with no row explaining them.
- The extra rows also draw on the log sub-reserve (:364-377).
- Location: save into `run_dir`, not `checkpoint_dir`. lineage_check.py:391-393 and :424-425 report any unknown file in the checkpoint directory as `unregistered_files`. Budget rows for another SHA do not disturb checkpoint qualification (:134 filters by `checkpoint_sha256`).

# 10. Exceptions in the hook end the run: real risk

Possible causes are `BudgetStop`, `SaveLimitExceeded`, or an `OSError` from `open(path, 'xb')` (entry_budget.py:412). The exception propagates through call.py:68-73 (`_interrupt` … `raise`), then train_entry.py:731-735 `_settle_failure`, then exit 6 or 1. The recording can therefore terminate a formal run.

# 11. Timing and stdout: timing real but harmless; stdout not inspected

- `timing_start` is set at the top of the hook (train_entry.py:502-503), and :525 writes `'batch_s': now - self.timing_start`. Hook time therefore lands in row 0 of `timing_rank0.jsonl`. Times are kept out of row comparisons (:465), so this is harmless.
- No timing-driven control: the profiler is PassThrough (setup.py:149 `trainer.profiler = profiler or PassThroughProfiler()`), and there is no Timer (callback_connector.py:158-159 `if max_time is None: return`).
- In ENTRY, "stdout" appears only in a comment (train_entry.py:769), and the only output is the final `print(json.dumps(...))` (:983). Outer wrappers are outside my scope.

# 12. Run identity and binding: real

- Editing `EntryRecorder` changes train_entry.py's SHA, which the launcher checks: entry_launcher.py:96-98 `if got != want: raise LaunchRefused('entry code ...')`. The config must then rebind it, so `config_file_sha256` changes (train_entry.py:429).
- `entry_code_sha256` is excluded from `binding_config_sha256` (entry_checkpoint.py:34-38).
- Any **new config key** (a flag or a path for the recording) is included in that hash unless it is added to `BINDING_OUT` (:336-343).
- That hash is written into the lineage `run_start` (train_entry.py:816) and each checkpoint's `cl89_meta` (entry_checkpoint.py:249-250), and resume checks it (:72-74).

# 13. "Bit-equal to :699" is not measured in the formal flow: real gap

The only state save before fit is in the segment flow: train_entry.py:845 `if flow == 'segment':` … `save_state_bounded(rt.torch, model.state_dict(), initial, ...)`. The formal fresh flow captures nothing at :699, so the equality to the built model rests on the copy semantics in section 3, which LIB cannot prove.

Closing it needs a CPU record before `run_fit` (the :845-850 pattern, budgeted) compared byte for byte with the batch-0 copy.

# 14. RNG: not real in the Python paths I read

None of these consume randomness in their Python code: `state_dict` (module.py:2195-2283), `.cpu()`, `hashlib`, or `torch.save` of CPU storages (serialization.py:1291-1313; only non-CPU storages are copied there). The Python, numpy, torch, CUDA and loader-generator RNG states are all saved in every checkpoint (entry_checkpoint.py:45-51, :248). So a run with the hook and a run without it can be compared through the epoch-1 `state_dict` and `cl89_rng`.

# 15. CUDA allocator, cuBLAS and cuDNN: open (not provable from LIB)

- The determinism flags are set and checked independently of the hook:
  - accelerator_connector.py:584, 590, 593 (`os.environ["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"`)
  - entry_determinism.py:48-62 (`assert_strict` at on_train_start and after fit)
- Copying a contiguous CUDA tensor with `.cpu()` should need no GPU memory. The ATen copy path is not fetched, so I cannot rule out a temporary GPU buffer (for example for a non-contiguous tensor). If one occurred it could:
  - shift the `max_memory_allocated` / `max_memory_reserved` row (train_entry.py:402)
  - change where the caching allocator places later blocks
- Address-independence of the deterministic kernels is likewise not provable from LIB.
- Keep the hook free of GPU compute (no GPU hashing, sums or `torch.equal`). Each epoch's checkpoint already does full GPU-to-CPU copies of the same tensors through `torch.save`.

# 16. DataLoader workers: not real for numbers

- Epoch 0's iterator, and so its workers, is created before training starts (fit_loop.py:209 `self.setup_data()` → :276 `iter(self._data_fetcher)`, ahead of on_train_start at :431). Its workers already exist when the hook runs.
- Epochs 1 and later rebuild the iterator after the hook (training_epoch_loop.py:245-246), and the new workers inherit main-process memory.
- Worker seeds come from the loader generator (dataloader.py:706-708 `.random_(generator=loader.generator)`) and `pl_worker_init_function` (fabric seed.py:95-110), not from main-process state. Not fetched: `torch/utils/data/_utils/worker.py`.
- Batch order does not depend on timing: `in_order: bool = True` (dataloader.py:267), not overridden in train_entry.py:335-337.
- The loader object is kept for a single device: data_connector.py:169-175 requires `is_distributed`, and accelerator_connector.py:554-568 gives False.
- Drop the CPU copies after saving; retained copies only cost memory in workers forked later.

# Also not fetched or not checked

- `unitraj/utils/visualization.py` and `wandb` are imported at base_model.py:6 and :9. Per the supplement, `visualization.py` on the server has a different digest from the local copy; its import-time side effects are not checked.
- ATen and C++ sources.
- The run's config values (reservation sizes, `load_num_workers`, `train_shuffle`).

# Bottom line

Reading `pl_module.state_dict()` at batch 0 does read the object and values that the first forward uses, apart from the open items in sections 4 and 5. It does not prove equality with the model at :699 (section 13). It is not free of side effects: it changes budget numbers, identity hashes and timing, and a failure in it can end the run.