# CL612 refutation review: comparison judges, init-records reader and judge, server scripts

## SCOPE

Everything was read-only. I created, edited and ran nothing, contacted no server, and opened, listed or hashed no SEALED-named file (none appeared in any listing). Abbreviations: C = `...\checks\20261123_cl612\compare\`, S = `...\checks\20261123_cl612\script\`.

1. Read `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\ANSWER_CL612_Q1_SOURCES.md`. Your request names this file; the computed list does not. It covers the Q1 source query only and changes nothing below.
2. Glob C `**/*.py`; Glob S `*`.
3. Read C: `derive_compare_cl612.py`, `derived\build_v3v2_cl612.py`, `derived\build_smoke_cl612.py` (lines 36-65), `judge_v3v2_cl612.py`, `judge_smoke_cl612.py`, `build_init_records_cl612_r2.py`, `judge_init_records_cl612.py`, `localtest\world_cmp_cl612.py`, `localtest\judge_cases_cmp_cl612.py`, `localtest\world_init_cl612.py`, `localtest\make_standin_verdict_init_cl612.py`.
4. Read S: `cmp_v3v2_cl612_241.sh`, `query_sources_cl612_241.sh`, `read_init_records_cl612_r2_241.sh`. Grep S (risky tokens, header lines, extra deny-style words). Grep `S\cmp_smoke_cl612_241.sh` (`ck_sha_ok|CK_RECORDED|R_BEGIN|RUNS = |GROWING`).
5. Read `cl587\judge_replication_cl587_r2.py`. Read `rev11\src\compare_runs.py` and `rev11\src\entry_checkpoint.py`. Grep `rev11\src\train_entry.py` (twice) and `rev11\src\entry_checkpoint.py`. Read `rev11\src\train_entry.py` lines 440-560.
6. Grep `entry_rev11_cl612_r2\src\train_entry.py` (twice). Read the same file at 28-67, 470-689, 880-904 and 990-1049.
7. Read `records\cmp_local_01_judge_output.txt` and `records\init_local_01_judge_output.txt`.

I did not open: `sources_01\lib\` (only mentioned in the context), `cl587\build_replication_cl587_r2.py`, `ssh_log.py`, `entry_budget.py` or `verdict_AB.txt`. The last three are outside the named scope, so the points that depend on them are listed as unverified. I made no out-of-scope call.

## Findings

No finding is blocking. Every false-pass path I found needs an unusual shape on disk. Most other findings are cases where the judge fails closed but gives the wrong state.

### F1 (should-fix): judge_v3v2 can PASS with an epoch left uncompared (duplicate or other-identity lineage rows)

- **Where:** `judge_v3v2_cl612.py:46-47`
  ```
  if m and p[1] in ('v3', 'v2'):
      ckpt.setdefault(p[1], {})[int(m.group(1))] = p[7].startswith('observed=exists')
  ```
  Builder side, `S\cmp_v3v2_cl612_241.sh:288`: `... if len(ca[e]) == 1 and len(cb[e]) == 1 and ...`
- **Problem:** The judge ignores the identity folder (`p[2]`) and keeps only the last A_CKPT row for each epoch. The builder silently drops any epoch that has more than one row, and prints nothing for it.
- **Scenario:** In v2's (or v3's) identity folder, RUN_LINEAGE has two `checkpoint_complete` rows for epoch 7: the first file exists, the later one is absent. A later-sorted other identity folder under the same runtime with an absent epoch-7 row has the same effect on the judge's side. The judge drops epoch 7 from `expected_epochs` and the builder skips it, so the result is ALL_HOLD without epoch 7. If the last row's file exists instead, the state stays INCOMPLETE forever and gives no reason.
- **Fix:** Keep A_CKPT rows only where `p[2]` is the run's identity name, and keep every row per (side, epoch). If an epoch has a number of rows other than 1, report NOT_ALL_HOLD with a reason. compare_runs.py:223-224 already treats "must be registered exactly once" as a difference. Have the builder print a `B_CK_DUP` line for such epochs.

### F2 (should-fix): a harness error in E1/E2 becomes NOT_ALL_HOLD (v3v2 and smoke)

- **Where:** `judge_v3v2_cl612.py:36-40` and `102-107`
  ```
  ok = compared and set(seen) == WANT[item] and ...
  if compared and not ok: found.append(item)
  ...
  if found: state = 'NOT_ALL_HOLD'
  ```
  The same pattern is in `judge_smoke_cl612.py:39,42,69-70`.
- **Scenario:** An `X_ERROR|B1-B2 v3-v2|...` (for example a complete events line that will not decode, or a MemoryError) leaves no B_EVENT rows. The judge then reports "a difference, report at once" when nothing was compared. The CL587 r2 judge put any X_ERROR outside B5 into INCOMPLETE (`judge_replication_cl587_r2.py:122-123`), so this is a regression.
- **Fix:** When an X_ERROR names `B1-B2 <pair>`, or no B_EVENT rows exist for a compared pair, mark the item incomplete instead of found.

### F3 (should-fix): judge_smoke calls a not-yet-grown formal run a failure

- **Where:** `judge_smoke_cl612.py:50,53`
  ```
  ok = m is not None and eq == k and first == 'none' and k >= MIN_K
  found += [] if ok else [...]
  ```
- **Scenario:** b2 has 200 complete rows, but M_Y's formal run has written only 30 so far. Then K = 30 (`static side 200` in the B_ROWS line) and the state is NOT_ALL_HOLD, a false "report at once".
- **Fix:** Parse `static side (\d+)` from the B_ROWS line. If K < 64 while the static side is at least 64, report INCOMPLETE. Report NOT_ALL_HOLD for K < 64 only when the start check itself has fewer than 64 rows.

### F4 (should-fix): judge_smoke accepts a missing start check too broadly, and treats truncated output as a failure

- **Where:** `judge_smoke_cl612.py:27,30`
  ```
  status = pl[0][2] if pl else 'no B_PAIR line'
  ok_absent = 'no identity folder' in status or 'run folders with a step log: 0' in status
  ```
- **Scenario (a), false ALL_HOLD:** b2 actually ran, but under an identity folder whose name differs from the hard-coded one. `pick()` returns "no identity folder", which is accepted as "never ran". b3 compares and passes, so the result is ALL_HOLD with b2 never compared.
- **Scenario (b):** "step log: 0" is accepted for any reason the start check wrote no step log, not only the card stop.
- **Scenario (c):** The output is truncated after part A, or part B raised before printing B_PAIR. The pair gets 'no B_PAIR line', which goes to `bad_absence` and then NOT_ALL_HOLD instead of INCOMPLETE.
- **Fix:** Accept "never ran" only when `A_WD|bX` is absent or `A_IDENTITY_DIRS|bX` is `[]`. For the card reason, print the start check's exception or stop event in the builder and require it. Treat a missing B_PAIR line as INCOMPLETE.

### F5 (should-fix): the init-records judge lets an X_ERROR hide a real mismatch

- **Where:** `judge_init_records_cl612.py:190`
  ```
  state = 'INCOMPLETE' if (not complete or errors) else ('ALL_HOLD' if holds else 'NOT_ALL_HOLD')
  ```
- **Scenario:** The v3 record shows `rng_unchanged: false` (read in full; I4 FAIL), while the M_Y arm hits an X_ERROR (for example its budget_log is unreadable). The state is INCOMPLETE ("run again later"), so the v3 failure is never escalated. The v3v2 and smoke judges put found failures first.
- **Fix:** If any check whose input was fully read is MISMATCH, report NOT_ALL_HOLD and also print the errors.

### F6 (should-fix): the init-records judge reports "not written yet" as NOT_ALL_HOLD

- **Where:** `judge_init_records_cl612.py:108` (an absent record fails I1) and `records\init_local_01_judge_output.txt:10` (`PASS my_absent | judge exit 10`).
- **Scenario:** The reader is sent before M_Y reaches its first batch, or before `my_r3` exists. The result is NOT_ALL_HOLD, a false "report at once".
- **Fix:** Use I_ROOT and I_RUN_DIR (both already printed). If the root is absent, or the run folder has no `step_log_rank0.jsonl` yet, report INCOMPLETE. An absent record next to an existing step log stays NOT_ALL_HOLD.

### F7 (should-fix): the verdict file SHA is not bound inside the judge

- **Where:** `judge_init_records_cl612.py:31-33`
  ```
  out_path, verdict_path, verdict_sha = sys.argv[1:4]
  if hashlib.sha256(vraw).hexdigest() != verdict_sha:
  ```
- **Problem:** The docstring names `8d8b53b2...`, but the code accepts whatever path and digest the caller passes. A wrong verdict file passed together with its own digest is accepted.
- **Fix:** Hard-code the full bound digest (and the path), as the other CL612 judges hard-code their constants.

### F8 (should-fix): some fields of the revision's records are not checked

Fields written by the revision (`entry_rev11_cl612_r2\src\train_entry.py`) that the reader does not print or the judge does not check:

- **First-forward schema:** `schema` 'cl612-first-forward-v1' (r2:608) is never checked. I7 (`judge_init_records_cl612.py:139-150`) checks presence, flags, digests, position, rng and module only.
- **Event record digests:** `record_sha256` in both events (r2:569, 619) is not compared with the record files. The reader prints the first-forward file's content only (`build_init_records_cl612_r2.py:128-130`), never its bytes or SHA, so the forward event's `record_sha256` cannot be checked at all. The I3 event check (`judge:121-122`) compares only `param_bytes_sha256` and `state_file_sha256`. It ignores `position`, `rng_unchanged` and `build_point_equal`. The forward event's `module` and flags are also unchecked.
- **Device:** Entry `device` (r2:513) is printed only as a RECORD line. The X1 key `(name, kind, shape, dtype, sha256)` (`judge:166`) leaves device out. Nothing checks that every entry sits on the training device, which is part of "as the first forward uses them".
- **State file and budget row:** `state_file.name`, `writer` and `limit_bytes` are unchecked (bytes ≤ limit_bytes is cheap to add). The budget row `path` is printed but unchecked (`judge:125`).
- **Suggested fix:** Have the reader print the forward file's `bytes sha256`. Then check both `record_sha256` values, both schemas, `differing_entries == []`, every entry device equal to one cuda device and equal across arms, `state_file.name == 'initial_model_state.pt'`, bytes ≤ limit_bytes, and that the budget path ends with `initial_model_state.pt`.

### F9 (note): the coverage constant 4137 is not tied to anything the run recorded

- **Where:** `judge_v3v2_cl612.py:18,59`: `STEPS_PER_EPOCH = 4137` and `need = STEPS_PER_EPOCH * last`.
- **Problem:** The local world uses the same constant (`world_cmp_cl612.py:20`), so the test is circular. If an epoch has more than 4137 batches, E3/E4 can pass without the tail of the last compared epoch.
- **Fix:** Take `need` from the `global_step` field of the A_CKPT row for the last expected epoch (printed at `S\cmp_v3v2...sh:193`). One row is written per batch and the checkpoint is written after the epoch (`entry_checkpoint.py:287-309`), so that value is the exact row count.

### F10 (note): the v3v2 judge can crash instead of returning a state

- **Where:** `judge_v3v2_cl612.py:83` runs `json.loads(...)` on `B_CK_DIFF_PATHS`. The builder caps that field at `js(..., 20000)` (`S\...sh:319`), and MAX_DIFFS is 200.
- **Problem:** About 200 long paths, or a non-integer epoch, raise an exception: exit 1 and no JUDGE line. The difference count in `B_CK` is parsed but never used (`judge:80`).
- **Fix:** If `diffs[e] > len(ALLOWED)`, report found whether or not the paths parse. Catch parse errors and report INCOMPLETE.

### F11 (note): smaller judge gaps

- **SHA line count not enforced:** `judge_v3v2_cl612.py:73` prints "2 per compared epoch" but never enforces it.
- **Unused parse:** `epochs` (`:50`) is parsed and never used.
- **Smoke checkpoints:** in the smoke judge a `B_CK_SKIP` counts as FAIL, and the smoke builder never hashes checkpoints (the derive script gives only v3v2 the hash check). Either matters only if a start check ever publishes a checkpoint.

### F12 (note): verdict_AB.txt is parsed against a stand-in, not the real file

- **Where:** `judge_init_records_cl612.py:39`
  ```
  r'^RECORD (\S+) cpu_capability=\S+ .*param_bytes_sha256=([0-9a-f]{64}) initial_model_state_sha256=([0-9a-f]{64})'
  ```
- **Assumptions:** the field order is fixed; exactly one RECORD line per tag (two capability lines per tag make I6 fail); no UTF-8 BOM; strict UTF-8 decoding.
- **Boundary risk:** `.*param_bytes_sha256=` has no word boundary, so a later `xxx_param_bytes_sha256=` field would be the one captured.
- **Test coverage:** The local test used a stand-in "in the line format" (`make_standin_verdict_init_cl612.py:14-15`). I could not compare it with the real file.
- **Fix:** Anchor on ` param_bytes_sha256=`, and confirm against the real file.

### F13 (note): I6 compares serialized bytes, which may differ for equal values

The I6 check that the state-file SHA equals the rebuild's `initial_model_state_sha256` also depends on how the file was serialized. torch.save names the zip archive after the target file, or "archive" for a stream. Storage sharing also changes after `.cpu()`. A rebuild that saved differently fails I6 even when `param_bytes_sha256` is equal. Report the two digests as separate checks, and confirm how the 11-22 rebuild wrote its file.

### F14 (note): the budget-row format is assumed, not verified

`judge_init_records_cl612.py:125` requires exactly `['before_save', 'after_save']` with the keys `event`, `passed` and `checkpoint_sha256`. That shape comes from the stand-in fixture (`world_init_cl612.py:79-81`), not from `entry_budget.BudgetGuard`, which is outside my scope. A real guard that logs an extra `initial_state` row (for example from `recheck_during_write`) fails closed. The reviewer should check this against `entry_budget.py`. The budget_log location does match: `train_entry.py r2:897`.

### F15 (note): scripts

- **Markers:** `R_BEGIN cl587` is still the marker in `S\cmp_v3v2_cl612_241.sh:6` and `S\cmp_smoke_cl612_241.sh:6`. r1 and r2 of the init reader both print `R_BEGIN cl612-initrecords`. No judge can tell which script produced an output. In particular, an r1 output fed to the r2 judge gives NOT_ALL_HOLD (I7 absent), not INCOMPLETE. Superseded r1 `read_init_records_cl612_241.sh` still sits in S.
- **Data-driven paths:** `cmp_v3v2` hashes and `torch.load`s paths taken from lineage rows (`:191, 212, 309`), not from fixed constants. This is the accepted CL587 design. Suggest refusing any path outside `<identity root>/checkpoints/` before opening it.
- **DENY words:** I could not check against ssh_log's regex. The visible words are `exec`, `nice`, `env`, the comment "signals nothing" (all present in the accepted CL587 script) and the path `signal_connector.py` (`query_sources...sh:16`). The builders print `WRAPPER_RULES deny=... rm=...`; check those records.
- **Stale comment:** the body comment "the logs of M_X v2 that grow" (`S\cmp_v3v2...sh:9`) is wrong for CL612; v3 is the growing side.

### F16 (note): the local tests miss the cases above

There are no local cases for: a time-budget or memory skip, K below the coverage target, two rows for one epoch, A_CKPT rows from another identity folder, an X_ERROR in B1-B2, a truncated output, the formal run short in smoke, a missing B_PAIR line, or an absent init record next to an existing step log.

## Claims I tried to refute and could not

1. **v3v2 E5:** ALL_HOLD requires all of the following:
   - every epoch with an existing checkpoint on both sides (per the A_CKPT parse) is in B_CK (`not_compared` empty);
   - there is no B_CK_SKIP line;
   - the epochs with a paths line are the same set as the B_CK epochs;
   - no path lies outside `$.cl89_meta.binding_config_sha256`;
   - at least one epoch was expected.

   A SHA mismatch is NOT_ALL_HOLD, and that epoch is excluded from loading. Both files are always hashed (`ok &=`, no short-circuit) before any `torch.load`. The time budget, memory rule and load failure all give INCOMPLETE, and so does a v3 that has not started.
2. **Growing logs and partial lines:** `compare_rows` stops at the first line lacking `\n` on either side. `jsonl()` reads complete lines only. K is bounded by the static side's complete lines counted first. A K of 0, a K below coverage, or an absent file is INCOMPLETE, not PASS. The K regex parses the real B_ROWS line.
3. **Checkpoint meta:** the revision should not create cl89_meta differences beyond binding_config. `source_sha256` covers the bound UniTraj sources only (`rev11 train_entry.py:647, 706-707`), and `entry_code_sha256` is in BINDING_OUT (`entry_checkpoint.py:37`). The copied `deep_compare`, VOLATILE_PATHS and MAX_DIFFS (`S\cmp_v3v2...sh:34-110`) match `compare_runs.py:23-101` line for line.
4. **Epoch numbering:** checkpoint, step-row and exposure-row epochs are all 1-based (`ctx.completed + 1`), so `4137 × last` lines up with the end of epoch `last`.
5. **Smoke:** at least one pair must be compared. K ≥ 64 and all rows equal are required for PASS. E5 is NONE when no epochs exist.
6. **Init judge:**
   - `param_bytes_sha256` is recomputed from the entries and from `build_point.entry_sha256`, using the writer's formula (r2:515).
   - The position (1, 0, 0, 0) and the four object identities are checked.
   - All five RNG digests are required, with before equal to after.
   - The first-forward record is required: its digest, its batch-start digest, its RNG equal to `rng_after`, global_step 0, and a non-empty module name.
   - Allocation counts must be equal, non-negative integers.
   - The state-file bytes and SHA must match the record.
   - Exactly one event row of each kind must exist.
   - Across arms, every entry (name, kind, shape, dtype, sha) and the state-file SHA must be equal.
   - Truncated JSON in any I_ field fails closed (`<unparsable>`).
7. **Scripts:**
   - All five start with `nvidia-smi < /dev/null`.
   - None contains `<<`.
   - None writes, renames, removes, signals or starts a subprocess.
   - Python runs as `exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -` with the bound PY line.
   - Every root path is a fixed constant.
   - The init reader and the source query import no torch.
