# EVIDENCE: what Wayformer WOMD registration v1.0 and later checks need from each seed's run, and where it comes from (CL992, 2026-12-08)

Tier 3 - if a row is missing here, a clause of the frozen registration can become uncheckable after the run, as initial weights did for CL417; recovered by: rows marked not written block the launch until a capture is in place.
Action: none

Written 2026-12-08 09:06 by the session 「Wayformer 装批修订审查（6）」 beside the WALK of the same date. Clauses are those of the candidate `T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_CANDIDATE.md` (section 1 is r3 section 1.4 items 1-11 word for word [C01]). "Written by" cites the PC copy of the entry, equal to 142 by digest [C02].

| # | Needed by | Evidence | Written by | Obtainable until | Compared by | Status |
|---|---|---|---|---|---|---|
| E1 | Item 7: three resolved WOMD configs archived with SHA; receipt checks them | Archived config files and their SHA; `config_file_sha256` in `run_record.json` | Dispatch step before launch; `train_entry.py:441` [C03] | Before launch for the archive; the run keeps the SHA | Pre-launch gate; receipt | Run record kept by the run; archive step not written |
| E2 | Item 7: key-by-key diff of each WOMD config with its nuPlan baseline | Diff output per seed | A compare script named in the binding table | Before launch | Pre-launch gate | Not written |
| E3 | Item 8: `PYTHONHASHSEED` equals the seed before the interpreter starts; effective `seed` and `data_order_seed` equal the seed | `env_whitelist` and `values` in `run_record.json`; refusal by the entry when `required_process_env` differs | `train_entry.py:444-447` [C04]; `entry_determinism.py:17, 36-45` [C05][C06] | Kept by the run | Pre-launch gate reads the config; reviewer reads the run record after start | Kept by the run. The entry refuses a mismatch when the binding table puts `PYTHONHASHSEED` in `required_process_env` [C06]; otherwise the value is recorded and not enforced |
| E4 | Item 8: `PYTHONHASHSEED=0` from the cache build not carried into training | Same field as E3 | Same | Same | Same | Kept by the run |
| E5 | Item 9 and S2 section 1 item 6: device ownership, MIG instance and exclusivity at launch | A device reading saved immediately before launch; `gpu_bus_checked` event | Dispatch check script; `train_entry.py:404` when `gpu_bus_id` is set [C07] | At launch | Executor at launch; reviewer after | Event kept by the run; device reading script not written. BLOCKING |
| E6 | Item 9: lineage and checkpoint each epoch | Lineage rows; one checkpoint per epoch | `entry_checkpoint.py:239-240, 283-290` [C08] | Kept by the run | `terminal_state` at the end (`train_entry.py:892-904`) [C09] | Kept by the run |
| E7 | Item 10: external interruption confirmed by logs (host reboot, power loss, driver or card loss, process ended by someone else) | System journal, kernel and driver messages, process exit evidence | Nothing in the entry writes them | While the logs last after the event | Reviewer, before any restart | Capture step not written. BLOCKING |
| E8 | Item 10: what was completed before a failure | `run_failed` row with `completed_epochs` and the last complete checkpoint | `train_entry.py:774-777` [C10], when the process reaches its failure path | Kept by the run; absent after a power loss or a kill | Reviewer | Kept by the run where reachable |
| E9 | Item 6 last bullet, a requirement of the registration [N01]: the formal entry reads all 100 lzf roots, the total equals the per-root sum, and no `file_list.pkl` points at raw roots [N01] | P10 output; the segment run's `sample_manifest.jsonl` and `dataset_built` sample count | P10 reader (ruling pending) [C11]; `train_entry.py:717, 805` [C12][C13] | Before launch | Reviewer at cache acceptance and pre-launch gate | Not obtained. BLOCKING |
| E10 | Item 6: samples, steps per epoch, updates, and ratios to nuPlan (705,832 samples; 5,515 steps) [C14][C15] | `dataset_built` sample count; lineage and trainer step counts | `train_entry.py:717` [C12]; lineage | Kept by the run | Reviewer after the run | Kept by the run |
| E11 | Registration section 3 item 4: `manifest_sha256` of the formal run equals the segment run's | Lineage `run_start` rows; `sample_manifest.jsonl` in both run roots | `train_entry.py:828, 805` [C16][C13] | Kept by both runs | Executor read after the formal `run_start` | Kept by the runs; read script not written |
| E12 | Registration section 3 item 2: frozen root record with acceptance state and basis | Root record file and its SHA in the config | Not written; the entry checks it at `train_entry.py:591` and `entry_samples.py:100-124` [C17][C18] | Before launch | The entry's read binding check | Not written. BLOCKING |
| E13 | Initial weights | None needed: no clause of v1.0 asks to verify the initialisation | The formal flow does not write them; the segment flow does (`train_entry.py:859-864`) [C19] | Before the first step | Nothing | Not needed; recorded so that no later check asks for it |
| E14 | Item 7 and item 11: precision and backend settings equal the nuPlan formal runs | `values` in `run_record.json`; determinism assertion before and after fit | `train_entry.py:447, 856, 877` [C04][C20] | Kept by the run | Reviewer | Kept by the run |
| E15 | Section 2 (item 17 of the phase A acceptance): the schedule's 150 steps are the 150 epochs | Per-step record whose last row of an epoch shows the scheduler after that epoch's step; fixed epochs check | `train_entry.py:471, 836-837` [C21][C22] | Kept by the run | Reviewer | Kept by the run |
| E16 | Item 7 (150 epochs, the last epoch taken) and item 11: terminal state finished at the target epoch | `run_end_record.json` | `train_entry.py:920` [C23] | Kept by the run | Reviewer | Kept by the run |
| E17 | Section 5: registration time | Freeze time in the frozen file's heading; push commit time | Freeze step and push record | At the freeze and push | Push verification by fresh clone | Captured by the push |
| E18 | Items 3-6: cache identity and counts | Cache receipts P4-P9 | Cache build (S3 dispatch) | Before launch | Cache acceptance | P9 pending (WALK W1) |

