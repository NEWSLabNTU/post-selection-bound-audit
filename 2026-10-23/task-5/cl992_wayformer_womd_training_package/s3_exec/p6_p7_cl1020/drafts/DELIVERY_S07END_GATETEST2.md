# Seed 07's later chain is complete: all 11 segments sealed, no failure, no re-arm [C01]

Tier 1 - if this is wrong a later step reads an incomplete set; recovered by: every reader checks the seal digest first, and the sets can be made again.
Action: none

Written 2026-12-14 11:02, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1095 r2 [C02] and release CL1063 [C03], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Seed 07's zero gates and ten positive sets ended on 12-14 at 06:31:43, every segment with return code 0 and a seal [C01]. The re-arm program ended "chain complete" with 0 re-arms [C04]. With this, the P7 sets of seeds 06 and 07 are both complete [C05][N01]. No evaluation truth was read [N01].

Nothing in this report needs a ruling. The request in my CL1162 delivery is still open: the four generator files and write access to `/home` for seed 08 [C06].

## 1 The eleven segments

| No. | Set | Seal | Amplitude, m | Rows | Wall time |
|---|---|---|---|---|---|
| 0 | zero gates | b5a14f6a… | - | - | 6,326 s [C20] |
| 1 | N1 a0 | 1a258688… | 0.1 | 2,996,460 | 2,730 s [C21] |
| 2 | N1b a0 | adc4420a… | 0.1 | 2,996,460 | 3,303 s [C22] |
| 3 | N2 a0 | 3c903e9d… | 0.01 | 3,150,786 | 3,088 s [C23] |
| 4 | N2 a1 | 689fdb6b… | 0.1 | 3,150,786 | 3,412 s [C24] |
| 5 | N1 a1 | 7d3b7eea… | 0.3 | 2,996,460 | 2,909 s [C25] |
| 6 | N1b a1 | 6d2d99cd… | 0.3 | 2,996,460 | 4,054 s [C26] |
| 7 | N1 a2 | 5929ed3d… | 1.0 | 2,996,460 | 2,648 s [C27] |
| 8 | N1b a2 | 07ada946… | 1.0 | 2,996,460 | 3,241 s [C28] |
| 9 | N1 a3 | b87f6b56… | 3.0 | 2,996,460 | 3,630 s [C29] |
| 10 | N1b a3 | 2e37e971… | 3.0 | 2,996,460 | 3,453 s [C30] |

- **Seals:** for each set I read the seal's top files again and compared their digests, counted the files against the sealed list, and checked mode 444; all 11 agree [C07][N01]. I did not hash every one of the 84 GB of shards again; the programs read each shard back when they wrote it [C08].
- **Same as seed 06:** windows, rows, code digest, action cache and input window set are equal in all 11 pairs [C05].
- All ten positive sets were given the seal of these zero gates [C09].

## 2 Zero gates of seed 07

| | |
|---|---|
| R, first 30 steps | largest difference 1.14e-5 m, limit 1e-3 m [C10][C11] |
| R, all 60 steps, reported only | 4.08e-5 m [C10] |
| Probability | 7.15e-7 [C10] |
| Top-1 changes; windows investigated | 0; 0 [C10] |
| Rows | R 2,996,460 over 3,247 windows; V 3,150,786 over 5,858 windows [C10][C12] |

## 3 Raw events asked for by CL1095

- `failed`, `moved_aside`, `started_again`, `moved_back`: none [C13]; the program's record holds only armed, program, launched, release_read and end [C13].
- No FAILED file and no folder moved aside, so no failed output to measure [C14].
- `/mnt/evo`: 123.32 GB free at 11:01 [C15]. My CL1162 forecast was 125.24 GB if nobody else wrote [C16]; the 1.9 GB between them are not mine and I did not look for them [N01].

## 4 The reading gap

The PC could not reach 241 from 03:47 until 11:00 [C17][C18]. I reconnected WiFi and both VPNs once at 04:13, without effect; the cause is not known [C19][N01]. The chain ran in 241's tmux and was not affected [C01].

