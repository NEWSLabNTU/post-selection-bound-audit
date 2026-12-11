# CL992-S3 acceptance plan r4, supplement A (executor): the CL807 commit rate recorded, not acting, during phase B

Written 2026-12-06 by the executor session 「Wayformer WOMD 建缓存执行」. This file supplements `ACCEPTANCE_PLAN_S3_r4.md` (7facba68…, digest recorded in `records\PLAN_DIGEST_RECORD_r4.txt`), which stays as delivered [C01][C02].

It carries the reviewer's record `REVIEW_CL992_S3_PHASE_B_PREP_04_02.md` (033e4d7f…) [C03]. That record rests on the owner's ruling, recorded in `records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt` (466e9caa…) [C04][C05]:
- during phase B the CL807 commit rate is recorded and does not act;
- disk, memory and MTR, with the gate-overlap exemption, act as before;
- the change goes into r4, with no r5.

The amended copies carry the suffix r4a. There is no new plan revision [C06]. Rows, sections and steps of r4 that this file does not name stand as they are.

Digest order:
- the new scripts' digests go into `records\PRE_RUN_SHA_r4a.txt` before any of them runs;
- this file's digest goes into `records\PLAN_DIGEST_RECORD_r4a.txt` after that, and before the first run of `rehearse_s3_r4a.py` [C07].

## 1 New files (the r4 files stay as delivered)

| r4 file | amended copy | change |
|---|---|---|
| `s3_throttle_r4.py` 6c276580… [C08] | `s3_throttle_r4a.py` | Adds `record_cl807_only` (a copy of the row without its `cl807` object) and `decide_r4a` = `decide(record_cl807_only(apply_exemption(row)))`, plus the CLI flag `decide --r4a`. `decide` and every other function are r4's (case DECIDE-identical). |
| `s3_controller_wf_r4.py` eb06a774… [C09] | `s3_controller_wf_r4a.py` | Imports `s3_throttle_r4a`; `decide_r4a` at its two call sites, the step-6 reading and `--gate-once`; the docstring changes. The throttle row keeps the CL807 object from `cl807_state` / `cl807_row`, unchanged. The HOLD_CL807_BASELINE branches stay in the code and can no longer be reached. |
| `s3_repack_all_r4.sh` 22819ac3… [C10] | `s3_repack_all_r4a.sh` | `s3_controller_wf_r4a.py` in its two controller calls; one header line. |
| `s3checks_r3.py` e7d6adc6… [C11] | `s3checks_r4a.py`, for P12 | `p12` derives each row's action from the row without its `cl807` object, with the 4.2 exemption as in r3. It also fails on a row with no CL807 object carrying an `active` field, and on an active one without the `rate` or `baseline` field. Every other subcommand is r3's. `s3checks_r3.py` stays the P10 check (`s3_read_all_r2.sh` calls it). |
| `make_deploy_142.py` a150add1… [C12] | `make_deploy_142_r4a.py` | The generated script carries no here-document (O2). The tar travels through bash's builtin `printf` into `base64 -d \| tar`, and the digest list through `printf` into `sha256sum -c -`. `TMPDIR` is set to `$W/logs/deploy_tmp` before the extraction. The builder refuses a script containing `<<`. Stand-in options (W, mount, line) exist for the PC rehearsal. |
| `rehearse_s3_r4.py` 023a777b… [C13] | `rehearse_s3_r4a.py` | See section 4. |

## 2 Rows

P12 is amended and RO1 to RO5 are new, one per item of the review's section 2 [C14]. F1, F2, F5, X4 and X5 keep their checks; they now decide what a row records (producing, ended, the current share and its rate), not an action.

