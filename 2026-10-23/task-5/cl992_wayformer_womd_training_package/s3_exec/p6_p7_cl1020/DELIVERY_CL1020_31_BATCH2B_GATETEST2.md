# CL1020-31 results (threshold, extended P5 build) and batch 2, part B: segment 2 with the R gate, the zero gates and the ten positive sets, rehearsed [C01][C02]

Tier 1 - if this is wrong the noise controls of seeds 06, 07 and 08 rest on wrong inputs or a wrong comparison; recovered by: no label is read, every segment can be redone from the caches [C01].
Action: run [C03]

Written 2026-12-12 17:11, session 「Wayformer WOMD 缓存构建执行」, for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C04].
Answers release CL1020-31 [C01]. No GPU segment of P7 has run; segment 1 still waits for the nuPlan fit [N01].

## 1 Threshold: replaced, T = 27,536 MiB

- Probe on 241 GPU1 with the bound interpreter: 23,117 MiB free before it, rc 0 [C05][C06]. Three readings after the convolution agree: this process 686 MiB, reserved 35,651,584 bytes, so **C = 652 MiB** [C07].
- T = 26,620 + 652 + 256 = 27,528, rounded up to 27,536; below your bound of 27,984 [C08][N01].
- The old pair is kept as `.r1_28000`; JSON moved first, sidecar second; both check OK on 241 [C09][C10][C11].
- New release JSON: e0973351... [C08]. Two values differ from draft B, the threshold and the release name [C12].
- The waiter was not restarted. Its own log has not shown the new file yet: it writes a line when its state changes or once an hour [C13].

## 2 Extended P5 build: done, rc 0

| Item | Value |
|---|---|
| Time, 5,858 scenes | 391.0 s to the end of the reread; 16:56:10 to 17:03:05 by the two access lines [C14][C15][C16] |
| Actions | 3,150,786; S0 5,858, D 148,468, R 2,996,460 [C14][N02] |
| Objects beyond slot 32 | 96,660; largest window 7,441 actions [C14] |
| `INDEX.json` | 64cd34cf4b8292fd044593a51c6f8151b08bd523408a5d69b50d73f034672a72 [C17] |
| `BUILD_RECEIPT.json` | 770cf61665305ada80105d6ed9bf1689b656d0fc9daf472e062f54da4fa57f13 [C18] |
| `/mnt/evo` free afterwards | 438,363,078,656 bytes [C19] |

Every window passed the byte comparison with the sealed P5 record, since a difference stops the build [C20]. The two access lines are in the console, lines 20 and 21 [C15][C16].

## 3 The programs for everything after segment 1

One folder, `code\p7f`, 16 files, manifest 33e3032a... [C21]. The rehearsal on 241 passed 63 of 63 on its first run, on CPU with invented windows and a stand-in model [C02]. The packed files are the rehearsed ones [C22].

**Segment 2.** Your R gate is in [C23].
- Compared: xy of all six modes over all 60 stored steps, for every S0 row, plus Top-1. CL807's own R gate also compares all 60 steps [C23][C24]. The module names the first 30; the largest difference over those 30 is reported beside it [C23][C25].
- Above 1e-4 m the program runs both batches again, the ledger's and segment 1's. If each gives its own stored bytes, the batch is named as the cause [C23].
- Above 1e-3 m, or with any Top-1 change, nothing is sealed and the evidence file stays [C26][C27].

**Noise producer.** CL807's forward, kernel binding, reference and storage files, and `cl286_forward.py`, are unchanged copies [C28][C29][C30][C31]. Version R; displacements stay float64 and are rounded once [C32]. The ordinal is the position of scenario_id in raw UTF-8 order [C33].

| Step | What it checks | A fault it caught in the rehearsal |
|---|---|---|
| Input gates (P, T, U, K), CPU, once for all seeds | every row and vector of the ten sets against the independent reference; marked rows through batching and storage | ordinal off by one; displacement rounded to float32 first; stored rows reversed [C34][C32][C35] |
| Zero gates (R, V), per seed | every zero N1 row against the ledger's S0; zero N2 bit for bit the whole ledger | a 2e-3 m batch effect; one value off by one float step [C36][C37] |
| Positive sets, 4+4+2 | input digests equal those of the input gates; one seal per set | altered gate record; other code or other weights [C38][C39][C40] |

