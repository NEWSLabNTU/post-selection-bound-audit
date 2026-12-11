# CL992-S3 GO_PHASE_B_STEP3_BASELINE_02: re-read at 12:53:35 after the 241 and 142 outages, no CL807 shard running [C20]; MTR baseline 0.8544 s from the clean hour 11:53:37 to 12:53:37 [C24]; it replaces the baseline of GO_PHASE_B_STEP3_BASELINE.md [C10]; step 3 starts on this record with relay r3, then P4 and X2 on 142 [C05][C07]

Tier 2 - if this is wrong we lose the step-3 relay round (33,920,772,455 B read on 241 and written to 142) or phase B throttles against a wrong MTR baseline from step 6 [C16]; recovered by: the relay writes new names under 142 `womd_v1/converted` and `womd_v1/manifests`, refuses an existing target, deletes nothing and resumes from its ledger [C01][C02][C03]; the baseline reaches `code/baselines.json` with deploy 2, before step 6.
Action: launch [C04][C05][C07][C08]

Written 2026-12-07 12:59, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C09].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: supplement 02 [C11], plan r3 [C12], GO_PHASE_B_STEP3_BASELINE.md [C10], GO_PHASE_B.md [C13], the dispatch [C14].

- Inputs: 142 wrapper call #2278 and 241 wrapper call #6231 (read-only); the owner's two messages of today [C17][C19]; GO_PHASE_B_STEP3_BASELINE.md for everything this record leaves unchanged.
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (records, the relay ledger `relay_step3\`); 142 `/tmp3/thsxw_wf/womd_v1` (`manifests/`, `converted/`, `receipts/`, `logs/step3_tmp`); nothing on 241 [C15].
- Downstream use: as GO_PHASE_B_STEP3_BASELINE.md section 5; the baseline value goes into deploy 2 for steps 6 and 8.
- Possible spend: 33,920,772,455 B read on 241 [C16] and written to 142 `/tmp3`, which had 2,630,949,654,528 B free at #2278 [C36]; streamed through the PC without PC disk; P4 hashing on 142 at nice 19.

## 0 Why a second record

- Step 3 did not start on GO_PHASE_B_STEP3_BASELINE.md: the first step-3 241 call, #6220 at 05:44:32, timed out [C18]; the 241 calls from 04:26:39 on had timed out too [C70].
- The owner wrote "241 已恢复" [C19]. The O1 read, #6231, returned at 12:51:12 (section 4) [C38].
- The first 142 call after that, #2277 at 12:50:16, returned rc 255 [C42]. The owner answered my reconnect question with "可以连上，你再看看" [C17]; the next 142 call, #2278, returned rc 0 [C43].
- Nothing was relayed and nothing was written on 142 or 241 by step 3 before this record: the relay ledger folder `relay_step3\` did not exist when this record was written.
- Supplement 02 takes the latest complete hour before step 3 [C21]. The hour 04:37:10 to 05:37:10 no longer is. This record replaces sections 3 and 4 of GO_PHASE_B_STEP3_BASELINE.md and adds the O1 reading. Its sections 1, 2, 5, 6 and 7 stay in force, except that section 5's O1 call is done.

## 1 Gate scan (plan r3 G1)

- #2278, 12:53:35: the deployed gate reader found no `cpu-shard` process [C20]. The digest of `s3_throttle_r3.py` printed on 142 equals deploy 1's 9f7f515c… [C37].
- The CL807 top level lists two folders that #2255 did not list: `s07_production_prep_r1`, dated 10:46:54 [C34], and `s07_production_prep_r2`, dated 12:20:55 [C35]. I read their names and times only. The busy list of `mtr-clean-hour` covers `s07_gates_r1` and `s08_gates_r1` only. Whether anything ran from the two new folders is not verified. Supplement 02 counts CPU-gate shards only, and the seed-07 and seed-08 CPU-gate shards had all exited by their receipts (GO_PHASE_B_STEP3_BASELINE.md section 2) [C10].
- Load average at #2278: 5.68, 7.64 and 8.10 over 1, 5 and 15 minutes [C39].

## 2 MTR baseline (plan r3 G3; supplement 02 section 2)

- Rule: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran [C21].
- Read 3, #2278 at 12:53:35, the same request bytes as reads 1 and 2 [C22][C23]: `mtr-clean-hour` returned OK with use_b0 false [C25].
  - Hour: 2026-12-07 11:53:37 to 12:53:37, after the seed-07 gate's end [C25].
  - Median step interval: 0.8544493 s over 4154 intervals, complete [C24].
- **Baseline: 0.8544493 s**, the hour 11:53:37 to 12:53:37 [C24].
  - `deploy2_inputs\baselines_02.json` holds the unrounded value [C26], made from #2278's output by `make_baselines_json.py` [C06].
  - The record is `records\MTR_BASELINE_STEP3_02.txt` [C27].
- The baseline of GO_PHASE_B_STEP3_BASELINE.md was 0.8209224 s for 04:37:10 to 05:37:10 [C28]. The new value is 4.1% higher [C24][C28].
- Six complete hours before the baseline hour (supplement 02 section 4 item 3), #2278. All six lie after the last CL807 gate shard end, in the shard table of GO_PHASE_B_STEP3_BASELINE.md section 2 [C10]:
  - 10:53:37 to 11:53:37: 0.8413 s, 4217 intervals [C29]
  - 09:53:37 to 10:53:37: 0.8484 s, 4141 intervals [C30]
  - 08:53:37 to 09:53:37: 0.8221 s, 4318 intervals [C31]
  - 07:53:37 to 08:53:37: 0.8095 s, 4427 intervals [C32]
  - 06:53:37 to 07:53:37: 0.8141 s, 4358 intervals [C33]
  - 05:53:37 to 06:53:37: 0.8102 s, 4412 intervals [C40]
- `wall_minus_mono`: 1793446120.628309 at #2278 [C25]. G4 recheck at #2278: d 1.908 s, within 10 s [C41]. B0's hour, recomputed at #2278: 0.8172121 s over 4365 intervals [C44].

## 3 CL807 segment on the MIG during the baseline hour (supplement 02 section 4 item 2)

- The CL807 seed-08 GPU chain `s08_gates_r1/launch/gpu_chain_01` ran on the MIG through the hour:
  - its `pid.txt` is dated 10:23:31 [C45] and its `launch.json` 10:23:32 [C46];
  - its `stdout.txt` was last written at 12:53:24 [C47];
  - its listing holds no `zero_exit.txt`, `rehearsal_exit.txt`, `access_exit.txt` or `exit.txt` [C52][C53]; each of those names appears in #2278 only in the seed-07 chain's listing [C48][C49][C50][C51].
- CL807's GPU segments run zero, then rehearsal, then access [C54]. So the seed-08 chain was in its zero phase during the whole hour. That is inferred from that order and the file names, not read from a process.
- At #2278 PID 989021 held 27102 MiB on GPU 0, which carries the MIG [C55][C56]. That this PID is the seed-08 chain is not verified: I did not open its `pid.txt`.
- The seed-07 chain had ended by then: its `access_exit.txt` and `exit.txt` are dated 05:48:50 [C48][C49]. GPU 1 listed one process, MTR's PID 632320 [C57].
- Supplement 02 keeps this load in the baseline [C58]. For the reviewer: the four hours from 05:53:37 to 09:53:37 lie between the seed-07 chain's exit and the seed-08 chain's start. Their medians were 0.8095 to 0.8221 s [C31][C32][C33][C40]. The hour that holds the seed-08 start, the hour after it and the baseline hour were 0.8413 to 0.8544 s [C24][C29][C30]. Those values fit the seed-08 chain adding load to MTR; they do not establish it as the cause.

## 4 O1, first 241 wrapper call (review of prep record 04 [C59])

- #6231, 12:51:12, `step3_o1_241.sh`, read-only [C69][C15].
- `/mnt/evo/thsxw/womd_train/cl992_s3` and `converted_v2` are on `/dev/sdb1`, mounted at `/home`, ext4 [C60][C61]. `/dev/sdb1` had 2,407,382,118,400 B available [C62].
- The P2m manifest still has digest 7c0bddd1… and 48,879 lines [C63][C64]. `converted_v2` has 100 top-level entries [C65].
- The first record after #6231 names the filesystem [C66]. Step 3 writes nothing on 241 [C15]. Any later 241 write is held against `/dev/sdb1`.

## 5 Step 3: what starts on this record

- As GO_PHASE_B_STEP3_BASELINE.md section 5 [C10], without its O1 call (done, section 4):
  - relay r3 [C05] with the shard list `TRAIN_SHARDS_v1.txt` [C67], in the background on the PC, ledger `s3_exec\phase_b\relay_step3\relay_ledger.jsonl`;
  - after it, P4 and X2 on 142 in one wrapper call [C07].
- The scripts and their digests are those GO_PHASE_B_STEP3_BASELINE.md binds [C05][C07].
- SSH: the relay's own connections, three per item; one 142 wrapper call for P4 and X2.

## 6 Deviations and disclosures

- **Baseline file name.** `deploy2_inputs\baselines.json` (#2255) stays as delivered and is not deployed. Deploy 2's manifest, not yet written, will name `baselines.json` under `code/` with `deploy2_inputs\baselines_02.json` as its source [C26]. The deploy builder takes the code path and the PC source per item [C68].
- **Read to start.** The baseline hour ends at 12:53:37 [C25]; step 3 starts when this record has passed the gate, some minutes later. The gap is the time to write and gate this record, as with GO_PHASE_B_STEP3_BASELINE.md (read 05:37:09, record written 05:44) [C10]. I do not read again before the relay starts: each new read would move the hour by the same gap.
- **VPN.** I issued no `rasdial` [C17]; NEWSLAB215 was listed as connected at 12:52:05 [C17].

## 7 Reading record for this file

- In full: supplement 02 sections 1 to 4; GO_PHASE_B_STEP3_BASELINE.md; #2278 `stdout.txt`; #6231 `stdout.txt`; the owner's two messages of today.
- In part: `make_deploy_142_r4a.py`, lines 1 to 40 and 83 to 84.
- Not read: the content of any CL807 share, production or production-prep folder (names and times, by the phase A acceptance S1 and the owner's folder ruling); the seed-08 GPU chain's `pid.txt`, `stdout.txt` and `launch.json` (names and times).

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds.
SUPERSEDED-OK GO_PHASE_B.md its newer siblings are the go supplements GO_PHASE_B_STEP3_BASELINE.md and this file; they add step-3 items and leave GO_PHASE_B.md in force.
SUPERSEDED-OK GO_PHASE_B_STEP3_BASELINE.md its newer sibling is this file, which replaces its baseline and MIG sections and leaves the rest in force [C10].
SUPERSEDED-OK MTR_BASELINE_STEP3.txt its newer sibling MTR_BASELINE_STEP3_02.txt is the new read, and the old record is bound here for the earlier baseline value [C28].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt
READ   | pc  | T5\cl465_a100_repack\remote
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 142 | /tmp3/thsxw_wf/cl807
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cl992_s3
FORBID | 241 | /mnt/evo/thsxw/womd_eval
```

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_relay_r3.sh | 12 | contains "# Nothing is deleted: each attempt extracts into its own staging directory"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_relay_r3.sh | 62 | contains "test ! -e $dst/$name && mv $st/$name $dst/$name"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_relay_r3.sh | 39 | contains "then return 0; fi"
C04 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_relay_r3.sh | 138ffd3e8baecaf24fdca90fabf7aebab9243a997727e0592769c5257c19c3d5
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_baselines_json.py | 0e085a34ba96d4e10e2e5898da9e8bf76d5644748a424f60978d3c61bad22483
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_p4_x2_142.sh | 0dc7a7391a4584fd668875b3c0992bd05d42d41b5e5cdc76d06ba46643d20d4b
C08 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B_STEP3_BASELINE.md | 64877ce5b2bdf5623c854d7a4af001f36ee01a4f2f88021e3fd6fc5e7837facb
C11 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md | e79d96bbeccde2508ce83a13f28abdb1daf3d39beaeab07541eaa947cb9a469b
C14 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_o1_241.sh | 2 | contains "Read-only: writes nothing."
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP2_INPUT_BYTES.txt | 3 | contains "conversion_output_bytes_sum 33920772455 entries 100"
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_VPN215.txt | 4e7b1420c6bfbafd8ea07d30257444d419b8c125bcc18623ae99d033186c3b94
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_241_UNREACHABLE_0544.txt | 7 | contains ""n": 6220 "start": "2026-12-07T05:44:32+08:00" "rc": 255"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-07_241_BACK.txt | 2 | contains "241 已恢复"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 21 | contains ""observed_at": "2026-12-07T12:53:35+08:00", "running": false"
C21 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 24 | contains "Baseline: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 4 | contains "0cde6b19517b91d48b5ae9af124e4eb02a150e0d79217cbc7710c4f941eab5a2"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 4 | contains "0cde6b19517b91d48b5ae9af124e4eb02a150e0d79217cbc7710c4f941eab5a2"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 48 | contains "MCH window intervals=4154 median_interval_s=0.8544492868240923 complete=True"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 47 | contains "MCH status=OK use_b0=False hour=2026-12-07T11:53:37+08:00..2026-12-07T12:53:37+08:00 s07_gate_end=2026-12-07T01:46:17+08:00 wall_minus_mono=1793446120.628309"
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\deploy2_inputs\baselines_02.json | b4c9b061edd3dc976c2c5c1518926b75de96cafb29ed0978b537fb9fceeda711
C27 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 61e67d22b78453b632ec4bcf02f840c62f51f03ff686fa27f5c4f83fcdfd5ffa
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 48 | contains "MCH window intervals=4360 median_interval_s=0.8209223530720919 complete=True"
C29 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 49 | contains "2026-12-07T10:53:37+08:00..2026-12-07T11:53:37+08:00 intervals=4217 median_interval_s=0.8413378838449717"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 50 | contains "2026-12-07T09:53:37+08:00..2026-12-07T10:53:37+08:00 intervals=4141 median_interval_s=0.8484316230751574"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 51 | contains "2026-12-07T08:53:37+08:00..2026-12-07T09:53:37+08:00 intervals=4318 median_interval_s=0.8220577680040151"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 52 | contains "2026-12-07T07:53:37+08:00..2026-12-07T08:53:37+08:00 intervals=4427 median_interval_s=0.8094724901020527"
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 53 | contains "2026-12-07T06:53:37+08:00..2026-12-07T07:53:37+08:00 intervals=4358 median_interval_s=0.8141314401291311"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 38 | contains "2026-12-07T10:46:54+0800 s07_production_prep_r1"
C35 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 39 | contains "2026-12-07T12:20:55+0800 s07_production_prep_r2"
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 5 | contains "2630949654528"
C37 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 19 | contains "9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720  /tmp3/thsxw_wf/womd_v1/code/s3_throttle_r3.py"
C38 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 1 | contains "CLOCK 2026-12-07 12:51:12 +0800"
C39 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 11 | contains "5.68 7.64 8.10"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 54 | contains "2026-12-07T05:53:37+08:00..2026-12-07T06:53:37+08:00 intervals=4412 median_interval_s=0.8101997647900134"
C41 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 57 | contains "G4_RECHECK d_s=1.908"
C42 | line | T5\cl471_wayformer_training\remote\ssh142_log\index.jsonl | 2277 | contains ""n": 2277, "host": "10.2.15.142", "start": "2026-12-07T12:50:16+08:00""
C43 | line | T5\cl471_wayformer_training\remote\ssh142_log\index.jsonl | 2278 | contains ""end": "2026-12-07T12:53:54+08:00", "rc": 0"
C44 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3_02.txt | 58 | contains "B0HOUR k=0 status=OK 2026-12-06T19:00:01+08:00..2026-12-06T20:00:01+08:00 intervals=4365 median_interval_s=0.8172121280804276"
C45 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 167 | contains "2026-12-07T10:23:31+0800 pid.txt"
C46 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 166 | contains "2026-12-07T10:23:32+0800 launch.json"
C47 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 169 | contains "2026-12-07T12:53:24+0800 stdout.txt"
C48 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 100 | contains "2026-12-07T05:48:50+0800 access_exit.txt"
C49 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 101 | contains "2026-12-07T05:48:50+0800 exit.txt"
C50 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 104 | contains "2026-12-07T05:05:13+0800 rehearsal_exit.txt"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 107 | contains "2026-12-07T05:00:10+0800 zero_exit.txt"
C52 | output | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | regex 0800 [a-z]+_exit\.txt | exactly 3
C53 | output | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | regex 0800 exit\.txt | exactly 1
C54 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_CPU_GATE_LAUNCH_20261206.md | 61 | contains "zero → rehearsal → access"
C55 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 16 | contains "GPU-d675772b-2b14-5155-8855-14786b425f58, 989021, 27102 MiB"
C56 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 13 | contains "GPU 0: NVIDIA A100-PCIE-40GB (UUID: GPU-d675772b-2b14-5155-8855-14786b425f58)"
C57 | line | T5\cl471_wayformer_training\remote\ssh142_log\2278_10.2.15.142\stdout.txt | 17 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 632320, 23680 MiB"
C58 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 25 | contains "their load stays in the baseline as acceptance S1 had it"
C59 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 77 | contains "Accepted as planned: `df -B1` and the mount source in step 3's first 241 wrapper call, named in the first record after it"
C60 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 6 | contains "/dev/sdb1 /home  ext4   rw,relatime"
C61 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 11 | contains "/dev/sdb1      7937302376448 5449887862784 2407382118400  70% /home"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 4 | contains "2407382118400"
C63 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 19 | contains "7c0bddd130f243be706cdc9172eba50e09a52756ae072f4bd3c120517987765d  /mnt/evo/thsxw/womd_train/cl992_s3/manifests/converted_v2.sha256"
C64 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 20 | contains "lines 48879"
C65 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6231_10.4.42.241\stdout.txt | 21 | contains "== converted_v2 top-level entries 100"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_O1_241_6231.txt | 28 | contains "are on /dev/sdb1 mounted at /home"
C67 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C68 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_deploy_142_r4a.py | 7 | contains "{"items": [{"name": "<path under womd_v1/code>", "src": "<PC path>", "sha256": "<expected>"}, ...]"
C69 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_o1_241.sh | 8bb9cd760d9c60d11b8236aea394092c84d47700a01a4c098d6f9a6da2b8998a
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_241_UNREACHABLE_0544.txt | 3 | contains ""n": 6216 "start": "2026-12-07T04:26:39+08:00" "rc": 255"
```
