# CL1020-30 batch 1: seed 06 P6 release package, P7 segment 1 (formal xy30 reference) release package, and the 241 GPU1 waiter armed; neither formal step has run [C01][C02][C03]

Tier 1 - if this is wrong P7 uses the wrong weights, or GPU1 stays idle after the fit; recovered by: nothing formal has run, each formal step still needs its own release [C01].
Action: run [C04][C05]

Written 2026-12-12 16:12, session 「Wayformer WOMD 缓存构建执行」, for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C06].
Answers dispatch CL1020-30 (96ef0939...) and supplement CL1020-30a [C07][C01].

## 1 Status read (2026-12-12 15:32, read-only)

| Item | Observed |
|---|---|
| Seed 06 | finished, 150 epochs, step 570150; terminal checkpoint c42d9f59..., 182,659,548 bytes; run end record present [C08][C09] |
| Seed 07 | 102 of 150 epochs complete [C10] |
| Seed 08 | 30 of 150 epochs complete, PID 778564 on 142 GPU1 [C11][C12] |
| 241 GPU1 | the nuPlan fit PID 3628197 (6,286 MiB) and one process of another user; the fit's `EXIT.json` was absent when the waiter was armed at 16:10 [C13][C03] |
| P7 producer for this model | none found for WOMD in the folders I may read; the CL807 code (Wayformer, nuPlan) is the base [N01] |

## 2 P6 release package, seed 06

What moves: 33 files named in `p6_s06\MANIFEST.json` (56d8bcb4...): the terminal checkpoint, two configs, 17 UniTraj source files, 13 entry files. The digests of the 30 code files come from the formal config 23f46c40... itself [C14][C15][N02].

| Step | Where | What |
|---|---|---|
| 1 | 142, read-only | `p6_s06\emit_142.sh` (bf747dc8...): compares the 33 digests first; on any difference it sends nothing, otherwise one tar [C04][C19] |
| 2 | PC | `make_p6.py chunks`: checks every member against the manifest again, cuts 32 MiB chunks [C16] |
| 3 | 241 | `append_NN.sh`, then `finish.sh`: each chunk checked on arrival; unpack; read every file back; `LANDING_RECEIPT.json` in `wf_p6_cl1020/s06` [C17] |
| 4 | 241, CPU | `release_s06\preflight_241.sh` (5aeaf7e0...): strict load of the real checkpoint into the moved source, 8 windows; stores no prediction [C18] |

