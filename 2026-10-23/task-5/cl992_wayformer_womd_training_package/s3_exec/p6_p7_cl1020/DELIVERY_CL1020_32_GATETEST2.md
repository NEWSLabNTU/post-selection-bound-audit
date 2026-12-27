# CL1020-32, CL1020-34 part 甲 and CL1024-A: switch package for segment 1, R gates on 30 steps, hand-over to the later segments - for review [C01][C02][C03]

Tier 2 - if this is wrong segment 1 starts twice, fails for lack of memory, or the later chain is judged on a wrong gate; recovered by: no label is read, every segment can be redone [C03].
Action: none

Written 2026-12-12 19:02, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C04].
Nothing here has been switched or started on 241; the first waiter and its release file are untouched [N01].

## 1 One premise of CL1024-A does not hold: there is no formal ledger from P6

- P6 ran no forward; it moved files. The ledger which gate V compares with is made by P7 segment 2 [C05], so it will also run under `expandable_segments`.
- So gate V compares this allocator with itself. It says nothing about default against `expandable_segments` at batch 128.
- I see no result this could disturb: no Wayformer WOMD set exists that was made under the default allocator, and all P7 segments will use one setting [N02].
- My suggestion: no new comparison. The default arm at batch 128 stays queued on GPU0 and compares bit for bit once 27,536 MiB are free there [C06]. Please say if you want more.

## 2 Allocator test on 241 GPU0

`ref_xy30.py` unchanged, segment 1's parameters, all 5,858 windows [C07]; nvidia-smi was read about twice a second [C07].

| Batch | Allocator | Process peak, MiB | Allocated, MiB | Outputs |
|---|---|---|---|---|
| 24 | default | 4,882 | 4,170.3 | [C08] |
| 24 | expandable | 4,870 | 4,170.0 | all four files identical to the row above [C09][C10] |
| 12 | default | 2,826 | 2,137.2 | [C11] |
| 12 | expandable | 2,814 | 2,130.6 | all four files identical to the row above [C12][C13] |
| 128 | expandable | **22,670** | 21,844.2 | its own second pass identical [C14] |
| 128 | default | not measured | - | waits for 27,536 MiB; 25,170 were free at 19:01 [C15] |

At batch 128 the saving is large: 22,670 MiB against 26,620 reserved plus 652 of context under the default setting on other runs [N02].

**Threshold: measured peak 22,670 + 256 = 22,926, rounded up to 22,928 MiB** [C16]. The provisional formula gives 22,816 (A = 21,846.57 from CL807 [C17], B = 4,870 - 4,169.97 [C09]); it is not used.

Speed in that run: the first pass took 42.1 s and the second 23.6 s for 5,858 windows, on a shared card and with reading the cache included [C14]. That is 139 and 248 windows per second.

## 3 Switch package for segment 1 (`release_seg1x_T22928`)

| File | What changes |
|---|---|
| `RELEASE_P7_S06_X.json` c2e10101 [C18] | threshold and release name; the name states the allocator [C19] |
| `WAITER_CONFIG_S06_X.json` e79bc857 [C20] | release file, waiter folder, 15 s between readings [C19] |
| `switch_241.sh` 62c386b9 [C21] | new |
| Old release now in force, e0973351 [C22] | moved aside, kept |

Waiter and program bytes stay as they are [C23]. The allocator is set on the waiter's command line and inherited by its segment.

**Why segment 1 can start once at most.** The script works in this order:
1. Refuse if the first waiter has launched.
2. Move its release file and sidecar aside, wait 130 s, and go on if that waiter has logged the missing file and has not launched.
3. Start the new waiter, read the allocator setting back from its process, then place the new release.

A second lock: the program refuses an existing output folder. Rehearsal on stand-ins: 9 of 9 [C24].
- With both thresholds met, the first waiter never started [C25].
- With its release moved back later, it stopped at the output folder and the sealed set was unchanged [C26].
- With the first waiter already running, the switch refused [C27].

If the fit exits before the switch, the first waiter may start segment 1 itself, under the default allocator, given 27,536 MiB free [C22].

## 4 R gates on the registered first 30 steps

