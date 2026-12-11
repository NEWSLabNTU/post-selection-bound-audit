# CL992-S3 GO_PHASE_B: the three conditions of supplement 01 section 2 hold; phase B starts with the 142 deploy and step 2 on 241

Tier 2 - if this is wrong we lose a phase B round on 142 and 241 (the code deploy, the step-2 reads on 241 and the 00008 reconversion) started under a condition that did not hold; recovered by: the deploy writes code into a new 142 directory and step 2 writes into a new 241 directory, both refuse to start over an existing directory, nothing is deleted, and steps 3 to 5 wait for the go supplement and for the CL807 gate [C01][C02][C40][C41].
Action: launch [C01][C02][C03][C04][C05]

Written 2026-12-06 20:59, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C06].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner; supplement 01 section 4 has the reviewer check this record while phase B runs [C07]. Governing records: the dispatch [C08], supplement 01 [C07], the acceptance of phase A [C09], supplement 02 [C10], the review of prep record 02 [C11], plan r3 [C12].

- Inputs: the phase A delivery and records; plan r2 and r3 records; 142 wrapper log #2194; 241 wrapper log #6139; the step-1 records; the step-2 rehearsal on stand-ins.
- Write targets: this file and its CLAIMS receipt; then 142 `/tmp3/thsxw_wf/womd_v1` (deploy 1) and 241 `/mnt/evo/thsxw/womd_train/cl992_s3` (step 2), both granted by the acceptance's access block [C13][C14].
- Downstream use: phase B steps 1 to 5 under plan r3; step 3 waits for `GO_PHASE_B_STEP3_BASELINE.md` [C15]. Possible spend: about 77 GB of reads on 241 for P1 and P2m (raw shards 43,399,739,986 B, converted shards 33,920,772,455 B) [C16][C17], one 00008 reconversion, and a code copy of 215,040 B on 142 [C18].

## 1 The conditions of supplement 01 section 2

| # | Condition | Evidence | Observed | Held against | Holds |
|---|---|---|---|---|---|
| 1a | step 0 passed | `phase_a\records\STEP0_DIGESTS.txt` | dispatch CLAIMS receipt ends in PASS and records the received digest [C19]; supplement 01 likewise [C20]; overall result PASS [C21] | supplement 01 section 2 item 1 [C22] | yes |
| 1b | every phase A plan check ran on its stand-ins | `phase_a\records\REHEARSAL_S3.txt` | 49 cases, 49 satisfied, 0 not satisfied [C23] | the same item | yes |
| 1c | plan digest recorded before the first run | `phase_a\records\PLAN_DIGEST_RECORD.txt` | recorded 16:49:49, before the first plan check [C24] | the same item | yes |
| 1d | the phase A report passed commit_gate | `phase_a\CLAIMS_REPORT_CL992_S3_PHASE_A.txt` | filled digest a2f0ee9d… [C25]; RESULT PASS [C26]; the report has that digest [C27] | the same item | yes |
| 2a | 142 `/tmp3` | #2194, 20:39:16 to 20:39:17 [C28][C29] | available 2,635,921,174,528 B [C30] | peak 1,524,786,307,337 B plus pause line 510,000,000,000 B = 2,034,786,307,337 B [C31][C32][C33] | yes, margin 601,134,867,191 B |
| 2b | 142 memory, same call | #2194 | available 451,681,783,808 B [C34] | reserve 90,000,000,000 B [C35] | yes |
| 2c | 241 `/mnt/evo` | #6139, 20:29:31 to 20:29:32 [C36][C37] | available 54,508,478,464 B [C38] | peak 1e9 plus pause line 1e10 = 11,000,000,000 B [C39] | yes; the launch script reads `df` again and exits 5 below 11,000,000,000 B [C40] |
| 2d | PC relay disk | phase A lines | none is used [C42] | – | yes |
| 2e | nothing on 142 `/home` | deploy script; writer runner | every write path is under `/tmp3/thsxw_wf/womd_v1` [C43][C44] | dispatch section 4 [C45] | yes |
| 3a | phase A stop items S1 to S6 | the acceptance | ruled one by one, Action approve [C46][C47][C48][C49][C50][C51][C52]; "Phase B starts on this record" [C53] | supplement 01 section 3 [C54] | yes |
| 3b | the new directories do not exist | #2194; #6139 | `womd_v1 absent` [C55]; `cl992_s3`: no such file or directory [C56] | dispatch section 7 [C57] | yes; both scripts exit 6 if the directory exists [C41][C58] |
| 3c | a throttle baseline can be established | #2182 (G4), CL807 launch receipt | MTR timing readable and active [C59]; B0 0.8172 s recorded by CL807 [C60] | supplement 02 section 2 [C61] | yes; the baseline itself is read before step 3 |
| 3d | no step-0 contradiction with the review of prep 02 | review 8ec47730 | its findings act at step 6 and at P10; it says steps 1 to 5 are unaffected [C62][C63] | – | yes |

