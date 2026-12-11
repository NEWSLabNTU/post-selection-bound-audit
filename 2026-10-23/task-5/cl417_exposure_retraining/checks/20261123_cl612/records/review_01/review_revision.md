# CL612 r2 revision: refutation review (read-only)

## SCOPE

Abbreviations: R = `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\entry_rev11_cl612_r2\src\`, C = `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl612\`, L = `C\records\sources_01\lib\`, J = `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\launch\job_formal_local.py`, R11 = `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\src\`.

1. Read `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md` (the file the user's request names; one Read, no search)
2. Glob `*` in R
3. Glob `*` in `C\revtest`
4. Read `C\records\revision_diff_02\output_py39.txt`
5–8. Read `R\train_entry.py` (lines 1–480, 480–629, 630–1079, 1080–1166)
9. Glob `**/*` in L
10. Read `R\entry_budget.py`
11. Grep `R\entry_checkpoint.py` `class PublishContext|self\.resumed|self\.guard|self\.generator|def capture_rng_state|def recheck_callback|def build_publisher|def build_checkpoint_io|initial_state|on_train_batch_start|def on_|budget_log|after_save|before_save`
12. Read `R\entry_checkpoint.py`
13. Grep `R\lineage_check.py` `def |budget|epoch|initial|runs|listdir|walk|glob`
14–15. Read `R\lineage_check.py` (lines 120–144, 385–396)
16. Grep J `listdir|walk|glob|budget_log|initial|run_events|kind|entry_code_sha256|entry_revision|expected_files|allowed|runs|after_save|before_save|quota|reservation_bytes|log_reserve|save_hard_limit`
17–18. Read J (lines 560–799, 800–1023)
19. Read `C\revtest\run_revtest_cl612.py`
20. Read `C\revtest\cases_revtest_cl612.json`
21. Grep `L\torch\nn\modules\module.py` `def _call_impl|_forward_pre_hooks\.items|_global_forward_pre_hooks\.items|def register_forward_pre_hook|def _wrapped_call_impl|forward_call = |if not \(self\._backward_hooks`
22. Read `module.py` (lines 1775–1884)
23. Grep `L\pytorch_lightning\trainer\connectors\callback_connector.py` `def _reorder_callbacks|def _attach_model_callbacks|tuner_callbacks|checkpoints = |other_callbacks|_configure_progress_bar|_configure_model_summary_callback|self.trainer.callbacks = `
24. Grep `L\pytorch_lightning\loops\training_epoch_loop.py` `on_train_batch_start|batch_to_device|_on_before_batch_transfer|convert_input|def advance|run\(|self.automatic_optimization.run|_on_after_batch_transfer`
25. Read `training_epoch_loop.py` (lines 274–373)
26. Grep `L\pytorch_lightning\strategies\` `def training_step|def model\(|def lightning_module|_forward_redirection|convert_module|self\.model = |self\._lightning_module = |def connect|def model_to_device|def setup\(`
27–28. Read `strategy.py` (lines 141–172, 350–394)
29. Grep `L\pytorch_lightning\trainer\call.py` `def _call_callback_hooks|pl_module = |fn\(trainer, trainer.lightning_module|def _call_and_handle_interrupt|def _interrupt|except BaseException|except KeyboardInterrupt|raise$|_call_callbacks_state_dict|if state_dict`
30. Read `call.py` (lines 36–95)
31. Read `L\torch\cuda\random.py` (lines 1–60)
32. Grep `R\entry_determinism.py` `def python_state_sha|def numpy_state_sha|def torch_state_sha|getstate|get_state|get_rng_state` (-A4)
33. Read `C\revtest\harness_revtest_cl612.py`
34. Read `C\records\revtest_01_output.txt`
35. Grep `L\pytorch_lightning\` `def on_train_batch_start`
36. Read `callback_connector.py` (lines 60–99)
37. Grep `R\entry_config.py` `def is_short_test_flow|def check_flow|entry_code_sha256|MODES =` (-A6)
38. Grep `R\entry_launcher.py` `def check_code|entry_code_sha256|ENTRY_FILES|listdir|\.py'` (-A3)
39. Grep J `a93c6010|2626bdaa|train_entry|entry_launcher|deploy_dir|DDIR \+ '/src|bound_files|code_sha`
40. Grep R (glob `entry_{verification,ledger,samples,stop,env}.py`) `budget_log|after_save|before_save|'epoch'\]|initial_model_state|run_events|\.get\('kind'\)`
41. Grep `R11\train_entry.py` `build_recorder\(|def on_train_batch_start|if flow == 'segment':|initial_model_state`
42. Grep `L\pytorch_lightning\plugins\precision\precision.py` `def convert_module|def connect|return module|return model` (-A3)
43. Grep `L\pytorch_lightning\strategies\` `def _setup_model|def model_to_device` (-A5)
44. Grep `L\lightning_fabric\plugins\precision\precision.py` `def convert_module` (-A8)
45. Grep `L\torch\serialization.py` `import random|uuid|random\.|secrets`
46. Read `call.py` (lines 203–233)
47. Read `strategy.py` (lines 576–581)
48. Grep `L\pytorch_lightning\loops\optimization\automatic.py` `step_output = self\._step_fn|self\._zero_grad_fn\(\)|self\._backward_fn\(|def _optimizer_step|def _run_optimization|closure\(\)|_optimizer_step\(`
49. Grep `L\torch\optim\adam.py` `loss = closure\(\)|def step\(`

**Scope note for the reviewer to rule on:** call 1 is the only file outside the computed list. The user's request names it. It was one Read and no search. No listing showed a file with SEALED in its name. Nothing was written, run, or sent. `autobot.py` and `base_model.py` were not opened because they are outside the dispatch scope. Anything that depends on them is marked unverified below. That includes the supplement's point 4 precondition, "only after the walk shows how AutoBot's forward is called".

## Findings

No blocking finding. There are 4 should-fix findings and 6 notes.

### F1: should-fix. The first-forward record can be missing without failing the run
`train_entry.py:583-594`
```python
    def first_forward(module, args):
        if initial.forward_done:
            return None
        initial.forward_done = True
```
Nothing checks that this hook fired. `on_train_batch_end` (689-702) has no check, and neither does anything else.

**Scenario:** the first training forward reaches no hooked submodule through `__call__`. Examples: AutoBot calls `sub.forward(...)` directly, or uses only parameters and functional ops before the loss. In that case `initial_state_first_forward.json` is never written. The run trains 100 epochs and exits 0. The job does not look for the file. The check could also fire late, for example at `global_step` 1. Then it records `equal_to_batch_start: false` at that position, and the run still does not fail.

This weakens claim (3) and the "measured inside the run" part of claim (2).

**Fix:** in `on_train_batch_end`, when `initial is not None and initial.done and not initial.forward_done`, raise `RuntimeError`. In `check_first_forward`, raise unless `(ctx.completed, trainer.global_step) == (0, 0)`.

### F2: should-fix. Equality, identity and RNG flags are only recorded
`train_entry.py:555-558, 562-563, 612-613`
```python
              'rng_before': rng_before, 'rng_after': rng_after, 'rng_unchanged': rng_before == rng_after,
              'build_point': dict(build, equal_to_first_pass=build.get('param_bytes_sha256') == digest),
...
              'equal_to_batch_start': digest == start['param_bytes_sha256'] and not differing,
```
`rng_unchanged`, `build_point_equal`, `pl_module_is_built_model`, `strategy_model_is_pl_module`, `lightning_module_is_pl_module`, `equal_to_batch_start` and `rng_equal_to_batch_start_after` are written, but none of them stops the run.

**Scenario:** a callback that the fetched sources do not show changes a parameter between the batch-start record and the forward. It could come from the `callbacks_factory` entry points (`callback_connector.py:84`) or from `configure_callbacks` (`_attach_model_callbacks`, :196). A BaseModel `on_train_batch_start` override would do the same (unverified). The record says `equal_to_batch_start: false`, yet v3 trains to the end. It is then no longer the run CL612 asked for, and that is found only after the fact.

**Fix (the reviewer's policy call):** after each record and event is written, raise on any false flag among these seven. Keep the CUDA allocation counts as recordings only.

### F3: should-fix. Budget headroom for the new bytes is not shown
`train_entry.py:544-547, 567, 616`. The state file goes through `before_save`/`after_save`, and two JSON records go through `files.write_new` (the 'log' sub-reserve). All three stay in `runs/<run_id>/` for the whole run. Every later gate counts them:
- `entry_budget.py:257-266` (`remaining = reservation - used - margins`, needs 2× the hard limit at each epoch's `before_save`)
- :321 and :340 (`over_reservation`)
- :364-369 (the log reserve is exhausted)

`initial_state_record.json` grows with the number of entries. It holds the entries, `build_point.entry_sha256`, and uses `indent=1`. Roughly 250–350 B per state_dict entry, plus 4 KiB quanta.

**Scenario:** M_X v2's last `before_save` (epoch 100) had less margin than about (state file size + about 0.1 MB). In that case v3 stops with `BudgetStop` (exit 6) at a late epoch. rev11 would have finished.

**Fix:** before launch, read M_X v2's `budget_log.jsonl`: the minimum `remaining_reservation_bytes - needed_bytes` and the log spend. Compare them with the computed size of the state file and records. If the margin is thin, raise `quota_bytes` / `budget_reservation_bytes` / `budget_log_reserve_bytes`. These fields are in `BINDING_OUT` (`entry_checkpoint.py:34-38`), so `binding_config_sha256` does not change. The job only requires `quota == reservation` (J:335).

### F4: should-fix. The local test does not cover several claims it is cited for
Evidence:
- harness:89-96: the stand-in `Trainer` sets `lightning_module = model` and `strategy = Strategy(model)`. So `lightning_module_is_pl_module` and `strategy_model_is_pl_module` are true by construction, and no case checks them.
- harness:145 and :164: the harness builds `InitialStateRecord` and `build_point` itself. `train_entry.py:1006` (`if flow == 'train'`) and 1026-1027 never run.
- harness:123: `'accelerator': 'cpu'`. On the CPU, `tensor.detach().cpu()` returns a view of the live tensor (`train_entry.py:503-504, 511`). So `state_file_equals_independent` holds by aliasing. The device-to-host copy, `cuda_state_sha256` (:524-525) and the allocation counts (:493-497) are never exercised.
- run_revtest:21-22: `record_other_object` reads `deepcopy(pl_module).half().float()`. The values differ, which is the only reason it is caught.

**Scenario:** a recorder that reads a different object with the same values passes every digest check (`same_as_base`, `record_equals_independent`, `equal_to_batch_start`). Examples are `copy.deepcopy(pl_module)`, or `initial.model` after Lightning had swapped in a wrapper. So claim (5), "would catch a recorder that records another object", holds only when the values differ.

Also not tested:
- a recording failure aborting the loop (claim 3)
- the hook not firing (F1)
- Python, NumPy or CUDA RNG draws
- num_workers>0 or the sequential sampler
- the real AutoBot first submodule ("encoder" is the stand-in's)

**Fix:** add these variants:
- a recorder that reads a value-identical deepcopy, run with a harness Trainer whose `strategy.model` is a separate object; expect the identity flags to be false
- a model whose forward calls no hooked submodule; expect failure after F1
- a save limit of 1 byte; expect the run to abort and leave a `run_failed` path
- a draw from `random`/`np.random`; expect `rng_unchanged: false`

State in the report that GPU behaviour and real-Lightning identity are verified by code reading only.

### F5: note. `check_first_forward` takes no RNG digest after its own work
`train_entry.py:600` takes `rng` before `state_digests`, `files.write_new` and `ctx.events` (602-619). Nothing is taken after them. A draw inside that body would not show in any in-run record. The chain from batch start up to the start of this function is covered: `rng_after` at :550 is compared at :613. I found no draw by reading the code. **Fix:** add `rng_after` and `allocations_after_write` to the first-forward record.

### F6: note. Only `state_dict` is covered
:539 and :602 read `pl_module.state_dict()`. Non-persistent buffers (`register_buffer(..., persistent=False)`) and plain tensor attributes are used by the forward but would not be recorded, and the "kind" labelling (:541-542) would not reveal the gap. AutoBot is unverified because it is out of scope. **Fix:** fail, or record separately, when a name from `named_buffers()` is missing from the state_dict.

### F7: note. The first batch's timing row includes the recording
:674-677 sets `self.timing_start` after `record_initial_state`. The pre-hook check falls inside `batch_s`. The job's `measure` (J:724-740) uses these values for epoch 1's window. It is informational only (J:725), but epoch-1 timing is not comparable with v2.

### F8: note. Accounting numbers move, training numbers do not
These run-produced values differ from M_X v2 by the new files:
- every later budget row's `used_allocated_bytes` / `remaining_reservation_bytes`
- the settlement's `used_allocated_bytes`
- `run_tree` `total_bytes` (J:761)
- `run_events.jsonl` gains 2 rows

The current checkers accept this:
- J:697-704 filters `post_complete` and the `passed` flags
- `lineage_check.py:134-139` matches by SHA
- `unregistered_files` (:388-393) lists only `checkpoints/`

The first `budget_log` row now carries `epoch: 'initial_state'`, a string. The segment flow already writes such a row. A future checker that runs `int(row['epoch'])` over all rows would trip. Comparers should be told these values are accounting, not training.

### F9: note. A recording failure exits through an uncaught exception
`RuntimeError` (:534) or a `TypeError` from `.numpy()` is not in `main`'s except list (1140-1159). The process exits with rc 1 and no JSON line. `run_inner` still settles (905-909), and the job treats rc 1 as a failure (J:930-935, reading stderr at 952-954). This satisfies claim (3), but the job's report holds only the traceback.

### F10: note. A missing allocator key is hidden
:497 uses `.get('allocation.all.allocated', -1)`, which would hide a renamed key. Prefer indexing that raises.

## Claims I tried to refute and could not

1. **The recording draws no random number (code reading).**
   - `rng_digests` calls only `getstate`, `get_state` and `get_rng_state` (`entry_determinism.py:65-78`, `torch/cuda/random.py:23-48`).
   - The same `get_rng_state_all` already runs at every checkpoint (`entry_checkpoint.py:50`).
   - `torch/serialization.py` has no `random` or `uuid` use.
   - So checkpoint `cl89_rng` and the loader generator stay unchanged.
2. **No value, dtype, device or order change.**
   - `state_dict()` gives detached tensors. `.cpu()` of a CUDA tensor makes a new tensor (:511).
   - The hooks return None, so the arguments are kept (`module.py:1822-1826`).
   - Hooks are snapshotted before they are called (1807-1810), so removing them during the call is safe.
   - The removal happens before `forward_call` (1833).
   - In training mode the extra `_call_impl` work changes no numbers.
   - Data order is untouched: the batch has already moved to the device (`training_epoch_loop.py:320-322`) before the callbacks run (334).
3. **It records the object and the values the first forward uses (Lightning 2.6.6).**
   - Order of the batch: callbacks (334), then the LightningModule hook (335), then the strategy hook, which is a no-op (336; `strategy.py:578-580`), then `automatic_optimization.run` (352).
   - Inside the closure, `training_step` runs first (`automatic.py:131`), then `zero_grad` (137), then backward (140). Adam calls the closure before it updates anything (`adam.py:227`).
   - Under 32-true on a single device, `strategy.model is lightning_module`: `convert_module` returns the module (fabric `precision.py:48-54`), `_setup_model` returns the model (`strategy.py:253-256`), and `training_step` calls `lightning_module.training_step` (389-391).
   - Callbacks receive `trainer.lightning_module` (`call.py:228`).
   - In the fetched sources, only the base classes define `on_train_batch_start`. The publisher comes last (`callback_connector.py:265`) and defines no such hook (`entry_checkpoint.py:247-321`).
4. **A failure propagates.** `_call_callback_hooks` has no `try` (`call.py:203-233`). `_call_and_handle_interrupt` re-raises (68-73). An exception inside the hook propagates through the closure.
5. **No recording in resume or segment flows.** Guards at :1006 (`flow == 'train'`) and :533 (`ctx.resumed`, the (0,0,0,0) position). `--stop-after` is refused outside segment (1129-1130). The segment block at 1020-1025 is unchanged and exclusive.
6. **Job, lineage_check and entry_checkpoint are not tripped.**
   - `event_problems` reads by kind (J:623-664).
   - The budget checks pass (J:697-704).
   - `publication_problems` matches by SHA. The state file's SHA cannot collide with a checkpoint's.
   - `measure` keys by unique basenames.
   - `entry_code_sha256` binds `train_entry.py` (`entry_launcher.py:92-97`). `binding_config_sha256` excludes it (`entry_checkpoint.py:34-38`).
   - The diff shows only `train_entry.py` changed and the parse passed (`output_py39.txt:2-14, 217-219`).
7. **The local test detects** a parameter perturbation, a global torch draw, a loader-generator draw and a value-changing other object. The revision without `initial` gives the same output as rev11 (`revtest_01_output.txt:32-64`). The anchors are unique (run_revtest:30-31).
