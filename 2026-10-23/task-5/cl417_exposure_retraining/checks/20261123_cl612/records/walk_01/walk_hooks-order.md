## SCOPE (every tool call, in order)

Abbreviations: LIB = `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl612\records\sources_01\lib\`, PL = LIB`pytorch_lightning\`, ENTRY = `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\src\`, MODEL = `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\tests\real_chain\unitraj\models\`

1. update_plan: no path. The hook refused it because I am a subagent.
2. Read `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md`. This is the supplement named in the relayed user request. It is outside the three named folders, and it was a single-file read, not a search.
3. PowerShell `Get-FileHash -Algorithm SHA256` on that same file. Result: `3c2d985820bc7e541b792d733e5b791c65d185220d5586563a868aeb643533be`, which equals the stated digest.
4. Read PL`trainer\call.py`
5. Read PL`trainer\connectors\callback_connector.py`
6. Read PL`loops\training_epoch_loop.py`
7. Read PL`loops\optimization\automatic.py`
8. Read PL`loops\optimization\closure.py`
9. Grep PL`core\module.py`, pattern `def (optimizer_step|optimizer_zero_grad|toggle_optimizer|untoggle_optimizer|training_step|lr_scheduler_step|_on_before_batch_transfer|_apply_batch_transfer_handler|example_input_array|backward)|_example_input_array|def forward`
10. Grep PL`core\hooks.py`, pattern `def (on_train_start|on_train_epoch_start|on_train_batch_start|on_before_zero_grad|on_before_backward|on_after_backward|on_before_optimizer_step|configure_model|configure_sharded_model|setup|on_fit_start|on_before_batch_transfer|transfer_batch_to_device|on_after_batch_transfer|on_train_batch_end)`
11–14. Read PL`core\hooks.py`, lines 25–114, 205–344, 410–449 and 560–669
15–17. Read PL`core\module.py`, lines 240–379, 1115–1204 and 1300–1394
18. Grep PL`strategies\strategy.py`, pattern `def (training_step|optimizer_step|on_train_batch_start|batch_to_device|setup|model_to_device|_setup_model|setup_optimizers|connect|post_training_step|backward|on_train_start|tensor_init_context|model_sharded_context|lightning_module|model|_forward_redirection|process_dataloader|setup_environment|on_exception)|class _ForwardRedirection|def __call__`
19–20. Read PL`strategies\strategy.py`, lines 100–399 and 500–650
21. Read PL`plugins\precision\precision.py`
22. Read PL`strategies\single_device.py`
23. Read LIB`lightning_fabric\plugins\precision\precision.py`
24. Read PL`loops\fit_loop.py`
25. Read PL`trainer\trainer.py`, lines 1–40
26. Grep PL`trainer\trainer.py`, pattern `def (fit|_fit_impl|_run|_run_stage|_run_sanity_check|current_epoch|global_step|__init__)\b|enable_model_summary|_callback_connector\.|_call_configure_model|_call_setup_hook|setup_environment|strategy\.setup\(|_call_callback_hooks\(self, "on_fit_start"|on_fit_start|_checkpoint_connector\.|_run_sanity_check\(|num_sanity_val_steps|_signal_connector|strategy\.connect|_data_connector\.attach_data|_log_hyperparams|_lightning_module\.|fit_loop\.run|isolate_rng|torch\.no_grad|inference_mode|\.train\(\)|\.eval\(\)`
27–30. Read PL`trainer\trainer.py`, lines 995–1164, 400–459, 1545–1574 and 560–639
31. Read PL`callbacks\model_summary.py`
32. Read PL`utilities\model_summary\model_summary.py`
33. Read ENTRY`train_entry.py`, lines 320–559
34. Read PL`callbacks\rich_model_summary.py`. The file does not exist, so it was not fetched.
35. Read ENTRY`train_entry.py`, lines 680–879
36. Read PL`trainer\trainer.py`, lines 340–401
37. Grep ENTRY`entry_checkpoint.py`, pattern `def build_publisher|class EpochPublishCheckpoint|def on_|def state_dict|def load_state_dict|def setup|class PublishContext`
38. Read ENTRY`entry_checkpoint.py`, lines 200–339
39. Grep ENTRY (the folder), pattern `CheckpointBase|CallbackBase|multistep_lr_adapter|drop_verbose_keyword|def build_model|example_input_array|configure_model|enable_model_summary|enable_progress_bar|num_sanity_val_steps`
40. Grep MODEL (the folder), pattern `example_input_array|def (setup|configure_model|configure_sharded_model|on_fit_start|on_train_start|on_train_epoch_start|on_train_batch_start|configure_callbacks|on_before_batch_transfer|transfer_batch_to_device|on_after_batch_transfer|optimizer_step|optimizer_zero_grad|lr_scheduler_step|training_step|forward|configure_optimizers|on_before_zero_grad|backward|configure_gradient_clipping)|class \w+`
41. Read MODEL`base_model\base_model.py` (whole file)
42. Read ENTRY`entry_config.py`, lines 244–251
43. Read ENTRY`train_entry.py`, lines 165–259
44–45. Read MODEL`autobot\autobot.py`, lines 1–14 and 160–394
46. Grep MODEL`autobot\autobot.py`, pattern `BatchNorm|register_buffer|running_|LayerNorm|Dropout`
47. Read ENTRY`entry_lr_adapter.py` (whole file)
48. Read MODEL`autobot\autobot.py`, lines 114–133
49. Read PL`core\optimizer.py` (whole file)
50. Read PL`trainer\connectors\checkpoint_connector.py`, lines 1–60
51. Grep the same file, pattern `def (_restore_modules_and_callbacks|restore_training_state|resume_start|resume_end|_select_ckpt_path|restore_model|restore_callbacks)|if not self\._loaded_checkpoint|if checkpoint_path is None|_hpc_resume_path is not None|return$|ckpt_path is None`
52–53. Read the same file, lines 64–153 and 404–423
54. Grep LIB`torch\optim\lr_scheduler.py`, pattern `def _initial_step|self\._initial_step\(\)|class MultiStepLR|def step\(`
55. Grep LIB`torch\optim\optimizer.py`, pattern `def zero_grad|set_to_none: bool = True|p\.grad = None|def step`
56. Read LIB`torch\optim\lr_scheduler.py`, lines 140–274
57. Read LIB`torch\optim\optimizer.py`, lines 1028–1117
58. Grep LIB`torch\optim\adam.py`, pattern `def step|loss = closure\(\)|with torch\.enable_grad|_use_grad_for_differentiable`
59. Read LIB`torch\optim\adam.py`, lines 212–241
60. Grep PL`loops\progress.py`, pattern `def optimizer_steps|return self\.optimizer\.step\.total\.completed|def reset_on_run|def increment_ready|def increment_completed|class _OptimizationProgress|class _BatchProgress|class _Progress\b|def reset\(`
61. Read PL`loops\progress.py`, lines 20–309
62. Read PL`loops\loop.py`, lines 14–63
63. Grep PL`trainer\trainer.py`, pattern `def checkpoint_callbacks|isinstance\(c, Checkpoint\)|def callbacks|def precision_plugin|def lightning_module` (with -A3)
64. Grep PL`core\module.py`, pattern `def configure_callbacks` (with -A30)
65. Grep PL`callbacks\progress\tqdm_progress.py`, pattern `def on_train|def on_fit_start|def setup`
66. Grep PL`callbacks\checkpoint.py`, pattern `class Checkpoint|def `
67. Grep PL`trainer\connectors\accelerator_connector.py`, pattern `"32-true"|== "32-true"|return Precision\(\)|_check_and_init_precision|def _check_config_and_set_final_flags`
68. Read PL`callbacks\checkpoint.py` (whole file)
69. Read PL`trainer\connectors\accelerator_connector.py`, lines 456–473
70. Read PL`callbacks\progress\tqdm_progress.py`, lines 255–294
71. Grep PL`callbacks\callback.py`, pattern `def on_train_batch_start|def on_train_epoch_start|def on_train_start|def setup|def on_fit_start` (with -A3)
72. Grep LIB`lightning_fabric\utilities\registry.py`, pattern `def _load_external_callbacks`. The path does not exist, so it was not fetched.
73. Grep LIB`torch\nn\modules\module.py`, pattern `def zero_grad|p\.grad = None|p\.grad\.zero_\(\)|def state_dict\(`
74. Read LIB`torch\nn\modules\module.py`, lines 2949–2978
75. Grep LIB`torch\nn\modules\module.py`, pattern `def _save_to_state_dict|param if keep_vars else param\.detach\(\)|buf if keep_vars else buf\.detach\(\)`
76. Read LIB`torch\nn\modules\module.py`, lines 2144–2171
77. Grep PL`loops\utilities.py`, pattern `def _select_data_fetcher|dataloader_iter|return _PrefetchDataFetcher|_DataLoaderIterDataFetcher\(`
78. Grep ENTRY (the folder), pattern `register_\w*hook|register_forward|register_step`. No match.
79. Grep MODEL (the folder), the same pattern. No match.
80. Grep PL`trainer\trainer.py`, pattern `max_time: |enable_progress_bar: |barebones: bool|detect_anomaly: bool|accumulate_grad_batches: int`
81. Grep PL`utilities\types.py`, pattern `class LRSchedulerConfig|interval: str|frequency: int`. The path does not exist, so it was not fetched.

**Overreach statement**
- Every Grep and Read stayed inside LIB, ENTRY or MODEL, apart from items 2 and 3.
- I made no Glob or directory listing.
- I opened, listed and hashed no file whose name contains SEALED.
- I wrote nothing, ran no Python and contacted no server.
- Items 2 and 3 are the only accesses outside the three named folders. Both touch the single file that the user request names; neither is a recursive search. The reviewer may rule on them.

**Not fetched** (not in LIB): `pytorch_lightning/callbacks/rich_model_summary.py`, `lightning_fabric/utilities/registry.py`, `pytorch_lightning/utilities/types.py`. RichProgressBar was not attempted.

---

## (1) Callback order, and callback hooks against module hooks

**How the callback list is built.** `Trainer.__init__` passes `callbacks` to `on_trainer_init` (trainer.py:447-454). There:
- `self.trainer.callbacks = callbacks or []` (callback_connector.py:68) gives `[EntryRecorder, EpochPublishCheckpoint]` (train_entry.py:834).
- Checkpoint callback: `if self.trainer.checkpoint_callbacks:` (92). This is `[c for c in self.callbacks if isinstance(c, Checkpoint)]` (trainer.py:1397). The publisher qualifies because it subclasses `pytorch_lightning.callbacks.Checkpoint` (train_entry.py:253, 833; entry_checkpoint.py:236). So no default `ModelCheckpoint` is added; that would only happen in the `elif enable_checkpointing:` branch at 98-114.
- Timer: `if max_time is None: return` (158-159). The Trainer default is `max_time ... = None` (trainer.py:106), and the entry does not pass it.
- Progress bar: the entry does not pass `enable_progress_bar`, so the non-barebones default applies: `if enable_progress_bar is None: enable_progress_bar = True` (trainer.py:405-406). The connector then appends `RichProgressBar() if _RICH_AVAILABLE else TQDMProgressBar()` (153-155).
- Model summary: likewise, `if enable_model_summary is None: enable_model_summary = True` (409-410). The connector appends `RichModelSummary() if _RICH_AVAILABLE else ModelSummary()` (129-130).
- External callbacks: `self.trainer.callbacks.extend(_load_external_callbacks("pytorch_lightning.callbacks_factory"))` (84). I cannot say what this adds, because registry.py was not fetched.
- Reorder: `return tuner_callbacks + other_callbacks + checkpoint_callbacks` (240-265). The docstring says this preserves "the order of all other callbacks".

**Resulting order:** `[EntryRecorder, progress bar, model summary, (external, if any), EpochPublishCheckpoint]`.
- At `_run`, `_attach_model_callbacks` (trainer.py:1024) calls `configure_callbacks`. The default is `return []` (module.py:988), and MODEL does not override it. So the code returns at `if not model_callbacks: return` (callback_connector.py:211-212).
- The entry also checks `list(trainer.checkpoint_callbacks) != [publisher]` (train_entry.py:360-361).

**Dispatch.** `_call_callback_hooks` iterates `for callback in callbacks: ... fn(trainer, trainer.lightning_module, *args, **kwargs)` in list order (call.py:224-228).

**Hook order for the three hooks:**
- `on_train_start`: callbacks first, then the module, then the strategy:
  ```
  call._call_callback_hooks(trainer, "on_train_start")
  call._call_lightning_module_hook(trainer, "on_train_start")
  call._call_strategy_hook(trainer, "on_train_start")
  ```
  (fit_loop.py:431-433)
- `on_train_epoch_start`: callbacks, then the module (fit_loop.py:451-452).
- `on_train_batch_start`: callbacks, then the module, then the strategy:
  ```
  call._call_callback_hooks(trainer, "on_train_batch_start", batch, batch_idx)
  response = call._call_lightning_module_hook(trainer, "on_train_batch_start", batch, batch_idx)
  call._call_strategy_hook(trainer, "on_train_batch_start", batch, batch_idx)
  ```
  (training_epoch_loop.py:334-336)

So EntryRecorder runs first among the callbacks for every one of these hooks.

## (2) The first batch of a fresh run

**`batch_idx` is 0.**
- `reset()` on a fresh run takes the `else` branch: `self.batch_progress.reset_on_run()` (training_epoch_loop.py:231-232). That sets `current` to 0 (progress.py:185-186, 222-224).
- `batch_idx` is then computed as `batch_idx = self.batch_idx + 1` (314), where `self.batch_idx` is `self.batch_progress.current.ready - 1` = −1 (110). So it is 0.
- `restarting` starts as `self._restarting = False` (loop.py:24).
- `using_dataloader_iter` is False. The fetcher is `_PrefetchDataFetcher()` unless the step signature has `dataloader_iter` (loops/utilities.py:148-154), and `BaseModel.training_step(self, batch, batch_idx)` (base_model.py:51) does not.

**`trainer.current_epoch` is 0.**
- It is `self.fit_loop.epoch_progress.current.completed` (trainer.py:1562-1564).
- `on_run_start` sets `self.epoch_progress.current.completed = self.epoch_progress.current.processed` (fit_loop.py:418), which is 0.
- `on_advance_start` only increments `ready` and `started` (449, 454). `completed` is incremented only after epoch end (500).

**`trainer.global_step` is 0.**
- It is `self.fit_loop.epoch_loop.global_step` (trainer.py:1559), which resolves to `self.automatic_optimization.optim_progress.optimizer_steps` (training_epoch_loop.py:116), which is `self.optimizer.step.total.completed` (progress.py:296-297).
- That counter is incremented only after the optimizer step returns (automatic.py:279-280).
- Restoring a checkpoint is a no-op here. `ckpt_path=None` with `model_provided` returns None (checkpoint_connector.py:138-140). `resume_start` returns at `if not checkpoint_path:` (77-79), and the `restore_*` functions return at `if not self._loaded_checkpoint: return` (e.g. 297-298). One condition: line 121 can substitute `"hpc"` if `SLURMEnvironment.detect()`; I did not check whether 241 is a SLURM environment.

**The publisher's `on_train_epoch_start` runs before `EntryRecorder.on_train_batch_start`.** `_FitLoop.run` calls `on_advance_start()`, which holds the epoch-start hooks (fit_loop.py:451), before `advance()`, which calls `self.epoch_loop.run(...)` (216-217, 469). In a fresh run the publisher's hook does three things, none of which touches parameters:
- checks the stop watch;
- skips the RNG restore, because `ctx.pending_rng` is None and `ctx.resumed` is False (entry_checkpoint.py:214, 218, 271-276);
- checks `config.scheduler.last_epoch != ctx.completed` (279-281).

**The batch is already on the GPU when EntryRecorder sees it.** `batch = call._call_strategy_hook(trainer, "batch_to_device", batch, dataloader_idx=0)` (training_epoch_loop.py:322) runs before the hook at 334.

## (3) What runs after the callbacks' `on_train_batch_start` and before `training_step`

Steps in order, each with what it does to parameter and buffer values:

1. **The rest of the callback list after EntryRecorder.**
   - TQDMProgressBar defines only `on_train_start`, `on_train_epoch_start`, `on_train_batch_end`, `on_train_epoch_end` and `on_train_end` (tqdm_progress.py:261-292). It has no batch-start hook.
   - ModelSummary defines only `on_fit_start` (model_summary.py:59-60).
   - The publisher defines no batch-start hook, and the `Checkpoint` base class is empty (checkpoint.py:4-10).
   - The base `Callback.on_train_batch_start` is docstring-only (callback.py:76-79).
   - Not verified: RichProgressBar and RichModelSummary (not fetched), and any external callbacks.
2. **The module hook.** The default `on_train_batch_start` body is docstring-only (hooks.py:68-78), and MODEL does not override it. It returns None, so `should_skip_rest_of_epoch` is False.
3. **The strategy hook.** `Strategy.on_train_batch_start: pass` (strategy.py:578-580). `SingleDeviceStrategy` does not override it.
4. **Bookkeeping.** `increment_started()` (342), then `_build_kwargs`, which reads only the signature (582-588).
5. **`automatic_optimization.run(trainer.optimizers[0], batch_idx, kwargs)`** (352).
   - `_make_closure` only builds functions (199-205).
   - If `accumulate_grad_batches == 1`, the call goes to `self._optimizer_step(batch_idx, closure)` (192). Otherwise, on the first batch it runs `closure()` directly (185); see (4).
6. **`_optimizer_step`.**
   - `optimizer = trainer.strategy._lightning_optimizers[0]` (261) and `increment_ready` (267).
   - It calls the module hook `optimizer_step` (270-277). The default is `optimizer.step(closure=optimizer_closure)` (module.py:1368), not overridden in MODEL.
   - That calls `LightningOptimizer.step`: `self._on_before_step()` (a `do_nothing_closure`, core/optimizer.py:53, 146), then `self._strategy.optimizer_step(self._optimizer, closure, **kwargs)` (154).
   - That calls `Strategy.optimizer_step` → `self.precision_plugin.optimizer_step(...)` (strategy.py:236-239).
   - That calls `Precision.optimizer_step`: `closure = partial(self._wrap_closure, model, optimizer, closure); return optimizer.step(closure=closure, **kwargs)` (precision.py:122-123).
   - That reaches torch: the scheduler's step wrapper sets `opt._opt_called = True` (lr_scheduler.py:163-166), then `Adam.step` runs `self._accelerator_graph_capture_health_check()` (adam.py:222).
   - Then `if closure is not None: with torch.enable_grad(): loss = closure()` (adam.py:225-227).
   - **Adam enters `optimizer.step` before `training_step`, but its parameter-update loop starts after the closure returns** (adam.py:229 onward).
7. **The closure.** `_wrap_closure` calls `closure()` (precision.py:109), then `Closure.closure` calls `step_output = self._step_fn()` first (automatic.py:131).
8. **`_training_step`.** `call._call_strategy_hook(trainer, "training_step", *kwargs.values())` (319), then `Strategy.training_step`:
   ```
   with self.precision_plugin.train_step_context():
       if self.model != self.lightning_module: ... _forward_redirection
       return self.lightning_module.training_step(*args, **kwargs)
   ```
   (strategy.py:388-391)
   - The precision plugin for `"32-true"` is `Precision()` (accelerator_connector.py:469-470). `train_step_context` is `with self.forward_context()` (precision.py:168-172), which is `return nullcontext()` (fabric precision.py:68-70).
   - `self.model` is the LightningModule itself:
     - `convert_module` → `return module` (fabric precision.py:48-54);
     - `_setup_model` → `return model` (strategy.py:253-256);
     - `connect` → `return model, optimizers, lr_schedulers` (precision.py:40-44).
   - So there is no redirection and no wrapper.
9. **`BaseModel.training_step`.** `prediction, loss = self.forward(batch)` (base_model.py:52).

**Optimizer toggles:** none on this path. `toggle_optimizer` (module.py:1139-1166) appears nowhere in automatic.py, closure.py or training_epoch_loop.py.

**`zero_grad` runs after `training_step`, not before.** The closure order is step, then zero_grad, then backward:
```
step_output = self._step_fn()
...
if self._zero_grad_fn is not None:
    self._zero_grad_fn()
if self._backward_fn is not None and step_output.closure_loss is not None:
    self._backward_fn(step_output.closure_loss)
```
(automatic.py:131-140). The `zero_grad` that does run earlier is `self.lightning_module.zero_grad()` at `_run_stage` (trainer.py:1113). It touches only `.grad`: `if p.grad is not None: if set_to_none: p.grad = None` (torch module.py:2967-2970).

**Conclusion for (3):** nothing between the EntryRecorder hook and `training_step` writes parameter or buffer values. This holds subject to the unverified Rich and external callbacks. ENTRY and MODEL register no torch hooks (greps 78 and 79: no match).

## (4) When `optimizer.step` first runs relative to the first `training_step`

**With `accumulate_grad_batches == 1`:**
- `_should_accumulate` is False because `self.batch_progress.current.ready % self.trainer.accumulate_grad_batches == 0` (training_epoch_loop.py:440, 447-454).
- `Adam.step` is entered before `training_step` and calls the closure first (adam.py:225-227).
- Inside the closure: `training_step`, then `on_before_zero_grad`/`optimizer_zero_grad` (automatic.py:224-226, 291-304), then backward with `on_before_backward`/`on_after_backward` (precision.py:47-82).
- Back in `_wrap_closure`: `_after_closure` runs `on_before_optimizer_step` and `configure_gradient_clipping` (precision.py:84-94, 109-110). Clipping changes `.grad` only.
- Only then does Adam update parameters (adam.py:229+).
- After that, `increment_completed` (automatic.py:279-280) makes `global_step` 1, which `on_train_batch_end` already sees.

**With `accumulate_grad_batches = k > 1`:**
- The first batch runs `closure()` with no step (automatic.py:174-185).
- The first parameter update is on the batch where `current.ready % k == 0`, or earlier if that batch is the final one (440-454).

**Earlier "steps" that do not touch parameters:**
- `MultiStepLR`'s constructor runs `self._initial_step()`, which does `with _initial_mode(self): self.step()` (lr_scheduler.py:174-180). This happens in `configure_optimizers`, called from `strategy.setup` → `setup_optimizers` (strategy.py:158-159; core/optimizer.py:180). It changes the learning rate only.
- Lightning's scheduler step comes after the batch (training_epoch_loop.py:360-362).

## (5) Any forward pass before the first `training_step` in this run?

None, given the files read:

- **ModelSummary.**
  - It runs at `on_fit_start` (trainer.py:1057), through `summarize(pl_module, ...)` (model_summary.py:85-90).
  - A forward runs only under `if self._model.example_input_array is not None: self._forward_example_input()` (utilities/model_summary/model_summary.py:327-328).
  - The default is `self._example_input_array ... = None` (module.py:140). MODEL never assigns it (grep 40: no hit); neither does ENTRY (grep 39).
  - Without a forward, the `LayerSummary` forward hooks are registered and then detached (113, 329-330).
  - Not verified: RichModelSummary (not fetched), which would be used if `_RICH_AVAILABLE`.
- **Sanity check.** Requires `self.enable_validation and self.num_sanity_val_steps > 0` (trainer.py:1130-1135). `num_sanity_val_steps` is fixed at `(0, ...)` (entry_config.py:248-249), and `run_fit` has "No val_dataloaders argument" (train_entry.py:411-413).
- **`configure_model` / `configure_sharded_model`.** These are called only `if is_overridden(...)` (call.py:117, 123). MODEL defines neither.
- **`setup`.** Callback `setup` is docstring-only (callback.py:58-59), and EntryRecorder and the publisher do not define it. Module `setup` is docstring-only (hooks.py:421-446) and not overridden. `_call_setup_hook` only sets `module._device` (call.py:92-94).
- **Other hooks before training.**
  - `on_fit_start` callbacks: only ModelSummary, above.
  - `on_train_start` callbacks: EntryRecorder (train_entry.py:473-495) reads the sampler, optimizer defaults and device; TQDM `init_train_tqdm`.
  - `on_train_epoch_start`: EntryRecorder timing (497-499) and the publisher (above).
  - The entry's `optimizer_construction_check` runs only when `stop_after == 'trainer'` (train_entry.py:701-702).

## Facts that bear on CL612's plan

1. **The recorded state is exactly what the first forward pass reads.** `EntryRecorder.on_train_batch_start` with `batch_idx == 0` and `current_epoch == 0` (`global_step == 0`) is the first hook of that batch and comes before the forward pass. Nothing between them writes parameters or buffers. Not verified: Rich callbacks and external callbacks.
2. **When the model reaches the GPU.** `strategy.setup` calls `self.model.to(self.root_device)` (single_device.py:79). This happens before `on_fit_start` (trainer.py:1053, 1057), so `state_dict()` in the hook returns GPU tensors. I did not read `Module._apply` / `.to` in torch, so the bitwise relation to the CPU tensors built at train_entry.py:699 is not established here.
3. **What `state_dict()` returns.** It returns `param.detach()` and `buf.detach()` and leaves out non-persistent buffers (`name not in self._non_persistent_buffers_set`, torch module.py:2159-2164).
   - autobot.py registers no buffer itself (grep 46).
   - `pos_encoder.pe` is a parameter, not a buffer: `self.register_parameter('pe', nn.Parameter(pe, requires_grad=False))` (autobot.py:126).
   - Whether torch.nn submodules hold buffers was not checked.
4. **A forward hook on the root module would not fire.** `training_step` calls `self.forward(batch)` directly (base_model.py:52), not `self(batch)`, and the strategy calls `lightning_module.training_step` directly (strategy.py:391). Hooks on submodules do fire, e.g. `self.agents_dynamic_encoder(agents_tensor)` (autobot.py:311). The root parameters `Q` and `P` are read directly (autobot.py:327, 337). This matters for the fallback named in the supplement ("Recording at the first forward pass with a one-shot hook").
5. **The entry's own pre-fit state save does not run in formal runs.** The entry already saves `model.state_dict()` before fit, but only `if flow == 'segment':` (train_entry.py:845-850). That is before the `.to(gpu)` move and does not apply to the formal flow.