Phase A's other two report items (OneCycleLR derivation, call-path differences) bear on training, and supplement 01 lists them as not stopping phase B [C64].

## 2 Items the acceptance adds (section 3)

- The `df -B1` and `free -b` readings after the acceptance: rows 2a to 2c.
- Plan revision r2: digest 656a5c7c… recorded at 19:02:33 [C65]; rehearsal 39 of 39 [C66]. Plan revision r3: digest 4b85043a… recorded at 20:01:42 [C67][C68]; rehearsal 42 of 42 [C69]; the read-only 142 check G4 passed [C59]. Prep record 03 (cfe77ad4…) delivered both [C70].
- The MTR baseline window and value, and the CL807 baseline: they exist just before step 3, so they go into `s3_exec\phase_a\GO_PHASE_B_STEP3_BASELINE.md`, which passes the gate before step 3 [C15].

## 3 142 at #2194 and the order (supplement 02 section 1)

- Eight CL807 seed-07 `cpu-shard` python processes ran: shard 0 from 20:20:50 and shards 1 to 7 from 20:23:31 [C71][C72]. The count line, 16, includes each shard's bash wrapper [C73].
- Marker: `cpu-shard`, the subcommand of the CL807 seed-07 gate code [C74][C75]; the CL807 status record shows it in the shard's argv [C76], and so does #2194 [C72]. Plan r3 names this source [C77]. The `gate` reader itself first runs on 142 at the step-3 scan.
- Plan r3 puts the gate scan right before steps 3, 4, 5 and 7 and before P10 [C78]; the deploy and step 2 come before that scan in its order [C79][C80]. So steps 3 to 5 wait while a shard runs, and the deploy and step 2 start now.

## 4 What starts on this record

- **Step 1 (done before this record).** #6139 fetched the seven E files and `run_full_autobot_h5.py`, read-only [C81]. The PC copies equal the digests 241 printed, and the seven E digests equal `writer_bindings_142.json` [C82][C83]. `wf_native.native_write` against the E writer's `native_write`: 27 of 34 lines equal [C84]; the differing lines are the signature, the dataset class and the config, and `W.BoundedFile`, as `wf_native`'s own comment states [C85].
- **Deploy 1 to 142.** `make_deploy_142.py`, unchanged [C03], builds `deploy1_142.sh` from `DEPLOY1_142_MANIFEST.json` [C86]: 20 files for steps 3 to 5 [C18]. Deviation from plan r3 section 4 item 3, which deploys the whole r3 manifest [C79]: the step-6 controller, the P9 producer and the P10 files go in a later deploy, after the plan revision r4 that the review requires before step 6 and before P10 [C63]. A later deploy refuses any name that already exists under `code/` [C87].
- **Step 2 on 241.** Runner `s3_step2_241.sh`, lister `s3_meta_241.py` and launch builder `make_step2_launch_241.py`: digests recorded at 20:46:12, before their first run [C88]. Stand-in rehearsal: pass flow, P1 violation, an extra top-level entry, and P11 change detection, each as designed; launch twice (the second exits 6); builder refusal on one altered digest [C89][C90][C91][C92]. Launch script: 9 files, digest 09221197… [C02].
  - Deviation from plan r2 row P11: the metadata lists come from `s3_meta_241.py`, which applies the name rule and lists names and sizes and times in `mkmeta`'s line format; `metadiff` is unchanged [C93].
  - P2m: one manifest of `converted_v2`, as plan r2 row P2m has it [C94], made after the top-level names equal the shard list.