Rehearsed with a 40 MB stand-in: a wrong digest sent nothing; a gap and a damaged chunk were refused; a repeated chunk was recognised; three files landed and read back; a second finish was refused [C19][C20][C21][C22][C23][C24]. 142's own python3 ran the sender on one permitted 843-byte config, once accepted and once refused [C25][C26].
One defect of mine on the way: Git Bash rewrote the 241 root, so the first eight landing calls stopped before touching the disk (TypeError). The root is now a constant in the tool; the first version is in `superseded\` [C27].

**Items for the P6 release:**
1. Seed 06, the manifest digest 56d8bcb4... and the sender digest bf747dc8... [C14][C04].
2. **Two more read paths on 142**, outside the current access block: `/home/thsxw/wf_train/entry` and `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj`. The training code is there, not under `/tmp3/thsxw_wf/womd_v1` [C28][C29].
3. Write on 241: `/mnt/evo/thsxw/womd_eval/wf_p6_cl1020/s06`.
4. Step 4 on the CPU, including its parameter file `wf_p7_cl1020/preflight_s06.json`.
5. Copies that stay: the checkpoint bytes also remain in the 142 wrapper log, in the 241 wrapper log (as chunks) and in `s3_exec`, because nothing is deleted.

## 3 P7 segment 1: formal xy30 reference

`code\p7\ref_xy30.py`: the unchanged scene S0 of all 5,858 windows from the P5 cache, in UTF-8 byte order of `scenario_id` from 0, batch 128, float32, deterministic [C30][C31][C46]. It stores six modes of 60 steps, the first 30 xy, six probabilities and Top-1, then reads the set back and seals it [C30][C31]. It also reports, without gating, two repeat passes: the same batches again, and one window per batch [C32].

**Version used:** CL807's R (slots in registered input order) is the one that fits the module: module line 142 asks for the zero-amplitude check on every row with the same two limits, 1e-4 m and 1e-3 m, and names no re-sorted version. S is not produced [C33][C34].

**Rehearsal on 241, CPU, stand-in weights: 44 of 44 checks passed** on the armed code (manifest 1af7b766...) [C02][C35]:

| Dispatch item | Evidence |
|---|---|
| Seal integrity | a changed byte, an added file, a missing file and a rewritten seal are each refused; the intact copies pass [C36][C37][C38][C39] |
| No rerun on failure | eight kinds of failure: recorded, not sealed, and a second start refuses [C40] |
| Waits when the card is busy | 13 situations in which it did not start, among them another user's process, our own process, too little free memory, a half-copied release, and other code in the release [C41][C42] |
| Both card rules | `no_process` and `ours_absent_free` each waited and each launched in their own cases [C43][C44] |
| Numbers | stored values agree with a separate calculation to 1.2e-6; the real P5 cache was read for all 5,858 windows [C45][C46] |

Not covered by the rehearsal: the real model source and weights (they arrive with P6; step 4 above is the first contact) and the GPU itself [N03].

## 4 The waiter

Armed 2026-12-12 16:10:03 in tmux `wfp7_s06` on 241, PID 260014, work folder `wf_p7_cl1020/waiter_s06` [C03]. It starts segment 1 when the fit's `EXIT.json` exists, the release file is in place and the released card rule holds on two readings 60 s apart. It tests that `EXIT.json` is present and does not open it, so a failed fit also opens the gate [C52]. It signals no process [C47]. It does not survive a reboot of 241.

**Order to release:** P6, then the CPU preflight, then one of the two P7 drafts, placed by the matching `place_release_*_241.sh`. If the P7 release is placed before P6 has landed, the one attempt is used up as a failure [N03].

## 5 Decisions I need

1. **Card rule (owner).** Another user's process has been on GPU1 at both readings today, so under `no_process` P7 may never start [C13][C48]. My recommendation is `ours_absent_free` with 28,000 MiB: CL807 measured 27,913,093,120 bytes (26,620 MiB) reserved for this architecture at batch 128 on 142, which leaves 1,380 MiB for the CUDA context and differences between the cards. At 16:10 the card would have had 29,146 MiB free without our fit [C49][C48][N04]. If the other process grows during the run, segment 1 can run out of memory; it would then stop as a failure and would not be run again without a ruling.
2. **Candidate objects for batch 2 (coordinator).** The P5 cache holds the 32 native slots and no further object [C50]. The replacements, all N1/N1b rows and the N2 rows need the objects beyond them, with the same projection [N05]. Please add read access to `/mnt/evo/thsxw/womd_eval/formal_v1/converted` on 241, with the future cleared and the access logged as in P5 [N05]. I would extend the P5 builder to keep the objects it now drops.
3. **What V compares with (coordinator).** Module line 142 asks that zero-amplitude N2 reproduce the stored action fields bit for bit [C33]. Segment 1 stores S0 and no other action, so V needs the formal ledger of all actions (S0, deletions, replacements) [C30]. I propose to add that ledger as P7 segment 2, before any positive set. It depends on item 2.

Until items 2 and 3 are answered, the ten positive sets cannot be rehearsed on real inputs. I continue with the producer on stand-ins.

## 6 Scope

- Read for this task outside the block of 30a: `/mnt/evo/thsxw/unitraj_av2_v1` on 241 (the interpreter only), as release CL1014-05 allowed for P5; please confirm it for P6 and P7 [C51].
- 142: status and one config read; nothing written there. No evaluation truth was opened. Nothing was deleted and no process was signalled [N06].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl308_womd_noise_controls_presealing
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\records\bundle_s07\candidate_01\wfledger
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30A_WFWOMD_PATHS_AND_ANSWERS.md | c46668b15486d1adf7f76a623b713ee65747fa3b6104357f8fbab3a857332af1
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 80 | contains "RESULT PASS 44/44"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_console.txt | 42 | contains ""fit_exit": false, "kind": "state", "ready": false, "release": "no release file with sidecar""
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s06\emit_142.sh | bf747dc853f4fad9f1669ddb8bbc41d2824b910392cd7faf55e1afd2d64c22d9
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\arm_241.sh | de8c7811251a22b8f6653c1da8e8e6c94a6e11561f2131865437d628b6a144b7
C06 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C07 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_30_WFWOMD_P6_P7_ARM_241GPU1.md | 96ef0939d4a86f39828ebaf78f616f7c456c961bc02773e0f523ab22fbaec908
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 64 | contains ""notice": "the target epoch was reached"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 66 | contains " "run_identity": "womd-s20261006-v1","
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 112 | contains "CHECKPOINTS 102"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 124 | contains "CHECKPOINTS 30"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 42 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 778564, 33060 MiB"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_241_console.txt | 31 | contains "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, 3628197, 6286 MiB"
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s06\MANIFEST.json | 56d8bcb47ffbc3497d7bf01e5519d8cd15993c5774a3e7675772b4611b42a122
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_womd-s20261006-v1_with_womd_application.json | 23f46c40749d08c70c0a89b54c987c207cb3569924548a421114a18a56a5a86f
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p6\make_p6.py | 39536e56e73981b2d29bbcc16a194ea7d5dfd9fe4a43fcece73c027a2f9c4a15
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p6\land.py | 4682de6dca8c8e9438965d0d5f36445db869aefd30b7dbfd6291a40bca2d6f21
C18 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\preflight_241.sh | 5aeaf7e00ea935a99b416a9f1b7ce85e84d82cac139864c8f3865253658eea60
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 3 | contains "CALL 241 #7008"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 13 | contains "this chunk starts at 33554432"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 14 | contains "REFUSED chunk bytes differ on arrival"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 15 | contains "CHUNK_ALREADY_THERE offset=0"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 18 | contains "LANDED files=3"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 19 | contains "REFUSED a landing receipt exists"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 20 | contains "EMITTED files=1 bytes=843"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 21 | contains "CALL 142 #2676"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P6_calls.txt | 4 | contains "CALL 241 #7009"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 198 | contains "84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955  /home/thsxw/wf_train/entry/train_entry.py"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_womd-s20261006-v1_with_womd_application.json | 1236 | contains "UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml"
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | 107 | contains "ids = sorted(cache.keys(), key=lambda s: s.encode('utf-8'))"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | 150 | contains "passes = {'same_batches_again': blank(), 'one_window_per_batch': blank()}"
C33 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "V：零幅 N2 存储动作字段逐位相同"
C34 | line | T5\cl807_wayformer_noise_production\DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 47 | contains "R 与 S 是两份逻辑产物"
C35 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_console.txt | 38 | contains "1af7b7669f3597777890b5bd064bab827f2ce8945329aac75c22e673ae9ff076  /mnt/evo"
C36 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 56 | contains "CHECK seal_refuses_byte_changed                    PASS"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 58 | contains "CHECK seal_refuses_file_added                      PASS"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 60 | contains "CHECK seal_refuses_file_missing                    PASS"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 62 | contains "CHECK seal_refuses_seal_rewritten                  PASS"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 73 | contains "CHECK f8_disk_floor                                PASS"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 34 | contains "CHECK w01_nothing_there_only_waits                 PASS"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 46 | contains "CHECK w13_vanished_pid_rule_ours_only_waits        PASS"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 47 | contains "CHECK w20_launches_and_seals                       PASS"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 63 | contains "CHECK w21_launches_beside_foreign_process          PASS"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 52 | contains "CHECK values_match_independent_calculation         PASS max 1.16e-06"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7_02_console.txt | 77 | contains "CHECK full_real_cache                              PASS"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 8 | contains "It sends no signal to any process and deletes nothing."
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ARM_241_console.txt | 14 | contains "9747MiB /  32607MiB"
C49 | line | T5\cl807_wayformer_noise_production\final_delivery_20261203\FINAL_EVIDENCE.json | 845 | contains ""peak_reserved_bytes": 27913093120"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p5_phase_b_cl1014\code\build_eval_wf_b.py | 48 | contains "OBJ_SHAPE = (32, 21)"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 102 | contains "state = dict(fit_exit=os.path.lexists(cfg['fit_exit']))"
C51 | sha | T5\cl1014_wfwomd_p5_and_n0_gates\RELEASE_CL1014_05_P5_PHASE_B.md | 9974f691d75c1681094850098f91231040de1cc983eaa50c60df520636e00ca4
N01 | nocode | result of my own reading of the permitted folders
N02 | nocode | file counts from the manifest generator
N03 | nocode | consequence of the program text and of what was rehearsed
N04 | nocode | arithmetic: 27,913,093,120 / 1,048,576 = 26,620; 28,000 - 26,620 = 1,380; 32,607 - 9,747 + 6,286 = 29,146
N05 | nocode | reading of wfledger history.py: the candidate pool is built from objects outside the native slots
N06 | nocode | own conduct in this task
```
