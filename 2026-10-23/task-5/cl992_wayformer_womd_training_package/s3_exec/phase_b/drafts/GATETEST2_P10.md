# CL992-S3 phase B P10 delivered: RESULT P10 PASS on the 100 lzf roots [C40]; 486,484 samples read, equal to the written sum [C41]; seed, data_order_seed and shuffle_seed 20261008, equal to the bound config [C42][C43][C44]

Tier 2 - if this is wrong we lose the binding of the WOMD training run to a cache it would not read as checked (wrong roots, wrong samples, changed bytes or a different shuffle seed); recovered by: the 100 lzf roots and the raw roots stay on 142 under `womd_v1` (nothing deleted), and P10 can be run again into a new receipt folder.
Action: read-only [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10]

Written 2026-12-08 23:20, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C11].
Recipient: the owner, and through the owner the reviewer session of CL992-S3. Governing records: the owner's message of 2026-12-08 [C12][C13][C14], plan r4 row P10 and the gate-scan rule [C15][C17], supplement A section 5 [C16][C18], the accepted steps 6-8 delivery [C19].

- Inputs: 142 wrapper calls #2479 (read-only precheck), #2480 (launch), #2481 and #2483 (polls), #2484 (copy-out); the records under `s3_exec\phase_b\records\`.
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (`scripts\`, `records\`, `drafts\`); on 142, inside `/tmp3/thsxw_wf/womd_v1` (`logs/p10`, `logs/p10_child`, `logs/jobs/p10_r1`, one row in `logs/gate_scans.jsonl`).
- Downstream use: the root record and the binding table, which I write next and hand to the owner for checking.
- Possible spend: none from this file.

## 1 The owner's instruction

- "现在做 P10：按验收计划 r4 / 补充 A 第 97 行，在 s3_read_all_r2.sh 下跑，再用 s3checks_r3.py p10 核" [C12]; the receipt states "seed、data_order_seed、shuffle_seed 和建入口前的 numpy 状态摘要" [C13]; limits "只写本任务的 womd_v1 目录，什么都不删；状态读取用 /proc，不用 kill，轮询输出不要丢到 /dev/null" [C14].

## 2 One repair before the run: the P10 driver

- **Defect.** The deployed r2 driver `s3_read_all_r2.sh` (07039a0c…) writes the check's config argument with no space after the option name [C20]; `s3checks_r3.py` declares `--config` as an option of its own [C21], so the parser would have refused `--config/tmp3/...` and the check line could not run. The rehearsals ran `s3checks_r3.py p10` directly, not through the driver, so they did not exercise this line.
- **Repair.** `s3_read_all_r3.sh` (deec3702…) is r2 with that one space added and three comment lines [C22][C23]; the reader line, the check's other arguments and the config digest are r2's. It is an own-tool defect under the standing step-4 ruling (fix engineering problems and note them); the P10 row, its cases and its check are the plan's [C15][C21]. It travelled as an input of the job and was checked on arrival [C24]; the deployed r2 file was not changed.
- **What ran is r2's content.** The reader `s3_read_all_wf_r2.py` and the check `s3checks_r3.py` ran as deployed by deploy 2, with the digests the job recorded at start [C25][C26][C27], equal to the PC copies [C28].

## 3 Precheck, launch and run

- **Precheck #2479, read-only, 22:56:03** [C29]: deployed reader, check and r2 driver equal to their recorded digests [C30][C31][C32]; bound config c6c8e65a… [C33]; `logs/p10` absent [C34]; 100 DONE_LZF records over 100 lzf roots [C35], 112,756,334,351 bytes of `0.h5` [C36]; memory available 503,912,900 kB [C37].
- **Digests.** The job script and the r3 driver were recorded at 22:56:44, before the first run [C38][C39].
- **Launch #2480, 22:57:04.** The launcher's CL807 gate reader returned running false [C45]; job `p10_r1`, pid 4146446, job digest fdd8f62e… [C46][C47].
- **Gate scan before P10.** The job ran `s3_controller_wf_r4a.py controller_142.json --gate-shards-once` (the r4a controller, because supplement A does not send the r4 one [C18]): running false, written to the shared gate log [C48][C49].
- **Run.** The driver started at 22:57:04 [C50]; the reader ran under `s3_run_child.py` from 22:57:04 to 23:10:24 with exit code 0 and a peak resident set of 2,073,924 KiB [C51]; the check printed RESULT P10 PASS and the job wrote exit 0 at 23:10:24 [C52][C53].
- **Status reads.** Two polls by /proc, at 23:01:45 (running) and 23:16:54 (exit 0) [C54][C55]; poll output kept in `records\POLL_p10_r1_full.txt`.

## 4 P10 result (check `s3checks_r3.py p10`, receipt `logs/p10_child/P10_check.txt`)

| comparison | observed | claim |
|---|---|---|
| lzf roots listed | 100 of 100 | [C56] |
| roots read, in order, equal to the listed roots | OK | [C57] |
| membership problems (`check_membership` against identity rows read separately from each lzf `0.h5`) | none | [C58] |
| shuffle-trace problems (`verify_shuffle_trace` against the written counts) | none | [C59] |
| per-root read equal to per-root written | no differing root | [C60] |
| total read equal to the written sum | 486,484 | [C41] |
| file_list paths under the raw cache, or outside the lzf roots | none, none | [C61][C62] |
| roots whose `0.h5` or `file_list.pkl` digest differs from DONE_LZF.json | none | [C63] |
| reader status | PASS | [C64] |
| bound config digest | c6c8e65a… | [C65] |
| seed, data_order_seed, shuffle_seed against the config | 20261008, 20261008, 20261008 | [C42][C43][C44] |

- **The receipt's own fields** (`logs/p10/p10_receipt.json`, af3329b4… [C66]): status PASS [C67]; seed 20261008 [C68]; data_order_seed 20261008 [C69]; shuffle_seed 20261008 [C70]; numpy state digest before the dataset build a67a21f5… (`numpy_state_sha` from the entry's `entry_determinism`, after the three seeds and the data_order_seed step) [C71][C72]; the note that P10 says nothing about the order of samples within a root [C73].
- **Seed path.** The reader seeds `random`, numpy and torch with `seed`, then reseeds numpy with `data_order_seed` only when the two differ, as `train_entry.build_data` does [C74][C75]. Both are 20261008, so the second step did not act and shuffle_seed is `seed`.
- **Sample identity manifest.** `p10_sample_identity_manifest.jsonl`: 486,484 lines, digest 42fe7773… [C76], the value the reader printed [C77]. The P13 total from step 8 is the same 486,484 [C78].
- **Entry code read.** The job recorded the digests of the entry files at start, among them `train_entry.py` 84f28892…, `entry_determinism.py` 54e99293…, `entry_samples.py` 3b6f8a8b… [C79][C80][C81].

## 5 Deviations and disclosures

1. **The driver repair.** Section 2. P10 ran under `s3_read_all_r3.sh`, not the byte-exact r2 the owner named; the difference is one space in the check line [C22].
2. **Digests recorded after a run.** The read-only precheck script ran at 22:56:03 and its digest was recorded at 22:56:44 [C38]; the launch script, built by `make_job_launch_142.py`, ran at 22:57:04 and its digest was recorded at 22:57:31 [C82]. The job script, the r3 driver, the status script, the poller and the copy-out script were recorded before their first runs [C38][C39][C83][C84].
3. **A refused socket bind.** The reader's write guard refused one `socket.bind` to `::1` during the run [C85]; the guard is in refuse mode and the reader went on to PASS. I did not trace which library made the call.
4. **`nvidia-smi -L` in the driver.** Line 1 of r2 and of r3 lists the GPUs, a read [C86]. The driver then sets `CUDA_VISIBLE_DEVICES` to the empty string, and nothing ran on the MIG or GPU1.
5. **The resource log's RSS column.** The job's sampler matched two small processes (10 MB and 40 MB) rather than the reader; the reader's peak is the child receipt's figure [C51].

## 6 State on 142 at #2484

No P10 process of this session runs (job exit 0 [C53]); `logs/p10` holds the receipt, the written counts, the root list, the identity manifest and the reader's runtime folder; nothing was deleted.

## 7 What is next

- The root record and the binding table, written next and handed to the owner to check.

## 8 Reading record for this file

In full: `records\COPYOUT_p10.txt` except the per-root lists inside `p10_receipt.json` (read by grep), `records\LAUNCH_p10_r1.txt`, `records\POLL_p10_r1.txt`, `records\PRE_RUN_SHA_p10.txt`, the #2479 output, plan r4 row P10 and section 3 to 5, supplement A section 5, `s3_read_all_wf_r2.py`, `s3_read_all_r2.sh`, `s3checks_r3.py` lines 621 to 656 and 840 to 841. Not read: the content of any `0.h5`, and the CL807 folders.

SUPERSEDED-OK s3_read_all_r2.sh the driver the owner named; r3 repairs one missing space in its check line (section 2) [C20][C22].
SUPERSEDED-OK job_status_142_r3.sh it reads the steps 6-8 jobs; r4 reads the P10 job [C07].
SUPERSEDED-OK poll_job_142_r2.sh it calls the r3 status script; r3 calls r4 [C08].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /home/thsxw/cl464
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p10_job_142.sh | fdd8f62e471bf8a3876b3e903d8a96b3a1cb2a1e9ed3c7dc9b21ed856c98d314
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_r3.sh | deec3702687e3cd2443a1a9bc6b9f9411118e4fcff355a6a2cbdfef36ba6b1ef
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_job_launch_142.py | d18b15ab6cf361907a1289c8941b71b49840a125d94b1db61ce2678475cd6994
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_p10_r1.sh | d7843b45d541b86e3d8c1f5a012575530148497e4705bd020af3a04a821248d2
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p10_precheck_142.sh | bf36d772bc9f150a3595b5de145df700df6d06060be6b9c5f2a460408c9d03b3
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\job_status_142_r4.sh | 23310d8fa6aac6df5feed843612f88109ef1fdd9de9f3b39badb969907c72b9c
C08 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\poll_job_142_r3.sh | f08e55815133e17fef1f4f878f316177a928eb6e9c909378c00d3455a1e0983c
C09 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\p10_copyout_142.sh | f9f71437669409237e16abc31c2ba6d77bd6274b90cda242b62a14bddc28fa98
C10 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\fill_claim_lines.py | db560f5471ab4d11efed99604aba60fa1eaafd65027446cda2ee66034291c1ef
C11 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_P10_GO.txt | 2 | contains "现在做 P10：按验收计划 r4 / 补充 A 第 97 行，在 s3_read_all_r2.sh 下跑，再用 s3checks_r3.py p10 核"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_P10_GO.txt | 2 | contains "回执写明 seed、data_order_seed、shuffle_seed 和建入口前的 numpy 状态摘要"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-08_P10_GO.txt | 3 | contains "只写本任务的 womd_v1 目录，什么都不删；状态读取用 /proc，不用 kill，轮询输出不要丢到 /dev/null"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 33 | contains "producer `s3_read_all_wf_r2.py`: after the three seeds"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | 97 | contains "P10: under `s3_read_all_r2.sh`."
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4.md | 43 | contains "the hand scans before steps 7 and P10 use"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | 92 | contains "The r4 throttle reader, controller and lzf loop are not sent and not run."
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_STEPS_6_8.md | e526f724f52861926b268af9ca8e15640bfa3eec2f881ef18bc578ca0d7926f7
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_r2.sh | 17 | contains "--config/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3checks_r3.py | 841 | contains "q.add_argument('--config'); q.add_argument('--config-sha')"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_r3.sh | 20 | contains "--config /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_r3.sh | 6 | contains "r3 (copy of s3_read_all_r2.sh 07039a0c...; executor repair 2026-12-08, own tool defect)"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\LAUNCH_p10_r1.txt | 13 | contains "/tmp3/thsxw_wf/womd_v1/logs/jobs/p10_r1/s3_read_all_r3.sh: OK"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 151 | contains "9792e178f6ea684dea8c06fac5ef5b851866b6bf043fc32a80f1851a0fb68c1d  s3_read_all_wf_r2.py"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 152 | contains "e7d6adc6081791168ebb27780e218e20ee7c55bd51ed068f14530ef9fc627dae  s3checks_r3.py"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 160 | contains "deec3702687e3cd2443a1a9bc6b9f9411118e4fcff355a6a2cbdfef36ba6b1ef  /tmp3/thsxw_wf/womd_v1/logs/jobs/p10_r1/s3_read_all_r3.sh"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY2_142_MANIFEST.json | 7 | contains "9792e178f6ea684dea8c06fac5ef5b851866b6bf043fc32a80f1851a0fb68c1d"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 1 | contains "CLOCK 2026-12-08 22:56:03 +0800"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 4 | contains "9792e178f6ea684dea8c06fac5ef5b851866b6bf043fc32a80f1851a0fb68c1d  /tmp3/thsxw_wf/womd_v1/code/s3_read_all_wf_r2.py"
C31 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 5 | contains "e7d6adc6081791168ebb27780e218e20ee7c55bd51ed068f14530ef9fc627dae  /tmp3/thsxw_wf/womd_v1/code/s3checks_r3.py"
C32 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 3 | contains "07039a0ce6b2ff6c6eab750ff4dcac8ca0ec8585b40921694ae3d9f87a92330f  /tmp3/thsxw_wf/womd_v1/code/s3_read_all_r2.sh"
C33 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 14 | contains "c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 33 | contains "ABSENT /tmp3/thsxw_wf/womd_v1/logs/p10"
C35 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 49 | contains "== lzf roots DONE_LZF=100 roots=100"
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 50 | contains "lzf 0.h5 total bytes 112756334351"
C37 | line | T5\cl471_wayformer_training\remote\ssh142_log\2479_10.2.15.142\stdout.txt | 55 | contains "503912900 kB"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_p10.txt | 1 | contains "clock read 2026-12-08 22:56:44 +0800"
C39 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_p10.txt | 4 | contains "deec3702687e3cd2443a1a9bc6b9f9411118e4fcff355a6a2cbdfef36ba6b1ef *s3_read_all_r3.sh"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 26 | contains "2026-12-08 23:10:24 +0800 P10 check last=[RESULT P10 PASS]"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 232 | contains "P10 total read == sum of per-root written observed=486484 expected=486484 OK"
C42 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 239 | contains "P10 receipt seed == config seed observed=20261008 expected=20261008 OK"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 240 | contains "P10 receipt data_order_seed == config data_order_seed observed=20261008 expected=20261008 OK"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 241 | contains "P10 receipt shuffle_seed == data_order_seed if it differs from seed, else seed observed=20261008 expected=20261008 OK"
C45 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\LAUNCH_p10_r1.txt | 2 | contains ""observed_at": "2026-12-08T22:57:04+08:00", "running": false"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\LAUNCH_p10_r1.txt | 14 | contains "LAUNCHED pid=4146446"
C47 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\LAUNCH_p10_r1.txt | 15 | contains ""job_sha256":"fdd8f62e471bf8a3876b3e903d8a96b3a1cb2a1e9ed3c7dc9b21ed856c98d314""
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 146 | contains ""pids": [], "running": false, "step": "lzf", "t": "2026-12-08T22:57:04+08:00"}"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 21 | contains "2026-12-08 22:57:04 +0800 GATE clear before P10"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 22 | contains "2026-12-08 22:57:04 +0800 P10 driver start"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 24 | contains ""exit_code":0,"started":"2026-12-08T22:57:04+08:00","ended":"2026-12-08T23:10:24+08:00""
C52 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 23 | contains "2026-12-08 23:10:24 +0800 P10 driver rc=0 driver_last=[RESULT P10 PASS]"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 27 | contains "2026-12-08 23:10:24 +0800 EXIT 0 done"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POLL_p10_r1.txt | 1 | contains "2026-12-08 23:01:45 +0800 poll=1 rc=0 n=2481 exit=[] run=[RUNNING pid=4146446"
C55 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POLL_p10_r1.txt | 2 | contains "2026-12-08 23:16:54 +0800 poll=2 rc=0 n=2483 exit=[ {"exit_code":0,"stage":"done""
C56 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 224 | contains "P10 lzf roots listed observed=100 expected=100 OK"
C57 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 227 | contains "P10 roots read, in order observed="
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 228 | contains "P10 membership problems (entry_samples.check_membership against the separately extracted rows) observed=[] expected=[] OK"
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 229 | contains "P10 shuffle-trace problems (entry_determinism.verify_shuffle_trace) observed=[] expected=[] OK"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 231 | contains "P10 per-root read == per-root written: differing roots observed=[] expected=[] OK"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 233 | contains "P10 file_list paths pointing under the raw cache observed=[] expected=[] OK"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 234 | contains "P10 file_list paths outside the listed lzf roots observed=[] expected=[] OK"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 236 | contains "P10 roots whose 0.h5 / file_list.pkl digests differ from DONE_LZF.json observed=[] expected=[] OK"
C64 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 237 | contains "P10 reader status observed=PASS expected=PASS OK"
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 238 | contains "P10 config sha256 observed=c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b expected=c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b OK"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 245 | contains "p10_receipt.json sha256=af3329b4cd46d9c7c28f085c148038bd02afc9784a3d61314d9884af06530cb8"
C67 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 247 | contains "  "status": "PASS","
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2140 | contains "  "seed": 20261008,"
C69 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2141 | contains "  "data_order_seed": 20261008,"
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2142 | contains "  "shuffle_seed": 20261008,"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2143 | contains ""numpy_state_before_build": "a67a21f50b4f7da03eaf8dbc61356e62a62bc36e53ce5f98691b486fb26fffa4""
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 48 | contains "numpy_before=entry_determinism.numpy_state_sha(np)"
C73 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2144 | contains "it says nothing about the order of samples within a root"
C74 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 45 | contains "random.seed(values['seed']);np.random.seed(values['seed']);torch.manual_seed(values['seed'])"
C75 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_wf_r2.py | 46 | contains "if values['data_order_seed']!=values['seed']:np.random.seed(values['data_order_seed'])"
C76 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2355 | contains "p10_sample_identity_manifest.jsonl sha256=42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a bytes=88068656 lines=486484"
C77 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 138 | contains "P10_READER PASS 486484 42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a"
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_step678.txt | 1419 | contains "P13 reported total records == per-root sum observed=486484 expected=486484 OK"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 174 | contains "84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955  /home/thsxw/wf_train/entry/train_entry.py"
C80 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 165 | contains "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f  /home/thsxw/wf_train/entry/entry_determinism.py"
C81 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 170 | contains "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd  /home/thsxw/wf_train/entry/entry_samples.py"
C82 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_p10.txt | 10 | contains "ran once as #2480 at 22:57:04, before this line was written"
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_p10.txt | 7 | contains "Added 2026-12-08 22:57:31 +0800"
C84 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_p10.txt | 11 | contains "Added 2026-12-08 22:57:52 +0800"
C85 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COPYOUT_p10.txt | 2136 | contains ""socket.bind","
C86 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_read_all_r3.sh | 1 | contains "nvidia-smi -L"
```
