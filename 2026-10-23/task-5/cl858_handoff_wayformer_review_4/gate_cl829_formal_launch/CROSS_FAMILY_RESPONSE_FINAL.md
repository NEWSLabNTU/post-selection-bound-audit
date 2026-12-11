# Independent review: CL829 WOMD three-seed launch on 241

**Verdict: no demonstrated launch-blocking defect in the supplied code and evidence.** The launch may proceed on the existing arrangement. I traced the formal `train` path by reading only; nothing was executed. Three points below should be closed by reading existing records before seed 20261006 starts.

## Launch blockers

None demonstrated.

## The `stage_name` correction has no scientific effect

- **What changed:** only `application.stage_name` in `womd_formal_application_r2.json`. It now matches `entry_ledger.STAGE_NAME = 'wayformer_training'`, which `load_formal_application` compares against.
- **What did not change:** the config's own `fields.stage_name` is still `mtr_training`, and `entry_config._fixed(STAGE_NAME)` still passes on it.
- **No ledger contact:** `entry_budget.backend_for` returns `LocalBudgetBackend` because `local_budget` is non-null. `task_id_for`, `check_stage` and `SocketRpc` are never reached.
- **No effect on run identity:** `formal_run_application` is in `BINDING_OUT`, so the new application path and digest do not enter `binding_config_sha256`. The label reaches no model, data-order, seed, optimizer or checkpoint code.
- **Residue:** the record carries two labels (`mtr_training` in the config, `wayformer_training` in the application). This is cosmetic.

## Findings (evidenced, not blocking under the stated arrangement)

1. **The receiver cannot be re-invoked for the same request.**
   - In `pc_archive_one_241_formal.py`, `main()` runs `record = HERE / 'records' / ('pc_archive_one_' + args.source_request_sha256); record.mkdir()`. A second invocation for the same request raises `FileExistsError`.
   - There is no partial-transfer path in this file. The short runs needed one: SSH 255 and prefix/suffix reassembly on 2 of 11 checkpoints [C39][C40][C47–C49][C79].
   - Formal training makes 120 transfers on the same link. A dropped transfer therefore most likely ends in `replica_protocol.publish` raising `OSError('Checkpoint awaits its second-machine archive…')` after 12600 s.
   - `train_entry.main` does not catch a plain `OSError`. The seed exits 1 with the checkpoint renamed but no lineage line, after `_settle_failure` has recorded it.
   - Continuing that seed then needs the manual reconciliation used in the short runs, or a resume, which this review does not authorize.
   - This falls inside the operator-held boundary you stated, so I do not count it as a blocker. The operator should expect it rather than treat it as a surprise.

2. **The sender's 12600 s clock starts before the receiver's.**
   - The sender's deadline starts when the request is written (`replica_protocol.publish`).
   - The receiver's 12600 s applies only to the `checkpoint_binary` RPC. Operator latency, `read_request`, per-tensor verification and the `acknowledge` RPC all come out of the sender's window.
   - At the observed 1,000–3,800 s per checkpoint this fits. A transfer that actually uses its full receiver timeout cannot be acknowledged in time.

3. **`lineage_check.REQUIRED_EPOCHS = 150` is a stale CL471 constant.**
   - Training is unaffected: `_check_prefix` uses only `check_running_prefix`, and `terminal_state` uses `FIXED_MAX_EPOCHS = 40`.
   - `lineage_check.py check --stage final` and `freeze` will refuse a correct 40-epoch chain ("chain incomplete, not all 150").
   - The end-of-seed verification must therefore use `--stage running` plus `run_end_record.json`.
   - `lineage_check.py` is bound in `entry_code_sha256`. Editing it after seed 1 would make the launcher refuse seeds 2 and 3, so settle how the later freeze is done before launch.

4. **PC capacity is sufficient but thin.**
   - 120 checkpoints at about 784 MB is about 94.1 GB. Free space is 121.29 GB with a 20 GiB floor checked per file.
   - That leaves about 5.7 GB of slack if checkpoint size holds and nothing else writes to D:.

5. **The launched config describes itself as not launchable.**
   - `MTR_WOMD_S20261006_FINAL.json` carries `"status": "CL829_FORMAL_DRAFT_HOLD_NOT_LAUNCHABLE"` and `"notice": "…No launch authorized."`.
   - No code reads these fields. Authorization rests on this gate's record, not on the config text.
   - Changing the text would change the bound config digest, so leave it and note it.

## Confirm from existing records before launch

- **PC `mtr_runtime.py` is unpinned.** The receiver does `sys.path.insert(0, str(HERE / 'entry_womd_241_archive'))`, which is the non-`r2` directory. The request check pins `replica_protocol.py` by digest, and the readiness match on 241 implies that file equals the r2 digest `86440fc2…`. Nothing pins the PC-side `mtr_runtime.py` that supplies `component_digests`. If it differs from the 241 file (`30db530f…`), every acknowledgement fails at `verify_archive`.
- **The delivery's digest claim is not visible.** The delivery says the imported paths and digests were recorded [C12]. The `PC_RECEIVER_PREPARATION.json` shown contains no such fields. Read the digest of the PC file once.
- **First full-root read binding.** Formal launch is the first time `check_read_binding` hashes all 100 H5 files and `file_list.pkl` files. The short runs hashed `training-00008` only. A mismatch exits 7 before the reservation and leaves no root, so it is recoverable.

## Advice (optional)

- Stale docstrings ("100 epochs", "deterministic False", "autobot_training") do not match behaviour. They are harmless.