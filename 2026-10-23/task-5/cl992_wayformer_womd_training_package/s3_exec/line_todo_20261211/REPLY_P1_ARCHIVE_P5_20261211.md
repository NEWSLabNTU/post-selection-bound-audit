# CL992 Wayformer WOMD: reply on P1 scripts for 07/08, checkpoint archive, and whether P5 reads validation futures

Tier 1 - if this is wrong a P1 check reads the wrong root, an archive copy is planned on a wrong basis, or P5 starts while it reads evaluation futures; recovered by: nothing here archived, built or started anything; P5 stays held until the coordinator answers [C01].
Action: read-only [C02][C03]

Written 2026-12-11 15:42, session 「Wayformer WOMD 缓存构建执行」 (side B executor), for 科研（6）, skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C04]. Basis: the coordinator's message of 12-11, saved verbatim [C05].

## 1 P1 scripts for seeds 07 and 08

- Made from `DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh` (c82ef1ec...) [C06] by replacing `s20261006` with `s20261007` / `s20261008`; the 06 script names the seed in one place, line 7 [C07].
- Diff, stored with both digests in `p1\DIFF_P1_06_TO_07_08.txt` [C08]: one changed line each, line 7, the training root path [C09][C10]. No other byte differs.
  - `p1\DRAFT_READ_P1_WAYFORMER_WOMD07_142.sh` 3f4626d3... [C02]
  - `p1\DRAFT_READ_P1_WAYFORMER_WOMD08_142.sh` fc10ca29... [C03]
