# CL1020-30 batch 1: seed 06 P6 release package, P7 segment 1 (formal xy30 reference) release package, and the 241 GPU1 waiter armed; neither formal step has run [C01][C02][C03]

Tier 1 - if this is wrong P7 uses the wrong weights, or GPU1 stays idle after the fit; recovered by: nothing formal has run, each formal step still needs its own release [C01].
Action: run [C04][C05]

Written {{NOW}}, session 「Wayformer WOMD 缓存构建执行」, for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C06].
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
