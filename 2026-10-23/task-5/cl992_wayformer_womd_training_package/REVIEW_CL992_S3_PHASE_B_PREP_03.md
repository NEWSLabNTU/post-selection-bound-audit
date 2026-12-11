# CL992-S3 phase B preparation record 03: review; what r4 changes before step 6 (the rest of F1, F2, P10, a new F5, and the 4.2 exemption); the answer to 4.1

Tier 2 - if this is wrong, phase B's step 6 or step 8 loses writer processes for good, or stops at zero, during CL807 seed-07 production or a CL807 gate, or holds through CL807 production for want of a baseline; recovered by: every change below is PC code that the executor rehearses under plan r4 before step 6, and steps 3 to 5 use the gate reader by hand, not the step-6 controller [C81].
Action: approve [C01][C02]
- Recipient: the executor session 「Wayformer WOMD 建缓存执行」, through 科研（4）. It adds to my review of prep record 02 (8ec47730… [C05]), which 科研（4） sent to the executor at 20:38 [C09]. That review stands wherever this record does not change it.
- Inputs: prep record 03 [C03]; plan r3 [C02]; my prep 02 review [C05]; supplement 02 [C06]; the phase A acceptance; the CL807 07/08 gate dispatch [C07]; the owner's folder ruling [C08]; the message of 科研（4） [C09].
- Write targets: this file and its CLAIMS receipt. Downstream use: the executor writes plan r4 and the r4 scripts, rehearses them on the PC, and runs step 6 and step 8 under r4. Possible spend: none on servers.

Written 2026-12-06 20:54, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 r3.

## 1 Prep record 03 against its evidence

| Item | Evidence | Result |
|---|---|---|
| Record and receipt | filled digest [C03]; receipt with 79 claims [C10] and RESULT PASS [C11] | holds |
| Plan r3 recorded before the first r3 run | plan digest record [C12]; pre-run digests [C13]; post-run check, eight files OK [C14]; the four r3 scripts hash as recorded [C01][C15][C16][C17] | holds |
| #2181 read-only | the probe lists, counts and stats, and says it writes nothing [C18]; rc 0 [C19]; no seed-07/08 root at that time [C20]; the line after the process header is the uptime line, so no process was listed [C21] | holds |
| #2182 read-only | module run from memory, the digest it loaded equals the PC file [C22][C01]; gate scan found no shard [C23]; MTR at epoch 30 [C24]; rc 0 [C25] | holds |
| G4 | d = 0.853 s and RESULT G4 PASS [C26][C27]; selftest pass, fail and digest cases [C28]; I read the check script in full [N01] | holds |
| Rehearsal | 42 written, 42 satisfied [C29]; I read the summary in full, not the case outputs [N01] | holds, with the limit that section 3 (F5) names |
| `decide()` unchanged from r2 | [C30] | holds |
| Plan r3's "43 cases" | the plan says 43 [C31]; the script defines 42 [C32] | accepted as the executor reports it [N01] |
| Stand-in date comment | wrong year in a comment; the cases build from differences [C33] | no verdict depends on it [N03] |

## 2 The items of my prep 02 review, against r3

- **F3: met.** The folder rule is case-sensitive by default in the reader (`s3_throttle_r3.py:42` [C34], command default [C35]) and in the controller (`s3_controller_wf_r3.py:116` [C36]), as the owner ruled [C08].
  - CL807 names its shares method, `_a`, index, `_`, version (`run_cl807_s07.py:61` [C37]), with methods N1, N1b, N2 (`cl807_forward.py:14` [C38]) and versions R, S (`cl807_forward.py:15` [C39]). So the case-sensitive rule hides no share folder [N03].
  - Inside a share the reader takes window names and modification times and opens nothing (`s3_throttle_r3.py:129` [C40]).
- **F4: met.** Plan r3 carries supplement 02: the gate hold (row G1 [C41]), the single-process gate (row G2), the MTR baseline (row G3 [C42]) and the go supplement (plan r3 section 3).
- **F1: met in part.**
  - Met: the gate, shard-test and prep roots no longer count as production (`s3_throttle_r3.py:160` [C43]; case S1-pattern-gate-roots [C44]).
  - Open: without a CL807 baseline the controller holds as soon as a production root exists (`s3_controller_wf_r3.py:121` [C45]; plan r3 line 54 [C46]). The acceptance starts that pause when the first window of a share method is committed [C47]. Before that, CL807 production writes nothing that phase B could slow [N03].
  - Must fail: a controller that holds while a production root exists, no CL807 baseline is set and no window has been committed [N02][N04].
