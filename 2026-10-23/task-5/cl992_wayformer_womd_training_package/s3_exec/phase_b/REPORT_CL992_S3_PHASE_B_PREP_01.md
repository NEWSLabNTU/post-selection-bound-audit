# CL992-S3 phase B preparation record 01: 241 unreachable, entry digests confirmed on 142, P10 through the data-only stop not available

Tier 2 - if this is wrong we lose a review round or run P10 on a check the reviewer did not accept; recovered by: nothing has been written on any server in phase B, and the reviewer's ruling on section 2 decides P10 before it runs.
Action: read-only [C01][C02]

Written 2026-12-06 18:24, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C03].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. Governing records: the dispatch [C04], supplement 01 [C05] and the acceptance of phase A [C06].

- Inputs: the three governing records; 142 wrapper log #2176; 241 wrapper logs #6133 and #6134; the PC copy of the 142 training entry. Write targets: this file and its CLAIMS receipt; `s3_exec\phase_b\scripts\` (three probe and comparison scripts); `s3_exec\phase_b\records\` (two records). Downstream use: the reviewer rules on section 2; phase B starts when 241 is reachable again and the go record is written. Possible spend: none.

## 1 State at 18:21

1. Nothing has been written on 142 or 241 in phase B. The single 142 call, #2176, ran `b0_142_a.sh`, whose header and commands read and print without writing [C07][C08].
2. 241 did not answer. Two wrapper calls, at 18:15:54 and 18:16:36, ended with "Connection timed out" and return code 255 (#6133, #6134) [C09][C10][C11][C12]. A PowerShell TCP test of port 22 at about 18:17 returned False; it has no wrapper log. The owner then wrote: “241目前网络有点问题，不要尝试连241了，以免触发防火墙，到时候恢复了我再通知你” [C13]. I have made no attempt since. Phase B step 2 (on 241), step 3 (relay from 241), step 7 (AutoBot keys on 241) and the E writer files of acceptance S4 (on 241) wait for the owner's notice [C14].
3. 142 reading #2176, 18:15:49 to 18:15:52 [C08]:
   - Entry: the 13 files under `/home/thsxw/wf_train/entry` have the digests the 142 baseline config records in `entry_code_sha256`, and the PC copy has the same 13 digests; 13 of 13 equal on the three sides [C15][C16][C17]. Acceptance section 4 makes its item 17 conclusion depend on this confirmation [C18].
   - The write directory `/tmp3/thsxw_wf/womd_v1` does not exist yet [C19].
   - `/tmp3` available 2,638,237,835,264 B; memory available 457,498,939,392 B [C20][C21]. The go record takes its own readings when 241 is back.
   - MTR nuPlan seed 20261006: PID 632320 holds GPU1 with the bound command [C22][C23]; timing file inode 83100216, last written 18:15:49 [C24]; epoch 29 in progress, 28 complete checkpoints in `RUN_LINEAGE.jsonl` [C25][C26]; `run_end_record.json` absent [C27].
   - MTR median step interval (consecutive `end_s` within one epoch, epoch crossings left out), six trailing hours, newest first: 0.827, 0.894, 0.994, 0.934, 0.868 and 0.836 s [C28][C29][C30][C31][C32][C33]. In each of the six windows the median of `batch_s` plus `before_batch_s` gives the same value [C28][C33]. The largest hour is 1.20 times the smallest, with no phase B process on 142. The 10% rule against a one-hour baseline can therefore fire from this variation alone. I apply the rule as accepted; the cost is time, one writer process fewer per breach window.
   - CL807: the top level of `/tmp3/thsxw_wf/cl807` holds ten folders, from `final_prepare_20261203` to `s06_resume_memory_v5`, none named for seed 07, with 0 names withheld by the name filter [C34][C35][C36]. At 18:15:52 there was no seed-07 attempt directory, so the CL807 throttle has no object yet. Acceptance S1 applies from the first reading that shows a seed-07 attempt [C37].

## 2 P10 through `--stop-after data`: not runnable as specified (stop item of acceptance S3)

Acceptance S3 asks me to establish whether P10 can run through the entry's data-only stop with `CUDA_VISIBLE_DEVICES` empty, and to stop and report if it cannot [C38]. Finding, from the PC copy whose 13 digests equal the 142 files:

- `--stop-after` is accepted in the segment flow alone (`train_entry.py:973`) [C39]. A segment config on CPU needs devices 1 and train batch size 1 (`entry_config.py:636`, `:640`) [C40][C41]. The CPU is therefore not the obstacle.
- Before the data stop is reached (`train_entry.py:830`) [C42], `build_data` binds the field `frozen_h_manifest` and refuses on a membership problem (`train_entry.py:578`, `:583`) [C43][C44]. It then binds `frozen_root_record` and refuses on a read-binding problem (`:586`, `:591`) [C45][C46].
- The read-binding check refuses a root whose acceptance state is not COMMITTED or ACCEPTED, and a root whose acceptance basis file does not match its bound SHA (`entry_samples.py:15`, `:109`, `:112`) [C47][C48][C49].
- The segment flow also needs the field `segment`, with `sample_indices_file`, and the field `coverage_declared`; the config template marks both as pending decisions (`entry_config.py:107`, `:325`, `:327`) [C50][C51][C52].

The 100 new lzf roots have no acceptance state before the reviewer gates phase B. COMMITTED is a ledger billing state, and the local budget mode has no ledger. If I wrote ACCEPTED into a root record, I would be asserting an acceptance the reviewer has not given. P10 therefore cannot run through `--stop-after data` in phase B without a reviewer record, which S3 makes a stop item.

My reading of what it stops: P10, the last check of step 8. Steps 2 to 8, up to and including P9, do not use P10's output. If that reading is wrong, a reviewer record names the point and I hold phase B there (supplement 01 section 4) [C53].

**Proposed decision.** P10's producer becomes a CPU reader that calls the entry's own functions in the order `build_data` calls them, as CL211's `final_reader.py` did for AutoBot's `cache_v2` [C54]:
- `resolve_model_config`;
- `check_read_layout`;
- `load_wayformer_route`, with its route-source and loaded-module checks;
- the shuffle trace around the dataset build, with `verify_shuffle_trace` against each root's written count;
- `map_h5_paths` with the null map;
- `build_manifest`;
- `check_membership` against identity rows extracted separately from the lzf files with h5py (the P8 extractor).

In place of `check_read_binding`, it prints each root's `0.h5` and `file_list.pkl` digests beside the P9 manifest and leaves the acceptance state out. It writes nothing but its receipt, under `womd_v1`.

**Reasoning.** This tests, with the entry's own code, what P10 protects: the 100 roots in shard order, a total equal to the per-root sum, and no list pointing at a raw root. It does not need a reviewer record.

**Main risk.** The entry's top-level run (launcher, reservation, run root) is not exercised. The training dispatch's data-stop test covers it once the registration binds the frozen manifest and root record. A reviewer record would change my mind if it gives the 100 roots an acceptance state and basis, and values for `segment` and `coverage_declared`.

**Alternative.** The reviewer writes that record after P9. I then run the entry under its launcher with `--mode segment --stop-after data` on CPU, in a fresh root under `womd_v1`. The cost is one review round between P9 and P10.

## 3 While 241 is unreachable

- I write the acceptance-plan revision r2 and its producers: the S1 readers for MTR and CL807 with the two 20% stand-ins, the S2 manifest step, the S5 and S6 rules, and the producers of P5, P6, P7 and P10 (P10 as section 2 proposes, pending the ruling).
- I rehearse them on the PC and record the plan digest before their first run.
- The E writer files cannot be read until 241 is back. The P6 and P7 producer is checked against them then, before any write.
- The go record is written when 241 is reachable, with fresh `df -B1` and `free -b` readings, and the MTR baseline read just before step 3.

## 4 Reading record for this file

- In full: the acceptance of phase A; CL807's seed-06 reader (151 lines); CL211 `config_pilot.py` and `write_native_pilot.py`; CL447 `wf_native.py` and `run_full_wayformer_h5.py`; `entry_launcher.py`; #2176; #6133 and #6134 (`stderr.txt`, `meta.json`).
- In part: `train_entry.py` lines 1 to 203, 254 to 345, 554 to 750, 796 to 890 and 940 to 1063; `entry_config.py` lines 186 to 343 plus a name search; `entry_samples.py` lines 1 to 172; `entry_determinism.py` lines 115 to 175; `entry_budget.py` lines 138 to 215 and 479 to 520; the dispatch lines 1 to 175; supplement 01 lines 1 to 80; #2164 lines 375 to 540.
- Not read: the rest of the entry files.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Nothing was sent with the variant.

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C04 | sha | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | c89a2e5f99f6858fef1b943d6b0fedbfbcd649bade3f6df5689bcb6e96fe9751
C05 | sha | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 61cc4318d8518ca3890c47519d334d09065e3b0871272a4fef5a8e7deb4a8775
C06 | sha | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 7ff9cd058af6d85c6942531fda8afa6b94007ada7b4cfbe59df3db56054cc8dd
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\b0_142_a.sh | bbe94077ae876a22cd583f764ddec14b63d9f522ad47672291cfca1981e037be
C08 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\meta.json | 5 | contains "bbe94077ae876a22cd583f764ddec14b63d9f522ad47672291cfca1981e037be"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6133_10.4.42.241\stderr.txt | 1 | contains "port 22: Connection timed out"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6133_10.4.42.241\meta.json | 7 | contains "rc": 255"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6134_10.4.42.241\stderr.txt | 1 | contains "port 22: Connection timed out"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6134_10.4.42.241\meta.json | 7 | contains "rc": 255"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_241_NETWORK.txt | 2 | contains "241目前网络有点问题，不要尝试连241了，以免触发防火墙，到时候恢复了我再通知你"
C14 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 36 | contains "Read access is added on 241 to `/home/thsxw/cl133/E`"
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\COMPARE_ENTRY_142.json | cce1f411450374747a17c05fd028d76027bfae83aba7fe8655cc4306fc5b0845
C16 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\compare_entry_142.py | aacce511a2059d95c1a644178e05f5212687a3051e671671e2e0b5dd860c665a
C17 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 32 | contains "84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955  train_entry.py"
C18 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 54 | contains "This holds once phase B confirms on 142 that the entry files have these digests"
C19 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 18 | contains "cannot access '/tmp3/thsxw_wf/womd_v1': No such file or directory"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 10 | contains "2638237835264  56% /tmp3"
C21 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 15 | contains "420297826304 457498939392"
C22 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 7 | contains "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 632320"
C23 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 53 | contains "MTR_NUPLAN_S20261006_NAS_A0002.json"
C24 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 49 | contains "ino": 83100216, "size": 42669420, "mtime": "2026-12-06T18:15:49+08:00""
C25 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 61 | contains "[27, 28, 29] count 29"
C26 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 68 | contains "checkpoint_complete": 28"
C27 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 50 | contains "run_end_record.json False"
C28 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 62 | contains "median_interval": 0.8267532577738166, "median_batch_plus_before": 0.8267532577738166"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 63 | contains "median_interval": 0.893674282124266, "median_batch_plus_before": 0.893674282124266"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 64 | contains "median_interval": 0.9939469078090042, "median_batch_plus_before": 0.9939469078090042"
C31 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 65 | contains "median_interval": 0.9336740684229881, "median_batch_plus_before": 0.9336740684229881"
C32 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 66 | contains "median_interval": 0.8684610994532704, "median_batch_plus_before": 0.8684610994532704"
C33 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 67 | contains "median_interval": 0.8358895708806813, "median_batch_plus_before": 0.8358895708806813"
C34 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 73 | contains "CL807_LS d final_prepare_20261203"
C35 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 82 | contains "CL807_LS d s06_resume_memory_v5"
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\stdout.txt | 83 | contains "CL807_LS_HIDDEN 0"
C37 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 24 | contains "This record does not assume that a seed-07 release exists"
C38 | line | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | 34 | contains "Whether P10 can run through it with `CUDA_VISIBLE_DEVICES` empty is for the executor to establish; if it cannot, stop and report"
C39 | line | T5\cl471_wayformer_training\entry\train_entry.py | 973 | contains "if args.stop_after and flow != 'segment':"
C40 | line | T5\cl471_wayformer_training\entry\entry_config.py | 636 | contains "segment on cpu needs devices as the count 1"
C41 | line | T5\cl471_wayformer_training\entry\entry_config.py | 640 | contains "segment needs per-device batch_size 1"
C42 | line | T5\cl471_wayformer_training\entry\train_entry.py | 830 | contains "if args.stop_after == 'data':"
C43 | line | T5\cl471_wayformer_training\entry\train_entry.py | 578 | contains "binding = values['frozen_h_manifest']"
C44 | line | T5\cl471_wayformer_training\entry\train_entry.py | 583 | contains "problems = entry_samples.check_membership(rows, frozen, values['train_roots'])"
C45 | line | T5\cl471_wayformer_training\entry\train_entry.py | 586 | contains "binding = values['frozen_root_record']"
C46 | line | T5\cl471_wayformer_training\entry\train_entry.py | 591 | contains "problems = entry_samples.check_read_binding(dataset, values['train_roots'], frozen_roots, sha256_file)"
C47 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 15 | contains "ACCEPTED_ROOT_STATES = ('COMMITTED', 'ACCEPTED')"
C48 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 109 | contains "if acceptance.get('state') not in ACCEPTED_ROOT_STATES:"
C49 | line | T5\cl471_wayformer_training\entry\entry_samples.py | 112 | contains "sha256_file(basis['path']) != basis.get('sha256')"
C50 | line | T5\cl471_wayformer_training\entry\entry_config.py | 107 | contains "need = {'max_epochs', 'sample_indices_file', 'compare_checkpoint_epochs'}"
C51 | line | T5\cl471_wayformer_training\entry\entry_config.py | 325 | contains "'segment': (PENDING, '待裁定"
C52 | line | T5\cl471_wayformer_training\entry\entry_config.py | 327 | contains "'coverage_declared': (PENDING, '待裁定"
C53 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 56 | contains "If a reviewer record names a defect, stop phase B where that record says"
C54 | sha | T5\cl211_womd_train_repilot\full_code\final_reader.py | 0af9fed095dc17338d6c1271aff79c975741c05d436c05b3ee4f0165ba19be89
```
