## SCOPE (every tool call; all read-only; no listing, no Glob/ls, no python, no writes, no server contact)
1. Read `rev11\src\compare_runs.py` (full)
2. Read `checks\20261123_cl587\build_replication_cl587_r2.py` (full)
3. Read `checks\20261123_cl587\judge_replication_cl587_r2.py` (full)
4. Read `out_r2\...\cl417-my-smokeb2-s20261007-v1\start_241.sh`: refused because the file is too large, so nothing was returned
5. Read smokeb2 `job.json`
6. Read smokeb2 `frozen_roots.json`
7. Read smokeb2 `start_241.sh` 1-40
8. Read smokeb2 `formal_application.json`
9. Read smokeb2 `job_payload.json` 1-120
10. Read smokeb2 `job_payload.json` 120-319
11. Grep smokeb2 `job_payload.json`, pattern `max_epochs|limit_|smoke|max_steps|output_dir|run_identity|runs_dir|"stop|exp_name|segment|mode`
12. Read smokeb2 `job_payload.json` 515-564
13. Read smokeb2 `job_payload.json` 1535-1572
14. Grep folder `rev11\src`, pattern `step_log_rank|exposure_rank|run_events\.jsonl|sample_manifest\.jsonl|RUN_LINEAGE|'runs'|initial_model_state|checkpoint_complete`. The output also showed matching lines of `tpack_compare.py`. That file is inside the named folder but is not one of the 14 listed names. I did not open it.
15. Grep smokeb2 `start_241.sh`, pattern `stop_request|smoke|64|max_steps|STOP_AFTER|global_step` (head 60)
16. Read smokeb2 `start_241.sh` 7642-7676
17. Grep folder `package_my`, pattern `smoke|\b64\b|stop_request|control_path|step_log` (head 80). The search went into the subfolder `package_my\plain\`, so its output included lines of `plain\cl417-my-smokeb2-s20261007-v1.start_241.plain.txt`, which is not among the listed names. It also showed lines of `install_watch4_241.sh` (VOID; I used none of its lines), `DIFF_start_my_to_cl526.diff`, `SCRIPT_SHA256.json` and `START_STEPS.md`. The reviewer should rule on the `plain\` recursion.
18. Grep `package_my\watch_241_v4.py`, pattern `SMOKE_STEPS|step_log_rank0|def smoke_rows|runtime|/runs|ARM_DIR|sdir`
19. Read `watch_241_v4.py` 180-304
20. Read `watch_241_v4.py` 28-43
21. Read `rev11\src\train_entry.py` 465-524
22. Read `train_entry.py` 665-864
23. Read `rev11\src\entry_checkpoint.py` 255-334
24. Read `rev11\src\lineage_check.py` 30-124
25. Grep `entry_checkpoint.py`, pattern `cl89_meta|def binding_config_sha256|BINDING_EXCLUDED|cl89_rng|checkpoint_name`
26. Read `entry_checkpoint.py` 236-255
27. Read `entry_checkpoint.py` 336-365
28. Grep `entry_checkpoint.py`, pattern `^BINDING_OUT|BINDING_OUT =` (-A4)
29. Grep `train_entry.py`, pattern `source_shas\s*=|def .*source_sha|bound_source_sha256` (-C3)
30. Read `rev11\src\entry_samples.py` 186-215
31. Grep `rev11\src\entry_budget.py`, pattern `def append_row|def write_new|def makedirs` (-A14)
32. Grep `train_entry.py`, pattern `def scheduler_states` (-A12)
33. Grep `train_entry.py`, pattern `def canonical_state` (-A14)
34. Read `out_r2\...\cl417-my-s20261007-v1\formal_application.json`

No file name containing SEALED appeared in any output. The only similar name was `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`, which says SIGNED, not SEALED.

Abbreviations below: CR = compare_runs.py, BR = build_replication_cl587_r2.py, JR = judge_replication_cl587_r2.py, TE = train_entry.py, EC = entry_checkpoint.py, LC = lineage_check.py, W4 = watch_241_v4.py.

---

## (1) deep_compare and VOLATILE_PATHS

CR:23
```
VOLATILE_PATHS = ('$.cl89_meta.run_id', '$.cl89_meta.branch_id', '$.cl89_meta.root_id', '$.cl89_meta.checkpoint_name', '$.cl89_meta.resume_origin')
```
CR:28 `MAX_DIFFS = 200`

CR:31-101
```
def _is_tensor(x):
    return type(x).__module__.split('.')[0] == 'torch' and type(x).__name__ in ('Tensor', 'Parameter')
