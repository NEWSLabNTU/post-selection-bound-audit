# CL992-S3 phase B preparation record 02: plan r2 recorded, P5 producer passed read-only on 142, rehearsal 39 of 39; 241 still not contacted

Tier 2 - if this is wrong we lose a phase B round on 142 with a plan that does not hold; recovered by: nothing has been written on any server in phase B, and the go record is written before the first write [C01].
Action: read-only [C01][C02][C03][C04]

Written 2026-12-06 19:10, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C05].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: the dispatch [C06], supplement 01 [C07], the acceptance of phase A [C08] and preparation record 01 [C09].

- Inputs: the governing records; the CL211 originals under `T5\cl211_womd_train_repilot\full_code\`; 241 wrapper log #6112 (CL211's resolved config of 00008, read in phase A); 142 wrapper log #2178. Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (plan r2, scripts, `records\`, `rehearsal_r2\`, `diffs\`). Downstream use: phase B runs under plan r2 once 241 is reachable again; the reviewer rules on record 01 section 2 (P10) before P10 runs. Possible spend: none.

## 1 State at the time of writing

1. Nothing has been written on 142 or 241 in phase B. The one 142 call of this round, #2178, ran from 19:03:57 to 19:03:58 [C13][C14]. Its script runs three modules from memory in print-only mode; it printed that `/tmp3/thsxw_wf/womd_v1` was absent before and after [C15][C16][C17].
2. 241: no attempt of any kind since the owner's message [C37]. Steps 2, 3 and 7 and the E writer files of acceptance S4 still wait for the owner's notice.
3. Acceptance plan r2, `ACCEPTANCE_PLAN_S3_r2.md`, digest 656a5c7c…, was recorded at 19:02:33, before the first run of any r2 check or producer [C10][C11][C12]. The phase A plan stays as delivered; r2 revises it for acceptance section 3. Every script digest taken at 18:58:26, and the plan's digest, read OK again after all runs of this round [C41][C35].

## 2 P5 producer on 142 (read-only, #2178)

- The three modules executed on 142 have the digests of the PC files: `s3_paths_wf.py`, the phase A `s3_guard.py`, and `s3_config_wf.py` [C18][C19][C20][C21][C22][C23].
- The producer's own asserts passed: `CONFIG_AUDIT_PASS`; the raw differences from the nuPlan baseline are the seven allowed keys; python exited 0; the guard logged no event [C24][C25][C26].
- `s3checks_r2.py p5` on the five printed documents, with CL211's resolved config of 00008 from #6112: RESULT P5 PASS [C27]. Against CL211, the writer-path keys differ in `cache_path`, `train_data_path` and the four Wayformer fields only: `max_num_agents` 15 to 32, `max_num_roads` 256 to 384, `max_points_per_lane` 20 to 30, `method.model_name` autobot to wayformer [C28][C29][C30][C31][C32].
- Limit: that comparison used the S6 stand-in key set, 27 keys from the CL447 Wayformer read config [C32]. At step 4 the key set is derived from the bound `base_dataset.py`, `wayformer_dataset.py`, the E writer and the step-4 `W.CONFIG` dump, and P5 is checked again with it (plan r2 row S6).

## 3 Rehearsal and diffs

- `rehearse_s3_r2.py`: 39 cases written before the run; 39 satisfied, 0 not satisfied, 0 missing; RESULT PASS [C33][C34]. They cover the S1 readers and actions, the step-6 controller (reduce to zero, failed root, partial root, recovery, determinism gate, space pause, missing baseline, CL807 hold, one-reading gate for step 8), S6, P5, P6, P9 relist, P10 and the deploy builder. P5-pass ran on the documents #2178 printed.
- Diffs of the eight copies against their originals are in `diffs\`; `INDEX.txt` names each copy and original with their digests [C36]. Phase A rehearsal results for the `s3checks` subcommands that r2 does not change stand on the `s3checks_r2.py` diff.
- Not exercised before phase B: the P6/P7 writer (needs the E files from 241; its first run is step 4, one scene), the lzf H5 adapter (first run in step 8), the P10 producer (waits for the ruling), and the deploy script on 142 (first write).

## 4 Question to the owner: share folders ending in `_S`

The owner's task message forbids opening or listing folders that end in `_s` [C40]. CL807's seed-06 continuation names a share `N1b_a0_S` [C39]. The CL807 throttle reader applies the folder rule without regard to case until the owner says otherwise, so such a share is not entered [C38].

**My decision and method.** Keep the reader case-insensitive. A seed-07 share ending in `_S` is then left out of the CL807 rate.
**Reasoning.** It keeps to the stricter reading of the rule. If the current share is left out, the controller takes the visible share with the latest commit, whose trailing-hour count is lower [C42]; a count below 0.90 of the baseline gives REDUCE [C43]. With no visible share, the CL807 baseline stays empty while seed 07 is active, which gives HOLD [C45][C44]. Both slow the WOMD build; neither touches CL807.
**Main risk.** Steps 6 and 8 can slow down for no real reason, or hold, while seed 07 writes to `_S` shares [C42][C43][C44]. The owner's word that the rule covers lower-case `_s` alone would change this; the controller configuration would then set `folder_case` to `sensitive` [C46].
**Alternative.** Count `_S` shares from their folder modification times alone, without entering them.

## 5 Order after the owner's notice that 241 is back

As plan r2 section 4: fetch and compare the E files; take `df -B1` and `free -b`; write `s3_exec\phase_a\GO_PHASE_B.md`; deploy to 142; step 2 on 241; MTR baseline in a go supplement; steps 3 to 8; P10 after the ruling.

## 6 Reading record for this file

- In full: `ACCEPTANCE_PLAN_S3_r2.md`; #2178 `meta.json`; `REHEARSAL_S3_r2.txt`; `PRE_RUN_SHA_r2.txt`, `PLAN_DIGEST_RECORD_r2.txt`, `POST_RUN_SHA_CHECK_r2.txt`; `diffs\INDEX.txt`; `s3_config_wf.py`; `make_p5_print_142.py`; `make_deploy_142.py`; `s3_read_all.sh`.
- In part: #2178 `stdout.txt` lines 1 to 8, 1284 to 1298 and the lines a name search returned (document headers, `womd_v1` paths, `guard_events`); lines 9 to 1294, the five printed documents, were read by `s3checks_r2.py p5` and the rehearsal's digest comparison; `rehearsal_r2_out\P5-pass.txt` lines 1 to 49, each cut at 260 characters; `entry_env.py` module-level statements and lines 50 to 60; `train_entry.py` lines 30 to 40, its import lines 37 to 66, and lines 300 to 345; `s3_throttle.py` lines 12 to 30.
- Not read: the eight diffs (counts in `INDEX.txt`); the other rehearsal case outputs (verdicts in the summary).

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Nothing was sent with either in this round.

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_p5_print_142.py | 95c6cca8b1a74cf435836fa43fe504bab8aefc545536d1930d7708ef86b31cec
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\rehearse_s3_r2.py | 4c5124edb898d4ab0d7620e44abe29ffa4168e30fb02aa1806f653b7da3ca159
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_diffs_r2.sh | 7c7da0c157654dd20a549e20a3f534fa7a30e1c3d6d04f1ec50479013d04b04e
C05 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C06 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C07 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C08 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_01.md | 729f9be2a32bb4dd9bf4059d13b846063bf683259b560635098cee5b2a30c14c
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 656a5c7c0bb8da1252f8a298618d5e5f9adca902cee2ed7eaf420bc9e4b41068
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r2.txt | 1 | contains "taken 2026-12-06 19:02:33 +0800 (clock read in this call), before the first run of any r2 check or producer"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r2.txt | 2 | contains "656a5c7c0bb8da1252f8a298618d5e5f9adca902cee2ed7eaf420bc9e4b41068"
C13 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\meta.json | 4 | contains "2026-12-06T19:03:57+08:00"
C14 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\meta.json | 6 | contains "2026-12-06T19:03:58+08:00"
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p5_print_142.sh | 2cd1204dbd28a4234ac1e20104997515d4c6fbbee8292e29e73c58a948b39f4d
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 5 | contains "womd_v1 absent (expected before phase B writes)"
C17 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1297 | contains "womd_v1 still absent"
C18 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 6 | contains "LOADED s3_paths_wf 7afe3883dc88fd2bfa40b91df7557300b79a9b96abcd6cdb5b6c10f729affa3b"
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 7 | contains "LOADED s3_guard fa09b4075cf940d81b38d89153665a3a63096161f1d589a204b9346d84d01dc9"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 8 | contains "LOADED s3_config_wf 07ae2f6f4a784e01842b5f9f348612491d31e6a6996a3e7ea20d544d3a90494a"
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_paths_wf.py | 7afe3883dc88fd2bfa40b91df7557300b79a9b96abcd6cdb5b6c10f729affa3b
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_guard.py | fa09b4075cf940d81b38d89153665a3a63096161f1d589a204b9346d84d01dc9
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_config_wf.py | 07ae2f6f4a784e01842b5f9f348612491d31e6a6996a3e7ea20d544d3a90494a
C24 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1295 | contains "CONFIG_AUDIT_PASS ["cache_path", "exp_name", "h5_path_map", "output_dir", "run_identity", "train_roots", "write_domain"]"
C25 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1296 | contains "python rc=0"
C26 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\stdout.txt | 1292 | contains ""guard_events": []"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 49 | contains "RESULT P5 PASS"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 45 | contains "P5 max_num_agents CL211 -> new observed=[15, 32] expected=[15, 32] OK"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 46 | contains "P5 max_num_roads CL211 -> new observed=[256, 384] expected=[256, 384] OK"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 47 | contains "P5 max_points_per_lane CL211 -> new observed=[20, 30] expected=[20, 30] OK"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 48 | contains "P5 method.model_name CL211 -> new observed=["autobot", "wayformer"] expected=["autobot", "wayformer"] OK"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\rehearsal_r2_out\P5-pass.txt | 16 | contains "writer-path keys compared with CL211 (acceptance S6): 27; differing: ['cache_path', 'max_num_agents', 'max_num_roads', 'max_points_per_lane', 'method.model_name', 'train_data_path']"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r2.txt | 42 | contains "cases=39 written=39 satisfied=39 not_satisfied=0 missing=[]"
C34 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r2.txt | 43 | contains "RESULT PASS"
C35 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POST_RUN_SHA_CHECK_r2.txt | 00fb978af0cc006b929e4b8677fc6ce32908768e6024f122eb0afcb46fccec53
C36 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\diffs\INDEX.txt | ff7c1ae9573f207322b905da1270548981b1015d798b228eda939aec380f1c50
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_241_NETWORK.txt | 2 | contains "241目前网络有点问题，不要尝试连241了，以免触发防火墙，到时候恢复了我再通知你"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 19 | contains "regard to case (so a share folder such as N2_a1_S is not entered) until the owner says otherwise"
C39 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 143 | contains ""reuse_partial_share": "N1b_a0_S""
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_TASK_MESSAGE_2026-12-06_NAME_RULE.txt | 2 | contains "以 _s 结尾或编号后紧跟 s 的文件夹，一律不打开、不列、不 grep"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_r2.txt | 1 | contains "taken 2026-12-06 18:58:26 +0800"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 103 | contains "cur = max(shares, key=lambda n: shares[n]['last_commit_t'])"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 223 | contains "c['rate'] < 0.90 * c['baseline']:"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle.py | 220 | contains "return 'HOLD_CL807_BASELINE'"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 98 | contains "r['cl807'] = dict(active=bool(cr['seed_folders']), seed_folders=cr['seed_folders'], hidden=cr['hidden'], baseline=None, rate=None)"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_controller_wf.py | 93 | contains "folder_case=k.get('folder_case', 'insensitive')"
```
