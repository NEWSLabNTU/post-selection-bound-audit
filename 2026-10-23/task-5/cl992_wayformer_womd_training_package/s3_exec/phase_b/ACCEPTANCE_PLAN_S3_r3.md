# CL992-S3 acceptance plan, revision r3 (executor): supplement 02 (CL807 CPU gates, MTR baseline) and the owner's folder-name ruling

Written 2026-12-06 by the executor session 「Wayformer WOMD 建缓存执行」. It revises `ACCEPTANCE_PLAN_S3_r2.md` (656a5c7c…, digest recorded 19:02:33 in `records\PLAN_DIGEST_RECORD_r2.txt`), which stays as delivered, for `SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md` (3b9f17f6…) and the owner's message of 2026-12-06 recorded word for word in `records\OWNER_MESSAGE_2026-12-06_FOLDER_RULE.txt`. Rows, sections and steps of r2 that this file does not name stand as r2 has them. This plan's digest is recorded in `records\PLAN_DIGEST_RECORD_r3.txt` before the first run of any r3 check or producer. The first runs after that record are: `check_r3_142_mono.py --selftest` and `make_r3_check_142.py` on the PC; the read-only 142 run of the builder's output (it writes nothing on 142); and `rehearse_s3_r3.py` on the PC.

Script digests: `records\PRE_RUN_SHA_r3.txt` (taken 19:52:36) lists `s3_throttle_r3.py` 9f7f515c…, `s3_controller_wf_r3.py` a9b2dd0e…, `s3_repack_all_r3.sh` 24555890… and `rehearse_s3_r3.py` e94b7c4c…, none of which has run. Two files were written after that record and have not run either: `make_r3_check_142.py` e544c5e1c1d2bf78385cee2c15871ca1dd59fe2a310ccc1b1cc2b341f6dbdcf5 and `check_r3_142_mono.py` b6932147c5ebca86003e9fc654c63a50ae1e9585507e9b7b720b0ca168221df9 (both taken 20:00:13); the plan digest record repeats both digests. `b1_142_gate_probe.sh` (02761ab6…) ran once, read-only, on 142 (#2181).

## 1 What changes against r2

| Item | r2 | r3 |
|---|---|---|
| throttle reader | `s3_throttle.py` d5f23585… | `s3_throttle_r3.py`, a copy. New: `gate` (supplement 02 section 1), which lists the python processes that have the operation `cpu-shard` in their argv, read from `/proc/<pid>/cmdline`. New: `mtr-clean-hour` (section 2). Changed: the default CL807 seed-folder pattern is `^production_s2026100[78]_r\d+$`. The r2 pattern `(s0?7\|20261007\|s0?8\|20261008)` also matched the seed-07/08 gate, shard-test and prep roots, so the controller would have held from the gate onward; case S1-pattern-r2-defect shows this. Changed: `folder_case` defaults to `sensitive` (owner). `mtr`, `cl807-s06` and `decide` are unchanged. |
| step-6 controller | `s3_controller_wf.py` 5d37080f… | `s3_controller_wf_r3.py`, changed as follows. A gate scan right before every start, and no start while a shard runs. HOLD_CL807_GATE and CL807_GATE_CLEAR entries in `start_checks.jsonl`, and `cl807_gate` and `gate_hold` fields in each `throttle.jsonl` row. `--gate-once` exits 8 on a hold (a shard running, or HOLD_CL807_BASELINE) and 7 on any other result that is not CONTINUE. New `--gate-shards-once` exits 8 while a shard runs. |
| P9 producer | `s3_repack_all.sh` 3b76aa85… | `s3_repack_all_r3.sh`, changed as follows. A gate scan before each root, waiting 600 s while a shard runs. A hold from the 1800 s reading waits 1800 s and reads again. Repack, relist, P9 and `verify_repack.py` are unchanged. |
| deploy manifest (section 4, step 3) | r2 names | The three r3 files replace `s3_throttle.py`, `s3_controller_wf.py` and `s3_repack_all.sh`; the controller imports `s3_throttle_r3` by name. `controller_142.json` sets `cl807.seed_pattern` to `^production_s2026100[78]_r\d+$`, `cl807.folder_case` to `sensitive`, and `cl807_gate` to `{"proc": "/proc", "markers": [<marker>]}`, with the marker confirmed as section 3 says. `make_deploy_142.py` is unchanged. |
| rehearsal | `rehearse_s3_r2.py`, 39 cases | `rehearse_s3_r3.py`, 43 cases. It reruns, against the r3 copies, every r2 case that runs the throttle or the controller, and adds the r3 cases. The S6, P5, P6, P9-relist, P10 and DEPLOY cases run scripts r3 does not change, so their r2 results (`REHEARSAL_S3_r2.txt`) stand. |
| first r3 run on 142 | – | `make_r3_check_142.py` builds a read-only script that runs `gate`, `mtr` (PID 632320, `--cmd-contains MTR_NUPLAN_S20261006_NAS_A0002.json`, `--expect-ino 83100216`) and `mtr-clean-hour` (no busy interval) from memory under venv310. `check_r3_142_mono.py` reads its stdout (row G4). |

## 2 Rows (P12 replaced; G1 to G4 new; the P9 producer as in section 1)

A must-pass case is satisfied by exit 0 or the stated outcome; a must-fail case by the stated exit, stop reason, action or verdict. Case outputs go to `records\rehearsal_r3_out\<case>.txt`, and the summary to `records\REHEARSAL_S3_r3.txt`. The satisfying outcome of each case is written in `rehearse_s3_r3.py` lines 30 to 73 before the run.

| Row | Property | Check (r3) | Compared against, and where it comes from | Must-pass | Must-fail (single field) | Status |
|---|---|---|---|---|---|---|
| P12 | resource rules (with S1 and supplement 02) | readers `s3_throttle_r3.py mtr`, `cl807` (production pattern; name rule case-sensitive), `cl807-s06`; actions by `decide` (unchanged); step 6 under `s3_controller_wf_r3.py`; step 8 under `s3_repack_all_r3.sh`; audit `p12` over `throttle.jsonl` | r2 lines and objects; the owner's ruling of 2026-12-06 on names (only lower-case `_s`; CL807 `*_R` and `*_S` share folders are entered, and for those only names and modification times are read) | S1-mtr-pass, S1-cl807-pass, S1-s06-baseline, S1-name-rule-r3 (N2_a1_S entered with 5 windows), S1-pattern-gate-roots, CTL-pass, CTL-recover, CTL-gate-roots, CTL-gate-once-pass, P12-audit-pass | S1-mtr-fail-supply20, S1-cl807-fail-rate20, S1-mtr-nobase, S1-cl807-hold, S1-name-rule-r3 (N3_a0_s hidden, the truth pair not counted), CTL-fail-reduce, CTL-fail-space, CTL-fail-nobase, CTL-hold-cl807, CTL-gate-once-fail, P12-audit-fail-action; info: S1-mtr-lapse, S1-cl807-absent, S1-pattern-r2-defect | to be rehearsed |
| G1 | no new step or root while a CL807 CPU-gate shard of seed 07 or 08 runs on 142; running roots finish (supplement 02 section 1 item 1) | `gate` reader; the controller's scan before each start; `--gate-shards-once` before each lzf root; by hand, `s3_throttle_r3.py gate` right before steps 3, 4, 5 and 7, before P10, and at the start of each step-3 send script, which writes nothing while a shard runs | a python process with the token `<marker>` as an argv element, or as `…=<marker>`. The marker is the dispatch's operation name `cpu-shard` (CL807 dispatch line 54), confirmed as in section 3 | GATE-none, GATE-grep (grep, awk and `bash -c` lines that name the marker are not shards), CTL-gate-shards-pass | GATE-shard, GATE-shard-opt, CTL-hold-gate, CTL-gate-midrun (the two running roots finish during the hold), CTL-gate-once-hold (exit 8), CTL-gate-shards-fail (exit 8) | to be rehearsed; first run on the real `/proc` in the 142 check |
| G2 | a CL807 gate that fell back to one process is not waited for (section 1 item 3) | `gate` reader | operation `cpu`, not `cpu-shard` | GATE-single (running false) | – (GATE-shard is the shard case) | to be rehearsed; GO states that a single-process gate ran |
| G3 | MTR baseline = the latest complete hour before step 3 with no gate shard running. If no complete hour lies after the end of the seed-07 gate, B0 from the CL807 07 launch receipt (section 2) | `mtr-clean-hour --timing <bound file> --expect-ino 83100216 --busy <start>/<end> … --s07-gate-end <t>` on 142 just before step 3, with times on the server wall clock taken from the CL807 launch and merge receipts | the measure of acceptance S1 (`mtr_window`, intervals that cross an epoch left out), unchanged | MTRB-after, MTRB-two, MTRB-iso | MTRB-b0 (use_b0 true), MTRB-running (exit 3, GATE_RUNNING), MTRB-naive (a time without offset: exit not 0) | to be rehearsed; first real run in the 142 check, with no busy interval |
| G4 (not listed) | `end_s` follows 142's monotonic clock, so `wall_minus_mono` maps receipt times onto `end_s`. Loss prevented: a baseline hour shifted onto a gate shard | `check_r3_142_mono.py` on the 142 check's stdout: d = the `mtr` run's last `end_s` + `wall_minus_mono` − the timing file's mtime, from the same `mtr` run | \|d\| ≤ 10 s (one-second stamps; the reader stats the file before reading its rows) | `--selftest` pass case (MONO_OK) | `--selftest` fail case (`end_s` on the wall clock: MONO_FAIL); digest case (a LOADED digest other than 9f7f515c…: loaded_ok false) | selftest on the PC, then the 142 check |

## 3 Throttle procedure (replaces r2 section 3 where named)

- **Gate hold (G1).** While a CL807 CPU-gate shard of seed 07 or 08 runs, phase B starts no new step or root, and running roots finish. During the hold the 1800 s readings and `decide` go on as before; supplement 02 section 2 keeps the rule unchanged. So a breach window during a gate can cost a writer process for good, because r2 never puts a process back. Record 03 asks the reviewer about this. Until the reviewer answers, the rule stays as written.
- **Marker (G1).** Before the deploy, the marker in `controller_142.json` is confirmed from the CL807 seed-07 gate code delivered under `T5\cl807_wayformer_noise_production`, or from the CL807 launch receipt under `/tmp3/thsxw_wf/cl807/s07_gates_r1`, whichever exists first. If neither exists at GO, the deploy uses `cpu-shard` and GO says so. When a gate starts, the first reading compares `gate`'s PIDs with the receipt's shard list. If `gate` misses a listed shard that is running, that is a stop. The executor sends SIGTERM to the controller's own PID only, so writer children finish and X3 recovery (CTL-recover) applies on restart. The executor then reports. A corrected configuration goes under a new file name, with a plan revision.
- **Single-process gate (G2).** Phase B does not wait for it. The MTR baseline is then the latest complete hour before step 3, as acceptance S1 has it, and GO states that one single-process CL807 CPU gate was running.
- **MTR baseline (G3, replaces the r2 MTR-baseline bullet).**
  - Just before step 3, read the CL807 launch and merge receipts of seeds 07 and 08 at the gate-root top level. Inside `*_R` and `*_S` share folders, only names and modification times are read.
  - Run `mtr-clean-hour`:
    - `--busy`: one `start/end` per shard, with `running` for a shard that has no end.
    - `--s07-gate-end`: the end of the last seed-07 shard.
  - Outcomes:
    - **GATE_RUNNING:** wait, as G1 holds anyway.
    - **OK with use_b0 false:** the baseline is that hour's `median_interval_s`.
    - **OK with use_b0 true, or NO_CLEAN_HOUR after a seed-07 gate:** the baseline is B0 as the CL807 07 launch receipt records it, with my own value for the receipt's hour written beside it.
    - **NO_CLEAN_HOUR with no gate:** stop and report.
  - The baseline goes to `code/baselines.json` on 142 and to `records\MTR_BASELINE_STEP3.txt`.
  - The baseline is used only after G4 has passed in the 142 check, or after the MTR rule has lapsed.
- **GO supplement (supplement 02 section 4).** GO_PHASE_B.md is written before the first write (the deploy). The section-4 items exist only just before step 3, so GO names a go supplement under a new file name, `s3_exec\phase_a\GO_PHASE_B_STEP3_BASELINE.md`. Step 3 starts only after that file has passed the gate. It carries:
  - the baseline hour and its value;
  - each shard's server-clock start and end, or a statement that none ran before step 3;
  - the CL807 segment that ran on the MIG during the baseline hour, from the CL807 receipts (names and modification times);
  - the six complete hours before the baseline hour (`prior_hours`);
  - `wall_minus_mono` and the G4 verdict.
- **CL807 production baseline (supplement 02 section 3, replaces the r2 CL807 bullet).**
  - The controller holds (HOLD_CL807_BASELINE) while a `production_s2026100[78]_r<n>` folder exists without `control/cl807_baseline.json`.
  - The executor reads the seed-07 candidate delivery. The first choice, seed 06's pace (`cl807-s06`), applies when the entry differs from a0df1c7c only in the seed check, the source root and the training-control binding, and the share worker is AST-identical to seed 06's. Otherwise the acceptance's fallback applies.
  - The CL807 dispatch also allows a change at line 19, the `record_only` check, which supplement 02 section 3 does not list. If line 19 is the only further difference, I choose no baseline and the hold stays. Record 03 asks the reviewer now.

## 4 Order of phase B after 241 is reachable again (replaces r2 section 4 where named)

1. As in r2 (E files).
2. As in r2 (df/free; GO_PHASE_B.md). GO also names this plan's digest and the r3 rehearsal and 142-check outputs, and states the marker source.
3. The deploy with the r3 manifest of section 1, then step 2 on 241, as in r2.
4. Gate scan; MTR baseline by G3; the go supplement through the gate; then step 3 relay and P4 per shard, with a gate scan at the start of each send; X2.
5. As in r2, with a gate scan by hand before steps 4, 5 and 7 and before P10. P10 still waits for the ruling on prep record 01 section 2.

## 5 Not exercised before phase B

- The wait branches of `s3_repack_all_r3.sh` (`sleep 600` and `sleep 1800`) do not run on the PC. Its exit-code handling is covered through the controller cases CTL-gate-once-* and CTL-gate-shards-*, and the script first runs at step 8 on 142, as the r2 producer did.
- The `gate` reader on the real `/proc` while a real shard runs. The 142 check can show only "no shard" (#2181 found none at 19:44). The first real positive comes with the CL807 gate, under the marker bullet of section 3.
- `mtr-clean-hour` with real busy intervals. The receipt format is not known before the CL807 gate writes it.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15; this plan names only the general 241 wrapper ssh_log.py.

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 656a5c7c0bb8da1252f8a298618d5e5f9adca902cee2ed7eaf420bc9e4b41068
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_FOLDER_RULE.txt | 2 | contains "控制器的 folder_case 改为 sensitive"
C04 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 54 | contains "two operations, `cpu-shard` and `cpu-merge`"
C05 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 85 | contains "the `record_only` check (line 19"
C06 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 30 | contains "in the seed checks, the source root and the training-control binding"
```