| Row | Property | Check | Must-pass | Must-fail (single field) |
|---|---|---|---|---|
| RO1 | the CL807 commit rate never acts: with disk, memory, MTR after 4.2 and the gate scan calling for nothing, the action is CONTINUE (review item 1) | `decide_r4a`; `s3_controller_wf_r4a.py` at step 6 and in `--gate-once` | S1-cl807-fail-rate20, S1-cl807-hold, F1-first-commit, F2-resumed, F2-other-seed, F5-young-slow, RO-go-rate80, RO-go-nobase, RO-ctl-rate80, CTL-hold-cl807 | RO-go-rate80-r4files (exit 7), RO-go-nobase-r4files (exit 8), RO-ctl-rate80-r4files (REDUCE, PAUSED_AT_ZERO): the same stand-ins under the r4 files, which act on the CL807 rate |
| RO2 | the CL807 reading is recorded: every row keeps the CL807 object as r4 builds it; a seed without a baseline file is recorded with baseline null (review item 2) | the row's `cl807` object from `cl807_row`; `s3checks_r4a.py p12` field checks | RO-ctl-rate80 (r4 keys, rate 80, baseline 100); CTL-hold-cl807, RO-go-nobase, S1-cl807-hold (baseline null); the F1, F2, F5 cases | P12-RO-fail-rate-field, P12-RO-fail-baseline-field, P12-RO-fail-no-cl807 |
| RO3 | disk, memory, MTR and the gate hold act as in r4 (review item 3) | unchanged code paths | RO-mtr-rate80 (REDUCE from MTR beside a CL807 rate at 80%), RO-mtr-rate80-cause, EX-70, EX-gate-pause, CTL-hold-gate, CTL-gate-once-hold | EX-30 (no REDUCE in the exempt window), CTL-fail-reduce, CTL-fail-space, CTL-gate-once-fail, CTL-gate-midrun |
| RO4 | the P12 audit uses the same rule (review item 4) | `s3checks_r4a.py p12` | P12-RO-pass-rate80, P12-RO-pass-nobase, P12-audit-pass, P12-EX-pass | P12-RO-fail-reduce, P12-RO-fail-hold; info P12-RO-r3-audit (the r3 audit on the same log) |
| RO5 | min_commits decides no more than whether a rate is recorded (review item 5) | `share_rate`; `cl807.min_commits` in `controller_142.json` | RO-minc, F5-few | – |
| O2 | deploy 2 carries no here-document (review section 5) | `make_deploy_142_r4a.py` | DEPLOY2-form-pass, DEPLOY2-form-text | DEPLOY2-form-rerun |

## 3 Procedure

These bullets replace the r4 bullets named.

- **min_commits** (replaces r4 section 3, first bullet [C15]). `controller_142.json` sets `cl807.min_commits` to 60.
  - Under the ruling, min_commits decides only whether a reading records a rate [C14].
  - 60 is the largest k in r4's candidate set. For every share kind it has the smallest fraction of seed-06 k-commit windows below 0.90 of the kind's pooled pace: 0.1937 to 0.27433, against 0.31521 to 0.3311 at k = 3 [C16][C17][C18][C19]. So a recorded rate is the least noisy the set offers.
  - It meets r4 condition (B) for every kind; the caps are 391 to 718 [C17][C19].
  - At the slowest kind's pooled pace, 978.24 windows per hour [C17], 60 commits span 59 intervals, about 217 s. A share's rate is recorded from about four minutes after its first commit; earlier readings record `commits_in_window` with rate null.
  - The chooser's NO_VALUE [C20] no longer blocks step 6 or step 8.
- **CL807 production baseline** (replaces r4 section 3, third bullet [C21]).
  - No baseline file is written in phase B. `cl807_baseline_dir` stays in `controller_142.json` as r4 names it [C22], with no file in it.
  - Every producing seed is recorded with baseline null, and nothing holds.
  - A ratio can be formed after phase B from a row's rate, its kind, and that kind's seed-06 pooled pace in `records\MIN_COMMITS_r4_2199.txt`. No phase B program forms it.
- **Attempt directory, for F2** (applicability limit). F2 reads a seed's attempt directory from its baseline file or from `cl807.attempts` [C23].
  - With no baseline file, `cl807.attempts` is set when the seed-07 or seed-08 release names its attempt directory before deploy 2.
  - Otherwise `cl807.attempts` is absent. An ended seed then stays recorded as producing, with rate null once its last commit leaves the trailing hour.
  - Nothing acts on either.
