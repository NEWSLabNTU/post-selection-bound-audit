## SCOPE

Path prefixes: L = `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl612\records\sources_01\lib\`, E = `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\src\`, M = `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\tests\real_chain\unitraj\models\`.

I used only Read, Glob and Grep. I ran no shell and no python, wrote nothing and contacted no server. The Glob of L listed no file with SEALED in its name, and I opened none.

**One call was outside the three named folders (call 1).** It was a single-file Read of the supplement the user named in the relayed request, `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md`. It was not a search or a traversal, and the output showed reviewer answer text only. I am flagging it so the reviewer can rule on it.

1 Read the supplement above (whole file)
2 Glob L `**/*`
3 Read L torch\__future__.py (whole file)
4 Read L torch\version.py (whole file)
5 Grep L torch\nn\modules\module.py `def _apply|def to\(|def cuda\(|def compute_should_use_set_data|_has_compatible_shallow_copy_type|get_swap_module_params_on_conversion|swap_tensors|def state_dict|def _save_to_state_dict|_metadata|keep_vars`
6–9 Read module.py lines 925-1104, 1240-1349, 1349-1388, 2140-2284
10 Grep L pytorch_lightning\strategies\single_device.py `def model_to_device|\.to\(|non_blocking`
11 Read L lightning_fabric\utilities\device_dtype_mixin.py (whole file)
12 Grep M `register_buffer|nn\.Parameter|persistent`
13–14 Read M autobot\autobot.py lines 108-132, 380-394
15 Grep L torch\optim\adam.py `class Adam|def __init__|super\(\).__init__|defaults|_init_group|torch\.(zeros|tensor|rand|randn|empty)|def step|_get_scalar_dtype|_device_dtype_check_for_fused|capturable|fused|foreach|differentiable`
16 Grep L torch\optim\optimizer.py `def __init__|def add_param_group|def _patch_step_function|def _cuda_graph_capture_health_check|_optimizer_step_code|self\.state|self\.param_groups|torch\.(rand|randn|manual_seed|empty|zeros|tensor)|_warned_capturable_if_run_uncaptured|_zero_grad_profile_name|hook_for_profile|def profile_hook_step|_global_backward|_accumulate|_foreach_supported|_default_to_fused_or_foreach|_get_scalar_dtype|_device_dtype`
17 Read adam.py lines 34-139
18–20 Read optimizer.py lines 376-425, 560-584, 1105-1196
21 Grep L torch\optim\lr_scheduler.py `^class |def __init__|def _initial_step|def step\(|_with_counter|patch_track_step_called|_get_closed_form_lr|def get_lr|verbose|_update_lr|_param_groups_val_list|initial_lr|base_lrs|last_epoch|_step_count|_update_param_group_val|Counter|bisect`
22 Grep optimizer.py `def _to_scalar|def profile_hook_step`
23–24 Read lr_scheduler.py lines 60-304, 700-774
25 Grep L torch\utils\data\dataloader.py `_base_seed|_get_shared_seed|generator|torch\.empty\(\(\), dtype=torch\.int64\)|random_|_index_sampler|_sampler_iter|def __iter__|def _get_iterator|class _BaseDataLoaderIter|class _SingleProcessDataLoaderIter|class _MultiProcessingDataLoaderIter|def __init__\(self, loader|_worker_loop|_shared_seed|_persistent_workers|multiprocessing_context|pin_memory|_worker_init_fn|torch\.manual_seed|torch\.cuda`
26–29 Read dataloader.py lines 380-514, 640-774, 773-806, 1117-1301
30 Grep L torch\utils\data\sampler.py `class RandomSampler|class SequentialSampler|class BatchSampler|def __iter__|generator|torch\.empty|random_|randperm|randint|manual_seed`
31–32 Read sampler.py lines 156-185, 330-354
33 Read E train_entry.py lines 690-729
34 Grep E train_entry.py `def build_loader|DataLoader\(|shuffle|sampler|num_workers|persistent_workers|pin_memory|worker_init_fn|generator=`
35–36 Read train_entry.py lines 332-351, 455-524
37 Grep L pytorch_lightning\trainer\connectors\data_connector.py `def _prepare_dataloader|def _requires_distributed_sampler|_update_dataloader\(|_is_dataloader_shuffled|use_distributed_sampler|def _process_dataloader|_auto_add_worker_init_fn|_worker_check`
38–39 Read data_connector.py lines 177-194, 478-497
40 Grep L lightning_fabric\utilities\data.py `def _auto_add_worker_init_fn`
41 Grep L torch\serialization.py `^def |^class |serialization_id|crc32|storage_alignment|_storage_key|id_map|storage_dtypes|byteorder|data\.pkl|data/|\.format_version|archive_name|write_record|_open_zipfile_writer|_use_new_zipfile_serialization|DEFAULT_PROTOCOL|pickle_protocol|_untyped_storage|_cdata|persistent_id|location_tag|get_use_pinned|_disable_byteorder_record`
42–48 Read serialization.py lines 805-869, 945-1019, 1184-1315, 168-227, 2180-2198, 530-559, 696-711
49 Grep L torch\nn\parameter.py `class Parameter|def __new__|_make_subclass|__torch_function__|def __reduce_ex__|_rebuild_parameter|def __deepcopy__`
50 Grep L pytorch_lightning\strategies\ `def setup\(|model_to_device\(\)|setup_optimizers|convert_module|_configure_optimizers|def setup_precision_plugin`
51 Grep L pytorch_lightning\core\module.py `^class LightningModule|_DeviceDtypeModuleMixin`
52 Grep L pytorch_lightning\plugins\precision\precision.py `def convert_module` (no match)
53 Read L pytorch_lightning\strategies\strategy.py lines 128-167
54 Grep L lightning_fabric\plugins\precision\precision.py `def convert_module`
55 Grep L lightning_fabric\utilities\optimizer.py `def _optimizers_to_device|def _optimizer_to_device|optimizer\.state|apply_to_collection|move_data_to_device`
56 Grep E `multistep_lr_adapter|drop_verbose_keyword_v1|verbose`
57 Read E entry_lr_adapter.py (whole file)
58 Grep E entry_determinism.py `seed_everything|PL_SEED_WORKERS|def seed_all|manual_seed|cuda\.manual_seed`
59 Grep dataloader.py `def _get_distributed_settings`
60 Grep L lightning_fabric\utilities\seed.py `def pl_worker_init_function|initial_seed|manual_seed|np\.random\.seed|random\.seed|def seed_everything|torch\.cuda`
61 Read seed.py lines 85-111
62 Grep M `BatchNorm|InstanceNorm|nn\.\w+Norm|MultiheadAttention|TransformerEncoderLayer`
63 Grep L torch\cuda\random.py `def get_rng_state|def get_rng_state_all|_lazy_init|default_generator|def initial_seed`
64 Grep L torch\random.py `def get_rng_state|default_generator`
65 Grep L `set_swap_module_params_on_conversion|set_overwrite_module_params_on_conversion|_swap_module_params_on_conversion\s*=|_overwrite_module_params_on_conversion\s*=`
66 Grep E `__future__|swap_module_params|overwrite_module_params|swap_tensors`
67 Grep M `__future__|swap_module_params|overwrite_module_params|swap_tensors|register_state_dict|_register_state_dict_hook|get_extra_state`
68 Grep module.py `is_traceable_wrapper_subclass|^from|^import`
69 Grep L pytorch_lightning\core\ `def state_dict|register_state_dict|_register_state_dict_hook|_register_load_state_dict_pre_hook|def _apply|def to\(`
70 Grep M `def on_train_batch_start|def state_dict|register_.*hook|def to\(|def cuda`
71 Grep serialization.py `_rebuild_tensor|stride|storage_offset|data_ptr`
72 Read serialization.py lines 2015-2064
73 Grep dataloader.py `def _try_put_index`
74 Read lr_scheduler.py lines 304-343

The library is torch `__version__ = '2.11.0+cu128'`, `git_version = '70d99e998b4955e0049d13a98d77ae1b14db1f45'` (torch\version.py:4,7).

---

## (1) Module.to / _apply: moving the model from CPU to CUDA

**How the move is called (Lightning, for context).**
- strategy.py:154-155: `self.model = self.precision_plugin.convert_module(self.model)` then `self.model_to_device()`.
- The base `convert_module` returns the module unchanged: `return module` (fabric precision.py:48-54). PL's precision.py does not override it (call 52). This assumes the resolved '32-true' plugin is that base class. I did not read the accelerator connector to confirm it.
- single_device.py:79: `self.model.to(self.root_device)`.
- LightningModule's first base class is `_DeviceDtypeModuleMixin` (core\module.py:98-99).
- Its `to` (device_dtype_mixin.py:54-59) calls `_update_properties`, which only sets the `module._device` and `module._dtype` attributes (113-124). It then runs `return super().to(*args, **kwargs)`.

**What `nn.Module.to` passes on (module.py:1361-1384).**
- `return t.to(device, dtype if t.is_floating_point() or t.is_complex() else None, non_blocking,)`, then `return self._apply(convert)`.
- For a device-only call, dtype is None, so no cast is requested. The documented default is `to(device=None, dtype=None, non_blocking=False)` (1260).
- A memory-format conversion happens only `if convert_to_format is not None and t.dim() in (4, 5)` (1363).
- not fetched: `torch._C._nn._parse_to` (C++).

**The two `__future__` flags both default to False.**
- `_overwrite_module_params_on_conversion: bool = False` and `_swap_module_params_on_conversion: bool = False` (__future__.py:1-2). Both getter docstrings say "Defaults to ``False``" (28, 71).
- No setter is called anywhere in L, E or M (calls 65-67 found only the definitions). L holds only a subset of Lightning's files.

**Parameters (module.py:931-1031).**
- Children are handled first: `for module in self.children(): module._apply(fn)` (933-934).
- New values are computed under no_grad: `with torch.no_grad(): param_applied = fn(param)` (964-965).
- `compute_should_use_set_data` returns `not torch.__future__.get_overwrite_module_params_on_conversion()` when `torch._has_compatible_shallow_copy_type(tensor, tensor_applied)` holds. Otherwise it returns False (938-952).
- The swap path is used only if the swap flag is set, or `is_traceable_wrapper_subclass(param_applied)`, or the parameter is a FakeTensor (969-973).
- **Set-data branch:** `param.data = param_applied` / `out_param = param` (995-997). The same Parameter object is kept and its `.data` is swapped.
- **Other branch:** `out_param = Parameter(param_applied, param.requires_grad)` / `self._parameters[key] = out_param` (1004-1005). A new Parameter object goes in under the same key.
- So with the flags at their defaults, the Parameter object survives exactly when `_has_compatible_shallow_copy_type(cpu, cuda)` is true and the result is not a wrapper subclass.
- not fetched: `torch._C._has_compatible_shallow_copy_type` (C++); `torch/utils/_python_dispatch.py`.
- The comment at 942-944 calls the in-place `.data =` "the current behavior" for compatible types.
- The `Module.cuda` docstring says it "makes associated parameters and buffers different objects" (1083-1085). For parameters, the code above is what governs.
- Gradients: `param_grad = param.grad` (975) is None before the first backward, so the grad branch at 1007 is skipped.

**Buffers are always replaced.**
- `self._buffers[key] = fn(buf)` (1033-1035) puts a new tensor object under the same key. Any reference taken before the move is stale.
- The model code registers no buffers. Call 12 found only parameters, at autobot.py:126, 212 and 229.
- It does use `nn.MultiheadAttention`, `nn.LayerNorm` and `nn.TransformerEncoderLayer` (call 62). not fetched: `torch/nn/modules/activation.py`, `normalization.py`, `transformer.py`, so whether those register buffers is unknown.

**No new entries, no dtype change.** `_apply` only reassigns existing keys of `_parameters` and `_buffers` (1005, 1035) and keeps `requires_grad` (985, 1004). The dtype is unchanged because dtype is None (above).

**Bit-for-bit preservation is not provable from L.** The copy is done by `Tensor.to`, which is C++ and not fetched. It can be measured instead: take a CPU snapshot right after `rt.build_model(cfg)` (train_entry.py:699) and compare it with the first-batch snapshot.

**Order relative to the optimizer.** The optimizer is built after the move: `self.model_to_device()` (strategy.py:155), then `self.setup_optimizers(trainer)` (159). So Adam holds the post-move Parameter objects whichever branch ran. `_optimizers_to_device` (162) moves only `optimizer.state` items (fabric optimizer.py:30-41), and that state is empty at this point.

## (2) Adam, MultiStepLR and LRScheduler construction

Neither reads or writes parameter values, and neither draws random numbers.

**Adam.__init__ (adam.py:35-113).**
- Range checks only (58-86).
- `betas = tuple(map(_to_scalar, betas))` (87). `_to_scalar` only squeezes tensor hyperparameters (optimizer.py:244-247).
- It builds `defaults` (89-101) and calls `super().__init__(params, defaults)` (102).
- The `if fused:` block (104-113) does nothing when fused is None.

**Optimizer.__init__ (optimizer.py:380-413).**
- `_patch_step_function()` (390; 564-571) wraps the class's `step` with a profiling wrapper. This changes code, not values.
- `param_groups = list(params)` (401), then `add_param_group` (1107-1193).
- `add_param_group` reads only metadata:
  - `isinstance(param, torch.Tensor)` (1151)
  - `param.is_leaf or param.retains_grad` (1157)
  - `set(params)`, which hashes by identity (1170, 1180, 1190)
  - `param_group.setdefault(name, default)` (1167)
- Optimizer state tensors are created only lazily, in `_init_group`, which is called from `step` (adam.py:238): `state["exp_avg"] = torch.zeros_like(` (178) and `exp_avg_sq` (182).
- So `optimizer.state` is empty at the first `on_train_batch_start`. This matches the entry's `self.optimizer_was_empty = not any(o.state ...)` (train_entry.py:512-513).
- `self.parameters()` (autobot.py:387) includes `pe`; that affects membership only.

**MultiStepLR.__init__ (lr_scheduler.py:709-718).** It sets `self.milestones = Counter(milestones)` and `self.gamma = gamma`, then calls `super().__init__`.

**LRScheduler.__init__ (119-174).**
- `group.setdefault("initial_lr", initial_lr)` (135); `base_lrs` (145-147); `last_epoch` (148).
- `patch_track_step_called` replaces `opt.step` with a wrapper that sets `opt._opt_called = True` (153-173).
- `_initial_step()` (176-180) calls `step()`. That moves `_step_count` from 0 to 1; no warning fires, because the check `if self._step_count == 1` at 255 runs before the increment.
- `_update_lr` (284-301) moves `last_epoch` from -1 to 0 and calls `get_lr()`:
  - `if self.last_epoch not in self.milestones: return _param_groups_val_list(self.optimizer, "lr")` (748-749)
  - otherwise `group["lr"] * self.gamma ** self.milestones[self.last_epoch]` (750-753)
- The result is written by `_update_param_group_val(param_group, "lr", lr)` (297; 83-92).
- Only `group["lr"]`, `group["initial_lr"]` and scheduler attributes are written; the helpers at 304-341 only set flags and warn.
- If `learning_rate_sched` contains 0, the initial lr is multiplied by gamma at construction. That changes the lr, not any parameter.

**The entry's adapter** only drops one keyword: `kwargs.pop('verbose', None)` / `return real_class(optimizer, *args, **kwargs)` (entry_lr_adapter.py:20-23).

## (3) DataLoader iterator creation and generators

**What the entry builds.**
- `generator = rt.torch.Generator()` / `generator.manual_seed(values['seed'])` (train_entry.py:714-715).
- `DataLoader(..., shuffle=values['train_shuffle'], ..., generator=generator, persistent_workers=False)` (335-337).
- `pin_memory` is not passed, so it is False (dataloader.py:257).

**What DataLoader.__init__ does with it.**
- With shuffle: `sampler = RandomSampler(dataset, generator=generator)` (393-394). Without shuffle: `SequentialSampler` (396), which uses no RNG.
- Then `BatchSampler` (400) and `self.generator = generator` (406).

**Lightning keeps the same loader object on one device.** It rebuilds the loader only `if self._requires_distributed_sampler(dataloader) or mode == RunningStage.PREDICTING` (data_connector.py:187-194), and the first condition needs `is_distributed` (169-174). It may add `worker_init_fn = partial(pl_worker_init_function, rank=rank)` when `PL_SEED_WORKERS` is set (fabric data.py:249-250). The entry calls `pl.seed_everything(seed, workers=True)` (entry_determinism.py:86).

**A new iterator every epoch.** With persistent_workers False, `__iter__` returns `self._get_iterator()` (499-500). That is the single-process iterator when num_workers is 0, otherwise the multiprocessing one (428-433).

**_BaseDataLoaderIter.__init__ (643-713) makes one RNG call.** It is `torch.empty((), dtype=torch.int64).random_(generator=loader.generator).item()` (706-710), so the base seed comes from the entry's generator.
- The IterDataPipe branch (647-655) also uses `loader.generator`, but only for IterDataPipe datasets. I did not read the entry's dataset class.
- `self._sampler_iter = iter(self._index_sampler)` (705) runs nothing yet. `BatchSampler.__iter__` is a generator function (sampler.py:333-344), so its body starts at the first `next()`.

**The sampler draws from the same generator.**
- `RandomSampler.__iter__` draws from the global generator only `if self.generator is None` (`seed = int(torch.empty((), dtype=torch.int64).random_().item())`, sampler.py:162-165). That path is not taken here.
- Otherwise `generator = self.generator` (167) and `torch.randperm(n, generator=generator)` (182-183).
- The order on the entry's generator, per iterator: the base seed first, then randperm.
- Single-process: randperm runs at the first `__next__`, via `_next_index()` (799-800).
- Multiprocessing: randperm runs inside the iterator's `__init__`: `self._reset(loader, first_iter=True)` (1250), then `self._try_put_index()` (1294-1295), then `index = self._next_index()` (1558).

**Workers.** Each worker gets `self._base_seed`, its index `i` and `self._worker_init_fn` (1163-1181). The seeding inside the worker is in a file that is not fetched: `torch/utils/data/_utils/worker.py`. `pl_worker_init_function` reads `torch.initial_seed()` inside the worker and reseeds that worker's torch, random and numpy (fabric seed.py:95-110). That is the worker process's own state.

**No CUDA generator use and no global CPU draw.**
- There is no CUDA RNG reference in lines 643-806 or 1117-1295.
- The pin-memory thread starts only `if self._pin_memory` (1206). `self._pin_memory = loader.pin_memory and ...` (681) is False here.
- So no draw from the main process's global CPU generator happens while the iterator is created.
- Not covered: the dataset's `__getitem__` and `collate`. not fetched: `torch/utils/data/_utils/fetch.py`, and I did not read the entry's dataset code.

## (4) `detach().cpu()` of a CUDA parameter

**What `state_dict()` gives the hook: references, not copies.**
- It returns `param if keep_vars else param.detach()` and the same for buffers (module.py:2161, 2164). The docstring says: "The returned object is a shallow copy. It contains references to the module's parameters and buffers." (2203-2204)
- Buffers that are not persistent are skipped: `name not in self._non_persistent_buffers_set` (2163).
- Extra state is included only if `get_extra_state` is overridden (2165-2170). The model code does not override it (call 67).
- `state_dict` does not deduplicate. A shared parameter appears under each module that owns it (2159-2161 run per module).
- So the tensors share the live GPU storage, and the copy must finish before the first optimizer step.

**Parameters come out as plain tensors.**
- `Parameter` sets `__torch_function__ = _disabled_torch_function_impl` (parameter.py:104), so `.detach()` gives a plain tensor. That function's implementation is not fetched.
- `pe` is built as `torch.Tensor._make_subclass(cls, data, requires_grad)` (parameter.py:54-57) on the view `pe.unsqueeze(0).transpose(0, 1)` (autobot.py:125-126). The parameter carries that view's sizes and strides; `_make_subclass` is C++ and not fetched.

**The core of question 4 cannot be answered from L.**
- not fetched: `torch/_tensor.py`, `torch/_tensor_docs.py`.
- The kernels for `.detach`, `.cpu`, `_to_copy`, `copy_` and the CUDA device-to-host copy are compiled into libtorch. No Python source for them exists in site-packages.
- So L cannot say whether copying a CUDA tensor with non-default strides to the CPU allocates a temporary CUDA buffer. It also cannot say whether the CPU copy keeps the source strides, whether the copy synchronizes, or whether it is bit-exact.
- No Python file in L on this path writes to the source tensor or draws random numbers.

**Indirect evidence in L.** `torch.save`'s own device-to-host path is either `storage = storage.cpu()` (1311), or a pinned buffer with `new_storage.copy_(storage)` followed by `torch.accelerator.current_stream(storage.device.index).synchronize()` (1304-1308). Only the pinned path synchronizes explicitly in Python.

**Suggestion: measure instead of reading.** Around the recorder's copy, record:
- `torch.cuda.memory_allocated()` and the peak, after resetting it.
- Digests of `torch.get_rng_state()` (random.py:22-29) and `torch.cuda.get_rng_state()` (cuda\random.py:23-42; it calls `_lazy_init()` at 33, which is harmless once CUDA is up), before and after.
- Each source tensor's `_version`, `data_ptr()` and `stride()`.

Normalize strides on the CPU side, for example with a contiguous CPU clone. Do not do it on the GPU, where it may allocate.

## (5) torch.save of a dict of CPU tensors with `_metadata`

**Entry point and writer.**
- `save(obj, f, pickle_module=pickle, pickle_protocol=DEFAULT_PROTOCOL, _use_new_zipfile_serialization=True, _disable_byteorder_record=False)` (serialization.py:945-952), with `DEFAULT_PROTOCOL = 2` (59). It goes through the zip path (1002-1011).
- The writer receives one of three things:
  - the path, if the name is ASCII: `torch._C.PyTorchFileWriter(self.name, get_crc32_options(), _get_storage_alignment())` (828-831)
  - an `io.FileIO(self.name, mode="w")` stream, if the name is not ASCII (821-825)
  - the buffer, for a file-like object (848-851)
- On exit it calls `self.file_like.write_end_of_file()` (835, 855).
- **Unverifiable from L:** how the archive's internal record prefix is derived from the name or stream, what `write_end_of_file` adds, and the zip header fields such as timestamps. These live in C++ and miniz, which are not fetched. The loader exposes `zip_file.serialization_id()` (2195), so each archive carries an id whose derivation is not in L. This is the main open item for byte equality.

**Defaults.** CRC32 "Defaults to ``True``" (176); a CRC is a function of the record bytes. Storage alignment "Defaults to 64" (219). The values themselves come from `torch/utils/serialization/config.py`, which is not fetched.

**Records written in Python, in this order (1259-1313).** `data.pkl`; `.format_version` = "1"; `.storage_alignment`; `byteorder` = `sys.byteorder`; then `data/{key}` for each storage.

**Storage sharing.**
- `storage_key = id_map.setdefault(storage._cdata, str(len(id_map)))` (1235); `serialized_storages[storage_key] = storage` (1240).
- Tensors that share a storage get one key and one record. Equal values held in separate storages get separate keys and records.
- Keys are numbered "0", "1", … in the order storages are first met while pickling, which is the dict's insertion order.

**The whole storage is written.** `num_bytes = storage.nbytes()` (1283) and `zip_file.write_record(name, storage, num_bytes)` (1313). A view into a larger storage writes the entire storage.

**Tensors are referenced from the pickle by a persistent id.** It is `("storage", storage_type, storage_key, location, storage_numel)` (1242). The location is `"cpu"` for CPU storages (536-538) and `cuda:N` for CUDA ones (551-558). Save CPU copies only.

**Strides, offset, size and requires_grad.** These go into `data.pkl` through `Tensor.__reduce_ex__` and `torch._utils._rebuild_*`, which are not fetched (`torch/_tensor.py`, `torch/_utils.py`). The legacy reader does read explicit `stride` and `storage_offset` fields (1756-1757). So treat strides as part of the bytes and normalize them.

**Parameters pickle differently from plain tensors.** `Parameter.__reduce_ex__` uses `torch._utils._rebuild_parameter` or `_rebuild_parameter_with_state` (parameter.py:88-102). The plain tensors from `state_dict()` avoid this.

**`_metadata`.** `state_dict()` sets `destination._metadata = OrderedDict()` (module.py:2259) and adds `destination._metadata[prefix[:-1]] = local_metadata`, where `local_metadata = dict(version=self._version)` (2261-2263). Whether and how an attribute on an OrderedDict gets into the pickle, and pickle's reuse of repeated objects, are CPython standard-library behavior, not in L. Keep `_metadata` identical in content and order.

**Layout.** The loader notes that it "relies on the behavior of the zipwriter in miniz.c" (2020-2022). It computes `get_record_offset_no_read(current_offset, name, numel, storage_alignment)` (2041-2043). So the record names, including the archive prefix, together with the sizes and alignment, shift the padding and offsets.

**Conditions for equal bytes, as far as L shows:**
- the same torch version and save configuration
- the same keys in the same order
- one independent CPU storage per tensor, exactly the tensor's extent, with the same size, strides and offset
- the same dtype
- plain tensors with `requires_grad=False`
- the same `_metadata`
- the same kind of target with the same basename (or BytesIO for both)

What is left open (C++ end-of-file records, header fields, the prefix rule) can be settled by a test. Save the same dict twice, in one process and in two processes, to a path with the same basename and to BytesIO, and compare the sha256. Alternatively, compare record by record (`data.pkl`, `data/*`) instead of whole files.

## not fetched (needed above)

- torch/_tensor.py
- torch/_tensor_docs.py
- torch/_utils.py
- torch/utils/_python_dispatch.py
- torch/utils/data/_utils/worker.py
- torch/utils/data/_utils/fetch.py
- torch/utils/data/_utils/pin_memory.py
- torch/utils/serialization/config.py
- torch/nn/modules/activation.py, normalization.py, transformer.py
- C++ sources that ship only as binaries: `_has_compatible_shallow_copy_type`, `_parse_to`, `Tensor.to` / `_to_copy` / `copy_` / `detach`, `_make_subclass`, `PyTorchFileWriter` (caffe2/serialize/inline_container.cc, miniz). They correspond to git `70d99e998b4955e0049d13a98d77ae1b14db1f45`.
- CPython `pickle` and `collections.OrderedDict` (standard library).

Also out of scope: whether anything between `on_train_batch_start` and `training_step` writes parameters. That is a question about Lightning's training loop, which was not asked here.