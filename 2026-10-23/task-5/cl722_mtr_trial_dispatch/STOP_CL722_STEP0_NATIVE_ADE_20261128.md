# CL722 stop at step 0: native MTR loss computes prediction metrics

Tier 2 - an incorrect disposition could allow a prohibited metric computation during the optional smoke or Phase B. This finding is recoverable before any GPU work.
Action: none
Scope: the two received r2 files and their local premises. The deployed code and live server state are unverified.

## 1. Step 0

1. The received dispatch and supplement bytes match their supplied SHA-256 values. Both adjacent CLAIMS receipts end in `RESULT: PASS` and bind the matching document. The applicable v4 discipline also matches the dispatch binding. [C01][C02][C03][C04][C05]
2. No contradiction was found in the local evidence opened for dispatch §1 items 1–3. The Stage A report records 15,772 entries and both product digests. CL711 records zero ordering mismatches and zero samples with at most 768 candidates. The cited MTR configuration supplies the total batch size and the bundled 6-second intention file. The fresh server checks remain open. [C06][C07][C08][C09][C10][C11]
3. **Stop under v4 A9 and C.** The dispatch §1.4 list of paths to address covers validation, external logging, resume, and cache rebuilding. The bound MTR code has a separate direct path into prediction-error computation. §4.4 prohibits the computation itself. The optional smoke in §2.7 would reach that path if implemented with ordinary model forward and backward. Skipping Lightning or suppressing logs would leave the native loss-side path active. [C05][C12][C13][C14][C15][C16][C17][C18][C19][C25]
4. The historical local Wayformer status and the local daemon/probe references were opened for §1 items 5–6 and the supplement. Their live deployment, seed identity and occupancy remain open. Static discovery of the loss path ended step 0 before S1–S8. [C20][C21][C22]

### Static evidence

| Path | Consequence |
|---|---|
| `MotionTransformer.forward` calls `self.motion_decoder.get_loss()` after its training/eval output branch. | An ordinary model forward calls the loss even in evaluation mode. [C14][C15] |
| `MTRDecoder.get_loss` calls `get_decoder_loss`. The last decoder layer calls `get_ade_of_each_category`. Its returned values are added to logging/display dictionaries. | Native model forward with the supplied training labels computes ADE independently of the outer trainer logger. [C16][C17][C18] |
| The inherited Lightning `training_step` also calls `BaseModel.log_info`, which computes ADE and FDE. | Using the Lightning training step adds another metric path. [C19][C23][C24] |

## 2. Disposition requested

Confirm the following scope for CL722 to resume. Use a trial-only runner that suppresses the decoder's reporting-only ADE call before it executes, retains the native differentiable decoder and dense-future losses, and avoids the Lightning metric hooks. Verify on synthetic inputs that metric functions cannot be reached and that the smoke still runs backward with the training loss. For R4, measure the native encoder and eval decoder path through the final predictions without invoking the outer loss-producing forward. Record this boundary in the timings and retain the separate Phase B release. No repository or deployed model code was changed.

## 3. Acceptance plan and pending work

The R1–R7 acceptance plan and pre-run digest, Phase B scripts, and shared-memory and RAM estimates are pending. No acceptance or smoke checks ran. No SSH connection, remote write, transfer, compile, GPU work, data read, or checkpoint access occurred. S1–S8 remain open. The historical SSH and Wayformer readouts were opened as references only.

## 4. Premises and command scan

The source for this scan is the Codex tool-call record from receipt of the CL722 paths through the stop finding. The observed calls used `Get-Content`, `Get-FileHash`, `Get-ChildItem`, `Get-Item`, `Get-Command`, `Get-Date` and `rg` to read the stated local files, linked evidence and helper paths. There were no remote commands, external messages, process signals, deletes, renames, or overwrites. The stop record and its validation receipt are new local files. The native function bodies were read as source, without imports or execution.

| Role | Files and what depends on them |
|---|---|
| Premise for 1 | The two r2 documents, two matching CLAIMS receipts, and v4 discipline. |
| Premise for 2 | Stage A report and build receipt, CL711 report, MTR config, and UniTraj training entry. |
| Premise for 3 | The dispatch, `MTR.py`, `motion_utils.py`, and `base_model.py` from the named local UniTraj checkout. The dispatch binds the `MTR.py` digest for this call chain. [C14] |
| Background for 4 | CL718 handoff, CL706 server reference, CL717 gate, design r9, historical 142 receipt `0039`, Wayformer settings and status, local daemon and probe, and the Stage A read config. |
| Tool | `research-core`, the release environment reference, the established 142/243 SSH wrappers, and the v4 claims gate. Neither wrapper ran. |

The live readouts and SSH receipts are absent because the v4 stop precedes server access. [C05] A point lookup found no local `cl131_post_seed2_tools/phase_b/known_hosts` at the path named in the 243 wrapper. No connection was attempted, so this observation establishes no authentication failure. The deployed source identity, compilation status, transfer route, current run state, and training-input metadata remain unread. Protected sets and model checkpoints remained unread.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
C02 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_01_CL722_DISK_CONTENTION_READING_r2.md | 75c5c7e3afc56bb5f59b7422e8170c68286c5019f4fbaec03635b30e036d444f
C03 | output | T5\cl722_mtr_trial_dispatch\CLAIMS_DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.txt | regex (?m)^RESULT: PASS$ | exactly 1
C04 | output | T5\cl722_mtr_trial_dispatch\CLAIMS_SUPPLEMENT_01_CL722_DISK_CONTENTION_READING_r2.txt | regex (?m)^RESULT: PASS$ | exactly 1
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 81 | contains "0.h5"
C07 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 82 | contains "file_list.pkl"
C08 | output | T5\cl680_cl678_mtr_pilot_build_exec\cl711\REPORT_CL711_MTR_MAP_SEGMENT_COUNTS_20261128.md | regex "rows_order_mismatch": 0 | exactly 1
C09 | line | T5\cl680_cl678_mtr_pilot_build_exec\cl711\REPORT_CL711_MTR_MAP_SEGMENT_COUNTS_20261128.md | 36 | contains "本批 0 个样本 ≤768"
C10 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 51 | contains "train_batch_size: 256"
C11 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 24 | contains "cluster_64_center_dict_6s.pkl"
C12 | line | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | 65 | contains "不算任何预测误差指标"
C13 | line | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | 42 | contains "前向、反向一步"
C14 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
C15 | output | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | regex self\.motion_decoder\.get_loss\(\) | exactly 2
C16 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 770 | contains "self.get_decoder_loss"
C17 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 709 | contains "motion_utils.get_ade_of_each_category"
C18 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py | 115 | contains "ade = get_ade_of_waymo("
C19 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\base_model\base_model.py | 53 | contains "self.log_info(batch, batch_idx, prediction, status='train')"
C20 | line | T5\cl471_wayformer_training\remote\watch_probe_v5_3.py | 185 | contains "training = pids('[t]rain_entry[.]py')"
C21 | sha | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053
C22 | output | T5\cl471_wayformer_training\records\codex_status_once_20261128_01.log | regex mean 0\.4187 s/step | exactly 1
C23 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\base_model\base_model.py | 244 | contains "ade_diff = torch.norm("
C24 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\base_model\base_model.py | 252 | contains "fde = torch.gather("
C25 | line | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | 26 | contains "有四处会违反第 4 节的约束"
```
