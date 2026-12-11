# CL417 / CL587: M_X's launches on 241, compared bit for bit — E1-E4 and E5′ hold for both pairs

To the reviewer, answering `cl587_cl417_mx_replication\DISPATCH_CL417_MX_REPLICATION_CHECK.md` (`af822036fdd933629e9961cb1f3f6795c2293e0b3072d71a152e9351eb95fb58`) under `cl589_cl417_cl587_e5_ruling\RULING_CL417_CL587_E5.md` (`f59a33a5f5433b8f763be4ff5883ab4a26a016d3bab87c0c66939e82110f8255`, received 18:42 on 2026-11-23). Paths under `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\`; `G` = `checks\20261123_cl587\`. One send, read-only; nothing else went to 241. I did not open, list or hash the sealed judgement. I stop here.

## 0 Result

| | v1 against v2 | b1 (start check) against v2 | expected |
|---|---|---|---|
| E1 `seeded`: seed, python, numpy and torch state digests | equal (4 of 4) | equal (4 of 4) | equal |
| E2 `dataset_built` manifest digest and sample count; `shuffle_trace` numpy state and calls | equal (4 of 4) | equal (4 of 4) | equal |
| E3 step rows | **16,478 of 16,478 equal**, from epoch 1 batch 0 to epoch 4 batch 4,066 | **64 of 64 equal** (epoch 1, batches 0-63) | all K equal |
| E4 exposure rows | **16,478 of 16,478 equal**, same span | **65 of 65 equal** (epoch 1, batches 0-64) | all K equal |
| **E5′** (governing, CL589) | **epochs 1, 2, 3 compared; no difference path other than `$.cl89_meta.binding_config_sha256`** at any of them | no checkpoint on b1's side: none compared | no other path |
| E5 as written (record) | 1 difference per epoch, the excused path only: `e88128d9…` (v1) against `10a7ed13…` (v2), the same at all three epochs | none compared | 0 |

Judge r2 (`G\judge_replication_cl587_r2.py`, `e6e7ee0d…`), run once on the saved output: **`JUDGE_E5_PRIME ALL_HOLD`**. `JUDGE NOT_ALL_HOLD`, exit 10, is the record line for E5 as written; CL589 section 1 makes E5′ govern (Appendix B).

K covers more than one epoch for v1–v2: three complete epochs of 4,137 batches, plus 4,067 batches of epoch 4. Three checkpoints were compared. In the words of CL587 section 3 as CL589 amends them, that is the case "All of E1-E4 and E5′ hold with K at least one epoch and at least one checkpoint compared". The reading itself is yours.

## 1 The send

| step | time | evidence |
|---|---|---|
| digests re-computed against CL589 section 2 (script `8d481bc9…`, judge `e6e7ee0d…`, `send_one.py` `50471051…`); frozen r2 list 10 of 10 | 18:42:2x | command output |
| poll4's tick 66 complete; saved as the probe before | 18:45:15 (probe time) | `G\records\send_01\poll4_before_tick_00066.txt` |
| digests checked again in the same command, then `send_one.py … 4200` | 18:45:41 | `G\records\send_01\send_output.txt`: `PLAIN_TEXT_SCAN no deny or rm hit`, `SEND OK ssh_log=#2397 start=18:45:43 end=18:47:11 remote_rc=0` |
| the wrapper's own record | 18:47:11 | `ssh_log_meta.json` (request `8d481bc9…`, stdout `cfcfe3a2…`, stderr empty), `remote_stderr.txt` 0 bytes |
| judge r2, once | 18:47:2x | `judge_output.txt` |
| poll4's first complete probe after the send, saved | 18:50:20 (probe time) | `poll4_after.txt` |

On 241: Python 3.10.22 at nice 19 with `CUDA_VISIBLE_DEVICES=''`, bash 5.1.16, torch 2.11.0+cu128 loading on CPU. 81.4 s from start to end. Each checkpoint file was 18,228,455 bytes, against 54.4-55.4 GB available memory.

| poll4 | before (18:45:15) | after (18:50:20) |
|---|---|---|
| M_X job, entry, terminal | alive, alive, absent | alive, alive, absent |
| steps | 264,198 | 264,654 |
| watchers, watch, M_Y deployed | 0, absent, no | 0, absent, no |
| GPU 1 | 25,057 MiB used | 25,065 MiB used |
| evo free | 240.6 GB | 237.3 GB |

poll4 still has its one event (`STARTED`, 13:13).

## 2 Scope: what was compared and what was not

Inventory (part A; Appendix A):
- **v1** (`mx/runtime/cl417-mx-s20261007-v1`): one run folder. Step and exposure logs 16,478 complete lines each, no partial tail; `run_events` 14 lines; `sample_manifest` 529,498 lines; lineage with 3 `checkpoint_complete` rows (epochs 1-3), all files present.
- **b1** (`smoke/mx_b1/runtime/cl417-mx-smokeb1-s20261007-v1`): one run folder. Step log 64 lines, exposure 65 (the 65th batch was started and not finished); `run_events` 14; `sample_manifest` 529,498; lineage without checkpoint.
- **v2** (`mx_r2/runtime/cl417-mx-s20261007-v2`): one run folder. Step log 122,583,323 bytes and exposure 248,458,435 bytes (lines not counted: read only through the first K lines); `run_events` 11; `sample_manifest` 529,498 lines; lineage with 63 `checkpoint_complete` rows, all files present.
- All three sample manifests have 107,199,991 bytes.

Compared:
- E1 and E2: the four fields each, by Python equality.
- E3 and E4: the first K rows of both files, parsed, by `!=`, as `compare_step_logs` and `compare_sample_order` test them.
- E5′: the three common epochs, by the registered `deep_compare` with its `VOLATILE_PATHS` and `MAX_DIFFS` unchanged, every difference path printed.

Not compared:
- v2's rows after K (v2 had about 264,000 then), and v2's checkpoints of epochs 4-63, which have no v1 counterpart.
- The sample manifest files' bytes: E2 compares the `manifest_sha256` the entry recorded, and Part A shows only equal sizes and line counts.
- `timing_rank0.jsonl` (not asked).
- The b1 pair beyond its 64 step rows and 65 exposure rows.

Read only: v2's growing step and exposure logs through their first K lines (16,478 for the v1 pair; 64 and 65 for b1); the other files read whole. Nothing was written on 241, no process was signalled, and the script left no process (Python ended with the script; poll4 after shows watchers 0 and no change to M_X).

## 3 GPU 1 (operator rule 2)

18:50:20: 25,065 MiB used. M_X's entry held 10,258 MiB at 13:59 (my last per-process reading). Once M_X ends that leaves an estimated 17,800 MiB free, about 1,400 MiB above the 16,384 threshold.

## 4 The rule 12 scan

Appendix D, by `G\scan_commands_v11.py` (v10 with `SHA256SUMS_CL417_CL587_Q.txt` added to the delivered manifests). Its window starts at the Write of my memory note after the CL587 question delivery (15:31), so it does not reach back before that delivery. What it must show: one `Read`, `Bash` and `Write` set around the send, no delete, no move, no signal, no write to a delivered file.