- **F2: open.** CL807 counts as active while the attempt's `launch.json` exists (`s3_throttle_r3.py:264` [C48]). So after production ends the trailing count falls, and each reading gives REDUCE. The property and the must-fail case of my prep 02 review stand [C49].
- **P10: open.** Prep 03 still lists it as open [C50]. My ruling in the prep 02 review stands: the reader is adopted with two changes, the root digests [C51] and the seed [C52].

## 3 A new defect, F5: the CL807 rate at a share's start

- What the code compares:
  - the current share's commits in the trailing hour (`s3_throttle_r3.py:262` [C53], `s3_throttle_r3.py:157` [C54], `s3_controller_wf_r3.py:128` [C55]);
  - against seed 06's windows per hour over a whole share (`s3_throttle_r3.py:299` [C56]);
  - with REDUCE below 0.90 of it (`s3_throttle_r3.py:320` [C57]).
- A share that began less than an hour before a reading has not had an hour to commit in.
  - Readings come every 1800 s (plan r2 line 48 [C85]; plan r3 keeps the r2 rows it does not name [C58]). So the first reading in a share comes less than 1800 s after the share's first commit.
  - At seed 06's pace the share's count is then under half the baseline, and the reading gives REDUCE [N03].
  - The same happens between shares. The current share is the one with the latest commit (`s3_controller_wf_r3.py:126` [C59]), so after a share's last commit its trailing count falls until the next share commits [N03].
- The production release has 20 shares (`run_cl807_production_nas_r4.py:23` [C60]), and step 6 starts with N = 4 (`s3_controller_wf_r3.py:7` [C61]). So four share starts during step 6 take N to 0 [N03].
- The rehearsal could not show it: its CL807 stand-ins put 100 and 80 commits into a full trailing hour [C62][C63].
- The acceptance measures "committed windows per hour within the current share" [C64]. Plan r2 wrote "the CL807 commit rate of the current share over the trailing hour" [C65], and r2 had the same code. My prep 02 review missed it [N01].
- Property: the rate compared is CL807's pace in the current share, over the part of the trailing hour in which that share has been committing. The executor sets how many commits a rate needs before it is compared, and writes the basis in plan r4 [N03].
- Must fail [N02][N04]:
  - a controller that returns REDUCE for a share whose first commit was 30 minutes before the reading and whose pace is seed 06's;
  - a controller that returns REDUCE for a reading 10 minutes after a share's last commit, before the next share commits, when that share ran at seed 06's pace.
- Must still reduce: a share 30 minutes old at 80% of seed 06's pace gives REDUCE [N02].

## 4 Answers to prep record 03 section 4

### 4.1 Line 19 of the seed-07 candidate: counted

- **Decision.** Suppose the delivered seed-07 candidate differs from seed 06's entry at line 19 [C70], and its other differences are those that supplement 02 section 3 lists [C69]. Then the first-choice baseline, seed 06's pace, applies. Condition: the signed seed-07 release carries `mtr_excess_action` = `record_only`.
- **Reasons.**
  - Line 19 sits in the release check. It refuses a release whose `mtr_excess_action` is not `record_only` (`run_cl807_production_nas_r4.py:19` [C66]).
  - The entry also passes that value into its record (`run_cl807_production_nas_r4.py:131` [C67]). Those are the only two lines of the entry that name the field [C68].
  - Line 19 is not in the share worker. Supplement 02 section 3 rests on the share computation staying the same [C69].
  - The CL807 dispatch lists line 19 beside line 15 as an allowed difference [C70]. Supplement 02 section 3 says the dispatch asks for that candidate [C86], and then left line 19 out of its own list. I wrote both, so the omission is mine [N01].
  - The condition: under `record_only`, seed-07 production runs without MTR cuts, as the dispatch proposes and as seed 06 ran [C71]. If the owner signs another action, the 07 pace can differ from 06's, and the acceptance's fallback applies [N03].
