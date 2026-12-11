# CL992-S3 phase B steps 6 to 8 delivered: 100 of 100 raw roots written with the 00008 determinism check PASS and P12 PASS [C20][C21][C22]; P8 PASS [C40]; P9 PASS on 100 of 100 lzf roots [C60]; P10 not run, waiting for its ruling

Tier 2 - if this is wrong we lose the WOMD training cache (100 lzf roots) built on a wrong identity set or a lossy repack, and the training registration that would bind it; recovered by: the raw roots stay on 142 under `womd_v1` (nothing deleted [C26]), the lzf roots can be rebuilt from them, and P10 has not run.
Action: read-only [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C100][C101][C102][C103][C104][C105][C106][C107][C108][C109][C110][C111]

Written 2026-12-08 22:36, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C14].
Recipient: the owner, and through the owner the reviewer session of CL992-S3. Governing records: the dispatch [C15], supplement 01 [C16], plan r2 rows P8, P9 and P13 [C112][C18][C19], plan r4 with supplement A for P12 [C23][C24], the owner's message of 2026-12-07 22:47 [C25][C26], the coordinator's ruling of 2026-12-08 [C27][C28].

- Inputs: 142 wrapper calls #2338 and #2339 (re-hash, deploy 2), #2342 (trial), #2344 (job r1), #2420 (MTR end check), #2421 (job r2), the polls, #2475 (receipt copy-out and P13) and #2476 (CL807 07 hourly counts); the P8 relay ledger; the records under `s3_exec\phase_b\records\`.
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (`scripts\`, `records\`, `relay_p8\`, `drafts\`); 142 `/tmp3/thsxw_wf/womd_v1` only.
- Downstream use: P10 waits for its ruling; the owner's chain is P9, then P10, then the root record and the binding table.
- Possible spend: none from this file.

## 1 Deploy 2 and the code re-hash (owner, 22:47)

- **Owner's message.** "controller_142.json → deploy 2（先重新核对已部署代码的摘要）→ 第 6 步 → 第 7 步（P8）→ 第 8 步（P9）" [C25]; limits "只写本任务的 womd_v1 目录，什么都不删。状态读取用 /proc，不用 kill，轮询输出不要丢到 /dev/null" [C26].
- **Re-hash.** #2338 at 22:55:22 re-hashed the deploy-1 files on 142 against their recorded digests: SHA_RC 0 [C29][C30].
- **Deploy 2.** #2339 ended with DEPLOY_OK at 22:55:53 [C31][C32].

## 2 Job, trial and first run (r1)

- **Job.** `step678_job_142.sh` runs steps 6, 7 and 8 as one detached, resumable job; its digest was recorded at 23:04:39, before its first run [C33].
- **Trial.** #2342 launched it with `S678_TRIAL=1` at 23:04:59 [C34]. The trial ended with exit 0 at 23:05:09 [C35]: gate clear [C114], X1 listing of 414 entries [C113], extract-keys of the step-5 copy of 00008 with 4,722 records [C37], one controller reading CONTINUE [C36].
- **Run r1.** #2344 launched job `step678_r1` at 23:10:58, pid 3455540 [C38][C39].
- **00008 and determinism.** 00008 ran alone; the controller's comparison with both step-5 copies passed at 23:19:01 [C21]. The controller then started roots four at a time.
- **Throttle.** From the third reading on, the MTR median breached the rule `m['median'] > 1.10 * m['baseline']` [C115] and the controller reduced one process per reading: REDUCE at 00:11:42, 00:41:40, 01:12:02 and 01:42:03 [C41][C42][C43][C44].
  - The controller stopped starting roots at N=0 and exited PAUSED_AT_ZERO at 01:42:23 with 36 of 100 roots done [C45]. The job ended with exit 4 at 01:42:29 [C46].
  - MTR median batch intervals from the deployed reader, read at 01:53:56 [C116], rounded to whole milliseconds: 826 ms in the half hour ending about 23:24 [C47]; 1,740, 1,847, 2,077 and 1,232 ms in the four half hours after it [C48][C49][C50][C51]; 1,103 ms in the quarter hour ending 01:54 [C52]. The cause of the slowdown is not established: the onset coincides with N=4, the slowdown stayed at N=0, and a CL807 share change overlaps it.
- **Ruling request and ruling.** I asked whether to resume at N=2 or wait for the MTR run to end. The coordinator ruled: "MTR 规则已失效，第 6 步现在就以 N=4 续做，不用 N=2，也不等" [C27], and to confirm the two lapse conditions read-only on 142 first [C28].

## 3 Step 6 resumed (r2) and completed

- **Read-only check #2420, 08:43:10** [C53]:
  - `run_end_record.json` exists, written 05:07:43, digest 81648522…, completed_epochs 40, terminal_state finished [C54][C55][C56][C57];
  - PID 632320 is absent from `/proc` [C58];
  - the deployed reader `s3_throttle_r4a.py mtr` with the controller's arguments returns active false and status OK [C59][C61], so the MTR terms do not act and no code change was needed;
  - 36 raw roots, 36 DONE.json, 36 run folders, none without DONE.json [C62]; the r1 controller `exit.json` was copied to `exit_step678_r1_paused_at_zero.json` before the restart, because the controller rewrites it [C63].
- **Run r2.** #2421 launched job `step678_r2` at 08:43:47, pid 1481832, with the same job digest cf22c132… [C64][C65][C66].
- **Result.** The controller ran from 08:43:47 to 10:57:39, 8,031.2 s: done 100 of 100, stop null, final N 4 [C67][C20].
  - The step-6 throttle log has 11 rows: 7 CONTINUE and 4 REDUCE, the five r2 rows all CONTINUE at N=4 [C68][C131].
  - The job counted 100 DONE.json and wrote `done_roots.jsonl` [C20][C69].
- **P12 on the step-6 throttle log: PASS** at 10:57:40 [C22].

## 4 Step 7 (P8)

- **Inputs relayed from 241 (read-only there).**
  - The reference list went to `p8/ref`: 486,484 lines, digest 9ca2b31f…, the value addendum 02 of the registration binds [C70][C17].
  - The AutoBot keys came in ten batches of ten roots through `ab_keys_241_r3.py` (sequential reads capped at 50 MB/s) [C71]. Batches b01 to b08 ran in relay r2 [C72][C73]; b09 failed three times after the VPN dropped at 01:12, and relay r2 gave up [C74][C75]; relay r3 completed b09 and b10 and concatenated them [C76][C77][C78].
  - `ab_keys_all.jsonl`: 486,484 lines, digest 9f7c16e1… [C78][C79].
- **Wayformer keys.** After a gate scan (clear at 10:57:40) [C80], extract-keys ran four at a time over the 100 raw roots; 100 key files, no part file left [C81].
- **P8 inputs** at 11:52:52 [C82]: the reference 9ca2b31f…, the AutoBot keys 9f7c16e1… and the Wayformer keys 9f7c16e1… [C83][C84].
  - The AutoBot and Wayformer key lists are byte-identical (`cmp`) and are two files with different inodes [C85][C86]. They come from two producers on two hosts: the AutoBot H5s of `cache_v2` on 241 and the 100 Wayformer raw roots on 142.
- **P8 PASS** at 11:53:08 [C40]. Its receipt: 100 roots, 486,484 AutoBot and 486,484 Wayformer records, no differing root and no unmappable record [C83].

## 5 Step 8 (P9)

- **Start.** 11:53:08, no lzf root before [C87].
- **End.** 22:19:43 [C88]; LZF_ALL_DONE [C89].
- **P9.** PASS on 100 of 100 roots (element-wise by record key with shape and dtype, `file_list.pkl` after prefix unification), counted from `receipts/step8/p9_per_root.txt` [C60].
- **verify_repack.** each line of `p9_per_root.txt` carries the root's `verify_repack.py` result; all 100 show differences 0, in the receipt `p9_per_root.txt` copied out by #2475 [C132].
- **P12 on the lzf throttle log.** PASS [C119].
- **X1.** X1 before and after compared: PASS at 22:19:47 [C118]; the job ended with exit 0 and no audit failure at 22:19:47 [C89].
- **Sizes.** per-root raw and lzf `0.h5` sizes are listed in section 5 of the copy-out, `records\COPYOUT_step678.txt`.

## 6 P13 counts

P13 PASS [C124]: total records 486,484, the per-root sum of the P9 record counts equal to the sum of the DONE.json samples [C120]; raw scenes 48,379 and kept scenes 48,310 [C125][C121]; 3,801 steps per epoch at batch 128 [C122]; 570,150 updates in 150 epochs [C123].

## 7 CL807 07 commit pairs per clock hour

Recorded only, as the coordinator relayed the owner's 12-06 rule [C130]. Window pairs per clock hour of `production_s20261007_r1`, names and mtimes only, read at 22:21:26 from 2026-12-07 22:00 [C126]: from 796 to 1,194 pairs per hour between 23:00 and 19:00 [C128][C129], and 1,517 to 1,847 per hour in the N2 share from 19:00 [C127]. Every hour with its shares is in `records\CL807_07_HOURLY_20261208.txt` [C126].

## 8 Deviations, repairs and disclosures

1. **The throttle pause and the restart.** Section 2 and 3. The r1 REDUCE sequence followed the deployed rule; the restart followed the coordinator's ruling [C27]. No root was rewritten: the 36 roots done by r1 were skipped by DONE.json [C62][C67].
2. **The first AutoBot key reader.** It read each H5 in random order on 241's rotational disk and projected more than ten hours; I stopped it by closing the PC ssh clients [C91]. Stopping the background task left the relay loop alive, which started attempt 2 at 23:07:41; I then stopped that bash process and its ssh clients on the PC. Partial files `p8/.staging/ab_keys_all.jsonl.a1` and `.a2` stay on 142. The r2 reader `ab_keys_241_r2.py` never ran, and r3 replaced it [C92].
3. **A digest typed from memory.** In the first relay draft I typed the module digest from memory; it was wrong, and I replaced it with the value read from the deployed list before the draft's digest was recorded [C93].
4. **Scripts run before their digest record.** Two local test scripts in the scratchpad (`test_jobs_throttle.sh`, `test_batches.sh`) ran before their digests were recorded [C94][C95]; the copy-out script and the hourly script ran on local stand-ins before their record [C96].
5. **VPN drop at 01:12.** b09 failed three times with rc 255 [C74]; "digest differs" in attempts 2 and 3 means that no module line came back [C75]. After the reconnect, relay r3 used a new staging prefix [C76].
6. **Leftover receivers on 142.** The dead b09 r2a1 connection left its receiving shell processes on 142 (started about 00:59:37), the receiving side of `.staging/b09.jsonl.r2a1` [C117]. I did not stop them. At #2420 none was listed [C97].
7. **Not taken or added.** X1 was not taken for steps 4 and 5; `lines_142.json` was added to deploy 2 for the P12 audit; `cl807.attempts` is absent from `controller_142.json`; `root_cap` 40e9 is my choice [C98][C99].
8. **The trial reading.** The trial's `--gate-once` reading is the first row of `logs/lzf/gate/throttle.jsonl` [C36].
9. **Inline python.** Once, I printed lines of a saved file on the PC with `python -c`; it computed nothing that enters this report.
10. **A stray file on the PC.** `/tmp/d1list.txt` (Git Bash temp) holds the deploy-1 digest list I compared against; it is not under T5.

## 9 State on 142 at #2475

No step 6-8 process of this session runs; `/tmp3` and memory as printed at the end of `records\COPYOUT_step678.txt`.

## 10 What is next (not started)

- P10 waits for its ruling; it runs under `s3_read_all_r2.sh` [C24].
- The root record and the binding table follow P10.

## 11 Reading record for this file

In full: the records cited, `COPYOUT_step678.txt` sections 1 to 4 and 6, `CL807_07_HOURLY_20261208.txt`. In part: section 5 of the copy-out (per-root lines by grep). Not read: the content of any `0.h5`, and the CL807 share folders beyond names and mtimes.

SUPERSEDED-OK p8_inputs_relay.sh it ran once, for the reference list and the first AutoBot key read that I stopped; r2 and r3 carried the key batches (section 4, item 2 of section 8) [C100].
SUPERSEDED-OK ab_keys_241.py the first key reader, stopped; r3 replaced it and r2 never ran [C101][C92].
SUPERSEDED-OK ssh_log.py the 241 wrapper the dispatch names; ssh_log_cl447_s15.py is another session's retired copy, not used here [C108].
SUPERSEDED-OK abkeys_proc_241.sh the first read-only /proc read of the 241 key reader; r2 added stat and the shard list comparison [C109][C110].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ   | pc  | T5\cl807_wayformer_noise_production\records\CL807_S08_MTR_END_CHECK_RAW.txt
READ   | 142 | /home/thsxw/cl464
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
FORBID | 241 | /mnt/evo/thsxw/womd_eval
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step678_job_142.sh | cf22c132c5071ffdf1bcb640664d2a9ee97320b4f779e1d4e7d4e96a81c3144a
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_job_launch_142.py | d18b15ab6cf361907a1289c8941b71b49840a125d94b1db61ce2678475cd6994
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\job_status_142_r3.sh | e5b451926c407f58dc11da5f668bfd9dd4a372930f527149f919ca47e3e5f50a
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\poll_job_142_r2.sh | 33b0ce7083438343bf41514e6beefb72a56ba03f68751b4f0fbd8075d08f7960
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\mtr_end_check_142.sh | 8554dbbdd50a6f24bc19ee8ffd1fa94c5110a5b870e3401818b377d9754ac47b
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step678_receipts_read_142.sh | d72f2fe32ba7f03d09e1b0f69bea7402f93c53aeb0a05f9a215b6139f418b526
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\cl807_07_hourly_142.sh | 4b6fe6d9128de43072a06fd6911e25a0893780082f1609b7b44a0125d78c3ea9
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p8_inputs_relay_r2.sh | e84afe34f0fb263c9ccbb054534c3fa593a8f5c6f91945113ef273f7482901c1
C10 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p8_inputs_relay_r3.sh | a92544027d48cae37c938c75b76744045940ffa3e078bf8a0d4f67f19a032146
C11 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\ab_keys_241_r3.py | 1701733ac2498405651ed7e69ca97b22dc2934f9deabc966d1b9662e20da489e
C12 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\code_rehash_142.sh | f456a727ebc96d47f338fd8568c395756197b26725198b4f6738af0720f601c5
C13 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy2_142.sh | 2a1de8032b5d7f2ea6f9e75adc89a5402b9a1f28e86b56b4c39b503fcdb2b595
C100 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p8_inputs_relay.sh | 64e4598601d4ca493d5e23624d4d5329512a42a6e20650259dcd9aca67acba26
C101 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\ab_keys_241.py | 0b0e0829f5c710b2f8be350df7a4ce7826873edc69d8b090790291b1a6e59d4e
C102 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_trial_step678_r1.sh | 75570f9ef82cafa997aa3cafad7bf0520aafe69448cd4a15aef7e03c05f5ff46
C103 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step678_r1.sh | a75ee0302ddc4f2b9eb07d5f3df46cbe2f1f5e0d47a3d22fca713ddf3a4ac49d
C104 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step678_r2.sh | 8832e96a1e4fb1a92d264fbd1cb8372432cb721099c3994122fd73cdb42a0adb
C105 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\throttle_rows_142.sh | b234583fdc5e40a57474e0555344b167fe9ba9ab48b10ea4e8465a3755b4adfe
C106 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\mtr_windows_142.sh | b66aadb91af09eb42acdd980ddbd8b8996f0b2f7a4792c3f8fc14fe1bb881560
C107 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\mtr_after_pause_142.sh | 87e093c70c58387d3d4a46c57b80e3b5db3d87a8e495bf58ca5c11d9b3a5653a
C108 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C109 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\abkeys_proc_241.sh | 54358bd4820eb814f08931c25a0a31a4be74b7ea308817b078fa85a6fc7d0799
C110 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\abkeys_proc_241_r2.sh | 549764d1b8e30fb6f9976dc8e7d8b782177cba3ba6ae7a0248d5ed10b2c39b2d
C111 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\fill_claim_lines.py | db560f5471ab4d11efed99604aba60fa1eaafd65027446cda2ee66034291c1ef
C14 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C15 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C16 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C17 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 10 | contains "9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c"
C112 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 36 | contains "phase A P8-fail-swap, -dup, -unmappable"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 37 | contains "producer `s3_repack_all.sh`: `repack_h5.py`, `s3_relist.py`"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 41 | contains "phase A P13-fail-total"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 23 | contains "STEP6 DONE.json roots=100 determinism="
C21 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 59 | contains "determinism {"status": "PASS", "copies": ["/tmp3/thsxw_wf/womd_v1/p7/a/cache_raw/training-00008", "/tmp3/thsxw_wf/womd_v1/p7/b/cache_raw/training-00008"], "t": "2026-12-07T23:19:01+08:00"}"
C22 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 25 | contains "AUDIT P12 last=[RESULT P12 PASS]"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 31 | contains "resource rules (with S1, supplement 02 and the rows above)"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | 97 | contains "P10: under `s3_read_all_r2.sh`."
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_STEPS6_9_GO.txt | 2 | contains "controller_142.json → deploy 2（先重新核对已部署代码的摘要）→ 第 6 步 → 第 7 步（P8）→ 第 8 步（P9）"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_STEPS6_9_GO.txt | 3 | contains "只写本任务的 womd_v1 目录，什么都不删。状态读取用 /proc，不用 kill，轮询输出不要丢到 /dev/null"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COORDINATOR_RULING_2026-12-08_RESUME_N4.txt | 6 | contains "MTR 规则已失效，第 6 步现在就以 N=4 续做，不用 N=2，也不等"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COORDINATOR_RULING_2026-12-08_RESUME_N4.txt | 7 | contains "启动前你自己在 142 上只读确认这两点"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2338_10.2.15.142\stdout.txt | 1 | contains "CLOCK 2026-12-07 22:55:22 +0800"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2338_10.2.15.142\stdout.txt | 23 | contains "SHA_RC 0"
C31 | line | T5\cl471_wayformer_training\remote\ssh142_log\2339_10.2.15.142\stdout.txt | 66 | contains "DEPLOY_OK"
C32 | line | T5\cl471_wayformer_training\remote\ssh142_log\2339_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-07T22:55:53+08:00""
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step678.txt | 7 | contains "2026-12-07 23:04:39 +0800  cf22c132c5071ffdf1bcb640664d2a9ee97320b4f779e1d4e7d4e96a81c3144a  scripts/step678_job_142.sh"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2342_10.2.15.142\stdout.txt | 17 | contains "START job /tmp3/thsxw_wf/womd_v1/logs/jobs/trial_step678_r1 trial=1 pid=3451657"
C35 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 41 | contains "exit.json {"exit_code":0,"stage":"trial-done","audit_fail":"","ended_at":"2026-12-07T23:05:09+08:00"}"
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 48 | contains "TRIAL controller --gate-once rc=0 action=["action": "CONTINUE"]"
C37 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 47 | contains "records=4722 sha256=9c81bd898404ccf82986cc84108bd2955ba3430359b74d84384fd732f63cdd62] lines=4722 null_or_empty_ids=0"
C113 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 46 | contains "trial_X1.txt.part.3451657 entries=414"
C114 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 45 | contains "23:04:59 +0800 GATE clear before trial"
C38 | line | T5\cl471_wayformer_training\remote\ssh142_log\2344_10.2.15.142\stdout.txt | 17 | contains "START job /tmp3/thsxw_wf/womd_v1/logs/jobs/step678_r1 trial=0 pid=3455540"
C39 | line | T5\cl471_wayformer_training\remote\ssh142_log\2344_10.2.15.142\stdout.txt | 13 | contains "LAUNCHED pid=3455540"
C40 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 29 | contains "11:53:08 +0800 CHECK P8 rc=0 last=[RESULT P8 PASS]"
C115 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_throttle_r4a.py | 496 | contains "if m.get('active') and m.get('median') is not None and m['median'] > 1.10 * m['baseline']:"
C45 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 11 | contains "STEP6 controller rc=4 exit.json=[{"elapsed_seconds":9085.1,"done":36,"of":100,"stop":"PAUSED_AT_ZERO""
C46 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 92 | contains "job r1 exit.json: {"exit_code":4,"stage":"step6-controller","audit_fail":"","ended_at":"2026-12-08T01:42:29+08:00"}"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 9 | contains "hours=0.5 end_offset_s=9000"
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 8 | contains "hours=0.5 end_offset_s=7200"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 7 | contains "hours=0.5 end_offset_s=5400"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 6 | contains "hours=0.5 end_offset_s=3600"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 5 | contains "hours=0.5 end_offset_s=1800"
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 3 | contains "hours=0.25 end_offset_s=0"
C116 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_WINDOWS_20261208_0154.txt | 1 | contains "CLOCK 2026-12-08 01:53:56 +0800"
C53 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 1 | contains "CLOCK 2026-12-08 08:43:10 +0800"
C54 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 3 | contains "size=942 mtime=2026-12-08 05:07:43"
C55 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 4 | contains "816485223a729fa78d5d122c913a3c02ab442ca6f7cf006ea4dfcc3884fd38df"
C56 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 7 | contains ""completed_epochs": 40,"
C57 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 63 | contains ""terminal_state": "finished""
C58 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 66 | contains "PROC_ABSENT"
C59 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 71 | contains ""active": false"
C61 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 76 | contains ""status": "OK""
C62 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 89 | contains "raw_roots=36 done_json=36 run_folders=36"
C63 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 104 | contains "  /tmp3/thsxw_wf/womd_v1/logs/full_controller/exit_step678_r1_paused_at_zero.json"
C64 | line | T5\cl471_wayformer_training\remote\ssh142_log\2421_10.2.15.142\stdout.txt | 17 | contains "START job /tmp3/thsxw_wf/womd_v1/logs/jobs/step678_r2 trial=0 pid=1481832"
C65 | line | T5\cl471_wayformer_training\remote\ssh142_log\2421_10.2.15.142\stdout.txt | 13 | contains "LAUNCHED pid=1481832"
C66 | line | T5\cl471_wayformer_training\remote\ssh142_log\2421_10.2.15.142\stdout.txt | 14 | contains ""job_sha256":"cf22c132c5071ffdf1bcb640664d2a9ee97320b4f779e1d4e7d4e96a81c3144a""
C67 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 22 | contains "10:57:39 +0800 STEP6 controller rc=0 exit.json=[{"elapsed_seconds":8031.2,"done":100,"of":100,"stop":null,"n_final":4"
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 2 | contains "{"item":"ref","status":"ok","attempt":1,"holds":0,"stream_sha":"9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c","lines":486484"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 4 | contains "{"event":"start_r2","rate":50000000"
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 5 | contains "{"item":"abkeys_b01","status":"ok""
C73 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 12 | contains "{"item":"abkeys_b08","status":"ok""
C74 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 15 | contains "{"item":"abkeys_b09","status":"fail","attempt":3,"rc":"255 255 ""
C75 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 16 | contains "{"event":"giveup","item":"abkeys_b09""
C76 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 17 | contains "{"event":"start_r3""
C77 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 19 | contains "{"item":"abkeys_b10","status":"ok""
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 20 | contains ""item":"abkeys_cat","status":"ok","out":"9f7c16e18c22b5f3b6952d60bd8ccaf86427b812f62c6d9c3fc49323fabb5209  ab_keys_all.jsonl 486484 ""
C80 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 27 | contains "10:57:40 +0800 GATE clear before step7"
C82 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 28 | contains "11:52:52 +0800 STEP7 inputs: 9ca2b31f"
C87 | line | T5\cl471_wayformer_training\remote\ssh142_log\2449_10.2.15.142\stdout.txt | 31 | contains "11:53:08 +0800 STEP8 repack start (DONE_LZF roots=0)"
C91 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 3 | contains "{"item":"abkeys","status":"fail","attempt":1"
C92 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step678.txt | 15 | contains "r2 0c966602 never ran"
C93 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step678.txt | 6 | contains "MOD_SHA corrected before this record"
C94 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step678.txt | 10 | contains "NOTE: it ran once before this record"
C95 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step678.txt | 17 | contains "NOTE: ran once before this record"
C96 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step678.txt | 25 | contains "two local stand-in runs in the scratchpad before this record"
C97 | line | T5\cl471_wayformer_training\remote\ssh142_log\2420_10.2.15.142\stdout.txt | 95 | contains "b09 r2a1 receivers:"
C98 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\deploy2_inputs\controller_142.json | 11 | contains ""root_cap": 40000000000,"
C99 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY2_142_MANIFEST.json | 14 | contains "lines_142.json"
C117 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\relay_p8\relay_ledger.jsonl | 13 | contains ""kept":"/tmp3/thsxw_wf/womd_v1/p8/ab_keys/.staging/b09.jsonl.r2a1""
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 837 | contains ""n": 3, "running""
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 838 | contains ""n": 2, "running""
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 839 | contains ""n": 1, "running""
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 840 | contains ""n": 0, "running""
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 834 | contains "throttle.jsonl sha256=00b5ecf757e5fbcb4bea2c8f619a850cc1fda825ff966a5d52d6a16ce0f28989 bytes=11969 lines=11"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 859 | contains "done_roots.jsonl sha256=42550df68e71659de3c952d32c425a7ce88e16ff3169943a99fafc42c9c3b54a"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1109 | contains "ab_keys_all.jsonl sha256=9f7c16e18c22b5f3b6952d60bd8ccaf86427b812f62c6d9c3fc49323fabb5209 lines=486484"
C81 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1107 | contains "wf_keys files=100 part_files=0"
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 979 | contains "P8 INFO roots=100 AutoBot records=486484 Wayformer records=486484"
C84 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1110 | contains "wf_keys_all.jsonl sha256=9f7c16e18c22b5f3b6952d60bd8ccaf86427b812f62c6d9c3fc49323fabb5209 lines=486484"
C85 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1111 | contains "CMP ab_keys_all == wf_keys_all (byte-identical)"
C86 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1113 | contains "inode 152588434 links 1"
C88 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 130 | contains "22:19:43 +0800 STEP8 repack rc=0 last=[LZF_ALL_DONE]"
C89 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 138 | contains "22:19:47 +0800 EXIT 0 done audit_fail=[]"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 131 | contains "22:19:46 +0800 STEP8 P9 PASS roots=100 of 100"
C118 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 137 | contains "22:19:47 +0800 AUDIT X1 last=[RESULT X1 PASS]"
C119 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1086 | contains "P12_lzf.txt sha256=a69f841a"
C120 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1419 | contains "P13 reported total records == per-root sum observed=486484 expected=486484 OK"
C121 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1421 | contains "P13 reported kept scenes == per-root sum observed=48310 expected=48310 OK"
C122 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1422 | contains "P13 reported steps per epoch == ceil(total / 128) observed=3801 expected=3801 OK"
C123 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1423 | contains "P13 reported updates in 150 epochs observed=570150 expected=570150 OK"
C124 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1425 | contains "RESULT P13 PASS"
C125 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1420 | contains "P13 reported raw scenes == per-root sum observed=48379 expected=48379 OK"
C126 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\CL807_07_HOURLY_20261208.txt | 1 | contains "CLOCK 2026-12-08 22:21:26 +0800 from=2026-12-07 22:00:00 +0800"
C127 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\CL807_07_HOURLY_20261208.txt | 26 | contains "2026-12-08 21:00 +0800 pairs=1847"
C128 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\CL807_07_HOURLY_20261208.txt | 16 | contains "2026-12-08 11:00 +0800 pairs=796"
C129 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\CL807_07_HOURLY_20261208.txt | 7 | contains "2026-12-08 02:00 +0800 pairs=1194"
C130 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COORDINATOR_RULING_2026-12-08_RESUME_N4.txt | 8 | contains "CL807 速率按负责人 12-06 裁定只记录"
C131 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 854 | contains "P12 INFO rows=11 exempt=0 actions={'CONTINUE': 7, 'REDUCE': 4}"
C132 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 983 | contains "p9_per_root.txt sha256=2cd04c1a804707eef385907f566bcfb26990d81143daab3c5b44c482f5301fe1"
```