def _is_ndarray(x):
    return type(x).__module__ == 'numpy' and type(x).__name__ == 'ndarray'
def _is_np_scalar(x):
    return type(x).__module__ == 'numpy' and hasattr(x, 'dtype') and not _is_ndarray(x)
def _tensor_bytes(t):
    data = t.detach().cpu()
    return str(data.dtype), tuple(data.shape), data.contiguous().numpy().tobytes()
def deep_compare(a, b, path='$', out=None, volatile=VOLATILE_PATHS):
    """Return the list of differences; exact bits for every number, nothing skipped except `volatile`."""
    out = [] if out is None else out
    if len(out) >= MAX_DIFFS or path in volatile:
        return out
    if type(a) is not type(b):
        out.append({'path': path, 'what': 'type', 'a': type(a).__name__, 'b': type(b).__name__})
    elif a is None:
        pass
    elif isinstance(a, dict):
        missing = [k for k in a if k not in b]
        extra = [k for k in b if k not in a]
        if missing or extra:
            out.append({'path': path, 'what': 'keys', 'only_a': repr(missing)[:300], 'only_b': repr(extra)[:300]})
        for key in a:
            if key in b:
                deep_compare(a[key], b[key], '%s.%s' % (path, key), out, volatile)
    elif isinstance(a, (list, tuple)):
        if len(a) != len(b):
            out.append({'path': path, 'what': 'length', 'a': len(a), 'b': len(b)})
        for i, (x, y) in enumerate(zip(a, b)):
            deep_compare(x, y, '%s[%d]' % (path, i), out, volatile)
    elif isinstance(a, (set, frozenset)):
        if a != b:
            out.append({... 'what': 'set' ...})
    elif _is_tensor(a):
        sa, sb = _tensor_bytes(a), _tensor_bytes(b)
        for label, x, y in (('dtype', sa[0], sb[0]), ('shape', sa[1], sb[1])):
            if x != y:
                out.append({'path': path, 'what': 'tensor ' + label, 'a': str(x), 'b': str(y)})
        if sa[:2] == sb[:2] and sa[2] != sb[2]:
            out.append({'path': path, 'what': 'tensor bits'})
    elif _is_ndarray(a):
        if a.dtype != b.dtype or a.shape != b.shape: out.append({... 'array dtype/shape' ...})
        elif a.dtype.hasobject: deep_compare(a.tolist(), b.tolist(), path, out, volatile)
        elif a.tobytes() != b.tobytes(): out.append({'path': path, 'what': 'array bits'})
    elif _is_np_scalar(a):
        if a.dtype != b.dtype or a.tobytes() != b.tobytes(): out.append({... 'numpy scalar' ...})
    elif isinstance(a, bool) or isinstance(a, (str, bytes, bytearray)):
        if a != b: out.append({... 'value' ...})
    elif isinstance(a, float):
        if struct.pack('<d', a) != struct.pack('<d', b): out.append({... 'float bits', 'a': a.hex(), 'b': b.hex()})
    elif isinstance(a, numbers.Integral):
        if a != b: out.append({'path': path, 'what': 'int', 'a': a, 'b': b})
    else:
        out.append({'path': path, 'what': 'unsupported type, not skipped', 'type': type(a).__name__})
    return out
