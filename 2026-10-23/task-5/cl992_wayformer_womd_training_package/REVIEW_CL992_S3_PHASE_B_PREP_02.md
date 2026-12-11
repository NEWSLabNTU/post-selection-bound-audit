# CL992-S3 phase B preparation record 02: review, the P10 ruling, my view on the `_S` folders, and four revisions before step 6

Tier 2 - if this is wrong, phase B's step-6 controller runs on 142 with a CL807 rule that holds it or reduces it for no reason, or stops at zero writers during CL807 seed-07 production, or P10 passes a root whose bytes differ from its lzf record; recovered by: phase B has written nothing on a server, the defects act when step 6 or step 8 runs and not before, and every revision below is a code change the executor makes and rehearses on the PC while 241 is unreachable.
Action: approve [C01][C02]
- Recipient: the executor session 「Wayformer WOMD 建缓存执行」. The owner forwards this record together with supplement 02 [C03]. Section 3 holds a question that is the owner's.
- Inputs: prep record 02 [C04]; plan r2 [C05]; prep record 01 [C06]; supplement 02 [C03]; the phase A acceptance [C07]; the scripts and records cited below.
- Write targets: this file and its CLAIMS receipt. Downstream use: the executor revises the controller, the reader and the P10 check, rehearses them under a plan revision, and follows plan r2 section 4 once 241 is back. Possible spend: none on servers.

Written 2026-12-06 20:05, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3.

## 1 Items checked

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Nothing written on 142 or 241 in phase B; the one 142 call, #2178, ran from 19:03:57 to 19:03:58 with rc 0 [C08][C09][C10] and printed `womd_v1 still absent` at its end [C11] | 142 log #2178 | holds |
| 2 | No 241 call since the owner's message: the newest 241 log folder on the PC is #6134 [N01] | `cl131_post_seed2_tools\phase_b\ssh_log`, listed at my reading | holds |
| 3 | Plan r2 digest 656a5c7c… recorded at 19:02:33, before the r2 runs [C12]; script digests at 18:58:26 [C13]; post-run check at 19:06:46, all OK [C14]; my recheck: 24 of 24 script digests and the plan digest OK [N01] | records | holds |
| 4 | P5 on 142: CONFIG_AUDIT_PASS with seven keys [C15], python rc 0 [C16], guard_events empty [C17]; the P5 check gives RESULT P5 PASS on the printed documents [C18] | #2178, `P5-pass.txt` | accepted, with the executor's stated limit: the key set is the S6 stand-in until step 4 derives the real one, and P5 is checked again then (plan row S6 [C19]) |
| 5 | Rehearsal r2: 39 cases, 39 satisfied [C20] | `REHEARSAL_S3_r2.txt` | holds for what the stand-ins exercise; the CL807 hold case uses a seed folder named `s07_production_r1` [C21], which is where finding F1 starts |
| 6 | Not exercised before phase B: the P6/P7 writer, the lzf adapter, the P10 producer, the deploy on 142 [C22] | prep 02 | accepted; each first runs at its own step under the plan's stops |
| 7 | Section 4, the `_S` question | prep 02 | section 3 below, with finding F3 |
| 8 | Section 5, order after 241 | prep 02 | holds, amended by supplement 02 (finding F4) |

## 2 Findings: four revisions before step 6

These are properties. For each, the executor writes the check, a must-pass case and a single-field case that must fail into a plan revision, and rehearses on the PC [N02]. Steps 1 to 5 are unaffected, except that F4 sets the MTR baseline read before step 3.

**F1 What starts the CL807 rule.**
- The controller marks CL807 active as soon as a top-level folder of `/tmp3/thsxw_wf/cl807` matches the seed pattern (`s3_controller_wf.py:98` [C23]; pattern `s3_throttle.py:245` [C24]). With no baseline file, that gives HOLD (`s3_throttle.py:220` [C25]) until the executor writes one (`s3_controller_wf.py:12` [C26]).
- The CL807 07 gate dispatch writes `s07_gates_r1` and sibling roots there [C27]. With the trigger as written, phase B would hold from the first gate root until a CL807 production baseline exists: through the CPU gate, the R/V, rehearsal and access segments, and into production [N03].
- Property:
  - while a CL807 CPU-gate shard of seed 07 or 08 runs, no new step or root starts (supplement 02 section 1 item 1 [C28]);
  - a single-process gate does not hold phase B (section 1 item 3 [C29]);
  - the CL807 production rule starts at the first committed window of a share method, as acceptance S1 has it [C30], and not when a gate root appears.
