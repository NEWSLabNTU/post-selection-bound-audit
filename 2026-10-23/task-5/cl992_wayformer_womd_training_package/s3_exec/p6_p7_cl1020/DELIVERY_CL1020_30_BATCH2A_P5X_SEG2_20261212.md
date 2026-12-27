# CL1020-30 batch 2, part A: the P5 build extended to objects beyond 32 slots, and P7 segment 2 (full action ledger), both rehearsed on invented scenes [C01][C02]

Tier 1 - if this is wrong every replacement of seed 06, 07 and 08 is made with a wrong object row; recovered by: the build and the ledger read no label and can be redone [C01].
Action: run [C03]

Written 2026-12-12 16:42, session 「Wayformer WOMD 缓存构建执行」, for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C04].
Answers R1 section 4, items 2 and 3 [C01]. **Nothing formal has run; `formal_v1/converted` was not opened.** Part B (R/V at zero amplitude and the ten positive sets) is not in this file.

## 1 Extended P5 build: ready for your release

- **What changes:** one setting. The native program orders all objects by distance and cuts at 32; the extension lets the order run to its end. Scenes, clearing, projection and bound files are those of P5 [C05].
- **Pool:** every object with a valid frame in 0 to 20, as in `history.py` [C05][C06]. Candidates are the pool minus the 32 slots, in UTF-8 byte order of the object id [C05][C06].
- **Tie to the sealed P5 cache:** for every window, all 14 fields must equal the P5 record byte for byte, otherwise the build stops [C05].
- **Ids:** every row is checked against its object's validity bits and its distance to the ego, both taken from the scene [C05].

| Rehearsal (28 of 28) | Result |
|---|---|
| Pool, slots, candidates and action count, computed from the scenes without the builder | equal, 7 scenes with 1 to 200 objects, 6,272 actions [C07] |
| 12 candidate rows against the unchanged P5 builder on a scene with the ego and that object alone | same bytes [C08] |
| Other futures in the scenes | same cache [C09] |
| P5 value off by one float step; P5 map changed; a future field in P5 | refused [C10][C11][C12] |
| Planted faults: two ids swapped (two versions), ids taken from all tracks, future not cleared | refused [C13][C14][C15][C16] |

Two earlier runs failed on faults of my new program [C17][C18]. The first hid the refusal text; the second had a wrong row count in one of my new checks (the native program pads to all 36 tracks, the pool has 33). I corrected both; the old versions and consoles are kept [C17][C18].

**For the release:** `release_p5x\build_p5x_241.sh` (a41bf22c...) with `PLAN_P5X.json` (320ab585...) inside [C03][C19].
- It reads on 241: `formal_v1/converted`, `formal_v1/cache/WINDOWS.jsonl`, the P5 folder. It writes `wf_p7_cl1020/code_p5x`, `wf_p7_cl1020/action_cache` and a start/end line beside it; the formal access line is yours to write [C01].
- CPU only. One pass over the scenes; a P5 pass took 270 s, so my guess is 10 to 20 minutes with the writing and the reread [C20][N01].
- `/mnt/evo` has 447 GB free; the cache needs about 9 GB plus the candidates [C21][N01].
- The launch script itself passed a syntax check and has not been run [N01].
- The receipt states the exact action count. Until then I cannot give the length or size of segment 2 [N01].

## 2 Segment 2: program ready, parameters after two inputs exist

`action_ledger.py` (c203bb19...) runs the unchanged `write_ledger` of `bundle_s07/candidate_01` on the new cache, batch 128, with the P6 model loader of segment 1 [C22][C23].
It refuses other weights than segment 1's, a changed cache byte, a wrong window count and too little disk [C24][C25]. It rereads every shard and seals once; a failed run is not started again.

| Rehearsal | Result |
|---|---|
| Action kinds | S0 7, D 158, R 6,107 as counted from the scenes [C26] |
| 216 actions recomputed with plain numpy, without the ledger's action code | largest error 1.7e-4 m, smallest real effect 0.39 m [C27] |
| S0 rows against the segment 1 stand-in | no Top-1 change, at most 3.8e-5 m [C28] |

Needed before its release: the SEAL digest of segment 1 and the INDEX digest of the new cache. It also needs a waiter that knows this segment; the armed one knows `reference` alone [C29].

## 3 Comparing the two definitions, as you asked