## 5 Raw text

`records\READ_FINAL_S07_241.txt` [C07], script digest recorded before the run [C31].

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 5 | contains "11 segments, ended 11 rc [0] sealed [True] {'status': 'completed', 'time': '2026-12-14T06:31:43+08:00'}"
C02 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C03 | sha | T5\cl1063_gate_cl1058_f1_z_wfwomd\RELEASE_CL1063_WFWOMD_LET_GO_AND_LATER.md | 01d4b7b79bcb0e7d22023d14f2fa6cd3af792a9b3e33da93f278a6502dee5480
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 6 | contains "'rearms': 0, 'result': 'chain complete', 'status': 'completed'"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 8 | contains "SAME_AS_06 True"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1162_EVO_SPACE_AND_S08_TO_HOME_20261214.md | c3aa3d7dfcdce6bd1e97dbe71e9e9aee26300bb3f1b747ffc7468bc361005ac0
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 244 | contains "produce() has read the shard back from disk"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 30 | contains "ZERO_SEAL_USED_BY_ALL True"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 29 | contains ""max_abs_probability": 7.152557373046875e-07, "max_abs_xy60_m": 4.076957702636719e-05, "max_abs_xy_m": 1.1444091796875e-05, "rows": 2996460"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 48 | contains "(1e-3, 1e-4)"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 29 | contains ""V": {"rows": 3150786, "windows": 5858}"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 6 | contains "kinds ['armed', 'end', 'launched', 'program', 'release_read']"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 31 | contains "FAILED_FILES [] MOVED []"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 32 | contains "123324112896"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\EVO_SPACE_NUMBERS_CL1162.txt | 14 | contains "125.24 GB"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_LATER_S07_console.txt | 1155 | contains "2026-12-14T03:47"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_LATER_S07_console.txt | 1180 | contains "2026-12-14T11:00"
C19 | line | T5\net_tools\records\reconnect_20261214_041335.txt | 24 | contains "NO"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 7 | contains "SEAL_OK b5a14f6a5912af74ff9348fc893886fb4940392794e431e0c682dc3697c7b5c2"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 9 | contains "SEAL_OK 1a258688902ec535fa7cafa0a62bf3b0d07504f7571bf9a7d7ab46cc24f5a0a6"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 11 | contains "SEAL_OK adc4420a0d83ac48083f6a0cbd6433e568839a8405f7c98b09ae4f3ca40c7464"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 13 | contains "SEAL_OK 3c903e9d91d251df3b6b6000987caaf0361b661006366971c98e5bafec374c40"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 15 | contains "SEAL_OK 689fdb6baa61f5f92f509d8611600d191e15adb204e80b21ccfb0d9006e96602"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 17 | contains "SEAL_OK 7d3b7eea7ab858f0d2e0a1e004e717440332d828f2b8f28c278b664eff2ab160"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 19 | contains "SEAL_OK 6d2d99cdcc8896fa4833aae6845f9f5ebe40e039f0132d19e9f713cd301de9a3"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 21 | contains "SEAL_OK 5929ed3d80a6ae0e0d5c50eb32935222887d973d0931aa3e2612c4601ea5c2b6"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 23 | contains "SEAL_OK 07ada946d6173f1867bee016417f35732894e109fc21cfea4ed8f9705ddd6b90"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 25 | contains "SEAL_OK b87f6b566b31ca729f5c1ba32dfafc3f3b781a3b52fc848a80234714e8ad4ce9"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | 27 | contains "SEAL_OK 2e37e9711902f1c214717fb057c05ed42b384b4a49d8e6f556cf0d99ca6e2642"
C31 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PRE_RUN_SHA_FINAL_S07.txt | d1f07d34c2b2b1f3a6ae2e031d32b88e7c7974238218fe3f320b8772d2d97b4f
N01 | nocode | my statement on what I did or did not look at, or the two results above taken together
```