- Two further 241 calls in the log, #6140 and #6141, belong to another session (CL829) [C95][C96].
- SSH: one 142 call for the deploy and one 241 call for the launch, spaced, as the owner asked [C97].

## 5 After this record

- Step 2 runs detached on 241; one read-only call later reads `STEP2_DONE.json` and the receipts.
- When no CL807 shard runs: gate scan, the MTR baseline by `mtr-clean-hour` or B0, the go supplement through the gate, then step 3 [C80][C61].
- Plan revision r4 (new file names) for the review's F1 and F2 and the two P10 changes, rehearsed on the PC, its digest recorded before the first run; step 6 and P10 wait for it [C63].
- Prep record 03 questions 4.1 and 4.2 stay with the reviewer [C98].

## 6 Reading record for this file

- In full: supplement 01 section 2; supplement 02; the review of prep 02; `LINES_RESERVE.txt`; #2194 `stdout.txt`; `E_FILES_DIGEST_CHECK_step1.txt`; `NATIVE_WRITE_COMPARE_step1.txt`; `s3_step2_241.sh`; `s3_meta_241.py`; `make_step2_launch_241.py`; `make_deploy_142.py`; `rehearsal_step2\INDEX.txt`.
- In part: the acceptance of phase A, lines 1 to 60; plan r3, lines 1 to 70; `STEP0_DIGESTS.txt`, lines 4 to 9 and 37; #6139 `stdout.txt`, lines 5 to 14 and 35 to 42; the CL807 seed-07 launch report; #6140 and #6141 `request.txt`, lines 1 to 4.
- Not read: the generated launch and deploy scripts beyond their check lines (their bytes are bound by digest), and the rehearsal case receipts other than those the index names.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl211_womd_train_repilot
READ   | pc  | T5\cl447_wayformer_train_h5_build\code
READ   | pc  | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cache_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cl211_logs
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_s3
FORBID | 241 | /mnt/evo/thsxw/womd_eval
```

```claims
C01 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step2_241.sh | 09221197105de5ce84b2c153b2f9804e23c7f24c56cc6fd54e988078a7b76ac8
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_deploy_142.py | a150add1ae1f1005922e74de7f9a9175f0f0fd59aca284bf08a3b1c2028b1d9f
C04 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C06 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C07 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C08 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C09 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C10 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C11 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 8ec477305aad7d4b01b588c80dda63ac7037494a0d87b8077568d628568e1dbd
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e
C13 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE  . 142 . /tmp3/thsxw_wf/womd_v1$ | exactly 1
C14 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE  . 241 . /mnt/evo/thsxw/womd_train/cl992_s3$ | exactly 1
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 47 | contains "GO names a go supplement under a new file name, `s3_exec\phase_a\GO_PHASE_B_STEP3_BASELINE.md`"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP2_INPUT_BYTES.txt | 2 | contains "raw_bytes_sum 43399739986 shards 100"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP2_INPUT_BYTES.txt | 3 | contains "conversion_output_bytes_sum 33920772455 entries 100"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 2 | contains "files=20 tar_bytes=215040"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 5 | contains "last_line="RESULT: PASS" recorded_sha=c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751 received_sha=c89a2e5f99f6"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 7 | contains "last_line="RESULT: PASS" recorded_sha=61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775 received_sha=61cc431"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\STEP0_DIGESTS.txt | 37 | contains "RESULT: PASS"
C22 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 21 | contains "Machine checks all pass"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\REHEARSAL_S3.txt | 52 | contains "cases=49 satisfied=49 not_satisfied=0"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\PLAN_DIGEST_RECORD.txt | 1 | contains "acceptance plan digest recorded 2026-12-06 16:49:49 (clock read in the preceding call), before the first run of any plan check"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\CLAIMS_REPORT_CL992_S3_PHASE_A.txt | 2 | contains "draft sha256 after fill: a2f0ee9d7093bcdbfa047fdb6e3c3117d6009e395e4795a9c21b10ecc4d7fd36"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\CLAIMS_REPORT_CL992_S3_PHASE_A.txt | 154 | contains "RESULT: PASS"
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | a2f0ee9d7093bcdbfa047fdb6e3c3117d6009e395e4795a9c21b10ecc4d7fd36
C28 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-06T20:39:16+08:00""
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-06T20:39:17+08:00""
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 4 | contains "2635921174528  56% /tmp3"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 14 | contains "= 1524786307337 B   <- the estimate used for the line check"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 15 | contains "= 510000000000 B"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 17 | contains "peak_upper + line 2034786307337"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 8 | contains "425861558272 451681783808"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 21 | contains "reserve 90000000000 : True"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\meta.json | 4 | contains ""start": "2026-12-06T20:29:31+08:00""
C37 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\meta.json | 6 | contains ""end": "2026-12-06T20:29:32+08:00""
C38 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\stdout.txt | 6 | contains "54508478464  98% /mnt/evo"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 27 | contains "peak + line 11000000000 : True"
C40 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step2_241.sh | regex ^\[ "\$AV" -ge 11000000000 \] .. \{ echo "PAUSE: /mnt/evo avail \$AV below peak \+ line"; exit 5; \}$ | exactly 1
C41 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step2_241.sh | regex ^test ! -e \$S3 .. \{ echo "STOP: \$S3 exists"; exit 6; \}$ | exactly 1
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 29 | contains "PC relay disk: none."
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | 4 | contains "W=/tmp3/thsxw_wf/womd_v1"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_run_shard.sh | 10 | contains "W=/tmp3/thsxw_wf/womd_v1"
C45 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 88 | contains "Write nothing on 142 `/home`"
C46 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 4 | contains "Action: approve"
C47 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 19 | contains "**S1 - throttle objects and baselines.**"
C48 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 32 | contains "**S2 - conversion source.** Accepted"
C49 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 34 | contains "**S3 - formal entry.** Read access is added on 142"
C50 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 36 | contains "**S4 - writer modules.**"
C51 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 38 | contains "**S5 - P3 rule.** Accepted"
C52 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 40 | contains "**S6 - P5 against CL211's resolved config.** Accepted"
C53 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 44 | contains "Phase B starts on this record"
C54 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 51 | contains "Phase B waits for the reviewer's written acceptance"
C55 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 16 | contains "womd_v1 absent"
C56 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\stdout.txt | 14 | contains "cl992_s3': No such file or directory"
C57 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 124 | contains "a new directory already exists"
C58 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | regex ^test ! -e \$W .. \{ echo "STOP: \$W exists before the first deploy"; exit 6; \}$ | exactly 1
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains "G4 {"active": true"
C60 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_CPU_GATE_LAUNCH_20261206.md | 43 | contains "**B0 = 0.8172 s**"
C61 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 24 | contains "Baseline: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran"
C62 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 26 | contains "Steps 1 to 5 are unaffected, except that F4 sets the MTR baseline read before step 3."
C63 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_02.md | 86 | contains "Step 6 does not start before F1 to F3 are in rehearsed code, and P10 does not run before its two changes are"
C64 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 39 | contains "These are reported in the phase A delivery but do not stop phase B"
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r2.txt | 1 | contains "taken 2026-12-06 19:02:33 +0800 (clock read in this call), before the first run of any r2 check or producer"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r2.txt | 42 | contains "cases=39 written=39 satisfied=39 not_satisfied=0 missing=[]"
C67 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r3.txt | 1 | contains "taken 2026-12-06 20:01:42 +0800 (clock read in this call), before the first run of any r3 check or producer"
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r3.txt | 2 | contains "4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r3.txt | 45 | contains "cases=42 written=42 satisfied=42 not_satisfied=0 missing=[]"
C70 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | cfe77ad4f56402cca128901a4ef988ff1fd472c13a7346329a53584d5f6befca
C71 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 19 | contains "Sun Dec  6 20:20:50 2026 /home/thsxw/cl464/venv310/bin/python -B"
C72 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 33 | contains "Sun Dec  6 20:23:31 2026 /home/thsxw/cl464/venv310/bin/python -B"
C73 | line | T5\cl471_wayformer_training\remote\ssh142_log\2194_10.2.15.142\stdout.txt | 34 | contains "CPU_SHARD_COUNT 16"
C74 | line | T5\cl807_wayformer_noise_production\code\run_cl807_s07.py | 449 | contains "shard_parser = sub.add_parser('cpu-shard')"
C75 | sha | T5\cl807_wayformer_noise_production\code\run_cl807_s07.py | ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722
C76 | line | T5\cl807_wayformer_noise_production\records\CL807_S07_SHARDS_STATUS_01_RAW.txt | 4 | contains "cpu-shard 0 8 --scopes both"
C77 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 33 | contains "the marker in `controller_142.json` is confirmed from the CL807 seed-07 gate code delivered under `T5\cl807_wayformer_noise_production`"
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 25 | contains "right before steps 3, 4, 5 and 7, before P10"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 62 | contains "3. The deploy with the r3 manifest of section 1, then step 2 on 241, as in r2."
C80 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 63 | contains "4. Gate scan; MTR baseline by G3; the go supplement through the gate; then step 3"
C81 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\request.txt | 6 | contains "# Writes nothing."
C82 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\E_FILES_DIGEST_CHECK_step1.txt | regex : OK$ | exactly 8
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\E_FILES_DIGEST_CHECK_step1.txt | 14 | contains "count 241=8 bindings_hex=7 common=7"
C84 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\NATIVE_WRITE_COMPARE_step1.txt | 3 | contains "EQUAL_LINES 27 of WF 34 and W 33; identical=False"
C85 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\NATIVE_WRITE_COMPARE_step1.txt | 8 | contains "W.native_write with WayformerDataset and the Wayformer CONFIG; nothing else changed."
C86 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_MANIFEST.json | 42a6cfa498dada1d2e344aa62ac0673e6f4d2f45b957105913886c28741b3b79
C87 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_deploy_142.py | regex do test ! -e "\$W/code/\$n" .. \{ echo "STOP: code/\$n exists"; exit 6; \}; done | exactly 1
C88 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step2.txt | 1 | contains "taken 2026-12-06 20:46:12 +0800 (clock read in this call), before their first run"
C89 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_step2\INDEX.txt | 2 | contains "R1 pass flow: DONE"
C90 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_step2\INDEX.txt | 4 | contains "R2 P1 single-field violation (one raw byte appended): STOPPED at P1"
C91 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_step2\INDEX.txt | 5 | contains "R3 extra top-level entry in converted_v2: P2agg rc 0 (listed shards only), P2m_names rc 1, STOPPED before mkmanifest"
C92 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_step2\INDEX.txt | 8 | contains "L3 builder with one altered expected digest: REFUSED, exit 1, no output file."
C93 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_meta_241.py | 2 | contains "It stands in for `s3checks_r2.py mkmeta` on 241 (plan r2 row P11 names mkmeta; this is a stated deviation)"
C94 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 28 | contains "`mkmanifest --root converted_v2 --out cl992_s3/manifests/converted_v2.sha256` on 241 at step 2"
C95 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6140_10.4.42.241\request.txt | 2 | contains "# CL829 WOMD label-free throughput prep, step 1"
C96 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6141_10.4.42.241\request.txt | 2 | contains "# CL829 WOMD throughput prep: read-only status"
C97 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_SSH_RATE.txt | 2 | contains "提醒：SSH频率不要过高，容易触发沙箱"
C98 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_03.md | 59 | contains "## 4 Questions to the reviewer"
```
