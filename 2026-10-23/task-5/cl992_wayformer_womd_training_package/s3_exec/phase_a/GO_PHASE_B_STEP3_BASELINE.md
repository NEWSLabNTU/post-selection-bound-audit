# CL992-S3 GO_PHASE_B_STEP3_BASELINE: gate scan at 05:37:09 found no CL807 shard [C84]; MTR baseline 0.8209 s from the clean hour 04:37:10 to 05:37:10 [C90]; step 3 starts with the O1 read on 241, relay r3, then P4 and X2 on 142 [C05][C06][C07]

Tier 2 - if this is wrong we lose the step-3 relay round (33,920,772,455 B read on 241 and written to 142) or phase B throttles against a wrong MTR baseline from step 6; recovered by: the relay writes new names under 142 `womd_v1/converted` and `womd_v1/manifests`, refuses an existing target, deletes nothing and resumes from its ledger [C01][C02][C03][C20]; the baseline reaches `code/baselines.json` with deploy 2, before step 6.
Action: launch [C04][C05][C06][C07][C08]

Written 2026-12-07 05:44, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C09].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: supplement 02 [C10], plan r3 [C11], GO_PHASE_B.md [C12], the review of prep record 04 [C13], the dispatch [C14], plan r4 supplement A [C15].

- Inputs: 142 wrapper calls #2252 and #2255 (read-only; the CL807 launch and merge receipts are read there); the relay message of 「CL462 接续」 [C16]; the owner's r4a acceptance [C17]; the stand-in records of section 5.
- Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\` (records, the relay ledger `relay_step3\`); 142 `/tmp3/thsxw_wf/womd_v1` (`manifests/`, `converted/`, `receipts/`, `logs/step3_tmp`); nothing on 241 [C18].
- Downstream use: the step-4 and step-5 writers read `womd_v1/converted/<shard>` and require `receipts/P4/<shard>.txt` to end in `RESULT P4 PASS` [C19]; the baseline value goes into deploy 2 for steps 6 and 8.
- Possible spend: 33,920,772,455 B read on 241 [C20] at nice 19 and ionice best-effort 7 [C21]; the same bytes written to 142 `/tmp3`, which had 2,633,361,309,696 B free at #2252 [C22]; streamed through the PC without PC disk; P4 hashing on 142 at nice 19.

## 1 Gate scan (plan r3 G1)

- #2252, 05:19:13: the deployed gate reader found no `cpu-shard` process [C23]; the digest of `s3_throttle_r3.py` printed on 142 equals deploy 1's 9f7f515c… [C24].
- #2255, 05:37:09: no `cpu-shard` process [C84].
- During step 3 each relay send and the P4/X2 call first run the same reader; while a shard runs, nothing is written (section 5) [C05][C07].

## 2 CL807 CPU-gate shards, server clock (supplement 02 section 4 item 1)

Start is the modification time of the shard's `pid.txt`, written right after the detached start [C25]; end is that of `exit.txt`, written by the shard's wrapper after the process exited [C26]; one-second resolution.

| seed | shard | start | end | exit |
|---|---|---|---|---|
| 07 | 0 | 2026-12-06 20:20:51 | 2026-12-07 00:45:58 | 0 [C27] |
| 07 | 1 | 20:23:32 | 00:33:36 | 0 [C28] |
| 07 | 2 | 20:23:32 | 01:01:40 | 0 [C29] |
| 07 | 3 | 20:23:32 | 01:11:19 | 0 [C30] |
| 07 | 4 | 20:23:32 | 01:23:12 | 0 [C31] |
| 07 | 5 | 20:23:32 | 00:40:53 | 0 [C32] |
| 07 | 6 | 20:23:32 | 01:13:06 | 0 [C33] |
| 07 | 7 | 20:23:32 | 01:46:17 | 0 [C34] |
| 08 | 0 | 2026-12-06 23:28:10 | 2026-12-07 04:02:28 | 0 [C35] |
| 08 | 1 | 23:31:08 | 04:00:03 | 0 [C36] |
| 08 | 2 | 23:31:08 | 04:03:04 | 0 [C37] |
| 08 | 3 | 23:31:08 | 04:22:41 | 0 [C38] |
| 08 | 4 | 23:31:08 | 04:06:11 | 0 [C39] |
| 08 | 5 | 23:31:08 | 03:53:54 | 0 [C40] |
| 08 | 6 | 23:31:08 | 04:15:26 | 0 [C41] |
| 08 | 7 | 23:31:09 | 04:36:04 | 0 [C42] |

- End of the seed-07 gate: 01:46:17, the last seed-07 `exit.txt` [C43]. Last seed-08 shard end: 04:36:04 [C42].
- Merge and S5, from `launch/merge/`: seed 07 merge 02:00:57 to 02:02:25 [C44][C45], exit 0 [C46], S5 exit 0 [C47] at 02:02:26 [C48]; seed 08 merge 05:03:37 to 05:04:01 [C49][C50], exit 0 [C51], S5 exit 0 [C52] at 05:04:01 [C53]. Neither has a `failed_step.txt` [C54][C55].
- The relayed message gave 02:00 for seed 07 and 05:02 for seed 08 [C16]. This record uses the receipts above; each message time lies near that seed's merge start, not its last shard end [C44][C49].
- G2 (single-process gate) does not apply: both launch receipts record eight shards [C56].

## 3 MTR baseline (plan r3 G3; supplement 02 section 2)

- Rule: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran; B0 when no complete hour lies between the end of the seed-07 gate and step 3 [C85].
- Read 1, #2252 at 05:19:13: `mtr-clean-hour` returned OK with use_b0 true, hour 2026-12-06 19:20:51 to 20:20:51 [C86], because the seed-08 shards ran until 04:36:04 [C42]. This go supplement could not pass the gate before 05:36:04, one hour after the last seed-08 shard end; from then on a complete clean hour after the seed-07 gate exists and, under the rule, replaces B0 at step 3. So I read again after 05:36:04.
- Read 2, #2255 at 05:37:09, the same request bytes as read 1 [C87][C88]: OK with use_b0 false, hour 2026-12-07 04:37:10 to 05:37:10, after the seed-07 gate's end [C89]; median step interval 0.8209224 s over 4360 intervals, complete [C90].
- **Baseline: 0.8209224 s**, the hour 04:37:10 to 05:37:10 [C90]. `baselines.json` holds the unrounded value [C77]; the record is `records\MTR_BASELINE_STEP3.txt` [C91].
- Six complete hours before the baseline hour (supplement 02 section 4 item 3), #2255; each overlaps CL807 gate shards, so none is a candidate:
  - 03:37:10 to 04:37:10: 0.8317 s, 4215 intervals [C92]
  - 02:37:10 to 03:37:10: 0.9991 s, 3465 intervals [C93]
  - 01:37:10 to 02:37:10: 1.0987 s, 3128 intervals [C94]
  - 00:37:10 to 01:37:10: 1.3127 s, 2194 intervals [C95]
  - 2026-12-06 23:37:10 to 00:37:10: 1.1339 s, 2994 intervals [C96]
  - 22:37:10 to 23:37:10: 1.1759 s, 2674 intervals [C97]
- B0 as the CL807 seed-07 launch receipt records it: 0.8172 s for the hour 2026-12-06 19:00, 4365 intervals [C57]. My own value for that hour (#2252; window 19:00:01 to 20:00:01, placed by the timing file's one-second mtime): 0.8172121 s over 4365 intervals [C58].
- `wall_minus_mono`: 1793446120.628309 at #2255 [C98], 1793446120.6283088 at #2252 [C59], 1793446120.6283085 at the G4 check #2182 [C60]. G4 at #2182: MONO_OK, RESULT G4 PASS [C60][C61], d 0.853 s [C62]. Recheck at #2252: d 2.205 s, within 10 s [C63]. Plan r3 uses the baseline after G4 has passed [C64].

## 4 CL807 segment on the MIG during the baseline hour (supplement 02 section 4 item 2)

- The CL807 seed-07 GPU chain `launch/gpu_chain_01`, started 02:05:01 [C99], was on the MIG: its `zero_exit.txt` is dated 05:00:10 [C100] and its `rehearsal_exit.txt` 05:05:13 [C101]; no access-phase exit file was listed at 05:37:09 [C102]. CL807's GPU segments run zero, then rehearsal, then access [C103]. So the zero phase ran from the start of the hour to 05:00:10 and the rehearsal phase to 05:05:13; that the access phase followed is inferred from that order and the file names, not read from a process.
- At both reads, PID 2483395 held 812 MiB on GPU 0, which carries the MIG [C104][C105][C107]. Which CL807 phase that PID belongs to is not verified here: I did not read the chain's `pid.txt` or `stdout.txt`.
- The seed-08 merge and S5 (05:03:37 to 05:04:01, CPU, not a gate shard) also ran in the hour [C49][C53]. GPU 1 listed one process, MTR's PID 632320 [C106].
- For comparison, B0's hour: the CL807 seed-07 launch report records no MIG process at its pre-launch read [C108].

## 5 Step 3: what starts on this record

- **O1 and 241 state, first 241 wrapper call.** `step3_o1_241.sh`: `df -B1` and the mount source of `/mnt/evo/thsxw/womd_train/cl992_s3`, `free -b`, load, the P2m manifest's digest and line count (7c0bddd1…, 48,879 files [C65]) and the top-level entry count of `converted_v2`; read-only [C06][C18]. The first record after it names the filesystem [C13].
- **Relay r3.** `s3_relay_r3.sh` [C05], derived from phase A's `s3_relay.sh` [C66], by the method the dispatch allows for a stream that cannot go through a wrapper [C67]. Changes against phase A, each in the script header [C05]:
  1. G1 in every send: the 142 side runs the gate reader first; `"running": true` prints GATE_HOLD and exits 9 before any write, and the relay waits 600 s and sends again without counting an attempt; a reading without the field counts as a failed attempt.
  2. The 142-side extraction runs at nice 19 and ionice best-effort 7, as the dispatch has reads and writes run [C21].
  3. The P2m manifest goes first, by the same function, to `womd_v1/manifests/`.
  4. Every command sent is written to the ledger folder, as the dispatch asks [C68].
  - Shard list: `TRAIN_SHARDS_v1.txt`, 100 names [C69]. It runs on the PC in the background; ledger `s3_exec\phase_b\relay_step3\relay_ledger.jsonl`.
  - Stand-in: hold then pass, rerun, gate error, each as designed [C70]; the first rehearsal version had a race in my own stand-in, so no hold occurred, fixed in v2 [C71].
- **P4 and X2 on 142, one wrapper call after the relay.** `step3_p4_x2_142.sh` [C07]: gate first; the relayed manifest must have digest 7c0bddd1… [C65]; it is split by shard prefix into `receipts/P4/manifests/<shard>.sha256`; every manifest line must fall to a listed shard; deploy 1's `s3checks_r2.py manifest --row P4` [C72] writes `receipts/P4/<shard>.txt` per shard [C19]; when all 100 pass, `chmod -R a-w womd_v1/converted` and `s3checks_r2.py pinned` write `receipts/X2.txt` [C109][C110]. Stand-in: pass, rerun, a truncated file, a manifest line outside the list, gate hold, a wrong manifest digest, each as designed [C73].
- **Stops.** Relay: an item that fails three attempts stops it (exit 3), a refused rename stops it (exit 4), and I report [C05]. P4: a failing shard or a manifest line outside the list stops before X2 (exit 8), class A [C07][C74].
- **SSH.** One 241 wrapper call (O1); the relay's own connections, three per item (241 read, 142 write, 142 rename); one 142 wrapper call for P4 and X2.

## 6 Deviations and disclosures

- **`code/baselines.json`.** Plan r3 sends the baseline to `code/baselines.json` on 142 and to `records\MTR_BASELINE_STEP3.txt` [C75]. The file was made from #2255's output by `make_baselines_json.py` [C76], and its bytes are bound here [C77]; it reaches 142 with deploy 2, after step 3 has started. Reason: its reader is the controller, which first runs at step 6, and deploy 2 refuses a name that already exists under `code/` [C78], so a separate write now would make deploy 2 stop.
- **P4 input form.** Phase A rehearsed P4 with one manifest per shard [C79]; step 2 made one manifest of `converted_v2` [C80]. The per-shard parts are derived on 142 from that manifest by prefix, after its digest is checked, and the line count must be conserved (section 5).
- **Access, earlier this session.** I listed the top level of `T5\cl465_a100_repack` and one of its supplement files by name; the access blocks grant `T5\cl465_a100_repack\remote` [C81]. Nothing else there was opened. The relay reads `remote\known_hosts_142`, inside the grant.
- **CL807 times.** Section 2 uses the receipts, not the relayed times.

## 7 Plan r4 supplement A (r4a), for the reviewer with this record

- Supplement A, digest ad03b094… [C15]; its digest record, written before the first run of the rehearsal [C82]; the rehearsal, 98 of 98 cases as designed [C83]; the owner's acceptance of r4a and the step-3 trigger [C17].
- Steps 4 and 5 run under r3 with a gate scan by hand before each [C11]; steps 6 and 8 run under the r4a files after deploy 2 [C17].

## 8 Reading record for this file

- In full: supplement 02 sections 2 and 4; plan r3 sections 3 and 4; phase A `s3_relay.sh`; `s3_throttle_r3.py` lines 41 to 240; #2252 and #2255 `stdout.txt`; the CL462 relay message; the owner's r4a message.
- In part: GO_PHASE_B.md, lines 1 to 66; the dispatch, lines 60 to 130; plan r2, rows P4 and X2 and line 49; `s3checks_r2.py`, lines 180 to 200 and 719 to 724; the CL807 seed-07 launch report, lines 14, 45 and 61; CL807 `start_s07_shard0_142.sh`, `start_s07_shards_rest_142.sh`, `start_s07_merge_s5_142.sh`, `start_s08_merge_s5_142.sh` and `start_s07_gpu_chain_142.sh` (their write lines).
- Not read: the content of any CL807 share or production folder (names and times, by the phase A acceptance S1 and the owner's folder ruling); the 07 GPU chain's `pid.txt`, `stdout.txt` and `launch.json` (names and times).

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds.
SUPERSEDED-OK GO_PHASE_B.md its newer sibling GO_PHASE_B_STEP3_BASELINE.md is this file, the go supplement that plan r3 names; it adds the step-3 items and leaves GO_PHASE_B.md in force.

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
C06 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_o1_241.sh | 8bb9cd760d9c60d11b8236aea394092c84d47700a01a4c098d6f9a6da2b8998a
C07 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_p4_x2_142.sh | 0dc7a7391a4584fd668875b3c0992bd05d42d41b5e5cdc76d06ba46643d20d4b
C08 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C09 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C10 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 3b9f17f605fb09c3d8dc2726620e81c944e711ee124eca36f80b4671b76fabff
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 4b85043a2bbe9e4ffde73b961f3e05422b2d9df13fbdfdb8fdcf9cc91c54109e
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md | e79d96bbeccde2508ce83a13f28abdb1daf3d39beaeab07541eaa947cb9a469b
C13 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_PHASE_B_PREP_04_02.md | 77 | contains "Accepted as planned: `df -B1` and the mount source in step 3's first 241 wrapper call, named in the first record after it"
C14 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r4_SUPPLEMENT_A.md | ad03b09411ae5cd8eff6ca4e985e83979085dabaa9ad70b3814e559775a16bb7
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PEER_MESSAGE_2026-12-07_CL462_S08_SHARDS_DONE.txt | 2 | contains "142 上 07 的 8 个分片 02:00 全部 exit 0，08 的 8 个分片 05:02 全部 exit 0"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_R4A_ACCEPTED_STEP3_TRIGGER.txt | 2 | contains "r4a 接受。第 3 步按补充 02"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_o1_241.sh | 2 | contains "Read-only: writes nothing."
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_write_wf.py | 19 | contains "STOP: no P4 PASS for this shard"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP2_INPUT_BYTES.txt | 3 | contains "conversion_output_bytes_sum 33920772455 entries 100"
C21 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 88 | contains "Run reads and writes at nice 19 and ionice best-effort level 7"
C22 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 5 | contains "2633361309696"
C23 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 21 | contains ""observed_at": "2026-12-07T05:19:13+08:00", "running": false"
C24 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 19 | contains "9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720  /tmp3/thsxw_wf/womd_v1/code/s3_throttle_r3.py"
C25 | line | T5\cl807_wayformer_noise_production\records\start_s07_shard0_142.sh | 90 | contains "$trace/pid.txt"
C26 | line | T5\cl807_wayformer_noise_production\records\start_s07_shard0_142.sh | 86 | contains "$4/exit.txt"
C27 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 58 | contains "SHARD s07 k=0 pid=2926704 start=1796559651 2026-12-06T20:20:51+0800 end=1796575558 2026-12-07T00:45:58+0800 exit=0"
C28 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 59 | contains "SHARD s07 k=1 pid=3524858 start=1796559812 2026-12-06T20:23:32+0800 end=1796574816 2026-12-07T00:33:36+0800 exit=0"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 60 | contains "SHARD s07 k=2 pid=3524862 start=1796559812 2026-12-06T20:23:32+0800 end=1796576500 2026-12-07T01:01:40+0800 exit=0"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 61 | contains "SHARD s07 k=3 pid=3524866 start=1796559812 2026-12-06T20:23:32+0800 end=1796577079 2026-12-07T01:11:19+0800 exit=0"
C31 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 62 | contains "SHARD s07 k=4 pid=3524870 start=1796559812 2026-12-06T20:23:32+0800 end=1796577792 2026-12-07T01:23:12+0800 exit=0"
C32 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 63 | contains "SHARD s07 k=5 pid=3524874 start=1796559812 2026-12-06T20:23:32+0800 end=1796575253 2026-12-07T00:40:53+0800 exit=0"
C33 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 64 | contains "SHARD s07 k=6 pid=3524878 start=1796559812 2026-12-06T20:23:32+0800 end=1796577186 2026-12-07T01:13:06+0800 exit=0"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 65 | contains "SHARD s07 k=7 pid=3524882 start=1796559812 2026-12-06T20:23:32+0800 end=1796579177 2026-12-07T01:46:17+0800 exit=0"
C35 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 120 | contains "SHARD s08 k=0 pid=3193847 start=1796570890 2026-12-06T23:28:10+0800 end=1796587348 2026-12-07T04:02:28+0800 exit=0"
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 121 | contains "SHARD s08 k=1 pid=3195615 start=1796571068 2026-12-06T23:31:08+0800 end=1796587203 2026-12-07T04:00:03+0800 exit=0"
C37 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 122 | contains "SHARD s08 k=2 pid=3195619 start=1796571068 2026-12-06T23:31:08+0800 end=1796587384 2026-12-07T04:03:04+0800 exit=0"
C38 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 123 | contains "SHARD s08 k=3 pid=3195623 start=1796571068 2026-12-06T23:31:08+0800 end=1796588561 2026-12-07T04:22:41+0800 exit=0"
C39 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 124 | contains "SHARD s08 k=4 pid=3195627 start=1796571068 2026-12-06T23:31:08+0800 end=1796587571 2026-12-07T04:06:11+0800 exit=0"
C40 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 125 | contains "SHARD s08 k=5 pid=3195631 start=1796571068 2026-12-06T23:31:08+0800 end=1796586834 2026-12-07T03:53:54+0800 exit=0"
C41 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 126 | contains "SHARD s08 k=6 pid=3195636 start=1796571068 2026-12-06T23:31:08+0800 end=1796588126 2026-12-07T04:15:26+0800 exit=0"
C42 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 127 | contains "SHARD s08 k=7 pid=3195640 start=1796571069 2026-12-06T23:31:09+0800 end=1796589364 2026-12-07T04:36:04+0800 exit=0"
C43 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 160 | contains "S07_GATE_END 1796579177"
C44 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 88 | contains "MERGE s07 merge.start 2026-12-07T02:00:57+08:00"
C45 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 89 | contains "MERGE s07 merge.end 2026-12-07T02:02:25+08:00"
C46 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 90 | contains "MERGE s07 merge.exit 0"
C47 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 91 | contains "MERGE s07 s5.exit 0"
C48 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 92 | contains "MERGE s07 s5.end 2026-12-07T02:02:26+08:00"
C49 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 150 | contains "MERGE s08 merge.start 2026-12-07T05:03:37+08:00"
C50 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 151 | contains "MERGE s08 merge.end 2026-12-07T05:04:01+08:00"
C51 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 152 | contains "MERGE s08 merge.exit 0"
C52 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 153 | contains "MERGE s08 s5.exit 0"
C53 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 154 | contains "MERGE s08 s5.end 2026-12-07T05:04:01+08:00"
C54 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 93 | contains "MERGE s07 failed_step.txt absent"
C55 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 155 | contains "MERGE s08 failed_step.txt absent"
C56 | output | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | regex "shard_count": 8 | exactly 2
C57 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 67 | contains ""B0_hour": "2026-12-06T19:00+08:00", "B0_intervals": 4365, "B0_s": 0.8172"
C58 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_READ_2252.txt | 58 | contains "B0HOUR k=0 status=OK 2026-12-06T19:00:01+08:00..2026-12-06T20:00:01+08:00 intervals=4365 median_interval_s=0.8172121280804276"
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_READ_2252.txt | 47 | contains "wall_minus_mono=1793446120.6283088"
C60 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""verdict": "MONO_OK", "wall_minus_mono": 1793446120.6283085"
C61 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 3 | contains "RESULT G4 PASS"
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\G4_CHECK_r3_2182.txt | 2 | contains ""d_s": 0.853"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_READ_2252.txt | 57 | contains "G4_RECHECK d_s=2.205"
C64 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 46 | contains "The baseline is used only after G4 has passed in the 142 check"
C65 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_04.md | 21 | contains "the P2m manifest holds 48,879 files and has digest 7c0bddd1"
C66 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3_relay.sh | 9e0e27b11a8c71d2f8c1c2e429b7df3f59d623a4780fa79ffb5dd79a9e7192db
C67 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 129 | contains "A streamed relay that cannot go through a wrapper may follow `xfer_batch.sh`"
C68 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 129 | contains "with every command and the chunk ledger kept in the task folder"
C69 | sha | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4
C70 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_RELAY_r3.txt | 4 | contains "R3-hold-then-pass: hold logged 1"
C71 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_RELAY_r3.txt | 2 | contains "own-tool race"
C72 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\DEPLOY1_142_RECORD.txt | 20 | contains "2bd635a083bc5faca57c69267489db8279e9c0f56c9f8e63b5ad234fd48bc29f  s3checks_r2.py"
C73 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_P4_X2.txt | 4 | contains "P4X2-trunc: 00001 one byte short"
C74 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 124 | contains "a digest mismatch of a bound file, or of a relayed file after retry"
C75 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\ACCEPTANCE_PLAN_S3_r3.md | 45 | contains "The baseline goes to `code/baselines.json` on 142 and to `records\MTR_BASELINE_STEP3.txt`."
C76 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_baselines_json.py | 0e085a34ba96d4e10e2e5898da9e8bf76d5644748a424f60978d3c61bad22483
C77 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\deploy2_inputs\baselines.json | 3c7713ed57b5a723c1911d99c9cfd03a3cd54f15c6cfebf7e7ffe1bdd5eb27f1
C78 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\make_deploy_142_r4a.py | 12 | contains "later deploys: no name in the tar may already exist under code/ (exit 6)"
C79 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\rehearse_s3.py | 215 | contains "'--manifest', d / '00020.sha256'"
C80 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\GO_PHASE_B.md | 51 | contains "P2m: one manifest of `converted_v2`"
C81 | output | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | regex ^READ   . pc  . T5.cl465_a100_repack.remote$ | exactly 1
C82 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\PLAN_DIGEST_RECORD_r4a.txt | 1 | contains "before the first run of rehearse_s3_r4a.py"
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\REHEARSAL_S3_r4a.txt | 101 | contains "cases=98 written=98 satisfied=98 not_satisfied=0 missing=[]"
C84 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 21 | contains ""observed_at": "2026-12-07T05:37:09+08:00", "running": false"
C85 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_02_CL992_S3_MTR_BASELINE_ORDER.md | 24 | contains "Baseline: the latest complete hour before step 3 in which no CL807 CPU-gate shard ran"
C86 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_READ_2252.txt | 47 | contains "MCH status=OK use_b0=True hour=2026-12-06T19:20:51+08:00..2026-12-06T20:20:51+08:00"
C87 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\STEP3_READ_2252.txt | 4 | contains "0cde6b19517b91d48b5ae9af124e4eb02a150e0d79217cbc7710c4f941eab5a2"
C88 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 4 | contains "0cde6b19517b91d48b5ae9af124e4eb02a150e0d79217cbc7710c4f941eab5a2"
C89 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 47 | contains "MCH status=OK use_b0=False hour=2026-12-07T04:37:10+08:00..2026-12-07T05:37:10+08:00 s07_gate_end=2026-12-07T01:46:17+08:00"
C90 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 48 | contains "MCH window intervals=4360 median_interval_s=0.8209223530720919 complete=True"
C91 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 108c905970a4cd2af8493d35f1e9367632d405bf3260e1044433e4d4a87cd3af
C92 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 49 | contains "2026-12-07T03:37:10+08:00..2026-12-07T04:37:10+08:00 intervals=4215 median_interval_s=0.8317114170640707"
C93 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 50 | contains "2026-12-07T02:37:10+08:00..2026-12-07T03:37:10+08:00 intervals=3465 median_interval_s=0.9991333610378206"
C94 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 51 | contains "2026-12-07T01:37:10+08:00..2026-12-07T02:37:10+08:00 intervals=3128 median_interval_s=1.0986975587438792"
C95 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 52 | contains "2026-12-07T00:37:10+08:00..2026-12-07T01:37:10+08:00 intervals=2194 median_interval_s=1.3127310199197382"
C96 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 53 | contains "2026-12-06T23:37:10+08:00..2026-12-07T00:37:10+08:00 intervals=2994 median_interval_s=1.133882313966751"
C97 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 54 | contains "2026-12-06T22:37:10+08:00..2026-12-06T23:37:10+08:00 intervals=2674 median_interval_s=1.1758689244743437"
C98 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\MTR_BASELINE_STEP3.txt | 47 | contains "wall_minus_mono=1793446120.628309"
C99 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 98 | contains "2026-12-07T02:05:01+0800 launch.json"
C100 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 103 | contains "2026-12-07T05:00:10+0800 zero_exit.txt"
C101 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 100 | contains "2026-12-07T05:05:13+0800 rehearsal_exit.txt"
C102 | output | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | regex access_exit | exactly 0
C103 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_CPU_GATE_LAUNCH_20261206.md | 61 | contains "zero → rehearsal → access"
C104 | line | T5\cl471_wayformer_training\remote\ssh142_log\2252_10.2.15.142\stdout.txt | 16 | contains "GPU-d675772b-2b14-5155-8855-14786b425f58, 2483395, 812 MiB"
C105 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 16 | contains "GPU-d675772b-2b14-5155-8855-14786b425f58, 2483395, 812 MiB"
C106 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 17 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 632320, 23680 MiB"
C107 | line | T5\cl471_wayformer_training\remote\ssh142_log\2255_10.2.15.142\stdout.txt | 13 | contains "GPU 0: NVIDIA A100-PCIE-40GB (UUID: GPU-d675772b-2b14-5155-8855-14786b425f58)"
C108 | line | T5\cl807_wayformer_noise_production\REPORT_CL807_S07_CPU_GATE_LAUNCH_20261206.md | 14 | contains "MIG 无进程"
C109 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_p4_x2_142.sh | 55 | contains "chmod -R a-w"
C110 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\step3_p4_x2_142.sh | 57 | contains "pinned --root"
```