- **Segment 2:** `action_ledger.py` judges the first 30 steps; the largest difference over 60 steps is reported [C28]. The 1e-4 m investigation also looks at 30 steps, since the module's sentence puts both limits on them [C29].
- **Zero gates:** a wrapper, `noise_r30.py`, hands CL807's own R function the first 30 steps [C30]. CL807 and CL286 files are unchanged [C31].
- **Why a wrapper:** the finished input gates are bound to the released 16 files. The wrapper refuses if any file they ran with has changed [C32]; the files that did change, `action_ledger.py` and `waiter.py`, are not loaded by them [C31]. So the input gates need no second run.

| Case | Segment 2 | Zero gates |
|---|---|---|
| 2 mm at step 30 | refused [C33] | refused [C34] |
| Top-1 change | refused [C35] | refused [C36] |
| 2 mm from step 31 on | sealed, 60-step value reported [C37] | sealed, 60-step value reported [C38] |

The positive sets tried through the wrapper (N1 a0, N1b a3, N2 a1) have the same bytes as through the old entry [C39][C40][C41].

## 5 Hand-over to the later segments (`release_handover_s06_x`)

`deploy_and_start_handover_241.sh` [C42] puts the code in place and starts `handover.py` in tmux. It waits for segment 1's `EXIT.json` (completed) and both seals. Then it forms the threshold from segment 1's reserved peak + 652 + 256, calls the release tool, arms the waiter and places the release. That release names the allocator too, and is placed after the setting was read back from the waiter.

Rehearsal: 71 of 71, including the whole chain of twelve segments and a release moved aside and back [C43][C44][C45]. If segment 1 failed, it places nothing [C46]. The packed bytes are the rehearsed ones [C47].

To give up the card between segments, move `RELEASE/RELEASE_P7_S06_LATER.json` aside; the waiter logs the time of both moves.

## 6 Input gates

Done, rc 0, sealed at 19:01:39 [C48][C49].

| Item | Value |
|---|---|
| T and K | 30,273,252 rows each, as many as the ten positive sets have [C50][C51][C52] |
| P | 9,143,706 zero rows; U 384,037,136 vectors [C53][C54] |
| Time | 5,148.6 s [C55] |
| `SEAL.json` | dc8c6bbe, whole in console line 182 [C56] |
| `HEADER.json` | f3d5515c, whole in console line 181 [C57] |
| Code digest | a2f52380, the value the hand-over expects [C58][C59] |

In a 30 s sample at 17:50 the fit's threads waited 3.1 s for a CPU core [C60]. So I bound my processes to 4 cores at 17:59, without stopping them. The wait was 2.1 s just before that and 1.6 s just after [C61][C62]. Other users' load was on the machine too.

## 7 What I need from you

1. **Segment 1:** release `switch_241.sh`, digest in section 3. Until the fit exits nothing on the card changes by it.
2. **Hand-over:** release `deploy_and_start_handover_241.sh`. It can be started in the same step; it waits by itself.
3. **Section 1:** is the default arm at batch 128 still wanted, beyond what stays queued?