238 stored rows from all ten sets were recomputed with plain numpy, without CL286 or CL807 code: largest error 1.43e-05 m [C41].

**Waiter.** Its code is r2 with two additions [C42]. One release can chain the twelve segments, because a later segment may name the seal of an earlier one; the waiter fills in the digest and logs it. The card rule is awaited again before every segment [C43][C44]. A failed gate stops the chain and nothing is started again [C45].

## 4 Cost, before you plan the order

| Per seed | Value |
|---|---|
| Rows through the model | 39,571,284: segment 2 3.15 M, zero gates 6.15 M, positive sets 30.27 M [C46] |
| Disk | about 103 GB; three seeds about 310 GB of the 438 GB free now [C47][C19][N02] |
| GPU time at CL807's slowest rehearsal speed on 142, 233 per second | segment 2 3.8 h, all 47 h [C48][C49] |
| At 1,000 per second, if 241 reached it | segment 2 0.9 h, all 11 h [C50] |

The 233 comes from another card and includes its file writing [C49]. Segment 1 will give the forward speed on 241, with 128 windows per batch as here. I would fix the order of segments after that number. Zero gates and ledger together cost as much as three positive sets [N02].

## 5 What I need from you

1. **Release the input gates now** [C03]: `release_p7f\input_gates_241.sh`. CPU, 8 processes, nice 19, no model. It reads the action cache and writes `code_p7f`, `sets/input_gates` and a parameter file below `wf_p7_cl1020`. My guess is one to two hours [N02]. It can run beside segment 1.
2. **After segment 1:** the release for the later segments needs three numbers: the SEAL digest of segment 1, the SEAL digest of the input gates, and the new threshold from segment 1's measured peak. `make_p7f_release.py` writes the waiter config, release file and arming script from them [C51]. An example with zero digests is in `release_p7f\EXAMPLE_s06_zero_digests` [C52].
3. **One release for the chain, or one per segment?** I suggest the chain: each gate stops it by itself. If you want to look at segment 2 first, I cut the list to one segment.
4. **Not covered here:** the constructed-score and pseudo-truth checks which the module lists beside P/T/U/K [C53]. In CL807 they run through the scorer, which is not in my bundle and belongs to the reader [C54]. Please say whether they are wanted before the positive sets or with the reader.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_31_WFWOMD_P5X_P7_THRESHOLD.md | be2e58df1ad1d8d3c83f06c96a2e1a13cea3461d5073266462154e413edc45f7
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 110 | contains "RESULT PASS 63/63"
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\input_gates_241.sh | 2648c96915aee9d0bebfa4dcda6d73717a7e9876086673fcea97ce81e0b399e3
C04 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PROBE_CUDA_CONTEXT_console.txt | 30 | contains "FREE_BEFORE 23117"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PROBE_CUDA_CONTEXT_console.txt | 38 | contains "PROBE_RC 0"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PROBE_CUDA_CONTEXT_console.txt | 37 | contains "used_mib 686 reserved_bytes 35651584 context_mib 652.0"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_t\RELEASE_P7_S06.json | e0973351a9e233c8fbb8bd200174bb0d1444693d00fec33c55fc3e90f9bb7a21
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REPLACE_RELEASE_T_console.txt | 33 | contains "RELEASE_P7_S06.json: OK"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REPLACE_RELEASE_T_console.txt | 36 | contains "RELEASE_P7_S06.json.r1_28000"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REPLACE_RELEASE_T_console.txt | 38 | contains "RELEASE_P7_S06.json.sha256.r1_28000"
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06_t\RELEASE_DRAFT_B_to_T.diff | 5a3d34cc87f78492ff5a76894d07092ab2f31fa32875cc29eda985090caa99f8
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 896d36d039faaf7c52d8f45928a47bef6b54905231437937b76ea3fb7cb39930
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\BUILD_P5X_console.txt | 18 | contains "BUILD_DONE {"actions": 3150786, "actions_max_per_window": 7441"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\BUILD_P5X_console.txt | 20 | contains ""time": "2026-12-12T16:56:10.989743+08:00""
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\BUILD_P5X_console.txt | 21 | contains ""outcome": "completed""
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\BUILD_P5X_console.txt | 22 | contains "64cd34cf4b8292fd044593a51c6f8151b08bd523408a5d69b50d73f034672a72"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\BUILD_P5X_console.txt | 23 | contains "770cf61665305ada80105d6ed9bf1689b656d0fc9daf472e062f54da4fa57f13"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\BUILD_P5X_console.txt | 25 | contains "438363078656"
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\CODE_MANIFEST.sha256 | 33e3032a225b5dd68ceb2ad506d20053260e1a6dea19e64cb2205a0c5c854236
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 8 | contains "CHECK PASS, 16 files as rehearsed"
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7f\action_ledger.py | 90f5b758a1d3ceb72b8edd3a730ac7af7392d4b7821d041b49afaec512f31caf
C24 | line | T5\cl807_wayformer_noise_production\code\cl807_gpu.py | 27 | contains "out[..., :2].astype(np.float64)"
C25 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "零幅每行全部六模态前 30 帧 xy"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 14 | contains "a04_xy_above_1e-3_after_step_30                PASS"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 16 | contains "a06_failed_gate_keeps_its_evidence             PASS"
C28 | sha | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C29 | sha | T5\cl807_wayformer_noise_production\code\cl807_frozen.py | 8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca
C30 | sha | T5\cl807_wayformer_noise_production\code\cl807_reference.py | e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368
C31 | sha | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 30 | contains "i12_displacement_rounded_to_float32            PASS"
C33 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 145 | contains "按 scenario_id 原 UTF-8 字节序从零编号"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 28 | contains "i10_ordinal_off_by_one                         PASS"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 31 | contains "i13_stored_rows_reversed                       PASS"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 53 | contains "z21_2e-3_is_refused                            PASS"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 56 | contains "z23_one_value_by_one_ulp                       PASS"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 86 | contains "p15_inputs_not_those_of_the_gate               PASS"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 40 | contains "z11_gates_of_other_code                        PASS"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 39 | contains "z10_other_weights                              PASS"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 79 | contains "max error 1.43e-05 over 238 rows"
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7f\waiter.py | 4866b199a7a3a201ffbad9a87eb7fa0847ea7c3acf52d46974eff59986a9e101
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 89 | contains "w03_filled_digests                             PASS"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 88 | contains "w02_card_taken_between_segments_waits          PASS"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7F_01_console.txt | 92 | contains "w11_failed_gate_stops_the_chain                PASS"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 2 | contains "ROWS ledger 3150786, zero gates 6147246, positive 30273252, total 39571284"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 3 | contains "GB per seed 103.4"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 4 | contains "segment 2 3.8, all 47.2"
C49 | line | T5\cl807_wayformer_noise_production\records\CL807_FINAL_COST_AND_PINS_RAW.txt | 2 | contains ""actions_per_second": 233.22703718505767"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\CHECK_EXAMPLE_RELEASE.txt | 6 | contains "segment 2 0.9, all 11.0"
C51 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\make_p7f_release.py | ab52dc3d06fc66caf01154b66d2bce875a7a89b155784a7323b135778677a5ca
C52 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\EXAMPLE_s06_zero_digests\RELEASE_P7_S06_LATER.json | bec39714c0e1f7f33ae5558302871676041092577daac4106d4134335196fdeb
C53 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 147 | contains "另核构造／伪真值"
C54 | line | T5\cl807_wayformer_noise_production\code\cl807_gates.py | 18 | contains "from wfledger.scoring import read_label, score_ledger, score_window"
N01 | nocode | state at writing, from my own observer on 241; rounding arithmetic 27,528 / 16 = 1,720.5
N02 | nocode | arithmetic: R = 31 x 96,660, D = total - S0 - R; 3 x 103.4 GB; (3.15 + 6.15) M rows against 3.0 M per set; the one to two hours are a guess, not a measurement
```