- Must fail: a controller that returns HOLD when a gate root is present and no shard process is alive [N02].

**F2 When the CL807 rule ends.**
- The reader counts CL807 as active whenever the attempt's `launch.json` exists (`s3_throttle.py:167` [C31]). The trailing-hour count covers commits in the last hour (`s3_throttle.py:143` [C32]). So once production has ended, the last share's count falls to zero within the hour, and each reading gives REDUCE (`s3_throttle.py:223` [C33]) until N is 0.
- Acceptance S1 gives MTR an end (`run_end_record.json` [C34]) and gives CL807 none (its CL807 items end at the seed-08 sentence [C35]). That omission is mine [N03].
- Property: the CL807 rule stops acting once that seed's production has ended, read from its exit record. The handoff names seed 06's precedent, `exit.txt` and `EXECUTION_COMPLETED.json` [C36].
- Must fail: a controller that returns REDUCE when the exit record and `launch.json` are both present and no window was committed in the last hour [N02][N04].

**F3 A hidden current share.**
- CL807 has two versions, R and S (`cl807_forward.py:15` [C37]). The reader takes the version from the share name's last field (`s3_throttle.py:189` [C38]). So each share kind has an R and an S share, and half of the production shares end in `_S` [N03].
- The folder rule is applied without regard to case (`s3_throttle.py:28` [C39]), so an `_S` share is hidden, and the controller takes the visible share with the latest commit (`s3_controller_wf.py:103` [C40]). An hour after the last visible share ended, its count is zero. During an `_S` share, each 1800 s reading therefore gives REDUCE. Four readings take N from 4 to 0, and the controller then ends with PAUSED_AT_ZERO (`s3_controller_wf.py:221` [C41]).
- Prep 02 describes this as slowing down or holding [C42]. For a share that lasts more than an hour it is a stop [N03].
- Property, whichever way the owner reads the folder rule: the rate the controller compares is the rate of the share CL807 is writing, never one taken from a share CL807 has left.
- Must fail: a controller that returns REDUCE while CL807 writes an `_S` share at baseline pace and the last `_R` share ended more than an hour earlier [N02].
- Acceptance S1 already names a measure that needs no folder: at a share's end, its rows per second from the `CL807_SHARE` line of the attempt's stdout [C43].

**F4 Plan r2 against supplement 02.** Plan r2 was written before supplement 02 [C12][C03]. When supplement 02 arrives:
- Its section 2 replaces plan r2's MTR baseline sentence (plan line 49 [C44]). The go supplement takes the latest complete hour before step 3 in which no CL807 CPU-gate shard ran, and otherwise B0 [C45].
- Its section 3 replaces plan r2's condition that the seed-07 release "binds the seed-06 entry digest" (plan line 51 [C46]) [C47].
- GO_PHASE_B adds the items of its section 4.

## 3 The `_S` folders: my view, for the owner

The executor asked the owner whether the folder rule covers `_S` [C42]. The rule as recorded: "以 _s 结尾或编号后紧跟 s 的文件夹，一律不打开、不列、不 grep" [C48].

- **My view.** Read the rule as written, with a lower-case `_s`. Then let the reader list the CL807 `_S` share folders by name and modification time, as it lists the `_R` ones; this is the configuration value `folder_case` `sensitive` (`s3_controller_wf.py:93` [C49]). Reasons:
  - the recorded text writes `_s`;
  - an `_S` folder holds CL807's noise version S [C37], whose window files the acceptance keeps closed whatever their folder is called [C50];
  - CL807's own seed-06 reader lists window pairs under `data_production/<share>/` in the same way [C51].
