# CL992-S3 phase B steps 6 to 8 delivered: 100 of 100 raw roots written with the 00008 determinism check PASS and P12 PASS [C20][C21][C22]; P8 PASS [C40]; P9 PASS on 100 of 100 lzf roots [C60]; P10 not run, waiting for its ruling

Tier 2 - if this is wrong we lose the WOMD training cache (100 lzf roots) built on a wrong identity set or a lossy repack, and the training registration that would bind it; recovered by: the raw roots stay on 142 under `womd_v1` (nothing deleted [C26]), the lzf roots can be rebuilt from them, and P10 has not run.
Action: read-only [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C100][C101][C102][C103][C104][C105][C106][C107][C108][C109][C110][C111]

Written {{NOW}}, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C14].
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
- **verify_repack.** each line of `p9_per_root.txt` carries the root's `verify_repack.py` result; all 100 show differences 0 (`recordsCOPYOUT_step678.txt`).
- **P12 on the lzf throttle log.** PASS [C119].
- **X1.** X1 before and after compared: PASS at 22:19:47 [C118]; the job ended with exit 0 and no audit failure at 22:19:47 [C89].
- **Sizes.** per-root raw and lzf `0.h5` sizes are listed in `recordsCOPYOUT_step678.txt` section 5.

## 6 P13 counts

P13 PASS [C124]: total records 486,484, the per-root sum of the P9 record counts equal to the sum of the DONE.json samples [C120]; raw scenes 48,379 and kept scenes 48,310 [C125][C121]; 3,801 steps per epoch at batch 128 [C122]; 570,150 updates in 150 epochs [C123].

## 7 CL807 07 commit pairs per clock hour

Recorded only, as the coordinator relayed the owner's 12-06 rule [C130]. Window pairs per clock hour of `production_s20261007_r1`, names and mtimes only, read at 22:21:26 from 2026-12-07 22:00 [C126]: from 796 to 1,194 pairs per hour between 23:00 and 19:00 [C128][C129], and 1,517 to 1,847 per hour in the N2 share from 19:00 [C127]. Every hour with its shares is in `recordsCL807_07_HOURLY_20261208.txt`.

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

No step 6-8 process of this session runs; `/tmp3` and memory as printed at the end of `recordsCOPYOUT_step678.txt`.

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
{{CLAIMS}}
```