## Reading record

As listed in the WALK of the same date. The rows above were built by going through every "核", "相同", "等于", "记录", "报" and "不小于" in section 1 of the candidate and in sections 2-6.

```claims
C01 | output | T5\cl992_wayformer_womd_training_package\records\CANDIDATE_V1_0_SECTION1_COMPARE.txt | regex ^EQUAL 26 lines$ | exactly 1
C02 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COMPARE_ENTRY_142.json | regex .equal.: true | exactly 13
C03 | line | T5\cl471_wayformer_training\entry\train_entry.py | 441 | contains "'config_file_sha256': config_sha"
C04 | line | T5\cl471_wayformer_training\entry\train_entry.py | 444 | contains "'env_whitelist': entry_determinism.snapshot_env()"
C05 | line | T5\cl471_wayformer_training\entry\entry_determinism.py | 17 | contains "'PYTHONHASHSEED'"
C06 | line | T5\cl471_wayformer_training\entry\entry_determinism.py | 43 | contains "wrong = {name: environ.get(name) for name, value in required.items() if environ.get(name) != value}"
C07 | line | T5\cl471_wayformer_training\entry\train_entry.py | 404 | contains "events({'kind': 'gpu_bus_checked'"
C08 | line | T5\cl471_wayformer_training\entry\entry_checkpoint.py | 239 | contains "every_n_epochs = 1"
C09 | line | T5\cl471_wayformer_training\entry\train_entry.py | 893 | contains "Every epoch from the start to the end must have its own complete checkpoint."
C10 | line | T5\cl471_wayformer_training\entry\train_entry.py | 774 | contains "row = {'kind': 'run_failed', 'type': type(exc).__name__, 'message': str(exc)[:500]}"
C11 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261208.txt | 8064 | contains "P10 等裁定"
C12 | line | T5\cl471_wayformer_training\entry\train_entry.py | 717 | contains "events({'kind': 'dataset_built', 'manifest_sha256': manifest_sha, 'samples': len(rows)})"
C13 | line | T5\cl471_wayformer_training\entry\train_entry.py | 805 | contains "files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), manifest)"
C14 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 8 | contains "nuPlan 为 705,832 个"
C15 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 9 | contains "每个 epoch 3,801 步（nuPlan 5,515 步）"
C16 | line | T5\cl471_wayformer_training\entry\train_entry.py | 828 | contains "'manifest_sha256': binding['manifest_sha256']})"
C17 | line | T5\cl471_wayformer_training\entry\train_entry.py | 591 | contains "problems = entry_samples.check_read_binding(dataset, values['train_roots'], frozen_roots, sha256_file)"
C18 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 109 | contains "if acceptance.get('state') not in ACCEPTED_ROOT_STATES:"
C19 | line | T5\cl471_wayformer_training\entry\train_entry.py | 860 | contains "initial = os.path.join(run_dir, 'initial_model_state.pt')"
C20 | line | T5\cl471_wayformer_training\entry\train_entry.py | 856 | contains "entry_determinism.assert_mode(rt.torch, values['deterministic'], values['benchmark'])"
C21 | line | T5\cl471_wayformer_training\entry\train_entry.py | 471 | contains "the last row of an epoch shows the lr and scheduler after that epoch's scheduler step"
C22 | line | T5\cl471_wayformer_training\entry\train_entry.py | 836 | contains "if short_flow or max_epochs != entry_config.FIXED_MAX_EPOCHS:"
C23 | line | T5\cl471_wayformer_training\entry\train_entry.py | 920 | contains "files.write_new(os.path.join(run_dir, 'run_end_record.json')"
N01 | nocode | restates a requirement of the registration text, not an assertion about existing code
```