The pool in `history.py` and the native WOMD order agree: both take any object seen in the history [C05][C06]. I found no contradiction, so I did not stop. Three points for you:

1. **Batching differs.** Segment 1 puts 128 windows in a batch; the ledger puts up to 128 actions of one window in a batch. The module asks to align the producer with the formal xy30 reference [C30]. Segment 2 therefore reports its S0 rows against segment 1 and gates nothing. Please say if you want a limit, for example the 1e-4 m of the R gate.
2. **Objects not visible at frame 20** stay in the pool, as `history.py` has it. I cannot open the AutoBot WOMD ledger folder, so whether that ledger used the same rule is not checked.
3. **Fields without a WOMD counterpart:** `recording_id` = scenario_id, `center_id` = the ego id, `anchor_us` = the time of frame 20 in microseconds, `vehicle_day` = scenario_id, `coverage` = original [C31]. This is my mapping. It enters the window digest, so please confirm it with the release.

## 4 What part B needs

CL807's R version can be used almost as it is [C32]. One file is missing from my access block: the draw kernels it binds by digest, `T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py` (71361670...) [C33]. Please add it as read-only; I have not opened it.
The rebinding changes the window ordinals: CL807 orders the digests of the window keys, the WOMD module orders the raw scenario_id [C34][C35].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s07\candidate_01\wfledger
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 911296a0f00e1209b0748a6d93bbbe51510121f1f2d51a0cff1b2c716c6a28b5
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 49 | contains "RESULT PASS 28/28"
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p5x\build_p5x_241.sh | a41bf22ceb2cbf5e0121ac9264dfe7848a4fee6fe643909dc8408f45a916dafd
C04 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 10 | contains "CHECK b03_pool_slots_candidates_and_counts       PASS actions 6272"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 11 | contains "CHECK b04_rows_equal_native_single_object        PASS 12 objects"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 12 | contains "CHECK b05_other_futures_same_cache               PASS"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 14 | contains "CHECK b07_p5_agent_one_ulp                       PASS"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 15 | contains "CHECK b08_p5_map                                 PASS"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 16 | contains "CHECK b09_p5_future_field                        PASS"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 21 | contains "CHECK m1_last_two_ids_swapped                    PASS"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 22 | contains "CHECK m2_nearest_outside_pair_swapped            PASS"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 23 | contains "CHECK m3_ids_of_all_tracks                       PASS"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 24 | contains "CHECK m4_future_not_cleared                      PASS"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_01_console.txt | 12 | contains "RESULT FAIL"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_02_console.txt | 10 | contains "REFUSED pool size differs from the native rows for Z"
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p5x\PLAN_P5X.json | 320ab5855d6c72a9e80662ed6fca60f08f00c4a13bab81765f45933e8009723a
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\records\LAUNCH_B_241_plain.txt | 2 | contains "BUILD_DONE build_seconds=269.4270896781236"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FACTS_P5X_241_console.txt | 35 | contains "447444504576"
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7s2\action_ledger.py | c203bb19895c51bddb8bcf1120d42ff5c32e9d91130c961e873f5ee6d7bbf789
C23 | sha | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s07\candidate_01\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 30 | contains "CHECK f1_other_weights_than_reference            PASS"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 35 | contains "CHECK f6_disk                                    PASS"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 27 | contains "{"S0": 7, "D": 158, "R": 6107}"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 29 | contains "max error 1.71e-04, smallest action effect 3.91e-01, 216 actions"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P5X_03_console.txt | 28 | contains ""max_abs_xy30_m": 3.814697265625e-05, "top1_changes": 0"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 23 | contains "PROGRAMS = {"
C30 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "逐种子依同一生产者对齐正式 xy30 参照"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | 119 | contains "identity = dict(recording_id=key, anchor_us=anchor_us, center_id=sdc)"
C32 | sha | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C33 | line | T5\cl807_wayformer_noise_production\code\cl807_frozen.py | 13 | contains "FORWARD_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'"
C34 | line | T5\cl807_wayformer_noise_production\code\cl807_forward.py | 46 | contains "ordered = sorted((row['window_id'] for row in rows), key=lambda wid: wid.encode('utf-8'))"
C35 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 145 | contains "用资格过滤前全集按 scenario_id 原 UTF-8 字节序从零编号"
N01 | nocode | my estimates (5,858 windows x 1.47 MB of P5 fields = 8.6 GB; time from the P5 pass) and plain statements of what was not run
```