- **Main risk.** A line-19 change that reaches beyond the release check. The executor reads the actual difference from the candidate delivery, as section 3 already says [C69].
- **Rejected alternative (the executor's default).** No baseline. The hold would then stay for as long as seed-07 production runs without one [C72].
- 科研（4） reached the same answer [C82]. I checked it against the lines above.

### 4.2 Readings that overlap a CL807 gate shard: agreed, with the window and the audit defined

- **Decision.** A reading whose trailing hour overlaps a CL807 CPU-gate shard of seed 07 or 08 records the MTR comparison and does not act on it. The disk, memory and CL807 rules act as before.
  - This amends the "rule unchanged" of supplement 02 section 2 [C73] for those readings.
  - It is an owner decision, signed by forwarding this record, as item 3a of the CL807 dispatch's section 6 was [C74].
- **Window.** From the first scan that finds a shard, to one hour after the first scan that finds none. So it covers every trailing hour that holds gate time [N03].
- **Reasons.**
  - Supplement 02 leaves gate hours out of the baseline because a baseline taken during a gate would be too high for most of phase B [C75]. A reading in or just after a gate compares an hour that holds up to eight gate processes with that baseline [N03].
  - REDUCE never gives a process back (plan r2 [C76]; `s3_controller_wf_r3.py:143` [C77]). At step 8, a reading other than CONTINUE or a hold exits 7 and the lzf loop stops (`s3_controller_wf_r3.py:280` [C78]; `s3_repack_all_r3.sh:36` [C79]).
  - During a gate, phase B starts nothing new (`s3_controller_wf_r3.py:157` [C80]), so its own load does not grow then [N03]. The owner already accepted MTR excess during the gates themselves [C74].
- **Main risk.** For the length of a gate plus one hour, MTR could lose more than 10% to the gate and phase B's running roots together. Supplement 02 put a gate at about four hours [C84].
- **Rejected alternative.** The rule unchanged. It can cost writers for the rest of the build, or stop step 8, for load that phase B did not add [N03].
- **Properties for r4.**
  - Each exempt reading still goes into `throttle.jsonl`, with the MTR comparison and a mark that it was exempt [N03].
  - The P12 audit derives each row's action with the same exemption [N03].
- Must fail [N02][N04]:
  - a controller that returns REDUCE, or exits 7 at step 8, for a reading 30 minutes after the first clear scan with the MTR median 20% above baseline;
  - a P12 audit that passes an exempt row logged as REDUCE for MTR.
- Must still act [N02]:
  - the same breach 70 minutes after the first clear scan gives REDUCE;
  - during a gate, `/tmp3` below the line gives PAUSE.
- 科研（4） proposed the same [C83]. The window and the audit rule are my additions [N01].

## 5 Order

- Steps 1 to 5 continue under plan r3, with the gate scans by hand that row G1 gives [C81]. The answer to 4.1 applies where plan r3 section 3 sets the CL807 production baseline [C46].
- Plan r4 carries the rest of F1, F2, F5, the 4.2 exemption and the two P10 changes. For each: a property and the must-fail cases above, a check that can fail, the plan's digest recorded before the first r4 run, and a rehearsal [N02].
- Step 6 and step 8 wait for r4 and its passed rehearsal [N03]. 科研（4） asks that 4.2 reach the executor before step 6 [C87]. P10 waits for its two changes [C51][C52].
- The r4 files go to 142 under new names, with an r4 deploy manifest. The r3 controller and the r3 repack script are not run [N03].

## 6 What I read for this record

- In full:
  - prep record 03, prose and claims, and the summary lines of its receipt;
  - plan r3; the three r3 diffs; `REHEARSAL_S3_r3.txt`;
  - the pre-run, plan-digest, post-run, decide-identical, G4 and selftest records;
  - `b1_142_gate_probe.sh`, `make_r3_check_142.py`, `check_r3_142_mono.py`;
  - #2181 `stdout.txt`, both `meta.json` files, and the message of 科研（4）.
- In part:
  - `r3_check_142.sh`, the lines outside the embedded module;
  - #2182 `stdout.txt`, each line cut at 400 characters;
  - `s3_throttle_r3.py` lines 41-42, 103-160, 243-264, 296-330 and 340-350;
  - `s3_controller_wf_r3.py` lines 105-160 and 266-296;
  - `rehearse_s3_r3.py` lines 28-76 and 185-212;
  - `run_cl807_production_nas_r4.py` lines 1-25, plus a search for the MTR action field;
  - the CL807 dispatch, lines 54 and 76-95; supplement 02 lines 18-30; the phase A acceptance, lines 24-27; plan r2 lines 48 and 52; `run_cl807_s07.py` lines 40-61; `cl807_forward.py` lines 14-15.
- Not read:
  - the rehearsal case outputs;
  - the r3 controller and reader outside the diffs and the lines above (the diffs carry every change from r2);
  - the files phase B wrote after prep record 03, which this record does not gate.

The revisions are PC work. Server reads and writes stay as the phase A acceptance's access block grants them; this record adds none [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142_log
NOWRITE | 142 | /tmp3/thsxw_wf/cl807
```

```claims
C01 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | cfe77ad4f56402cca128901a4ef988ff1fd472c13a7346329a53584d5f6befca
C05 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 8ec477305aad7d4b01b588c80dda63ac7037494a0d87b8077568d628568e1dbd
C06 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C07 | sha | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b
C08 | line | T5\cl992_wayformer_womd_training_package\records\OWNER_MESSAGE_2026-12-06_S_FOLDER_CASE.txt | 2 | contains "控制器 folder_case 设为 sensitive"
C09 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3_PREP03.txt | 2 | contains "8ec47730 已于 20:38 发给执行方"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\CLAIMS_REPORT_CL992_S3_PHASE_B_PREP_03.txt | 3 | contains "claims: 79 (deferred to executor: 0)"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\CLAIMS_REPORT_CL992_S3_PHASE_B_PREP_03.txt | 85 | contains "RESULT: PASS"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r3.txt | 1 | contains "taken 2026-12-06 20:01:42 +0800 (clock read in this call), before the first run of any r3 check or producer"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_r3.txt | 1 | contains "taken 2026-12-06 19:52:36 +0800"
C14 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POST_RUN_SHA_CHECK_r3.txt | regex : OK$ | exactly 8
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | a9b2dd0e0a44837ebc28e27338293edae072107bba90ba16b2b2df75aa93c65b
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_repack_all_r3.sh | 24555890575a505ee269ba01041cc1da2dfa0f5bf040ddab30aac347cd5d2682
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r3.py | e94b7c4c788e844e685ee138a25374ecbbab15e3e3bd1b794f7d4d53fae6bb4f
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\b1_142_gate_probe.sh | 6 | contains "Writes nothing."
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\meta.json | 7 | contains ""rc": 0"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\stdout.txt | 16 | contains "== s07_gates_r1 absent"
C21 | line | T5\cl471_wayformer_training\remote\ssh142_log\2181_10.2.15.142\stdout.txt | 25 | contains "19:44:19 up 36 days"
C22 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 6 | contains "LOADED s3_throttle_r3 9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720"
C23 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 7 | contains ""running": false, "shards": []"
C24 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\stdout.txt | 11 | contains ""epoch": 30"
C25 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\meta.json | 7 | contains ""rc": 0"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""d_s": 0.853"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 3 | contains "RESULT G4 PASS"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_SELFTEST_r3.txt | 2 | contains "digest-case loaded_ok=False -> PASS"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 45 | contains "cases=42 written=42 satisfied=42 not_satisfied=0 missing=[]"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DECIDE_IDENTICAL_r3.txt | 4 | contains "DECIDE_IDENTICAL"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 15 | contains "`rehearse_s3_r3.py`, 43 cases."
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | 47 | contains "The script defines 42"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | 51 | contains "so no verdict depends on the date"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 42 | contains "if case == 'sensitive' else"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 344 | contains "default='sensitive')"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 116 | contains "folder_case=k.get('folder_case', 'sensitive')"
C37 | line | T5\cl807_wayformer_noise_production\code\run_cl807_s07.py | 61 | contains "return f'{m}_a{i}_{v}'"
C38 | line | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 14 | contains "METHODS = ('N1', 'N1b', 'N2')"
C39 | line | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 15 | contains "VERSIONS = ('R', 'S')"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 129 | contains "nothing is opened"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 25 | contains "no new step or root while a CL807 CPU-gate shard of seed 07 or 08 runs on 142"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 27 | contains "MTR baseline = the latest complete hour before step 3 with no gate shard running"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 160 | contains "PRODUCTION_PATTERN = r'^production_s2026100[78]_r"
C44 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | regex ^S1-pattern-gate-roots .*seed folders empty, active false, action CONTINUE . SATISFIED | exactly 1
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 121 | contains "r['cl807'] = dict(active=bool(cr['seed_folders'])"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 54 | contains "The controller holds (HOLD_CL807_BASELINE) while a `production_s2026100[78]_r<n>` folder exists without `control/cl807_baseline.json`."
C47 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 27 | contains "when the first window of a share method (N1, N1b, N2) is committed, phase B starts no new step or root on 142"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 264 | contains "res['active'] = bool(alive_override == 'yes') if alive_override else bool(res['launch'])"
C49 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 40 | contains "the CL807 rule stops acting once that seed's production has ended, read from its exit record"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | 83 | contains "P10 is still open with the reviewer"
C51 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 72 | contains "**The P10 check fails when a root's digests differ from its lzf record.**"
C52 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 73 | contains "**The seed.**"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 262 | contains "trailing_hour=per_hour(p.values(), now, hours)"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 157 | contains "return sum(1 for t in mtimes if lo < t <= now)"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 128 | contains "rate=shares[cur]['trailing_hour']"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 299 | contains "windows_per_hour=(len(ts) - 1) / span * 3600.0"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r3.py | 320 | contains "c['rate'] < 0.90 * c['baseline']"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 3 | contains "Rows, sections and steps of r2 that this file does not name stand as r2 has them."
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 126 | contains "cur = max(shares, key=lambda n: shares[n]['last_commit_t'])"
C60 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 23 | contains "(('N1',4),('N1b',4),('N2',2))"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 7 | contains "start N=4"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 7 | contains "rate 100 baseline 100 action CONTINUE"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 8 | contains "rate 80 baseline 100 action REDUCE"
C64 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 25 | contains "committed windows per hour within the current share"
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 48 | contains "the CL807 commit rate of the current share over the trailing hour"
C66 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 19 | contains "if doc.get('mtr_excess_action')!='record_only':raise ValueError('06 MTR record-only ruling is not bound')"
C67 | line | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | 131 | contains "mtr_excess_action=doc['mtr_excess_action']"
C68 | output | T5\cl807_wayformer_noise_production\code\run_cl807_production_nas_r4.py | regex mtr_excess_action | exactly 2
C69 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 30 | contains "the share computation stays the same"
C70 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 85 | contains "Allowed differences: the seed check (line 15 [C52]) and the `record_only` check (line 19 [C67])"
C71 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 89 | contains "The release proposes `mtr_excess_action` = `record_only` for 07 production, as for seed 06"
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | 65 | contains "Then I choose no CL807 baseline."
C73 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 26 | contains "Rule unchanged: when the MTR median rises more than 10% above the baseline"
C74 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_S07_S08_GATES_20261206.md | 88 | contains "An MTR excess over 10% is recorded and does not stop or reduce the 07 and 08 gates"
C75 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 25 | contains "so a baseline taken during it would be too high for most of phase B"
C76 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 52 | contains "REDUCE takes one process off N and never puts it back"
C77 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 143 | contains "self.n = max(self.n - 1, 0)"
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 280 | contains "if c.stop_reason or act not in ('CONTINUE', 'HOLD_CL807_BASELINE'):"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_repack_all_r3.sh | 36 | contains "STOP: throttle reading before $s is not CONTINUE (exit $G)"
C80 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf_r3.py | 157 | contains "self.set_gate(self.gate_summary(), 'start')"
C81 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 25 | contains "right before steps 3, 4, 5 and 7, before P10"
C82 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3_PREP03.txt | 2 | contains "4.1 算（门派发第 6 节第 1 项把第 19 行和第 15 行并列为允许的差异"
C83 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3_PREP03.txt | 2 | contains "4.2 同意执行方的建议（与门分片重叠的读数小时及其后一小时，MTR 只记录不动作，其余规则照常）"
C84 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 18 | contains "each gate should take about four hours"
C85 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 48 | contains "Every 1800 s during steps 6 and 8 one reading"
C86 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 30 | contains "the CL807 dispatch asks for that candidate"
C87 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3_PREP03.txt | 2 | contains "4.2 需要在 phase B 第 6 步之前到执行方手里"
N01 | nocode | a statement of what my own reading or recheck covered, or of my own error, not an assertion about what existing code does
N02 | nonacceptance | names must-fail and must-act cases the executor writes into its own plan r4; the cases themselves go in that plan, not here
N03 | nocode | a judgement or a forward requirement of the reviewer's, stated with its basis in the tagged lines of the same item; no existing file records it
N04 | nocode | a must-fail case for a controller revision not yet written; it states what the revised controller must not return and asserts nothing about what existing code does
```
