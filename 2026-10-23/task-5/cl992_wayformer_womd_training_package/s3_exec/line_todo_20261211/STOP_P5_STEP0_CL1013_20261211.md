# CL992 Wayformer WOMD P5, step 0 under CL1013: no digest-bound Wayformer window list; stopped before writing the build script

Tier 1 - if this is wrong P5 is built on a window set other than the registered one, or waits for nothing; recovered by: nothing was written for P5, nothing ran on any server [C01].
Action: none

Written 2026-12-11 16:22, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（7）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C02].
Received: `DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.md` 987d0380...; its receipt ends `RESULT: PASS` on those bytes [C03]. Read: sections 2 and 3 and the claims, as asked.

## 1 Section 3 (checkpoint archive)

Noted, nothing to do now: terminal set in two copies (PC, read-only directory on 243), no GitHub, the 150 intermediate checkpoints stay in the 142 training root; the write dispatch follows 06's P1 pass and tomorrow's read-back [C04].

## 2 Section 2, step 0: window list by digest

- MTR's evaluation build binds `cache/WINDOWS.jsonl` of CL250, SHA-256 cde6c99c..., and refuses unless it holds 5,858 unique keys [C05][C06].
- This line has no window list bound by digest. Its files give only the count: "AutoBot WOMD final 5,858 scenes" in the design page and "5,858-window evaluation input built on 241" in the ledger snapshot cited by the package [C07][C08]. The Wayformer registration v1.0 covers training only and leaves analysis and reading order to module v0.4 [C09]; the module file names no window list (searched for the digest, the file name and the count; no hit) [N01].
- So the two cannot be compared by digest. The section says to stop and ask if they differ; an absent binding is not an equality, so I stop here.

Question 1: is CL250 `WINDOWS.jsonl` cde6c99c... the registered window list for Wayformer WOMD P5? If yes, a line naming it (with its digest) in a dispatch is enough for step 0 to pass.

## 3 What the script and rehearsal will also need (not started)

- An access block: 241 read of the converted validation scenes and of CL250's `WINDOWS.jsonl`; 241 read of the converted training shards for the rehearsal; 241 write in a new folder of this line; the CL250 access-log file for the "build, not a read" entry; and which wrapper reaches 241 for this line.
- One fact already in hand for the refusal rule: CL196 ran the native UniTraj AutoBot dataset class (same `base_dataset.py` as Wayformer, c190bd89...) on 200 windows with frames 21 on set to zero, and every one kept the ego as centre (`center_objects_id == sdc_id` asserted) [C10][C11]; that run blocked `postprocess`, which the Wayformer build will block the same way [C12].

Question 2: the access block and wrapper for 241.

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\records\MESSAGE_2026-12-11_SCIENCE6_TODO_REPLY.txt | 2 | contains "在答复之前 P5 不启动"
C02 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C03 | line | T5\cl1013_coord_answers_mtr08_wfwomd\CLAIMS_DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.txt | 2 | contains "draft sha256 after fill: 987d038076778103b131ded569fa2c363c844c4aa0d7c41e140564f9b683a6db"
C04 | line | T5\cl1013_coord_answers_mtr08_wfwomd\DECISIONS_CL1013_MTR08_OOM_WFWOMD_P5_ARCHIVE.md | 29 | contains "归档的写入派发在 06 的 P1 打出终点核对通过之后给"
C05 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 36 | contains "WINDOW_SHA = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'"
C06 | line | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | 50 | contains "len(wanted) != 5858"
C07 | line | T5\cl992_wayformer_womd_training_package\DESIGN_WAYFORMER_WOMD_20261206_r2.md | 68 | contains "最终场景 5858 个"
C08 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 353 | contains "5,858 窗评估输入在 241 建"
C09 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 27 | contains "本登记只管训练"
C10 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 42 | contains "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
C11 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 168 | contains "assert str(output['center_objects_id'])==identity['sdc_id']"
C12 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 49 | contains "raise RuntimeError('Stage0 must never invoke future-derived difficulty/type postprocessing')"
N01 | nocode | absence from a text search of the line folder and the module v0.4 file for cde6c99c, WINDOWS.jsonl, 5,858 and 5858, made 12-11 in this session
```
