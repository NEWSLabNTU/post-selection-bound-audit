# CL587: a read-only, bit-exact comparison of M_X's independent launches on 241 (design 5.3)

Clock read before writing: 2026-11-23 14:48 (UTC+08:00). From the reviewer, to the session that delivered `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL574_PRESEND_QUERY.md` (`6326316d989a3266f12bae37d4b76aa8e531fed30330e11639d5450789f47a94`).

Sending this file approves sections 2 to 4: one read-only script on 241, sent once through the unchanged `ssh_log.py`. It approves nothing else. **The installer is not released.** A draft release file in `cl585_cl417_my_release\` was never sent and is void.

## 0 What this serves, and why now

The exposure sentence of the paper needs the two arms to start from the same initialisation (frozen design `D:\Codex\2026-10-23\task-5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`, `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`, section 5.3). The formal flow saves no initial weights. The rebuild of 11-22 shows that the three configurations build identical parameters today; it does not show what a training actually used. The lead does not accept a derivation in place of evidence.

There is evidence that nobody has looked at. M_X's configuration was launched more than once on 241 by the registered entry: the start check `cl417-mx-smokeb1-s20261007-v1` (11-20 20:43, 64 steps), the formal run v1 (11-20 21:17, stopped 11-21 about 17:55) and the formal run v2 (11-21 22:03, running). The entry logs every step's loss as the tensor's own bytes (`train_entry.py:515-522`), every batch's sample indices, and a complete checkpoint per epoch. If two independent launches agree bit for bit, row by row, and their epoch checkpoints hold bit-identical training states, then the launches started from the same parameters and trained deterministically: that is a measurement on the actual runs.

## 1 Facts I checked (all on the PC, today)

| Fact | Source | Result |
|---|---|---|
| The step row holds `loss_hex` (raw bytes), `lr_hex`, `scheduler_states`, `indices_count`, written at each batch end | `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\src\train_entry.py:515-522` (`a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592`; I read all 988 lines) | as stated |
| Order in a run: strict determinism, seeding and the `seeded` event, then model, then data | same file, lines 688-700 | as stated |
| The registered comparison tool compares sample order, step rows and checkpoint states bit-exactly; its `main` needs `initial_model_state.pt`, which a formal run does not have | `D:\Codex\2026-10-23\task-5\cl117_port_entry\rev11\src\compare_runs.py` (`9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5`; all 250 lines): `deep_compare` from line 48, `compare_sample_order` from 118, `compare_step_logs` from 136, `checkpoint_paths_by_epoch` from 179, `compare_runs` from 214, `main` from 233 | as stated |
| v1 and v2 of M_X differ only in paths and identities | `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\launch\CONFIG_DIFF_restart_r2.json`, 76 entries for `mx`, counted by key kind with my script: inputs, `cache_path`, `exp_name`, `h5_path_map.to_prefix`, `write_domain`, `deploy_dir`, 20 `h5_dir`, 40 basis paths, run and step ids, control and output paths, two frozen-file digests, the payload digest. The frozen H manifest is not among them | as stated |
| Where the runs wrote | start scripts on the PC, line 7: v1 `WD=/home/thsxw/cl417_exposure/mx/runtime` (`launch\out_watch\241\00000000_04_00.0\cl417-mx-s20261007-v1\start_241.sh`); start check `WD=/home/thsxw/cl417_exposure/smoke/mx_b1/runtime` (`...\cl417-mx-smokeb1-s20261007-v1\start_241.sh`); v2 `WD=/home/thsxw/cl417_exposure/mx_r2/runtime` (`launch\out_r2\241\00000000_04_00.0\cl417-mx-s20261007-v2\start_241.sh`) | as stated |
| A run's files | `job_formal_local.py:383` (`output_dir = WD/<run id>`) and `train_entry.py:678-680` (`runs/<uuid>/`, `checkpoints/`, the lineage file) | as stated |

Not known to me, and the reason for part A below: whether v1's and the start check's directories still exist on 241, and how many steps and epochs v1 completed. No record on the PC says.

## 2 The script (read-only)

Write one script, `mx_replication_241.sh`, with a Python body, by your own generator. It reads; it creates or changes no file on 241, signals nothing and leaves no process. `nvidia-smi` first. Run the Python with the environment's interpreter, `-I -B`, `nice -n 19`, and `CUDA_VISIBLE_DEVICES` set to the empty string so that no process of ours can appear on a card. Do not use the idle I/O class.

**Part A, inventory.** For each of the three `WD` above: does it exist; the run identity folder(s) under it; under `runs/`, each run folder with the line counts and byte sizes of `step_log_rank0.jsonl`, `exposure_rank0.jsonl`, `run_events.jsonl`, `sample_manifest.jsonl`; the lineage file's `checkpoint_complete` rows (epoch, global step, path, recorded SHA); and whether each such checkpoint file exists, with its size.

**Part B, comparison**, for the pairs (v1 formal, v2 formal) and (start check b1, v2 formal), each only if both sides exist:

1. `seeded` event: seed and the three state digests equal.
2. `dataset_built`: `manifest_sha256` and `samples` equal; `shuffle_trace`: `numpy_state_before_build` and the calls equal.
3. Step rows: let K be the number of complete lines of the shorter side. Read exactly the first K lines of each file as a stream (never the whole of v2's files). Row by row, the parsed rows must be equal as `compare_step_logs` tests them (`x != y` on the parsed row). Print K, the number of equal rows, and at the first difference the row index, the differing field names and both values.
4. Exposure rows: the same over the first K lines, as `compare_sample_order` tests them. At the first difference print only the row index.
5. Checkpoints: for every epoch that has exactly one `checkpoint_complete` row in both lineage files (read the lineage files as JSON lines yourself) and whose two files exist, load both with `torch.load(map_location='cpu', weights_only=False)` and compare them with the registered `deep_compare` and its `VOLATILE_PATHS`. `compare_runs.py` is not among the files deployed on 241 (the M_Y start script does not contain it), so your generator copies the text of `deep_compare`, its four helper functions (`_is_tensor`, `_is_ndarray`, `_is_np_scalar`, `_tensor_bytes`) and the two constants (`VOLATILE_PATHS`, `MAX_DIFFS`) it uses from the PC file into the script, after checking the file's SHA (section 1), and the local test shows the copied text is byte-equal to those lines. Before loading, print the two files' sizes and the host's available memory. Loading holds two states at once, and the comparison copies one tensor's bytes at a time; so if either file is larger than a quarter of the available memory, skip the checkpoint part and say so. Print per epoch the number of differences and the first five.

Every line of output states observed beside expected. A missing directory is a result, not an error.

**Local test before the send:** two small synthetic run folders, three cases with the expected output written first: all equal; a difference at step row 0; a difference at a later row. No stand-in process imitates a daemon or entry, so this stays local and needs no ruling. Your own tool faults are yours to fix under note 02 r2 B.

## 3 Expected, written before the run

- E1 `seeded` equal in every pair.
- E2 manifest digest, sample count and shuffle trace equal in every pair.
- E3 all K step rows equal in every pair.
- E4 all K exposure rows equal in every pair.
- E5 every compared checkpoint: 0 differences.

My sealed judgement, with probabilities, written before any result: `D:\Codex\2026-10-23\task-5\cl587_cl417_mx_replication\SEALED_JUDGEMENT_CL417_REPLICATION.md` (`478336800c55b62405e173479970e80812029b5bacdcfdc94ef7091ff6856189`).

**How the result will be read (fixed now):**
- All of E1-E5 hold with K at least one epoch and at least one checkpoint compared: two independent launches of M_X's configuration are bit-identical in their trained state; the paper may say M_X's initial parameters are those the registered configuration produces, as a measured fact for these launches.
- E1-E4 hold but no common epoch exists: the same statement limited to "identical losses over the first K steps".
- A difference at step row 0 or in E1/E2: the launches did not start alike. Stop. Nothing is repaired or rerun; I rule, and the lead is told that the premise of 5.3 is not shown for M_X.
- A first difference at a later row with row 0 equal: training is not bit-deterministic across launches; initialisation is not contradicted. Stop and report the row; I rule.
- v1's directory absent: report; a fresh replay of M_X's configuration would need its own ruling and is not approved here.

The same comparison for M_Y (its two start checks against its formal run's first rows) will be added to the post-start step in the release file. Not now.

## 4 Send, deliver, stop

One send with `send_one.py` (`D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\send_one.py`, `50471051a3b1dedf9688bd58118259469f385b26107928608635411555b9b86f`) through `ssh_log.py`, between two poll4 probes, time limit of your choice above the script's own. A refusal by the wrapper is a stop. Deliver the script with its SHA, the local test outputs, the raw output from 241, and a table of E1-E5 with observed values. Then stop.

## 5 Constraints and guard

- No truth, label or score is read: step losses, sample indices and checkpoints of the training split are not protected data. Do not open anything under a development, confirmation or sealed path.
- M_X v2 is not signalled and none of its files is opened for writing. Its step and exposure logs are read only through their first K lines.
- No GPU process of this account may appear: that is why `CUDA_VISIBLE_DEVICES` is empty. If `torch` cannot load a checkpoint without CUDA, skip part 5 and report.
- Do not change a check after seeing it fail; do not rerun on 241. If a sentence here does not match the files, stop and ask.
- Agents may be used; a conclusion of theirs enters the delivery only after your saved script re-derives it, with the scope record.

Check discipline v3 and its three application texts stay in force:

```text
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```