- **Main risk.** If the owner meant the rule for both cases, listing an `_S` folder breaks it. That is why the decision is the owner's.
- **Alternative (the executor's).** Keep the case-insensitive reading, and take from the parent listing the hidden folder's own modification time, without entering it. With F3's property, that tells the controller the current share is hidden, and the share-end rows per second gives the comparison [C43].

Either way, F3 holds. The owner's answer picks the mechanism.

## 4 P10 ruling

**Decision.** The executor's proposal in prep 01 section 2 is adopted [C52]. P10's producer is `s3_read_all_wf.py` [C01] and its check is `s3checks_r2.py p10` [C02]. The producer runs the entry's own functions in `build_data` order, and replaces `check_read_binding` with a comparison of each root's `0.h5` and `file_list.pkl` digests against its lzf record. Two changes are needed first:
1. **The P10 check fails when a root's digests differ from its lzf record.** The check's receipt comparisons run from `s3checks_r2.py:617` to `s3checks_r2.py:624` [C53][C54]. They read the order, membership, shuffle, path-map, per-root, total and path fields; none reads `root_digests` or `status`, which the producer computes (`s3_read_all_wf.py:60` [C55]) [N03]. Must fail: P10 PASS on a receipt in which one root's `equal` is false [N02].
2. **The seed.** The producer seeds numpy with `seed` (`s3_read_all_wf.py:41` [C56]). `build_data` reseeds with `data_order_seed` when the two differ (`train_entry.py:561` [C57]). Either follow those lines, or write in the receipt which seed drove the shuffle, and that P10 says nothing about the order within a root.

**Reason.** `check_read_binding` refuses a root whose acceptance state is not COMMITTED or ACCEPTED, or whose acceptance basis does not match its digest (`entry_samples.py:109` [C58], `entry_samples.py:112` [C59]). No such acceptance exists before phase B is gated. Writing one for 100 roots so that P10 can run would assert the acceptance that P10 is meant to support. The reader builds the dataset with the bound config values (`s3_config_wf.py:26` to `s3_config_wf.py:29` bind the config, entry and source digests [C60][C61]). It exercises the dataset build, the shuffle trace, the path map, the manifest and the membership check, which decide which roots and samples training reads.

**Not covered, and where it goes.** The launcher, reservation and run-root path, and `check_read_binding` itself. The v1.0 training launch is to include the entry's own `--mode segment --stop-after data` run against the frozen manifest and root record before training starts. I carry this into the v1.0 registration freeze [N03]. The `segment` and `coverage_declared` values that run needs are still pending registration decisions (`entry_config.py:325` [C62], `entry_config.py:327` [C63]).

**Rejected alternative.** A reviewer root record after P9, so that `--stop-after data` runs in phase B. It costs a review round, and it would need those two pending registration values now.

**What would change this.** A finding that the reader calls different entry functions from those the bound training run calls.

## 5 Order from here

- While 241 is down, nothing changes on any server. The executor can make F1 to F3 and the two P10 changes now, on the PC, rehearse them, and record a plan revision's digest before their first run.
- Step 6 does not start before F1 to F3 are in rehearsed code, and P10 does not run before its two changes are [N03]. Steps 1 to 5 follow plan r2 section 4 once the owner says 241 is back, with F4 applied.
- This record and supplement 02 travel together.

## 6 What I read for this record

- In full:
  - prep 02, plan r2, prep 01 sections 1 to 3, and supplement 02 sections 0 to 4;
  - `s3_throttle.py`, `s3_controller_wf.py`, `s3_read_all_wf.py`, `s3_read_all.sh`, `s3_config_wf.py`, `s3_paths_wf.py`;
  - `REHEARSAL_S3_r2.txt`; the pre-run, plan-digest and post-run records; `diffs\INDEX.txt`; the owner's name-rule record; #2178 `meta.json`.
- In part:
  - `s3checks_r2.py` lines 608 to 627 and 668 to 687, and its function list;
  - #2178 `stdout.txt` lines 1292 to 1298; `P5-pass.txt`, the last six lines;
  - `train_entry.py` lines 540 to 596; `entry_samples.py` lines 95 to 125;
  - acceptance phase A, the lines a name search for CL807 returned;
  - CL807 dispatch lines 16, 39, 79 and 137; `cl807_forward.py` line 15, plus a name search in the CL807 code; handoff lines 17 and 28.
- Not read:
  - the eight diffs;
  - `s3_write_wf.py`, `s3_relist.py`, `s3_repack_all.sh`, `s3_run_shard.sh`, `s3_run_child.py`, `make_deploy_142.py`, `make_p5_print_142.py`, `p5_print_142.sh`, `writer_bindings_142.json`, `b0_142_a.sh`, `b0_142_b.sh`, `b0_241_a.sh`, `compare_entry_142.py`, `extract_b64tar.py`, `rehearse_s3_r2.py`;
  - the other rehearsal outputs, the folders `code_from_142` and `rehearsal_r2`, and #2178 `stdout.txt` lines 1 to 1291.

The revisions are PC work. Server reads and writes stay as the phase A acceptance's access block grants them; this record adds none [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl471_wayformer_training\entry
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md
NOWRITE | 142 | /tmp3/thsxw_wf/cl807
```

```claims
C01 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf.py | a1dddf0d0820a768655c495739afe364484a83c467eaee0ae4b5b7ff955a069b
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r2.py | 2bd635a083bc5faca57c69267489db8279e9c0f56c9f8e63b5ad234fd48bc29f
C03 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_02.md | fa76eb84ccd22dd2a2deb89d2bdd3fd06b453a4dbe28c77c4446ff0acf9e9089
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 656a5c7c0bb8da1252f8a298618d5e5f9adca902cee2ed7eaf420bc9e4b41068
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 729f9be2a32bb4dd9bf4059d13b846063bf683259b560635098cee5b2a30c14c
C07 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C08 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T19:03:57+08:00""
C09 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-06T19:03:58+08:00""
C10 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\meta.json | 7 | contains ""rc": 0"
C11 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1297 | contains "womd_v1 still absent"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r2.txt | 1 | contains "taken 2026-12-06 19:02:33 +0800 (clock read in this call), before the first run of any r2 check or producer"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_r2.txt | 1 | contains "taken 2026-12-06 18:58:26 +0800"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POST_RUN_SHA_CHECK_r2.txt | 26 | contains "ACCEPTANCE_PLAN_S3_r2.md: OK"
C15 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1295 | contains "CONFIG_AUDIT_PASS ["cache_path", "exp_name", "h5_path_map", "output_dir", "run_identity", "train_roots", "write_domain"]"
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1296 | contains "python rc=0"
C17 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1292 | contains ""guard_events": []"
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 45da4bbb7c7ab723deab621956214250f16fe9d731f1ff830864284c000b330b
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 33 | contains "its digest goes to `p5 --prep-keys-sha`"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r2.txt | 42 | contains "cases=39 written=39 satisfied=39 not_satisfied=0 missing=[]"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r2.txt | 9 | contains "seed folders ['s07_production_r1'] action HOLD_CL807_BASELINE"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_02.md | 28 | contains "Not exercised before phase B: the P6/P7 writer"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 98 | contains "r['cl807'] = dict(active=bool(cr['seed_folders'])"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 245 | contains "q.add_argument('--base', required=True); q.add_argument('--seed-pattern', default=r'(s0?7"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 220 | contains "return 'HOLD_CL807_BASELINE'"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 12 | contains "HOLD_CL807_BASELINE (a CL807 seed-07/08 folder appeared and no CL807 baseline is set)"
C27 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 137 | contains "/tmp3/thsxw_wf/cl807/s07_gates_r1"
C28 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 18 | contains "While a CL807 CPU-gate shard process of seed 07 or seed 08 runs on 142, phase B starts no new step or root"
C29 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 20 | contains "If the CL807 gate falls back to one process under the CL807 dispatch's section 1 step 3, phase B does not wait for it"
C30 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 27 | contains "when the first window of a share method (N1, N1b, N2) is committed, phase B starts no new step or root on 142"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 167 | contains "res['active'] = bool(alive_override == 'yes') if alive_override else bool(res['launch'])"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 143 | contains "return sum(1 for t in mtimes if lo < t <= now)"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 223 | contains "if c.get('active') and c.get('rate') is not None and c['rate'] < 0.90 * c['baseline']:"
C34 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 21 | contains "test whether `run_end_record.json` exists beside the timing file"
C35 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 28 | contains "If seed 08 of CL807 begins before phase B ends, it is treated as seed 07"
C36 | line | T5\cl788_wayformer_ledger_stage_b\HANDOFF_CL462_CONTINUATION_20261206.md | 28 | contains "The seed-06 report documents the exit.txt and EXECUTION_COMPLETED.json precedent"
C37 | line | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 15 | contains "VERSIONS = ('R', 'S')"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 189 | contains "name.rsplit('_', 1)[1])"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 28 | contains "else re.compile(r'(?i)(_s$"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 103 | contains "cur = max(shares, key=lambda n: shares[n]['last_commit_t'])"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 221 | contains "self.stop_reason = self.stop_reason or 'PAUSED_AT_ZERO'"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_02.md | 36 | contains "Steps 6 and 8 can slow down for no real reason, or hold, while seed 07 writes to `_S` shares"
C43 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 25 | contains "at a share's end its rows per second from the `CL807_SHARE` line"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 49 | contains "MTR baseline: the median step interval of the latest complete hour before step 3"
C45 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 24 | contains "Baseline: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 51 | contains "If it binds the seed-06 entry digest (prefix a0df1c7c)"
C47 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 30 | contains "The first-choice baseline, seed 06's pace on the same MIG, applies when the seed-07 release binds a prediction entry that differs from seed 06's"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_TASK_MESSAGE_2026-12-06_NAME_RULE.txt | 2 | contains "以 _s 结尾或编号后紧跟 s 的文件夹，一律不打开、不列、不 grep"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 93 | contains "folder_case=k.get('folder_case', 'insensitive')"
C50 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 24 | contains "Window `.json` and `.npz` files are prediction outputs and are not opened"
C51 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 61 | contains "pairs={p.stem:p for p in d.glob('*.json')"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 36 | contains "**Proposed decision.** P10's producer becomes a CPU reader"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r2.py | 617 | contains "r.cmp('roots read, in order', rc['roots_in_order'], roots)"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r2.py | 624 | contains "file_list paths outside the listed lzf roots"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf.py | 60 | contains "all(d['equal'] for d in digests.values()) else 'FAIL'"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf.py | 41 | contains "np.random.seed(values['seed'])"
C57 | line | T5\cl471_wayformer_training\entry\train_entry.py | 561 | contains "rt.np.random.seed(values['data_order_seed'])"
C58 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 109 | contains "if acceptance.get('state') not in ACCEPTED_ROOT_STATES:"
C59 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 112 | contains "sha256_file(basis['path']) != basis.get('sha256')"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_config_wf.py | 26 | contains "assert sha(src)==CONFIG_SHA"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_config_wf.py | 29 | contains "for rel,h in orig['bound_source_sha256'].items()"
C62 | line | T5\cl471_wayformer_training\entry\entry_config.py | 325 | contains "'segment': (PENDING, '待裁定"
C63 | line | T5\cl471_wayformer_training\entry\entry_config.py | 327 | contains "'coverage_declared': (PENDING, '待裁定"
N01 | nocode | a statement of what my own reading or recheck covered, not an assertion about what existing code does
N02 | nonacceptance | names must-fail cases the executor writes into its own acceptance plan; the cases themselves are in that plan, not here
N03 | nocode | a judgement or a forward reference of the reviewer's, stated with its basis in the tagged lines of the same item; no existing file records it
N04 | nocode | a must-fail case for a controller revision not yet written; it states what the revised controller must not return and asserts nothing about what existing code does
```