- Run once each on 142, read-only, 15:40: 07 printed `WAIT_FINAL_RECEIPT 52`, exit 0 (#2611) [C11]; 08 exited 1 with `FileNotFoundError` on `womd-s20261008-v1/RUN_LINEAGE.jsonl` (#2612) because 08 has not started [C12][C13]. The 06 script behaves the same on a missing root; run the 08 script only after 08's run_end [C12].

## 2 Checkpoint archive

No precedent on this line: 06 has not finished, and every line file leaves the archive method to a dispatch [C14][C15]. The nearest precedent is CL237 (nuPlan formal seeds, 11-17): final checkpoint and lineage on the PC, in a read-only directory on 243 and in a private GitHub repository, plus all intermediate checkpoints on 243 [C16][C17].

Proposal, per seed, after its P1 prints `P1_TERMINAL_CKPT_VERIFIED`:
1. Leave the training root on 142 as it is; nothing moved or deleted.
2. Terminal set = epoch-150 checkpoint (182,661,120 B allocated [C18]), `RUN_LINEAGE.jsonl`, `run_end_record.json`, the formal config and application, the launcher's stdout/stderr, the P1 output; a `SHA256SUMS.txt` written on 142.
3. Copy 1 on the PC under `T5\cl992_wayformer_womd_training_package\archive\<root_id>\` (P6 relays through the PC anyway [C19]); check every file against the 142 list.
4. Copy 2 on 243 in a new read-only directory beside the CL237 one, `/mnt/disk1/thsxw/unitraj_av2_v1/backup/womd_wayformer_formal_ckpt_<date>/`, by PC relay (142 to 243 connectivity not checked; CL237 found 241 to 243 refused [C20]); `sha256sum -c` there, then `chmod -R a-w`.
5. Not proposed: the GitHub copy, because one checkpoint is 182.7 MB and GitHub refuses single files above 100 MB without LFS (GitHub's documented limit; not tried on that repository).
6. Open choice: all 150 checkpoints of each seed on 243 as CL237 did; that is about 27.4 GB per seed (150 x 182,661,120 B, inferred), and 243's free space has not been read on this line.
Needs: a dispatch with write scope (PC archive folder, 243 backup folder) and a df read on 243 first.

## 3 Does P5 read future frames of the validation shards?

The Wayformer P5 producer itself is not located on this line [C21]. The registration says the evaluation set is converted and windowed "as CL196 did" [C22][C23]; so I read the CL196 code, read-only. **Yes: as written, it reads future frames.**
- **Future valid bits as a window filter.** `convert_shards_stage0.py` line 57 computes `sdc_score_valid` from the ego's states 21-50 (the future frames) [C24]; `window_candidates_stage0_v2.py` line 127 drops every window where it is false [C25]. That filter is part of the registered window rule.
- **Future frames stored.** `convert_shards_stage0.py` line 61 converts the whole scenario, line 68 asserts that every state field (position, velocity, heading, size, valid) has one entry per timestamp (91 frames), and line 73 writes it to the per-scenario pickle [C26][C27][C28]. The converted files therefore hold future coordinates.
- **Where the future is not used.** Ranking and slots use frame 20 and frames 0-20 only (`window_candidates_stage0_v2.py` lines 70, 75-76) [C29]; before any UniTraj preprocessing the code zeroes frames 21 onward and cuts dynamic map states to 21 frames (lines 148-154; `verify_native_tensors_stage0.py` lines 34-37) [C30][C31].
- Consequence under the coordinator's rule: P5 waits until 08 has finished (about 12-15). Whether valid bits alone count as "future truth" is the coordinator's call; the stored coordinates in the converted files do. P5 is not started.

## 4 P7

Noted: the 241 card for P7 comes after the first Wayformer nuPlan round, scheduled by 科研（7）.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
READ   | pc  | T5\cl205_womd_training_registration
READ   | pc  | T5\cl196_womd_probe_stage0
READ   | pc  | T5\cl237_checkpoint_backup
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\records\MESSAGE_2026-12-11_SCIENCE6_TODO_REPLY.txt | 2 | contains "在答复之前 P5 不启动"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\p1\DRAFT_READ_P1_WAYFORMER_WOMD07_142.sh | 3f4626d39161709f5eadbe1c5b4255ef1874329a359791183e0082d7aaee4915
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\p1\DRAFT_READ_P1_WAYFORMER_WOMD08_142.sh | fc10ca29ce7fe0f1ee057d8c80d096dde261161dce45456a0170433b0098350b
C04 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\records\MESSAGE_2026-12-11_SCIENCE6_TODO_REPLY.txt | 4d2440601c53529b14d682b738cb191bc5169ee79fd0fb7b25704f16e95e8f82
C06 | sha | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | c82ef1ec973cc62a03f2907d4088265d340e8e1a77ab51e13178c7c00ed5cfa5
C07 | line | T5\cl992_wayformer_womd_training_package\DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh | 7 | contains "root=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1').resolve()"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\p1\DIFF_P1_06_TO_07_08.txt | 5aa272c1c349ea55139187a521f077058cf3a2df4c3c3216569ebe7bb50e6739
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\p1\DRAFT_READ_P1_WAYFORMER_WOMD07_142.sh | 7 | contains "root=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261007-v1').resolve()"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\p1\DRAFT_READ_P1_WAYFORMER_WOMD08_142.sh | 7 | contains "root=Path('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1').resolve()"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\records\SSH_2611_stdout.txt | 1 | contains "WAIT_FINAL_RECEIPT 52"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\records\SSH_2612_stderr.txt | 7 | contains "FileNotFoundError: [Errno 2] No such file or directory: '/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/RUN_LINEAGE.jsonl'"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\records\SSH_2612_meta.json | 7 | contains ""rc": 1,"
C14 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 76 | contains "估不了：归档方式由派发定"
C15 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 177 | contains "估不了（归档方式由派发定）"
C16 | line | T5\cl237_checkpoint_backup\REPORT_CL237.md | 1 | contains "三颗 nuPlan 正式种子 checkpoint 备份（本机 + 243 + GitHub 私有仓库）"
C17 | line | T5\cl237_checkpoint_backup\REPORT_CL237.md | 28 | contains "/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17/"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2608_stdout.txt | 10 | contains ""allocated_bytes": 182661120"
C19 | line | T5\cl992_wayformer_womd_training_package\SCHEDULE_WAYFORMER_WOMD_20261206.md | 81 | contains "142 → 本机 → 241"
C20 | line | T5\cl237_checkpoint_backup\REPORT_CL237.md | 57 | contains "Permission denied (publickey,password)"
C21 | line | T5\cl992_wayformer_womd_training_package\PREP_WAYFORMER_WOMD06_POSTTRAIN_20261210.md | 9 | contains "P5 dispatch and approved build path not located"
C22 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 49 | contains "照 CL196 的 `windows.jsonl` 生成逻辑"
C23 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 52 | contains "评估集转换照 CL196 的做法（不调用 `update_summaries`）"
C24 | line | T5\cl196_womd_probe_stage0\convert_shards_stage0.py | 57 | contains "sdc_score_valid=(len(sdc.states)>50 and all(s.valid for s in sdc.states[21:51])),"
C25 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 127 | contains "if not row['sdc_score_valid']: exclusions['sdc_invalid_or_missing_frames21_50']+=1;continue"
C26 | line | T5\cl196_womd_probe_stage0\convert_shards_stage0.py | 61 | contains "converted=convert_waymo_scenario(scenario,'v1.1')"
C27 | line | T5\cl196_womd_probe_stage0\convert_shards_stage0.py | 68 | contains "assert all(len(track['state'][key])==identity['timestamps'] for key in STATE_FIELDS)"
C28 | line | T5\cl196_womd_probe_stage0\convert_shards_stage0.py | 73 | contains "pickle.dump(value,f,protocol=pickle.HIGHEST_PROTOCOL)"
C29 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 75 | contains "['position'][:21]"
C30 | line | T5\cl196_womd_probe_stage0\window_candidates_stage0_v2.py | 151 | contains "for state in track['state'].values(): state[21:]=0"
C31 | line | T5\cl196_womd_probe_stage0\verify_native_tensors_stage0.py | 35 | contains "for state in track['state'].values(): state[21:]=0"
```