- **controller_142.json** (amends the r4 bullet [C22]). As r4, with `cl807.min_commits` 60, no baseline file, and `cl807.attempts` as above. It is built after step 5, because it binds the step-3 MTR baseline and the step-5 copies. Its digest is recorded before deploy 2.
- **Gate scan log.** As r4. After deploy 2, the hand scans use `s3_controller_wf_r4a.py controller_142.json --gate-shards-once`.

## 4 Rehearsal (`rehearse_s3_r4a.py`)

`rehearse_s3_r4a.py` reruns the 78 r4 cases [C24] against the amended files and adds 20 cases, 98 in all. The satisfying outcome of each case is written in its CASES, GATE_MTRB, CTL_CASES and RO_CASES lists before the run; a changed outcome starts with `r4a:`.
- Case outputs go to `records\rehearsal_r4a_out\<case>.txt`, and the summary to `records\REHEARSAL_S3_r4a.txt`.
- Stand-ins are under `rehearsal_r4a\`. Stand-in min_commits is 10.

The cases whose satisfying outcome changes are listed below, before the run. The reason for every one is the reviewer's record 033e4d7f, at the item named.

| Case | r4 outcome | r4a outcome | Reason |
|---|---|---|---|
| S1-cl807-fail-rate20 | rate 80, action REDUCE (must-fail) | rate 80, baseline 100, action CONTINUE (must-pass) | section 2 item 1 |
| S1-cl807-hold | active true, action HOLD_CL807_BASELINE (must-fail) | active true, rate and baseline fields present, baseline null, action CONTINUE (must-pass) | items 1 and 2 |
| F1-first-commit | active true, action HOLD_CL807_BASELINE | active true, baseline null, action CONTINUE | item 1; section 3 names this case |
| F2-resumed | ended false, active true, action REDUCE | ended false, active true, rate 80, action CONTINUE | item 1; section 3 names this case |
| F2-other-seed | active seeds [08], action HOLD_CL807_BASELINE | active seeds [08], baseline null, action CONTINUE | items 1 and 2 |
| F5-young-slow | rate 80, action REDUCE | rate 80, action CONTINUE | item 1 |
| CTL-hold-cl807 | no start while held, HOLD logged; after the baseline file is written, exit 0 with 6 DONE (must-fail then pass) | no baseline file at any time; exit 0, 6 DONE, n_final 2, no HOLD_CL807_BASELINE logged, every row CONTINUE with active true and baseline null (must-pass) | items 1 and 2 |
| DECIDE-identical | `decide` of `s3_throttle_r4.py` equals r3's | `decide` of `s3_throttle_r4a.py` equals r3's | the compared file is the amended copy |

Other notes on the rerun:
- The P10 cases keep their outcomes. They run against `s3checks_r3.py`, the P10 file that deploy 2 sends. The P12 cases run against `s3checks_r4a.py`.
- Some cases keep their outcome but lose their power to fail: F2-ended, F2-ended-ems, F5-young-pace, F5-boundary, CTL-F2-ended and CTL-F5-young. Their "not REDUCE" can no longer fail through the CL807 rule, since r4a never reduces on it. Each still checks the fields it records (ended, active, rate).
- The 20 new cases are the RO_CASES list: RO1 to RO5 above, and the deploy-2 form.
- The three `-r4files` cases run the r4 files on twin stand-ins. Their expected outcome is the action r4 takes, so they show that the check of the case before them fails on code that acts on the CL807 rate.

## 5 Order

These items replace r4 section 4, items 2 and 3 [C25]. Item 1 (steps 3 to 5 under r3, with hand gate scans) stands.

2. Before step 6, deploy 2 goes out through `make_deploy_142_r4a.py`, after the stand-in run of its form (DEPLOY2-form-pass) and the pre-send check of the built script.
   - It sends `s3_throttle_r4a.py`, `s3_controller_wf_r4a.py`, `s3_repack_all_r4a.sh`, `s3checks_r4a.py`, `s3checks_r3.py`, `s3_read_all_wf_r2.py`, `s3_read_all_r2.sh`, `s3_relist.py`, `repack_h5.py`, `verify_repack.py` and `controller_142.json`.
   - The r4 throttle reader, controller and lzf loop are not sent and not run.
3. Steps 6 and 8 run under r4a after `REHEARSAL_S3_r4a.txt` ends in RESULT PASS.
   - Step 6: `s3_controller_wf_r4a.py controller_142.json`.
   - Step 8: `s3_repack_all_r4a.sh`.
   - P12 audit: `s3checks_r4a.py p12 --gate-scans <gate_scans_log> --exempt-s 3600`.
   - P10: under `s3_read_all_r2.sh`.
   - Under supplement 01 the executor starts these steps, and the reviewer checks afterwards [C26].

## 6 Not exercised before phase B

- The deploy-2 run on 142. DEPLOY2-form-pass runs the script's form on the PC under Git bash, with that bash's tar, base64 and sha256sum. Shims stand in for nvidia-smi and free, and W, the mount and the line are stand-ins. 142's bash and coreutils are not the PC's.
- `controller_142.json`. It is built after step 5; the rehearsal deploys a stand-in file of that name.

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 7facba680882b37207afb0f6f5a3375fd71130c3f99f9c6efe64961bebdfd87b
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r4.txt | 0eab033536eea4ecabb90ce510d470396c69db00b0e3961ee9f8c840e03fadfd
C03 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 033e4d7f87a1e5a7683ff2a21c60ba98fc898acb5ec609b0bfe36661560975f3
C04 | sha | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt | 466e9caad2beaa6397148130704163a9660fa984d46e1dce18921ba6c069b0ce
C05 | line | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt | 2 | contains "CL807 的提交速度只记录不动作"
C06 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 52 | contains "a supplement to plan r4 and copies of the scripts that change, under names the executor chooses"
C07 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 53 | contains "the supplement's digest before the first run of the amended rehearsal"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4.py | 6c2765806e338a354c6b41acbe26bf62c99b9712d490af576d4b3632268e4e23
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r4.py | eb06a7744adb7b652dbb59a848e465240e3cdcd4d3103c410c156a658bc27492
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_repack_all_r4.sh | 22819ac321091b8c4f07d5cbf5d16167688792ff36ee5f40b76ed84b1a1986cf
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r3.py | e7d6adc6081791168ebb27780e218e20ee7c55bd51ed068f14530ef9fc627dae
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_deploy_142.py | a150add1ae1f1005922e74de7f9a9175f0f0fd59aca284bf08a3b1c2028b1d9f
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r4.py | 023a777be66099f4db3255c2f71334fd7855f7a7b3b80bfd2db528bb4dbd7084
C14 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 47 | contains "min_commits decides no more than when a rate is recorded"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 40 | contains "The value in `controller_142.json` is chosen by `choose_min_commits_r4.py`"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 58 | contains "k=60 no"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 59 | contains "N1b|R W=978.24/h windows=7424 below=1438 fraction=0.1937 A=False cap=391 B=True"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 6 | contains "fraction=0.31521"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 63 | contains "fraction=0.27433 A=False cap=718 B=True"
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MIN_COMMITS_r4_2199.txt | 4ddb43558159eb314668884a495d8b2ecc0167da810b0b5ae23147f784d4736e
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 42 | contains "The controller holds (HOLD_CL807_BASELINE) from the first committed window of a seed"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 44 | contains "`cl807_baseline_dir` = `/tmp3/thsxw_wf/womd_v1/code/control/cl807_baselines`"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 28 | contains "(from its baseline file, or `cl807.attempts`)"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r4.txt | 81 | contains "cases=78 written=78 satisfied=78 not_satisfied=0 missing=[]"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 50 | contains "Steps 6 and 8 run under r4 only after `REHEARSAL_S3_r4.txt` ends in RESULT PASS"
C26 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 58 | contains "Under supplement 01 the executor starts them and I check afterwards"
```