```
(The `set`, ndarray, np-scalar, value and float append dicts are shortened here; the full text is CR:70-95.)

How it works:
- **Types must match exactly** (CR:53). For example, a dict and an OrderedDict differ, and so do a Tensor and a Parameter.
- **Dicts:** missing or extra keys produce one `keys` entry. The walk then follows a's key order, and key order itself is not compared (CR:57-64).
- **Lists and tuples:** a length difference is recorded, then only the common prefix is compared (CR:65-69).
- **Tensors** (CR:43-45, 73-79): each tensor is detached, moved to CPU and made contiguous, then dtype string, shape and raw bytes are compared. The bytes are compared only when dtype and shape are equal. Device, stride and requires_grad are not compared.
- **ndarrays:** dtype and shape are compared, then the bytes. Object arrays are compared recursively through `tolist()` (CR:80-86).
- **numpy scalars:** dtype and bytes (CR:87-89). This branch comes before `float`, so np.float64 lands here.
- **Python floats:** IEEE bits via `struct.pack('<d')` (CR:93-95), so -0.0 and 0.0 differ.
- **bool, str and bytes** are compared by `!=`. bool is tested before Integral (CR:90, 96).
- **Unknown types** are recorded as differences, never skipped (CR:99-100).

**MAX_DIFFS:** the cap is checked at the start of each node (CR:51) and each call with `out=None` starts a fresh list (CR:50), so the cap applies per checkpoint. One tensor node can add 2 entries (CR:75-77), so a list can reach 201. A count at the cap means "at least 200".

**Skipped checkpoint paths:** only the 5 in CR:23. They match only when the call starts at path `'$'`, which is how checkpoints are compared (CR:226; BR:259 `diffs = deep_compare(a, b)`). The initial state is compared from path `'$.initial_model_state'` (CR:218), so no exclusion applies there.

Everything else in `cl89_meta` is compared:
- the binding fields `ctx.binding` (EC:249-250), which are `binding_config_sha256, manifest_sha256, source_sha256, seed` (TE:706-707);
- `epoch_completed, at_epoch_boundary, global_step, lightning_current_epoch, scheduler_last_epoch, lr_hex` (EC:251-254);
- `cl89_rng` (EC:248).

## (2) Per-epoch comparison: growing v3 against finished v2

**What can be reused unchanged.** The copied block (CR:23, 28, 31-45, 48-101) compares two objects already loaded in memory. It knows nothing about files, runs or growth, so it can be reused exactly as CL587 does it:
- the source is pinned by SHA: `WANT = {CMP: '9b7b89ca…'` (BR:19) and `if sha(raw[p]) != h: sys.exit('STOP…` (BR:28-29);
- lines are copied by number: `COPIED = ((23, 23), (28, 28), (31, 45), (48, 101))` (BR:22, 30-31, 290);
- the comparison for epoch e is `deep_compare(torch.load(v3_e), torch.load(v2_e))` from path `'$'`.

The CL587 pair logic already allows a growing side:
- `GROWING = ('v2',)` (BR:56);
- epochs are compared only when they appear in both lineages: `common = sorted(e for e in set(ca) & set(cb) if len(ca[e]) == 1 and len(cb[e]) == 1 and os.path.isfile(...))` (BR:232);
- lineage files are read through `jsonl()`, which keeps only complete lines: `if line.endswith(b'\n')` (BR:88-90).

Do not use `CR.checkpoint_paths_by_epoch` (CR:179-184) on the growing lineage. It goes through `LC.load_lines`, which raises when a line is half written: `raise LineageError('last line of %s is incomplete' % path)` (LC:73-74).

**What must be added:**

a. **Completeness comes from the lineage row, not from the file.** The entry writes in this order:
   - saves to a temporary file `part = final + '.part'` (EC:291), via `trainer.save_checkpoint(part)` (EC:299);
   - renames it: `os.rename(part, final)` (EC:304);
   - reads the SHA back (EC:305-306) and calls `after_save` (EC:307);
   - only then appends the `checkpoint_complete` row (EC:308-312).

   So a file with the final name can exist before its row. An epoch may be loaded only if:
   - exactly one `checkpoint_complete` row exists for it on each side (BR:232, CR:223);
   - its path is the row's `checkpoint_path`, never a `.part` file;
   - `sha256(file) == row['checkpoint_sha256']` holds before `torch.load`.

   CL587 r2 does not check that SHA. It only prints the recorded value: `'recorded_sha256 %s' % r.get('checkpoint_sha256')` (BR:156). A comparison against the file was not found.

b. **Keep a record of epochs already compared.** It should be append-only, outside both run roots, with one row per epoch: v3 SHA, v2 SHA, number of differences, paths, and status `compared` or `skipped`. On each pass:
   - confirm the v3 lineage rows of recorded epochs are byte-unchanged (the lineage is append-only: LC:58-64, EB:402-405);
   - skip epochs already compared;
   - retry skipped epochs. Skip reasons are the time budget (`CK_BUDGET_S = 2400`, BR:50, 241-243), the quarter-of-memory rule (BR:245-251) and a load failure (BR:252-258). The judge rates these SKIPPED, not FAIL (JR:2-4, 97-108).

c. **Name the expected number of step rows for epoch e.** Let `K_e` be the number of v2 step rows with `epoch ≤ e`. Require `K == K_e`. Today the judge passes on `ok = eq == k and first == 'none'` (JR:79) for any K, including K = 0.

d. **Decide in advance what is expected to differ.** `binding_config_sha256` excludes the names in `BINDING_OUT` (EC:34-38, 340): `output_dir, run_identity, controlled_stop, entry_code_sha256, …`. `exp_name` is not excluded, and it is a config field read by `train_entry.resolve_model_config` (job_payload.json:865-869). So a renamed v3 should show `$.cl89_meta.binding_config_sha256` as a difference.
   - That is the E5_PRIME case: `ALLOWED_E5_PRIME = ('$.cl89_meta.binding_config_sha256',)` (JR:16, 98, 108).
   - The docstring says "Which of E5 and E5_PRIME governs is the reviewer's ruling" (JR:5-6).
   - Changing CR:23 would break the copy check at BR:28-29, so this must be ruled on, not edited.
   - The recording revision must add nothing to the checkpoint dict (EC:247-254). Any extra key would show up as a `keys` difference (CR:58-61).

## (3) Step-log and exposure-log comparison (E3/E4)

`CR.compare_step_logs` cannot be used on a growing run, because any count mismatch is reported as a difference: `if len(rows_a) != len(rows_b): diffs.append({... 'step count' ...})` (CR:144-145). CL587 uses its own `compare_rows` (BR:191-227):
```
static = pa if a_tag not in GROWING else pb
k_static, partial = lines_of(static)
k = k_static
...
        for i in range(k_static):
            la, lb = fa.readline(), fb.readline()
            if not (la.endswith(b'\n') and lb.endswith(b'\n')):
                k = i
                break
            x, y = json.loads(la), json.loads(lb)
            ...
            if x == y:
                equal += 1
```
(BR:198-213). If both sides grow, it raises: `raise RuntimeError('both sides grow')` (BR:196-197).

**How K is chosen:** K is the static side's count of complete lines. The loop stops early at the first line on either side that lacks `\n`, whether from end of file or a half-written line. So in effect K = min(complete lines of the two sides).

Pitfall: if neither tag is in GROWING, static = a. Rows that only b has are then neither compared nor reported, so side order matters.

**What a row contains.**
- Step row (TE:518-521): `{'epoch', 'batch_idx', 'global_step', 'loss_dtype', 'loss_hex', 'lr_hex', 'scheduler_states', 'indices_count'}`. It is written at batch end (TE:515-522). Scheduler floats are stored as `{'float_hex': value.hex()}` (TE:441-444). Every field is therefore a string or int, so `x == y` is a bit-exact comparison.
- Exposure row (ES:199-200): `{'epoch', 'batch_idx', 'global_step', 'rank', 'indices'}`. It is written at batch start (TE:501-505), so after a SIGTERM the exposure log can be one row ahead of the step log. Each file gets its own K.
- Neither row carries a run identity, so runs with different names compare directly.
- Only E3 prints the values of the first difference (`True`, BR:278). E4 does not (`False`, BR:279).

**Judging:** the judge needs exactly one `B_ROWS` line and one `B_FIRST_DIFF` line (JR:69-70). It prints `K`, `equal` and the first and last `(epoch, batch_idx)` compared (JR:82-84). It never checks K against an expected value.

## (4) Files CL587 reads, and where the M_Y smoke b2 writes

**What CL587 reads, for each working directory `WD`** (BR:51-54: `H/mx/runtime`, `H/smoke/mx_b1/runtime`, `H/mx_r2/runtime`):
- it lists `WD` (BR:123), then for each identity folder lists `<WD>/<id>/runs` (BR:127-128);
- in each run folder it reads `FILES4 = ('step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'run_events.jsonl', 'sample_manifest.jsonl')` (BR:57, 132-143);
- the run folder used is the single one that contains a step log (BR:144-145, 169-171);
- the lineage file is `<WD>/<id>/RUN_LINEAGE.jsonl` (BR:59, 146);
- checkpoints are found only through the lineage rows' `checkpoint_path` (BR:150-158);
- events read: `seeded` (seed plus the 3 state digests), `dataset_built` (`manifest_sha256`, `samples`) and `shuffle_trace` (`numpy_state_before_build`, `calls`). Each must appear exactly once (BR:177-184), so a new event kind does not disturb E1/E2.

**How the entry lays out a run:**
- `run_dir = os.path.join(output, 'runs', run_id)` with `run_id = uuid.uuid4().hex` (TE:674, 678);
- `checkpoints/` and `RUN_LINEAGE.jsonl` sit under `output` (TE:679-680);
- checkpoint files are named `'epoch=%03d-%s.ckpt' % (epoch, ctx.branch_id)` (EC:289);
- the run folder also holds `run_events.jsonl` (TE:791), `sample_manifest.jsonl` (TE:793), `budget_log.jsonl` (TE:723) and `timing_rank0.jsonl` (TE:479).

**M_Y smoke b2 locations:**
- `WD=/home/thsxw/cl417_exposure/smoke/my_r2_b2/runtime` (start_241.sh:7; `write_domain`, job_payload.json:167);
- deploy directory `.../smoke/my_r2_b2/code` (start_241.sh:6);
- `output_dir` `/home/thsxw/cl417_exposure/smoke/my_r2_b2/runtime/cl417-my-smokeb2-s20261007-v1` (formal_application.json:32, identity at :33);
- step log: `<that output_dir>/runs/<32-hex>/step_log_rank0.jsonl`; lineage: `<output_dir>/RUN_LINEAGE.jsonl`.

**M_Y formal run:** `output_dir` `/home/thsxw/cl417_exposure/my_r2/runtime/cl417-my-s20261007-v1` (cl417-my-s20261007-v1/formal_application.json:32).

**The smoke uses the formal configuration:** `"mode": "train"` (job_payload.json:543), `"target_epochs": 100` (:555), the same seed 20261007 (:149), `"batch": 128` (:2) and `"drop_last": false` (:100). start_241.sh sets no step limit (7672). The watcher stops it:
- `SMOKE_STEPS ... = 50` (W4:39), polled every `POLL_SMOKE_S = 30` seconds (W4:38);
- `if rows >= SMOKE_STEPS ...: break` (W4:281), then `stop_smoke`, which SIGTERMs the entry (W4:228-233, 285).

So the smoke's row count is 50 or more but not fixed. "64" has to be read from the smoke's own count of complete lines (`lines_of`, BR:76-85), not assumed. The watcher's own count includes a half-written last line (W4:189). The smoke is very likely to have no `checkpoint_complete` row, which gives E5 = `NONE` (JR:103-104).

**To compare the smoke's rows with the formal run's first rows:**
- Put the smoke on the static side: either give it as side a with the formal tag in `GROWING`, or list the formal run in `GROWING` (BR:198). K then equals the smoke's number of complete lines.
- Add a check that K equals the expected count (see 2c).