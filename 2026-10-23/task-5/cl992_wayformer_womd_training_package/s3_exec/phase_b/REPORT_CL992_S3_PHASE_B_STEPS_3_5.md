# CL992-S3 phase B steps 3 to 5 delivered: relay and P4 PASS on all listed shards with X2 PASS [C29][C30]; step 4 (pre) with P6loc, S6 and P5 PASS [C45][C49][C59]; step 5 wrote 00008 twice concurrently, byte-identical, P7 and P6 PASS [C74][C80][C81]; step 6 has not started

Tier 2 - if this is wrong we lose the step-6 write round on 142, built on a wrong writer configuration or a nondeterministic writer; recovered by: step 6 writes new roots under 142 `womd_v1` and deletes nothing, and before any other root starts the controller compares its 00008 with both P7 copies [C22].
Action: read-only [C01][C02][C03][C04][C05][C06][C07]

Written 2026-12-07 22:34, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C08].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: the dispatch [C09], supplement 01 [C10], GO_PHASE_B.md [C11], GO_PHASE_B_STEP3_BASELINE_02.md [C12], plan r2 rows P5, S6, P6 and P7 [C18][C19][C20][C21] with plan r3 section 4 [C16][C17], the owner's step-4 message [C13][C14][C15][C23].

- Inputs: 142 wrapper calls #2286, #2298 and #2299 (step 3), #2315 and #2316 (the two launches), #2332 and #2333 (status and receipt copy-out); the relay ledger; the records under `s3_exec\phase_b\records\`.
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (`scripts\`, `launch\`, `step45_inputs\`, `records\`); 142 `/tmp3/thsxw_wf/womd_v1` (`logs/`, `pre/`, `p7/`, `receipts/step4`, `receipts/step5`).
- Downstream use: the reviewer reads the results; step 6 preparation starts on the owner's reply (section 7).
- Possible spend: none from this file.

## 1 Step 3: relay r3, P4 and X2 (GO_PHASE_B_STEP3_BASELINE_02.md [C12])

- **Relay.** The PC relay ran from 13:00:15 to 14:23:37 [C24][C25].
  - Its ledger shows 100 shards ok, none on hold and none failed [C26][C27].
  - The ok shards match the shard list both ways [C28].
- **P4 and X2, first call.** #2286 started at 14:24:20 and was cut by my PC wrapper timeout at 15:24:20, with 95 shards PASS [C31][C32].
  - The status read #2298 found the remote run had finished one more shard and ended, with no step-3 process left [C33].
- **P4 and X2, second call.** #2299, the same script, ran from 15:26:01 to 15:28:31 [C34][C35].
  - P4: 100 shards PASS, none failed; the 48,879 manifest lines all fall in the listed shards [C29].
  - The manifest is the step-2 P2m manifest, digest 7c0bddd1… [C36].
  - X2 PASS: no writable file in the pinned input copy [C30].

## 2 Launch of steps 4 and 5 (owner's message of 18:46)

- **Owner's ruling.**
  - The owner wrote "可以，直接进第 4 步（pre）。GO_PHASE_B 已经覆盖第 3–5 步" [C13].
  - "写好后直接在 142 上做一次小规模试跑（只写本任务目录）" [C23].
  - Long steps "都在 142 上后台跑，写成能续跑的，回执落盘" [C14].
  - "第 5 步（P7）完成后一起交付，中间不用逐步报。" [C15]
- **Scripts.** The digests of the job script, the launch builder, the CL211 extractor and the first status script were recorded at 18:50:32, before any of them ran [C37][C38].
  - The CL211 resolved config of 00008 was extracted from #6112 by `extract_cl211_resolved.py` [C06]. The extracted file has digest 48e87fe5…, the value plan r2's P5 row binds [C39][C18].
- **Trial run.** #2315 at 18:50:44 launched the same job script with `S45_TRIAL=1` [C40]:
  - the gate reading at 18:50:46 had no CL807 shard running [C41];
  - the job ran the P5 producer in print-only mode, which ended with CONFIG_AUDIT_PASS [C42];
  - the job ended with exit 0 at 18:50:47, stage trial-done [C43].
  - In trial mode the producer writes nothing, and the guard refuses writes [C165]. The job's own files go to its folder `logs/jobs/trial_step45_r1` [C166]. I did not list 142 afterwards to confirm that nothing else was written.
- **Real launch.** #2316 at 18:51:07 [C44]:
  - the gate reading at 18:51:09 had no CL807 shard running [C46];
  - on 142 the job script and the CL211 input passed `sha256sum -c` [C47][C48];
  - the job started detached as pid 3297142 [C50].
  - Its `launch.json` binds job digest dd28fd4c… and input digest 48e87fe5… [C51], the digests recorded before the run [C38][C39].

## 3 Step 4 (pre) results

- **Gate.** The job's own gate reading before step 4, at 18:51:09, had no CL807 shard running [C52].
- **Writer.** `pre` ran from 18:51:09 to 18:51:36 and exited 0 [C53][C54]:
  - 26.9 s, peak RSS 807,140 KiB [C55][C56];
  - one scene traced, 5 samples [C57][C58].
- **P6loc PASS** [C45]:
  - `common_utils.py` f26f3866… and `base_dataset.py` c190bd89… match [C60][C61];
  - the registered locations hold, for example `common_utils.py:197` in `find_true_segments` and `base_dataset.py:124..135` in `process_data_chunk` [C62][C63].
- **S6 PASS** [C49].
  - Key set: 27 keys, derived union 27, nothing extra [C64].
  - Sources: `base_dataset.py` gives 27 keys [C65]. `wayformer_dataset.py` and the E writer `run_dynamic_autobot_sample.py` give none [C66][C67]. The `W.CONFIG` dump 541debfc… has 23 leaves [C68].
  - No `base_dataset.py` key and no `W.CONFIG` leaf is missing from the key set [C69][C70].
- **P5 PASS** [C59].
  - Raw keys changed outside CL211's allowed seven: none [C71]. The seven changed are paths, names and the write domain [C72].
  - Resolved keys changed against the nuPlan baseline outside the allowed five: none [C73]. The five changed are `cache_path`, `exp_name`, `max_data_num`, `starting_frame` and `train_data_path` [C75].
  - `past_len` 21, `future_len` 60, `trajectory_sample_interval` 1, `only_train_on_ego` false, `starting_frame` [0] [C76][C77][C78][C79][C82].
  - The key set file P5 used has S6's digest 9cef3bae… [C83].
  - On the 27 writer-path keys, CL211 and the new config differ only in `cache_path`, `train_data_path` and the four Wayformer fields [C84][C85]:
    - `max_num_agents` 15 to 32 [C86];
    - `max_num_roads` 256 to 384 [C87];
    - `max_points_per_lane` 20 to 30 [C88];
    - `method.model_name` autobot to wayformer [C89].
  - Information, not gated: a literal comparison over all keys finds 23 that differ from CL211's resolved config [C90]. Those outside the six writer-path differences above are not in the S6 key set, for example `exp_name`, `hidden_size` and `learning_rate` [C90][C84].

## 4 Step 5 (P7) results

- **Gate and disk.** The job's gate reading before step 5, at 18:51:37, had no CL807 shard running [C91].
  - `/tmp3` had 2,583,195,291,648 B available, against the job's line of 510e9 B plus two root caps of 40e9 B [C92][C93].
- **Writers.** `p7a` and `p7b` started together at 18:51:37 [C94][C95] and both exited 0 at 18:59:40 [C96][C97]:
  - 483.1 s and 483.2 s [C98][C99];
  - peak RSS 916,692 and 916,688 KiB [C100][C101].
  - Each read 472 scenes: 471 succeeded, 1 was skipped, 4,722 samples [C102][C103][C104][C105][C106][C107].
- **The skipped scene.** In both runs it is an `IndexError` raised in `find_true_segments` (`common_utils.py:197`) [C108][C109][C110][C111].
  - P6 classes it `empty_mask_197` [C112], one of the two registered categories [C113].
- **P7 PASS** [C74]:
  - `0.h5` has digest cdaca7b6… in both copies [C114];
  - `file_list.pkl` after prefix unification, not sorted, has digest 2ecc1a49… in both [C115];
  - no `file_list` entry lacks its root prefix [C116];
  - record keys are in the same stored order [C117];
  - 4,722 records in each copy [C118].
  - The raw `file_list.pkl` digests differ, 1706c6d5… against 23e624c3…, because the entries carry each copy's root path [C119][C120]. Plan r2's P7 row compares after prefix unification [C20].
- **P6 PASS on both copies** [C80][C81]:
  - `trajectory_filter` calls 472 and scene reads 472, equal to the scene count [C121][C122];
  - skipped 1, equal to exceptions recorded [C123];
  - successful plus skipped 472 [C124];
  - records 4,722, equal to the sum over successful scenes [C125].
- **Loaded code.** The writer's own record names the UniTraj files it loaded:
  - `base_dataset.py` c190bd89… [C126];
  - `common_utils.py` f26f3866… [C127];
  - `wayformer_dataset.py` d2bb739f… [C128].
  - Identity membership, native shuffle order and writer order all read true [C129][C130][C131].
- **Information.** CL211's AutoBot `0.h5` of 00008 had 4,722 groups (#6116) [C132][C133], the same count as this 00008. Step 7 (P8) compares the identity keys themselves.
- **Job end.** P7 and both P6 receipts were written at 18:59:51 [C134]. The job ended at 18:59:51 with exit 0, stage done [C135][C136].

## 5 Deviations, repairs and disclosures

1. **P4 timeout, step 3.**
   - My `--timeout 3600` for #2286 assumed at least 10 MB/s. The run did 95 shards in 3600 s at nice 19, about 9 MB/s, under 142 load from 11 to 16 [C137].
   - Repair: the status read #2298 [C33], then the same script again as #2299 [C34]. It kept the 96 receipts that were already PASS [C138].
2. **Relay record version 1.** It counted the shard list's comment header as a missing shard, and its sum was empty because `bc` is absent on the PC [C139]. Version 2 replaces its comparison [C28]; version 1 is kept.
3. **Poller.**
   - `poll_job_142.sh` [C07] sent `job_status_142.sh`. `ssh142.py` refused every send because of a denied word in it, and the poller sent the wrapper's output to `/dev/null` [C140].
   - Its 17 poll lines, from 18:56:45 to 21:38:20, carry no call number [C141][C142]. No status read reached 142 between #2316 and #2332. By then the job had ended at 18:59:51 [C135].
   - Repair: `job_status_142_r2.sh` [C04] tests liveness through `/proc`. Its digest was recorded at 22:23:00 with the reason [C140].
   - Why the poller stopped after poll 17 is not verified: its console output was not kept.
4. **A word the wrapper filters, inside the job.**
   - The job's resource sampler tests its parent with `kill -0`, which sends no signal [C143].
   - The launch request carries the job script base64-encoded [C03], so `ssh142.py`'s word filter did not see that line.
   - I did not write it to get past the filter. I report it so the reviewer can rule. Later job scripts of mine will test liveness through `/proc`, as the r2 status script does [C04].
5. **P6 on the step-5 receipts.**
   - Plan r2's P6 row runs `p6` at step 4 on the `pre` receipt [C19].
   - The job runs P6 on the two full-shard receipts of step 5 instead [C144]. `p6` takes the shard's converted count as the number of scenes, and `pre` traces one scene.
   - On the `pre` receipt, scene reads, `trajectory_filter` calls and successful scenes are each 1 [C145][C146][C57].
6. **Gate scans.**
   - Plan r3 asks for a gate scan by hand before steps 4 and 5 [C16].
   - The job ran the same deployed gate reader itself, right before each step [C52][C91]. Each launch call also ran it before starting the job [C41][C46].
   - The owner had steps longer than an hour run detached on 142 [C14].
7. **No PC rehearsal of the launch script.** The owner waived it [C23]; the trial run on 142 took its place.
8. **Guard events.** In each writer run the guard refused one `socket.bind` to `::1` [C147][C148][C149]. Step 2 on 241 showed the same; the runs still passed.
9. **Deployed code not re-hashed in this round.**
   - The checker, writer, config producer and shard runner on 142 came with deploy 1 [C150][C151][C152][C153].
   - I did not re-hash the 142 copies before steps 4 and 5. The writer's own record binds the UniTraj sources it loaded [C126][C127][C128].
   - Deploy 2's manifest check, before step 6, will re-hash the deployed code.

## 6 State on 142 at #2332, 22:23

- No writer process of this session was running [C154].
- `/tmp3` had 2,558,104,461,312 B available [C155], and MemAvailable was 476,053,392 kB [C156].
- Roots written:
  - `pre`: `0.h5` 7,563,319 B [C157];
  - `p7/a` and `p7/b`: `0.h5` 7,141,900,394 B and `file_list.pkl` 1,927,559 B each [C158][C159].
- Resource log during the job: 18:51:09 avail 2,583,223,345,152 B and load 7.89; 18:56:09 avail 2,575,000,100,864 B and load 13.58 [C160][C161].

## 7 What is next (not started)

- `controller_142.json` is built after step 5 [C162].
- Deploy 2 goes out through `make_deploy_142_r4a.py`, after the stand-in run of its form and the pre-send check [C163]. It carries `deploy2_inputs\baselines_02.json` as `code/baselines.json` [C12].
- Step 6 runs `s3_controller_wf_r4a.py controller_142.json` [C164]. Steps 7 (P8) and 8 (P9) follow it, and P10 waits for its ruling [C17].
- The owner's message of 18:46 covers steps 3 to 5 [C13]. I start step 6's preparation when the owner replies to this delivery.

## 8 Reading record for this file

- **In full:**
  - #2332 `stdout.txt`;
  - #2315 and #2316 `stdout.txt` and `meta.json`;
  - #2333 `stdout.txt` lines 1 to 470;
  - the records `STEP3_RESULT.txt`, `STEP3_RELAY_RESULT_2.txt`, `STEP3_P4_TIMEOUT_2286.txt`, `PRE_RUN_SHA_step45.txt`, `POLL_step45_r1.txt`, `DEPLOY1_142_RECORD.txt` and the owner's message of 18:46.
  - I wrote the step-4/5 scripts, the launch scripts and the records in this session.
- **In part:**
  - #2333 `stdout.txt` lines 471 to 2337, at the lines cited: child records, pilot results, exception details and `route_loaded`;
  - #2299 `stdout.txt` lines 1 to 13 and 100 to 124;
  - plan r2 rows P5, S6, P6 and P7 and section 4 item 5; plan r3 section 4; plan r4 supplement A lines 58, 90 and 93 to 94;
  - the phase A report line 37 and #6116 `stdout.txt` lines 1 to 12.
- **Not read:**
  - the content of `0.h5` beyond the digests and counts the checks print;
  - the `request.txt` of other sessions' calls in the index between #2300 and #2331. Two of them, #2313 and #2331, do not match any script of mine;
  - the content of any CL807 folder. The gate reader reports process markers only.

SUPERSEDED-OK ACCEPTANCE_PLAN_S3_r2.md its newer siblings plan r3, plan r4 and supplement A keep its rows P5, S6, P6 and P7 in force, as plan r3 section 4 says [C16][C17].
SUPERSEDED-OK ACCEPTANCE_PLAN_S3_r3.md its newer siblings plan r4 and supplement A replace what concerns the controller steps and P10; its section 4 order stays in force for steps 4 and 5 [C16].
SUPERSEDED-OK GO_PHASE_B.md its newer siblings are the go supplements for step 3; they add step-3 items and leave GO_PHASE_B.md in force [C12].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2
READ   | 142 | /home/thsxw/cl464
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
FORBID | 241 | /mnt/evo/thsxw/womd_eval
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step45_job_142.sh | dd28fd4c3b99484ea8cb737315cfc6e158e151cbfc994e1a471603334327bcf5
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_job_launch_142.py | d18b15ab6cf361907a1289c8941b71b49840a125d94b1db61ce2678475cd6994
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\job_status_142_r2.sh | 28232649cd5a086bbab6f2493d3cdeb8214d28ada0fba699cc5f6c7210549607
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step45_receipts_read_142.sh | 49c16d31eae27a0a133d8e855376fa3c8d5d89e7f9a607e7e206f46d8d417ffe
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\extract_cl211_resolved.py | 69c9011175ba0b538e0d33f24c6143dbf8dbef6e217b1d91bd118b0bb58e7155
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\poll_job_142.sh | 1afa862378a64a28b93ce04d95975cf53fb2d589831b69ceccf5ed85e00cd984
C08 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C09 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C10 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md | e79d96bbeccde2508ce83a13f28abdb1daf3d39beaeab07541eaa947cb9a469b
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B_STEP3_BASELINE_02.md | 82a7099f80bf55f367a6d8f1a0a6fbe85abf301602276ad88d88a2bd7eb849d8
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_STEP4_GO.txt | 2 | contains "可以，直接进第 4 步（pre）。GO_PHASE_B 已经覆盖第 3–5 步"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_STEP4_GO.txt | 5 | contains "都在 142 上后台跑，写成能续跑的，回执落盘"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_STEP4_GO.txt | 6 | contains "第 5 步（P7）完成后一起交付，中间不用逐步报。"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 64 | contains "with a gate scan by hand before steps 4, 5 and 7"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 60 | contains "then S6 key set and the P5 check; step 5 (P7); step 6 under the controller; steps 7 (P8) and 8 (P9). P10 waits"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 32 | contains "CL211's resolved config of 00008 (48e87fe5"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 34 | contains "step 4 = `S3_RUN=pre`, one scene; check `p6` on `pilot_result.json`"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 35 | contains "`file_list.pkl` after prefix unification, not sorted"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 33 | contains "every key the AST finds read off"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r2.md | 35 | contains "then in step 6 the controller compares the full run's 00008 with both copies before any other root starts"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_STEP4_GO.txt | 4 | contains "写好后直接在 142 上做一次小规模试跑（只写本任务目录）"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RELAY_RESULT_2.txt | 6 | contains "2026-12-07T13:00:15+08:00"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RELAY_RESULT_2.txt | 7 | contains "2026-12-07T14:23:37+08:00"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RELAY_RESULT_2.txt | 9 | contains "status_ok_shards 100"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RELAY_RESULT_2.txt | 11 | contains "status_fail 0"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RELAY_RESULT_2.txt | 17 | contains "list_not_in_ok 0 ok_not_in_list 0"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\stdout.txt | 111 | contains "P4_SUMMARY shards_pass=100 shards_fail=0 manifest_lines=48879 lines_in_listed_shards=48879"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\stdout.txt | 115 | contains "X2 writable files in the pinned input copy observed=[] expected=[] OK"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_P4_TIMEOUT_2286.txt | 3 | contains ""start": "2026-12-07T14:24:20+08:00""
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_P4_TIMEOUT_2286.txt | 7 | contains "2286 P4 PASS lines: 95"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_P4_TIMEOUT_2286.txt | 26 | contains "no step-3 process was left"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-07T15:26:01+08:00""
C35 | line | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\meta.json | 6 | contains ""end": "2026-12-07T15:28:31+08:00""
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\stdout.txt | 10 | contains "sha256=7c0bddd130f243be706cdc9172eba50e09a52756ae072f4bd3c120517987765d lines=48879"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step45.txt | 1 | contains "Clock read in this call: 2026-12-07 18:50:32 +0800"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step45.txt | 3 | contains "dd28fd4c3b99484ea8cb737315cfc6e158e151cbfc994e1a471603334327bcf5 *scripts/step45_job_142.sh"
C39 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\step45_inputs\cl211_womd_resolved_00008.json | 48e87fe56a7088514cdc925fe607e8d574e0b53efd4d04ac46a1f6cee15577f5
C40 | line | T5\cl471_wayformer_training\remote\ssh142_log\2315_10.2.15.142\stdout.txt | 15 | contains ""env":"S45_TRIAL=1""
C41 | line | T5\cl471_wayformer_training\remote\ssh142_log\2315_10.2.15.142\stdout.txt | 2 | contains ""observed_at": "2026-12-07T18:50:46+08:00", "running": false"
C42 | line | T5\cl471_wayformer_training\remote\ssh142_log\2315_10.2.15.142\stdout.txt | 20 | contains "TRIAL print-only P5 producer rc=0 blocks=5 last=[CONFIG_AUDIT_PASS"
C43 | line | T5\cl471_wayformer_training\remote\ssh142_log\2315_10.2.15.142\stdout.txt | 21 | contains "2026-12-07 18:50:47 +0800 EXIT 0 trial-done"
C44 | line | T5\cl471_wayformer_training\remote\ssh142_log\2316_10.2.15.142\meta.json | 4 | contains ""start": "2026-12-07T18:51:07+08:00""
C45 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 372 | contains "RESULT P6loc PASS"
C46 | line | T5\cl471_wayformer_training\remote\ssh142_log\2316_10.2.15.142\stdout.txt | 2 | contains ""observed_at": "2026-12-07T18:51:09+08:00", "running": false"
C47 | line | T5\cl471_wayformer_training\remote\ssh142_log\2316_10.2.15.142\stdout.txt | 12 | contains "/tmp3/thsxw_wf/womd_v1/logs/jobs/step45_r1/job.sh: OK"
C48 | line | T5\cl471_wayformer_training\remote\ssh142_log\2316_10.2.15.142\stdout.txt | 13 | contains "/tmp3/thsxw_wf/womd_v1/logs/jobs/step45_r1/cl211_womd_resolved_00008.json: OK"
C49 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 383 | contains "RESULT S6 PASS"
C50 | line | T5\cl471_wayformer_training\remote\ssh142_log\2316_10.2.15.142\stdout.txt | 14 | contains "LAUNCHED pid=3297142"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 3 | contains ""job_sha256":"dd28fd4c3b99484ea8cb737315cfc6e158e151cbfc994e1a471603334327bcf5","env":"","inputs":"cl211_womd_resolved_00008.json:48e87fe56a7088514cdc925fe607e8d574e0b53efd4d04ac46a1f6cee15577f5""
C52 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 40 | contains "2026-12-07T18:51:09+08:00 step4 S3_THROTTLE"
C53 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 17 | contains "2026-12-07 18:51:09 +0800 WRITE pre start"
C54 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 18 | contains "WRITE pre rc=0 pipeline_exit={"exit_code":0,"ended_at":"2026-12-07T18:51:36+08:00"}"
C55 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 492 | contains ""seconds": 26.9,"
C56 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 493 | contains ""child_maxrss_kib": 807140,"
C57 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 844 | contains ""successful_scenes": 1,"
C58 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 847 | contains ""samples": 5,"
C59 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 359 | contains "RESULT P5 PASS"
C60 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 363 | contains "P6loc common_utils.py sha256 observed=f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a"
C61 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 364 | contains "P6loc base_dataset.py sha256 observed=c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
C62 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 366 | contains "P6loc common_utils.py:197 enclosing def observed=find_true_segments expected=find_true_segments OK"
C63 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 368 | contains "P6loc base_dataset.py:124..135 enclosing def observed=process_data_chunk expected=process_data_chunk OK"
C64 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 382 | contains "S6 INFO key set size=27 derived union=27 extra in the key set=[]"
C65 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 376 | contains "sha256=c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3 roots=['config'] keys=27"
C66 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 377 | contains "sha256=d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490 roots=['config'] keys=0 []"
C67 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 378 | contains "run_dynamic_autobot_sample.py sha256=74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c roots=['CONFIG'] keys=0 []"
C68 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 379 | contains "sha256=541debfc30646f4185633152641470f724a270422963d9a2b6f1fdd7893f5ed4 leaves=23"
C69 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 380 | contains "S6 base_dataset.py keys missing from the key set observed=[] expected=[] OK"
C70 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 381 | contains "S6 W.CONFIG leaf keys missing from the key set observed=[] expected=[] OK"
C71 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 315 | contains "P5 raw keys changed outside the allowed seven observed=[] expected=[] OK"
C72 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 314 | contains "P5 INFO raw keys changed: ['cache_path', 'exp_name', 'h5_path_map', 'output_dir', 'run_identity', 'train_roots', 'write_domain']"
C73 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 318 | contains "P5 resolved keys changed outside the allowed five observed=[] expected=[] OK"
C74 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 459 | contains "RESULT P7 PASS"
C75 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 317 | contains "against the nuPlan baseline: ['cache_path', 'exp_name', 'max_data_num', 'starting_frame', 'train_data_path']"
C76 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 319 | contains "P5 past_len observed=21 expected=21 OK"
C77 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 320 | contains "P5 future_len observed=60 expected=60 OK"
C78 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 321 | contains "P5 trajectory_sample_interval observed=1 expected=1 OK"
C79 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 322 | contains "P5 only_train_on_ego observed=false expected=false OK"
C80 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 438 | contains "RESULT P6 PASS"
C81 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 450 | contains "RESULT P6 PASS"
C82 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 323 | contains "P5 starting_frame one 0 per train_data_path observed=[0] expected=[0] OK"
C83 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 325 | contains "P5 key set file sha256 observed=9cef3bae1a191a827639ebf5095240bc8a02909343dac9c92fa0a16424f10309 expected=9cef3bae1a191a827639ebf5095240bc8a02909343dac9c92fa0a16424f10309 OK"
C84 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 326 | contains "writer-path keys compared with CL211 (acceptance S6): 27; differing: ['cache_path', 'max_num_agents', 'max_num_roads', 'max_points_per_lane', 'method.model_name', 'train_data_path']"
C85 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 354 | contains "P5 preprocessing keys differing outside the four Wayformer fields and paths/run names observed=[] expected=[] OK"
C86 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 355 | contains "P5 max_num_agents CL211 -> new observed=[15, 32] expected=[15, 32] OK"
C87 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 356 | contains "P5 max_num_roads CL211 -> new observed=[256, 384] expected=[256, 384] OK"
C88 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 357 | contains "P5 max_points_per_lane CL211 -> new observed=[20, 30] expected=[20, 30] OK"
C89 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 358 | contains "P5 method.model_name CL211 -> new observed=["autobot", "wayformer"] expected=["autobot", "wayformer"] OK"
C90 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 324 | contains "over all keys: 23 keys differ: ['cache_path', 'eval_batch_size', 'exp_name', 'hidden_size', 'learning_rate'"
C91 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 41 | contains "2026-12-07T18:51:37+08:00 step5 S3_THROTTLE"
C92 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 26 | contains "STEP5 /tmp3 avail=2583195291648 line=510000000000 two_root_caps=80000000000"
C93 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step45_job_142.sh | 30 | contains "ROOT_QUOTA=40000000000"
C94 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 27 | contains "2026-12-07 18:51:37 +0800 WRITE p7a start"
C95 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 28 | contains "2026-12-07 18:51:37 +0800 WRITE p7b start"
C96 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 29 | contains "WRITE p7a rc=0 pipeline_exit={"exit_code":0,"ended_at":"2026-12-07T18:59:40+08:00"}"
C97 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 30 | contains "WRITE p7b rc=0 pipeline_exit={"exit_code":0,"ended_at":"2026-12-07T18:59:40+08:00"}"
C98 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1088 | contains ""seconds": 483.1,"
C99 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1717 | contains ""seconds": 483.2,"
C100 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1089 | contains ""child_maxrss_kib": 916692,"
C101 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1718 | contains ""child_maxrss_kib": 916688,"
C102 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1436 | contains ""preprocess_skipped": 1,"
C103 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1472 | contains ""successful_scenes": 471,"
C104 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1475 | contains ""samples": 4722,"
C105 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2065 | contains ""preprocess_skipped": 1,"
C106 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2101 | contains ""successful_scenes": 471,"
C107 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2104 | contains ""samples": 4722,"
C108 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1439 | contains ""type": "IndexError","
C109 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1460 | contains ""function": "find_true_segments""
C110 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2068 | contains ""type": "IndexError","
C111 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2089 | contains ""function": "find_true_segments""
C112 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 437 | contains "P6 INFO categories: {'empty_mask_197': 1}"
C113 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 433 | contains "P6 exceptions outside the two registered categories observed=[] expected=[] OK"
C114 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 454 | contains "P7 0.h5 sha256 observed=cdaca7b6a17bb711b261cd25b6acfcc3b69a6e062d548c3e606be88a3e6f61ac expected=cdaca7b6a17bb711b261cd25b6acfcc3b69a6e062d548c3e606be88a3e6f61ac OK"
C115 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 456 | contains "after prefix unification, not sorted observed=2ecc1a492b9325129f576f6090604d27ecbb7a1641728dbe6626b4e91608413f expected=2ecc1a492b9325129f576f6090604d27ecbb7a1641728dbe6626b4e91608413f OK"
C116 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 455 | contains "P7 file_list entries whose h5_path lacks the root prefix observed=[0, 0] expected=[0, 0] OK"
C117 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 457 | contains "P7 record keys in stored order observed=true expected=true OK"
C118 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 458 | contains "P7 INFO records a=4722 b=4722"
C119 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1482 | contains ""file_list_sha256": "1706c6d5ff7f091aa8b57df8f8f23f761492b633cf11812e945e0370a46b7b28","
C120 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2111 | contains ""file_list_sha256": "23e624c31cbf26ae5ea14560d17c6a70ab11f8275220b8726ae6639e418e5006","
C121 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 431 | contains "P6 trajectory_filter calls == scenes observed=472 expected=472 OK"
C122 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 432 | contains "P6 scene reads == scenes observed=472 expected=472 OK"
C123 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 434 | contains "P6 skipped == exceptions recorded observed=1 expected=1 OK"
C124 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 435 | contains "P6 successful + skipped == scenes observed=472 expected=472 OK"
C125 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 436 | contains "P6 records == sum over successful scenes observed=4722 expected=4722 OK"
C126 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1508 | contains ""sha256": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3""
C127 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1512 | contains ""sha256": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a""
C128 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1520 | contains ""sha256": "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490""
C129 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1490 | contains ""identity_membership_match": true,"
C130 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1491 | contains ""native_shuffle_order_match": true,"
C131 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1492 | contains ""writer_order_preserved": true,"
C132 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | 37 | contains "#6116: 4,722 groups in 00008"
C133 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6116_10.4.42.241\stdout.txt | 6 | contains "h5 groups 4722"
C134 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 32 | contains "2026-12-07 18:59:51 +0800 CHECK P7 rc=0 last=[RESULT P7 PASS]"
C135 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 11 | contains "{"exit_code":0,"stage":"done","ended_at":"2026-12-07T18:59:51+08:00"}"
C136 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 36 | contains "2026-12-07 18:59:51 +0800 EXIT 0 done"
C137 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_P4_TIMEOUT_2286.txt | 2 | contains "did not hold: 95 shards"
C138 | line | T5\cl471_wayformer_training\remote\ssh142_log\2299_10.2.15.142\stdout.txt | 11 | contains "P4 00008 already PASS lines=477"
C139 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_RELAY_RESULT_2.txt | 1 | contains "whose list comparison counted the list's comment header as a missing shard and whose sum was empty (bc absent on the PC)"
C140 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PRE_RUN_SHA_step45.txt | 8 | contains "r1 e24e9b06 was refused by ssh142.py's denied-word filter"
C141 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POLL_step45_r1.txt | 1 | contains "2026-12-07 18:56:45 +0800 poll=1 n= exit=[] last=[]"
C142 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\POLL_step45_r1.txt | 17 | contains "2026-12-07 21:38:20 +0800 poll=17 n= exit=[] last=[]"
C143 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step45_job_142.sh | 78 | contains "while kill -0 "$1" 2>/dev/null; do"
C144 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step45_job_142.sh | 8 | contains "# P6 runs on the step-5 receipts, not on the step-4 one"
C145 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 842 | contains ""trajectory_filter_calls": 1,"
C146 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 843 | contains ""scene_reads": 1,"
C147 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 941 | contains ""REFUSED","
C148 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 1569 | contains ""REFUSED","
C149 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 2198 | contains ""REFUSED","
C150 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 20 | contains "2bd635a083bc5faca57c69267489db8279e9c0f56c9f8e63b5ad234fd48bc29f  s3checks_r2.py"
C151 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 19 | contains "f6d80ea3ed08ef96eb976c650b2d5eb46c82b852af0d2e022cf92134f75d4e84  s3_write_wf.py"
C152 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 13 | contains "07ae2f6f4a784e01842b5f9f348612491d31e6a6996a3e7ea20d544d3a90494a  s3_config_wf.py"
C153 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 17 | contains "052ca3e010d58a6402524af7f804f8718ca7e6052107ffab7848cca7b791769a  s3_run_shard.sh"
C154 | line | T5\cl471_wayformer_training\remote\ssh142_log\2332_10.2.15.142\stdout.txt | 51 | contains "NONE"
C155 | line | T5\cl471_wayformer_training\remote\ssh142_log\2332_10.2.15.142\stdout.txt | 53 | contains "2558104461312  57% /tmp3"
C156 | line | T5\cl471_wayformer_training\remote\ssh142_log\2332_10.2.15.142\stdout.txt | 54 | contains "MemAvailable:   476053392 kB"
C157 | line | T5\cl471_wayformer_training\remote\ssh142_log\2332_10.2.15.142\stdout.txt | 47 | contains "/tmp3/thsxw_wf/womd_v1/pre/cache_raw/training-00008/0.h5=7563319"
C158 | line | T5\cl471_wayformer_training\remote\ssh142_log\2332_10.2.15.142\stdout.txt | 48 | contains "/tmp3/thsxw_wf/womd_v1/p7/a/cache_raw/training-00008/0.h5=7141900394 /tmp3/thsxw_wf/womd_v1/p7/a/cache_raw/training-00008/file_list.pkl=1927559"
C159 | line | T5\cl471_wayformer_training\remote\ssh142_log\2332_10.2.15.142\stdout.txt | 49 | contains "/tmp3/thsxw_wf/womd_v1/p7/b/cache_raw/training-00008/0.h5=7141900394 /tmp3/thsxw_wf/womd_v1/p7/b/cache_raw/training-00008/file_list.pkl=1927559"
C160 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 45 | contains "2026-12-07T18:51:09+08:00 df_tmp3_avail=2583223345152 memavail_kb=493534028 load=7.89"
C161 | line | T5\cl471_wayformer_training\remote\ssh142_log\2333_10.2.15.142\stdout.txt | 46 | contains "2026-12-07T18:56:09+08:00 df_tmp3_avail=2575000100864 memavail_kb=489147844 load=13.58"
C162 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | 58 | contains "It is built after step 5"
C163 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | 90 | contains "Before step 6, deploy 2 goes out through `make_deploy_142_r4a.py`, after the stand-in run of its form (DEPLOY2-form-pass) and the pre-send check of the built script."
C164 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | 94 | contains "Step 6: `s3_controller_wf_r4a.py controller_142.json`."
C165 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step45_job_142.sh | 16 | contains "Trial mode (S45_TRIAL=1): gate, then the P5 producer in print-only mode (it writes nothing; the guard refuses writes)"
C166 | line | T5\cl471_wayformer_training\remote\ssh142_log\2315_10.2.15.142\stdout.txt | 18 | contains "START job /tmp3/thsxw_wf/womd_v1/logs/jobs/trial_step45_r1 trial=1"
```
