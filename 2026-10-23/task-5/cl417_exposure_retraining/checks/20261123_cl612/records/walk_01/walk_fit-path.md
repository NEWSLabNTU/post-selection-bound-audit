## SCOPE

Everything below is read-only. I wrote no files, contacted no server and ran no Python or shell commands. I opened, listed and hashed no file whose name contains SEALED; the two Globs listed only `*.py` files and none had SEALED in the name.

**Outside the three folders (1 call):** Read `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md`. This is the supplement the relayed user request names. It was a single-file read, not a content search. It holds the reviewer's approval of the read-only 241 query, and I acted on nothing in it. The computed task lists the three folders as my only scope, so I am reporting this read for the reviewer to rule on.

**ENTRY = `...\cl117_port_entry\rev11\src\`**
- Glob `*.py`
- Read `train_entry.py` lines 300–559, 560–899, 160–259
- Grep `train_entry.py`: `build_model|lr_adapter|MultiStepLR|configure_optimizers|CallbackBase|CheckpointBase|CheckpointIO\b|def load_runtime`
- Read `entry_lr_adapter.py` (whole file)
- Grep `entry_checkpoint.py`: `def (on_|setup|state_dict|load_state_dict|build_publisher|build_checkpoint_io|load_checkpoint)|class `
- Read `entry_checkpoint.py` lines 186–285
- Grep ENTRY dir: `torch\.compile|\.compile\(|register_forward_pre_hook|register_forward_hook|register_step_pre_hook|register_optimizer_step_pre_hook|set_overwrite_module_params_on_conversion|set_swap_module_params_on_conversion|load_state_dict|set_default_device|set_default_dtype|\.to\(|\.cuda\(|\.half\(|\.double\(`

**MODEL**
- Read `base_model\base_model.py` (whole file)
- Grep `autobot\autobot.py`: `def |register_buffer|Lazy|nn\.init|reset_parameters|torch\.compile|on_|setup|configure_model|class `
- Read `autobot.py` lines 100–399 and 1–100
- Grep MODEL dir (glob `{autobot/autobot.py,base_model/base_model.py}`): `save_hyperparameters|example_input_array|automatic_optimization|configure_model|def setup|def on_|val_dataloader|train_dataloader`

**LIB = `...\20261123_cl612\records\sources_01\lib\`**
- Glob `**/*.py`
- `pytorch_lightning\trainer\trainer.py`
  - Grep `def (__init__|fit|_fit_impl|_run|...)`
  - Read lines 380–639, 340–381, 990–1309, 300–339
  - Grep `def enable_validation|def checkpoint_callbacks|def training\(|...` with -A12
  - Grep `def _log_hyperparams|...|^from|^import`
- `strategies\strategy.py`: Grep `def `; Read lines 40–339 and 340–650
- `strategies\single_device.py`: Read (whole file)
- `plugins\precision\precision.py` (PL) and `lightning_fabric\plugins\precision\precision.py`: Read both (whole files)
- `trainer\connectors\accelerator_connector.py`
  - Grep `32-true|def _check_and_init_precision|def _choose_strategy|SingleDeviceStrategy\(|...`
  - Read lines 106–165, 395–594, 180–394
  - Grep `_determine_root_gpu_device|^from|^import`
- `accelerators\cuda.py` (PL): Read (whole file)
- `lightning_fabric\accelerators\cuda.py`: Grep `def _clear_cuda_memory|def _check_cuda_matmul_precision` with -A14
- `trainer\call.py` and `trainer\connectors\callback_connector.py`: Read both (whole files)
- `loops\fit_loop.py`: Read lines 180–557
- Grep `LIB\pytorch_lightning` (recursive): `\.train\(|\.eval\(|_ModuleMode|module_mode`
- `callbacks\model_summary.py`: Read from line 30 to end
- `utilities\model_summary\model_summary.py`: Grep `example_input_array|...`; Read lines 210–394 and 75–124
- `core\module.py`
  - Grep `_example_input_array|...`
  - Read lines 120–379, 1115–1144, 1335–1394
  - Grep `def state_dict|def load_state_dict|def _apply|def to\(|def cuda`
- Grep `LIB\pytorch_lightning` (recursive): `\.trainer = |_maybe_unwrap_optimized|_verify_strategy_supports_compile`
- `utilities\compile.py`: Read from line 20 to end
- `trainer\connectors\data_connector.py`: Read lines 40–189; Grep `def is_defined|def _request_dataloader|class _DataLoaderSource` with -A14
- `trainer\connectors\checkpoint_connector.py`
  - Grep `def _select_ckpt_path|...`
  - Read lines 44–428
  - Grep `def __max_ckpt_version_in_folder` with -A30
- `loops\training_epoch_loop.py`: Grep `def `; Read lines 140–389, 519–589, 436–457
- `loops\optimization\automatic.py`: Read from line 100 to end
- `core\optimizer.py`: Grep `def step|...`; Read lines 40–254
- `lightning_fabric\utilities\optimizer.py` and `lightning_fabric\utilities\device_dtype_mixin.py`: Read both (whole files)
- `torch\nn\modules\module.py`
  - Grep `def _apply|def to\(|...`
  - Read lines 928–1037, 1255–1393, 2945–2984
  - Grep `def _save_to_state_dict|keep_vars else` with -A3
  - Grep `def __eq__|def __ne__|def __call__|...`
  - Grep `_wrapped_call_impl|...` (head 20)
  - Grep `__setattr__\("training", True\)|self\.training = mode`
- `torch\__future__.py`: Read (whole file)
- `torch\optim\lr_scheduler.py`: Grep `def __init__|...` (head 40); Read lines 119–188
- `torch\optim\optimizer.py`: Grep `def profile_hook_step|...`; Read lines 505–564, 56–85, 380–427, 564–583
- `torch\optim\adam.py`: Grep `def step|loss = closure\(\)|...`; Read lines 212–236
- `core\hooks.py`: Grep `def (setup|configure_model|...)`; Read lines 26–85, 320–349, 560–659
- Grep `LIB\pytorch_lightning\core`: `def configure_callbacks|def setup|...` with -A2
- Grep `LIB\pytorch_lightning\core`: `def __eq__|def __ne__`
- Grep `LIB\pytorch_lightning\callbacks\progress`: `def (setup|on_fit_start|...)|pl_module\.`
- `callbacks\progress\progress_bar.py`: Read lines 170–189
- `utilities\seed.py`: Grep `def isolate_rng|...`
- `loops\fetchers.py`: Grep `def __iter__|...`; Read lines 96–144
- `loops\utilities.py`: Grep `def _block_parallel_sync_behavior|def _set_sampler_epoch|def _parse_loop_limits` with -A20
- `core\mixins\hparams_mixin.py`: Grep `def hparams|_hparams\b|self\._hparams =` with -A8
- `trainer\setup.py`: Grep `def _init_profiler` with -A20
- Grep `LIB\pytorch_lightning\callbacks`: `def on_train_batch_start|class Checkpoint|def on_fit_start|def setup|def on_train_start` with -A4
- `callbacks\checkpoint.py`: Read (whole file)
- `trainer\configuration_validator.py`: Grep `def _verify_loop_configurations|...|model\.`

---

## 1. Trainer.__init__ (train_entry.py:837)

The model is not passed to `Trainer.__init__`, so nothing in it can touch a parameter.

**Global flags only.** `_set_torch_flags` sets `torch.backends.cudnn.benchmark = benchmark` (accelerator_connector.py:584). It then calls `torch.use_deterministic_algorithms(deterministic)` (:590) and sets `CUBLAS_WORKSPACE_CONFIG` (:593).

**Strategy.** `'gpu'` resolves to `'cuda'` (:141-142, 335-341). With one device, `_choose_strategy` returns `SingleDeviceStrategy(device=device)` (:411-419). The device comes from `_determine_root_gpu_device`, which is not fetched: `lightning_fabric/utilities/device_parser.py`.

**Precision.** The entry's plugin is a `CheckpointIO`, so it goes to `self.checkpoint_io = plugin` (:232-233) and leaves precision alone. `'32-true'` then gives `return Precision()` (:469-470).

**Callbacks.**
- `trainer.callbacks = callbacks or []` (callback_connector.py:68), so the list starts as [EntryRecorder, EpochPublishCheckpoint].
- No default ModelCheckpoint is added, because `if self.trainer.checkpoint_callbacks:` is true: the publisher is a `Checkpoint` (callback_connector.py:92; trainer.py:1397).
- `enable_progress_bar` and `enable_model_summary` are not passed, so they default to True (trainer.py:405-410).
  - A progress bar is appended: `RichProgressBar() if _RICH_AVAILABLE else TQDMProgressBar()` (:154-155).
  - A summary callback is appended: `RichModelSummary() if _RICH_AVAILABLE else ModelSummary()` (:129-130).
- External callbacks are added by `_load_external_callbacks("pytorch_lightning.callbacks_factory")` (:84). Not fetched: `lightning_fabric/utilities/registry.py`.
- `_reorder_callbacks` puts `Checkpoint`s last (:240-265).
- Final order: **[EntryRecorder, progress bar, model summary, (external, if any), EpochPublishCheckpoint]**. EntryRecorder runs first in every callback hook.

**Profiler.** `trainer.profiler = profiler or PassThroughProfiler()` (setup.py:149).

## 2. fit → _fit_impl → _run

Each row is a call that could touch module state, with whether it writes any parameter or buffer in this run.

| # | Call (file:line) | Code | Writes parameters or buffers in this run? |
|---|---|---|---|
| 1 | trainer.py:577 → compile.py:105-109 | `if isinstance(model, OptimizedModule): return from_compiled(model)` / `if isinstance(model, pl.LightningModule): return model` | **No.** AutoBotEgo is a LightningModule. No `torch.compile` appears in ENTRY (Grep). |
| 2 | trainer.py:579 → compile.py:117 | `if model._compiler_ctx is not None:` | **No.** `_compiler_ctx` is initialised to None (module.py:148). |
| 3 | trainer.py:584 → call.py:47-49 | `if trainer.strategy.launcher is not None: ... return trainer_fn(*args, **kwargs)` | **No.** SingleDeviceStrategy's `_configure_launcher` is a no-op (strategy.py:118-119), so the call is direct. |
| 4 | trainer.py:617 → data_connector.py:124 | `model.trainer = self.trainer` | **No.** It also sets `val_loop._data_source.instance = ... model` (:143-145), because there is no val loader. |
| 5 | trainer.py:624-629 → checkpoint_connector.py:121, 138-140 | `if ckpt_path is None and SLURMEnvironment.detect() and self._hpc_resume_path is not None: ckpt_path = "hpc"` … `if model_provided and ckpt_path is None: return None` | **No, with one condition.** It returns None unless SLURM is detected **and** `default_root_dir` (= the fresh `run_dir`) contains a file whose name contains `hpc_ckpt_` (:536-544). The entry creates that directory fresh at train_entry.py:789. `slurm.py` is not fetched. |
| 6 | trainer.py:1018-1019 | `parsing.clean_namespace(model.hparams)` | **No.** `hparams` is an empty AttributeDict (hparams_mixin.py:175-177; MODEL never calls `save_hyperparameters`). Not fetched: `utilities/parsing.py`. |
| 7 | trainer.py:1022 → strategy.py:115-116 | `self._lightning_module = model` / `self.model = model` | **No.** References only. |
| 8 | trainer.py:1024 → callback_connector.py:210-212 | `configure_callbacks` → default `return []` (module.py:988) | **No.** |
| 9 | trainer.py:1033 → strategy.py:129 → cuda.py:44-47 | `torch.cuda.set_device(device)` | **No.** The model is still on CPU here. |
| 10 | trainer.py:1037 | `prepare_data` | **No.** Not overridden (data_connector.py:98). |
| 11 | trainer.py:1039 → call.py:92-94 | `module._device = trainer.strategy.root_device` | **No.** This sets a Python attribute on mixin modules, not a tensor. Callback `setup` hooks: ProgressBar only stores the trainer (progress_bar.py:175-178); the entry callbacks define none. LightningModule `setup` is not overridden. |
| 12 | trainer.py:1041 → call.py:123-129 | `if is_overridden("configure_model", trainer.lightning_module): ...` | **No.** Neither `configure_model` nor `configure_sharded_model` is overridden in MODEL, so the hook is never called. |
| 13 | trainer.py:1044-1046 → checkpoint_connector.py:77-79, 279-280 | `if not checkpoint_path: ... return`; `restore_model`: `if not self._loaded_checkpoint: return` | **No.** `restore_checkpoint_after_setup` is False (strategy.py:449-458), and `ckpt_path` is None, so `load_model_state_dict` (strategy.py:370-372) is never reached. |
| 14 | trainer.py:1053 → strategy.py:149 → cuda.py:52-53, fabric cuda.py:183-186 | `torch._C._cuda_clearCublasWorkspaces()` / `torch.cuda.empty_cache()` | **No.** |
| 15 | strategy.py:154 → fabric precision.py:48-54 | `convert_module` → `return module` | **No.** Base Precision for `'32-true'`; PL `Precision` does not override `convert_module`. No dtype cast. |
| **16** | **strategy.py:155 → single_device.py:77-79** | **`self.model.to(self.root_device)`** | **Yes: the only parameter and buffer move on the path.** See §3. |
| 17 | strategy.py:156, 253-256 | `_setup_model` → `return model` | **No.** No wrapper is added. |
| 18 | strategy.py:159, 139 → optimizer.py:180 → autobot.py:387-390 | `optim.Adam(self.parameters(), ...)`; `MultiStepLR(...)` (verbose dropped by entry_lr_adapter.py:21-23) | **No parameter write.** The scheduler constructor (lr_scheduler.py:130-135, 171, 174) sets `group["initial_lr"]`, patches `opt.step`, and runs `_initial_step()`, which only sets the lr. Adam is built on the parameters **after** the GPU move. |
| 19 | strategy.py:160 → PL precision.py:40-44 | `connect` → `return model, optimizers, lr_schedulers` | **No.** |
| 20 | strategy.py:162 → fabric optimizer.py:32 | `for p, v in optimizer.state.items():` | **No.** Adam state is empty before the first step. |
| 21 | trainer.py:1057 → model_summary.py (callback) 64, 90 → model_summary.py 228, 326-330 | `summary = OrderedDict((name, LayerSummary(module)) ...)`; `if self._model.example_input_array is not None: self._forward_example_input()`; `layer.detach_hook()` | **No.** `example_input_array` is None (module.py:140, 260; MODEL never sets it), so no summary forward runs. The shape hooks are registered (:113) and then removed. The parameter counts only read `p.numel()` (:295-299). With rich installed, `RichModelSummary` is used instead and is **not fetched** (`callbacks/rich_model_summary.py`). |
| 22 | trainer.py:1058 | LightningModule `on_fit_start` | **No.** Empty default (hooks.py:30-35), not overridden. |
| 23 | trainer.py:1061-1062 | `_log_hyperparams(self)` | Logger is False, so there are no loggers. Not fetched: `loggers/utilities.py`. |
| 24 | trainer.py:1070, 1072 → checkpoint_connector.py:297-298, 227-228 | `if not self._loaded_checkpoint: return`; `torch.cuda.empty_cache()` | **No.** |
| 25 | trainer.py:1113 → torch module.py:2967-2970 | `self.lightning_module.zero_grad()` → `p.grad = None` | **No.** Touches gradients only. |
| 26 | trainer.py:1120-1121, 1130-1135 | `with isolate_rng(): self._run_sanity_check()`; `should_sanity_check = (self.enable_validation and self.num_sanity_val_steps > 0 ...)` | **No.** No sanity step runs. `enable_validation` is False: the val source is the module, whose `val_dataloader` is not overridden (data_connector.py:312; trainer.py:1356-1360), and `num_sanity_val_steps` is 0. `isolate_rng` saves and restores RNG only (seed.py:44-46). |

**There is no `model.train()` call on this path.** Lightning 2.6.6 has no `_run_train`. A Grep for `.train(`/`.eval(` in LIB `pytorch_lightning` finds only the evaluation and test hooks, the summary forward and export paths, none of which run here. The module is in training mode from construction (torch module.py:506 `super().__setattr__("training", True)`). Mode flags are not tensors in any case.

## 3. The one write: model_to_device (single_device.py:79)

**Lightning wrapper.** `_DeviceDtypeModuleMixin.to` (device_dtype_mixin.py:57-59) updates `_device` and calls `super().to(...)`.

**The copy.** `torch.nn.Module.to` builds `convert` (module.py:1370-1374): `return t.to(device, dtype if t.is_floating_point() or t.is_complex() else None, non_blocking)`. Only a device is passed, so `dtype` is None: **no dtype cast**, only a device copy.

**Parameters** (module.py:958-1005):
- `param_applied = fn(param)`.
- If `compute_should_use_set_data` is true: `param.data = param_applied`, so the same Parameter object gets new CUDA storage.
- Otherwise: `out_param = Parameter(param_applied, param.requires_grad); self._parameters[key] = out_param`, so a new Parameter object is created.
- `compute_should_use_set_data` depends on `torch._has_compatible_shallow_copy_type` (C++, not in LIB) and on `get_overwrite_module_params_on_conversion()`, which defaults to False (`__future__.py:1, 25-32`).
- The swap branch is off because `_swap_module_params_on_conversion` is False (`__future__.py:2`), and ENTRY never sets either flag (Grep).
- Either way the **storage is new (on the GPU)**. Parameter object identity is not determined from the fetched files.

**Buffers.** `self._buffers[key] = fn(buf)` (:1033-1035) creates new tensor objects. AutoBot declares no buffers: there is no `register_buffer`, and positional encoding is `self.register_parameter('pe', nn.Parameter(pe, requires_grad=False))` (autobot.py:126). The model has no BatchNorm (autobot.py:1-240). Whether torch's built-in Linear, LayerNorm, MultiheadAttention or Transformer layers own buffers is **not fetched** (`torch/nn/modules/{linear,normalization,activation,transformer}.py`).

**Values and timing.** No Python code on the path changes values. The copy kernel itself is C++ and not fetched. The move happens before Adam is built (row 18), so the optimizer holds the GPU parameters.

## 4. _run_stage → fit_loop.run → epoch loop, up to batch 0

- **fit_loop.run.** `fit_loop.run` (fit_loop.py:208-224) calls `setup_data()` (:226-276). This wraps the loader in a `CombinedLoader` (:241-242), selects a data fetcher, and creates the DataLoader iterator: `iter(self._data_fetcher)` (:276). This is data only; the model is not referenced.
- **reset.** `reset()` calls `torch.set_grad_enabled(True)` (:386).
- **on_run_start** (:414-433):
  - The val setup branch is skipped because `_should_check_val_epoch` needs `enable_validation` (training_epoch_loop.py:523-527).
  - `_warn_if_modules_in_eval_mode` only reads `module.training` (:532-543).
  - Then the `on_train_start` hooks run in this order:
    - callbacks: EntryRecorder (train_entry.py:473-495; reads only, and wraps `sampler.set_epoch`), then TQDM (tqdm_progress.py:261-262);
    - the module (empty, hooks.py:44-45);
    - the strategy (`pass`, strategy.py:546-548).
- **on_advance_start** (:435-454):
  - `_set_sampler_epoch` runs.
  - Then the `on_train_epoch_start` hooks:
    - EntryRecorder: timing only (train_entry.py:497-499);
    - EpochPublishCheckpoint: restores RNG only if `ctx.pending_rng`, which is set only by `on_load_checkpoint` and so never in a fresh run, then checks scheduler `last_epoch` (entry_checkpoint.py:268-281);
    - the module.
- **Epoch loop.** `advance` → `epoch_loop.run` (:469; training_epoch_loop.py:148-158) → `reset` → `on_run_start` (:239-251; no second `iter()` at epoch 0).
- **training_epoch_loop.advance** (:274-336):
  - `batch, _, __ = next(data_fetcher)` (:311)
  - `trainer.precision_plugin.convert_input(batch)` (:320), an identity (fabric precision.py:72-79)
  - `_on_before_batch_transfer` (:321)
  - `batch_to_device` (:322 → strategy.py:275-278 → hooks.py:612 `move_data_to_device(batch, device)`), which moves the batch only
  - `increment_ready` (:324) and `_logger_connector.on_batch_start(batch)` (:325)
  - `call._call_callback_hooks(trainer, "on_train_batch_start", batch, batch_idx)` (:334). **EntryRecorder runs first here** (call.py:224-228).

## 5. Between EntryRecorder.on_train_batch_start (batch 0) and the start of training_step (batch 0)

In order, after EntryRecorder returns:

1. **Remaining callbacks' `on_train_batch_start`** (call.py:224-228), in the order progress bar, model summary, external, EpochPublishCheckpoint.
   - TQDMProgressBar, ProgressBar, ModelSummary and EpochPublishCheckpoint do not override this hook, so the base no-op `Callback.on_train_batch_start` runs (callback.py:76-79; checkpoint.py:4 adds nothing).
   - The Rich variants and any external callbacks are **not fetched**.
   - call.py:230-232 restores `_current_fx_name`.
2. **LightningModule hook.** `call._call_lightning_module_hook(trainer, "on_train_batch_start", ...)` (training_epoch_loop.py:335) runs the empty default (hooks.py:68-78), which is not overridden. Profiler: PassThrough.
3. **Strategy hook.** `call._call_strategy_hook(trainer, "on_train_batch_start", ...)` (:336) runs `pass` (strategy.py:578-580).
4. **Bookkeeping.** `should_skip_rest_of_epoch = response == -1`, then `self.batch_progress.increment_started()` (:337-342).
5. **Kwargs.** `_build_kwargs` puts `kwargs["batch"] = batch` and checks the `training_step` signature for `batch_idx` (:570-588).
6. **Optimisation entry.** `with trainer.profiler.profile("run_training_batch"):` then `self.automatic_optimization.run(trainer.optimizers[0], batch_idx, kwargs)` (:349-352).
7. **Closure built, nothing called.** `_make_closure` (automatic.py:199-205) builds `Closure(step_fn, backward_fn, zero_grad_fn)`.
8. **Branch on gradient accumulation** (automatic.py:174-192; training_epoch_loop.py:440, 447-454):
   - **`accumulate_grad_batches` > 1 and batch 0 is not the last batch:** `closure()` is called directly (automatic.py:184-185). `_block_parallel_sync_behavior` just yields for a non-parallel strategy (loops/utilities.py:106-110).
   - **`accumulate_grad_batches` == 1:** `_optimizer_step` (:245-277) runs this chain:
     - `optimizer = trainer.strategy._lightning_optimizers[0]`
     - LightningModule `optimizer_step` → `optimizer.step(closure=optimizer_closure)` (module.py:1368)
     - `LightningOptimizer.step`: `self._on_before_step()`, a no-op (core/optimizer.py:146, 53), then `self._strategy.optimizer_step(...)` (:154)
     - `Strategy.optimizer_step` (strategy.py:236-239) → `Precision.optimizer_step`: `closure = partial(self._wrap_closure, ...)` then `optimizer.step(closure=closure)` (PL precision.py:122-123)
     - The scheduler's patched instance wrapper sets `opt._opt_called = True` (lr_scheduler.py:163-166)
     - `profile_hook_step` runs the global and per-instance optimizer step pre-hooks (optimizer.py:519-523). ENTRY registers none (Grep); nothing else on the path does either.
     - `_use_grad_for_differentiable`: `torch.set_grad_enabled(self.defaults["differentiable"])` (optimizer.py:79-81)
     - `Adam.step`: `self._accelerator_graph_capture_health_check()`, then `with torch.enable_grad(): loss = closure()` (adam.py:222-227)
     - `Precision._wrap_closure`: `closure_result = closure()` (PL precision.py:109)
9. **Into training_step.**
   - `Closure.__call__` → `closure` (automatic.py:145-146, 129-131): `step_output = self._step_fn()`.
   - `_training_step` → `call._call_strategy_hook(trainer, "training_step", *kwargs.values())` (:319).
   - `Strategy.training_step` (strategy.py:388-391): `with self.precision_plugin.train_step_context():`, which is a nullcontext (PL precision.py:169-172; fabric precision.py:68-70).
   - `if self.model != self.lightning_module:` is False: the model was never wrapped, and no `__eq__` is defined in LIB `core` or torch `module.py`.
   - So `return self.lightning_module.training_step(*args, **kwargs)` runs, which is **base_model.py:51-52: `prediction, loss = self.forward(batch)`**.

**Nothing in steps 1–9 writes a parameter or buffer.** One correction to the task's ordering: in 2.6.6, `zero_grad` and `backward` run **after** `training_step`, inside the closure (automatic.py:131-140: `step_output = self._step_fn()` comes before `self._zero_grad_fn()` and `self._backward_fn(...)`). The Adam update itself (adam.py:229 onward) comes only after the closure returns.

## 6. Points that matter for CL612's design

- **The recorder sees exactly what the first forward uses, with one condition on the copy.**
  - `pl_module.state_dict()` returns `param.detach()` and `buf.detach()`. These alias the live GPU storage (module.py:2161, 2164).
  - Because nothing writes between the hook and the forward, they are what the first forward uses.
  - The CPU copy must be complete before Adam's in-place update after the closure (adam.py:229+). A synchronous copy is needed; a non-blocking copy into pinned memory is not safe here. Its exact semantics are C++ and not fetched.
  - Non-persistent buffers are left out of `state_dict` (module.py:2163). `named_buffers()` would cover them if any exist; the torch module files are not fetched.
- **Hook fallback: the root module's forward is called directly.** BaseModel calls `self.forward(batch)` (base_model.py:52), not `self(batch)`. A forward pre-hook on the root AutoBotEgo therefore would **not** fire on this path, because hooks run only through `__call__` → `_wrapped_call_impl`/`_call_impl` (torch module.py:1775-1787). A one-shot hook would have to sit on the first submodule called, `self.agents_dynamic_encoder(agents_tensor)` (autobot.py:311).
- **Everything before the hook is fixed.**
  - The only parameter or buffer operation between `build_model` (train_entry.py:699, CPU) and batch 0 is the device copy in §3.
  - There is no restore, compile, wrapper, precision cast, `configure_model`, lazy module (no `Lazy` in autobot.py), summary forward or sanity step.
  - ENTRY makes no `.to()`, `.cuda()` or `load_state_dict` call before fit (Grep).
  - `initial_model_state.pt` is saved only in the `segment` flow (train_entry.py:845-850), so not in this run.

## 7. Not fetched or unverified

- `lightning_fabric/utilities/device_parser.py`: the root device index
- `lightning_fabric/utilities/registry.py`: external callbacks, which `check_built_trainer` does not inspect beyond checkpoint callbacks (train_entry.py:360)
- `callbacks/rich_model_summary.py` and `callbacks/progress/rich_progress.py`: used if `rich` is installed
- `plugins/environments/slurm.py`
- `utilities/parsing.py` and `loggers/utilities.py`
- `utilities/model_registry.py`: `_is_registry(None)` at trainer.py:622
- torch's built-in module files: which buffers Linear, LayerNorm, MultiheadAttention and Transformer layers own
- C++ behaviour: `_has_compatible_shallow_copy_type` and `Tensor.to`

I did not guess the contents of any of these.