The threshold is the measured one, so no later change is planned. If segment 1 ends for lack of memory I stop and report, with the card's readings.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | f35e0d665d4f11ecc598ffd8be44cccec1d6b81c2c63683b1c797f6810f7812d
C02 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 03b967d1d27a7965a156cc7bfa2d781cfea853840c69b936c4d3b985c6464765
C03 | sha | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\SUPPLEMENT_CL1024_A_WFWOMD_P7_SEG1_ALLOCATOR_AND_THRESHOLD.md | bada8c63d4d589b67db1976a6304a8058f69f672b72ec6d1fe7fd3265165ac06
C04 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\make_p7g_release.py | 52 | contains "ledger=first['output'], ledger_seal_sha256='SEAL_OF_SEGMENT_0'"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\memtest_b128_241.sh | f68bddabe38e71ea53edf09bfceb6bc1af25a2d69f54002b16994fffe3c217bf
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\memtest\memtest_alloc.py | 7ea2c55e3daa9d02f4cb3199ca22a58b7d5309c988f9f3d682810d84d705a07c
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 5 | contains ""process_peak_mib": 4882"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 7 | contains ""process_peak_mib": 4870"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 8 | contains "{"all_identical": true, "batch": 24"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 10 | contains ""process_peak_mib": 2826"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 12 | contains ""process_peak_mib": 2814"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 13 | contains "{"all_identical": true, "batch": 12"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WAIT_B128_console.txt | 6 | contains ""process_peak_mib": 22670, "rc": 0"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WAIT_B128_console.txt | 7 | contains "{"free_mib": 25170, "kind": "waiting", "min_free_mib": 27536, "run": "b128_default""
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SEG1_THRESHOLD_B128.txt | 1 | contains "process peak 22670 MiB, + 256 = 22926, T = 22928"
C17 | line | T5\cl807_wayformer_noise_production\final_delivery_20261203\FINAL_EVIDENCE.json | 844 | contains ""peak_allocated_bytes": 22907785728"
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\RELEASE_P7_S06_X.json | c2e10101135cbb842647fb8ff63eef9b695acf8b0d9d66c8c215501f6155212c
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_PACKAGES_A06.txt | 3 | contains "differs in ['card', 'release'] waiter config in ['poll_seconds', 'release', 'work']"
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\WAITER_CONFIG_S06_X.json | e79bc8573434e788c48e2d801561f0ef73a579930ab937fa4232f249d7b663c4
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh | 62c386b950b1ae282bb821b658d2ea8c51cce305418f4d2318b795299741e3ed
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_t\RELEASE_P7_S06.json | e0973351a9e233c8fbb8bd200174bb0d1444693d00fec33c55fc3e90f9bb7a21
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\make_seg1x_release.py | 10 | contains "1af7b7669f3597777890b5bd064bab827f2ce8945329aac75c22e673ae9ff076"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_SEG1X_01_console.txt | 26 | contains "RESULT PASS 9/9"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_SEG1X_01_console.txt | 13 | contains "PASS"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_SEG1X_01_console.txt | 14 | contains "PASS"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_SEG1X_01_console.txt | 15 | contains "PASS"
C28 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C29 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "全部六模态前 30 帧 xy，记最大概率差，>1e−4 m 查明，>1e−3 m 或 Top-1 改变不通过"
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 08412f04673b09c5d2592f1dd0cbe5f3b1137a9cfe9c705ca3e0508ae7c6b520
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_PACKAGES_A06.txt | 2 | contains "['action_ledger.py', 'noise_r30.py', 'waiter.py']"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 37 | contains "PASS"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 13 | contains "PASS"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 53 | contains "PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 17 | contains "PASS"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 66 | contains "PASS"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 16 | contains "PASS"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 61 | contains "PASS"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 72 | contains "PASS"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 77 | contains "PASS"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 82 | contains "PASS"
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_handover_s06_x\deploy_and_start_handover_241.sh | 738000cd2ee292ba3fb6357caf4b62f6ff5f2b2358d3e56ca2bf9e698bf8eb47
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 124 | contains "RESULT PASS 71/71"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 101 | contains "PASS"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 100 | contains "PASS"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 89 | contains "PASS"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_PACKAGES_A06.txt | 1 | contains "CHECK code and hand-over package equal rehearsal 05; switch tool equals rehearsal seg1x 01"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 118 | contains "INPUT_GATES_RC 0"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 178 | contains "2026-12-12T19:01:39+08:00"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 126 | contains ""T_rows": 30273252"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 123 | contains ""K_rows": 30273252"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 2 | contains "positive 30273252"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 125 | contains ""P_rows": 9143706"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 127 | contains ""U_vectors": 384037136"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 140 | contains ""seconds": 5148.6168"
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 182 | contains "dc8c6bbe0550f220f4bb7ac820d16aed8fa828bae36592814d318f1d6ec2d334"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 181 | contains "f3d5515cf6895932e2123815867b4b5bc869d6b828e45fc63b079c6923c828b7"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 121 | contains "a2f523803b95b2f7cebc3b1c57a3c9259b06879b7d7caca8ee3f0084c5cc6cf9"
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_handover_s06_x\CONFIG_SEED_06.json | 5 | contains "a2f523803b95b2f7cebc3b1c57a3c9259b06879b7d7caca8ee3f0084c5cc6cf9"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIT_WAIT_during.txt | 2 | contains "wait_ms 3128"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\LIMIT_GATES_console.txt | 3 | contains "wait_ms 2054"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\LIMIT_GATES_console.txt | 22 | contains "wait_ms 1586"
N01 | nocode | state at writing: I ran neither script; the deploy and switch scripts have no ssh record
N02 | nocode | my judgement about use, from the plan of P7 and P9; 26,620 and 652 are the numbers of release CL1020-31 section 1
```
