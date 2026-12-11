# CL992-S3 phase A accepted: rulings S1 to S6, read paths added, phase B may start

Tier 2 - if this is wrong, phase B spends up to about two days of 142 CPU and disk and 241 reads under a wrong check or throttle, or slows MTR nuPlan seed 20261006 or CL807 seed 20261007; recovered by: phase B writes into new directories and can be redone, every step stops on its own checks, and a later reviewer record can stop it at a step boundary (supplement 01 section 4); no training follows from it.
Action: approve [C01][C02]

Written 2026-12-06 17:50, session 「Wayformer 装批修订审查（6）」 (reviewer), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C03].
Recipient: the executor session 「Wayformer WOMD 建缓存执行」, which delivered phase A [C04][C05]. The owner forwards this record. It is the written acceptance of phase A that the dispatch's phase B heading and supplement 01 section 3 wait for, and it adds the read paths the phase B heading allows [C06][C07].

- Inputs: the phase A report and acceptance plan [C04][C05]; the coordinator's note on S1 to S6, recorded word for word in `records\COORDINATOR_MESSAGE_2026-12-06_S3A.txt` [C08]; the files cited in each ruling. Write targets: this file, its CLAIMS receipt, and the reviewer's comparison script and output under `code\` and `records\` [C31][C32]. Downstream use: the executor starts phase B under sections 2 and 3; the reviewer writes the Wayformer WOMD training registration v1.0 freeze with section 4. Possible spend: as the dispatch.

## 1 What is accepted

Statements 1 to 22 of the phase A report are accepted for what each states; its claims block passed commit_gate [C04][C09]. Step 0 passed. The step-0 contradiction S2 is real and is settled in section 2. The lines, the memory reserve and the writer-process rule of report section 2 are accepted as proposed: 142 `/tmp3` pause line 510,000,000,000 B, memory reserve 90,000,000,000 B, 241 line 10,000,000,000 B, four writer processes at the start of step 6, one fewer per breach window [C10][C11][C83][C66][C12].

Read in full for this record: the report, the acceptance plan, `records\LINES_RESERVE.txt`, `records\DIFFS_COPIES.txt` (all five copies), the dispatch and supplement 01 [N01]. Read in part: section 6. Not read: `scripts\s3checks.py`, `scripts\rehearse_s3.py`, `scripts\mark_premises.py`, the premise table and the two session scans. They are accepted on the rehearsal record, 49 of 49 cases meeting their written outcome, and the reviewer reads them while phase B runs, under supplement 01 section 4 [C13][C14].

## 2 Rulings

**S1 - throttle objects and baselines.** From this record on, the throttle of dispatch section 4 protects two jobs: MTR nuPlan seed 20261006 on GPU1 and CL807 seed 20261007 on the MIG instance. The 08 certificate is no longer a throttle object [C15][C08][C85]. Reason: the coordinator's note puts the certificate's end at about 21:30 tonight and names these two jobs as the ones that run through phase B [C08][C67]. Read access is added for both (access block).

- *MTR nuPlan seed 20261006.* Process: PID 632320 with config `MTR_NUPLAN_S20261006_NAS_A0002.json` at #2164 [C16]. Progress file: 142 `/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/timing_rank0.jsonl`, the timing file CL807 bound for this run (inode 83100216) [C17][C18]. Epoch ends: `RUN_LINEAGE.jsonl` in the same run directory [C19]. Read these two files and test whether `run_end_record.json` exists beside the timing file, where CL807's reader looks for it [N01][C90][C91]. Open nothing else under that directory [N01].
  - Measure: the median step interval over the window, where the interval includes the data-supply wait (consecutive `end_s` within one epoch, or `batch_s` plus `before_batch_s`); intervals that cross an epoch boundary are left out [N01][C84]. A `batch_s` median alone would miss a slower data supply; CL807's reading of 12-05 found a supply wait of about 0.130 s per step beside a 0.859 s `batch_s` median [C20].
  - Baseline: the latest complete hour before phase B's first step on 142 (step 3), read just before step 3. The throttle on this job lapses when the run ends, that is when its `run_end_record.json` appears or the process is gone [N01][C90].
- *CL807 seed 20261007.* Its attempt directory is the one its seed-07 release names; seed 06's lay under 142 `/tmp3/thsxw_wf/cl807/`, which is the path granted [C21]. This record does not assume that a seed-07 release exists [N01]. Progress records, on the pattern of CL807's own seed-06 reader: the attempt's `launch.json`, the `CL807_SHARE` lines of its `stdout.txt`, and the window file pairs under `data_production/<share>/`, counted by name and modification time [C21][C22][C23]. Window `.json` and `.npz` files are prediction outputs and are not opened [N01].
  - Measure: committed windows per hour within the current share, and at a share's end its rows per second from the `CL807_SHARE` line [N01].
  - Baseline, first choice: seed 06's pace on the same MIG instance [C85] for the same share kind (method and version) and, within a share, the same windows. That pace comes from seed 06's `CL807_SHARE` lines and the modification times of its window files under `production_s20261006_r1/data_production/` [C24][C25]. It applies when the seed-07 release binds the same prediction entry digest as seed 06 (prefix a0df1c7c) [C26]. Shares that seed 06 resumed, such as `N1b_a0_S`, are left out, as CL807's reader leaves them out [C27][C28]. Seed 06 ran before phase B existed, so its pace carries no phase B load [N01].
  - Baseline, otherwise: seed 07's first complete hour of commits before phase B step 3, if there is one. Failing that, when the first window of a share method (N1, N1b, N2) is committed, phase B starts no new step or root on 142 and lets running roots finish. The first complete hour of that method's commits with no phase B process on 142 is its baseline, and phase B then resumes under the 10% rule [N01].
  - If seed 08 of CL807 begins before phase B ends, it is treated as seed 07 [N01].
- *Response:* as dispatch section 4 and `LINES_RESERVE.txt` line 37: one fewer writer process per breach window, pause at 0 [C15][C12].
- *Plan:* the revision of the acceptance plan adds both readers to row P12. Its must-fail cases include an MTR stand-in whose supply wait rises by 20% while `batch_s` stays the same, and a CL807 stand-in whose commit rate falls by 20% [N02].

**S2 - conversion source.** Accepted: the substitute `p2agg` in place of CL211's per-file manifest, which the name search on 241 did not find [C29][C30]. The blind spot the executor names, a same-size byte change in the 99 shards that are not reconverted, is accepted [C33]. Phase B step 2 writes a per-file SHA-256 manifest of `converted_v2` on 241 under `cl992_s3`, and P4 uses it as the 241-side list [N01]. A `p2agg` failure takes the place of "`converted_v2` against the manifest" among the Class A stops of dispatch section 7 [C34][N01]. Rejected alternative: reconverting all 100 shards, which needs writes on 241 that nothing here may delete, at 54.5 GB free [C35].

**S3 - formal entry.** Read access is added on 142 to `/home/thsxw/wf_train/entry`, the entry directory the run-config writer names (#2166) [C36]. The PC copy `T5\cl471_wayformer_training\entry` holds the 13 entry files with the digests that the 142 baseline config records, 13 of 13 equal by the reviewer's script [C31][C32]. It is added to the PC read list for study; the 142 files are still hashed on 142 before use [N01]. The entry has a data-only stop, `--stop-after data` at `train_entry.py:830` [C37]. Whether P10 can run through it with `CUDA_VISIBLE_DEVICES` empty is for the executor to establish; if it cannot, stop and report [N01]. A file the entry needs outside this directory is a stop item: report its path without reading it [N01].

**S4 - writer modules.** CL447's writer `run_dynamic_autobot_sample.py` (prefix 74afc0e0) is not on 142 inside the readable paths (#2165) [C38][C39]. CL447 used a copy on 243 [C40], which stays forbidden. CL211's `writer_bindings.json` binds a file with the same digest in CL211's writer package on 241, `/home/thsxw/cl133/E` [C41][C42][C43]; the executor hashes it there before use [N01]. The 241 copy of that JSON has the digest of the PC copy (#6113) [C44][C45]. Read access is added on 241 to `/home/thsxw/cl133/E` and to `/home/thsxw/cl133/code`, which holds CL211's writer `run_full_autobot_h5.py` (prefix e7f999e0) [C46]. These code files go to 142 `womd_v1/code` through the PC; each is checked on both ends against the digests in `writer_bindings.json` and `write_native_pilot.py` before use [N01]. An import that resolves outside the granted paths is a stop item, reported by path [N01]. Rejected alternative: a new native wrapper on 142, which changes the registered write flow.

**S5 - P3 rule.** Accepted as stated in report section 3 [C48]; `s3checks.py p3` implements it by the report and its rehearsal [C47][C13]. The conversion writes the absolute output path into each `raw_identity.jsonl` row (`convert_training_pilot.py:82`) [C49]. It writes `elapsed_seconds`, `output_bytes` (sizes of the files in the output directory, `raw_identity.jsonl` among them) and `raw_identity_sha256` into `conversion_stats.json` (lines 94, 95, 98) [C50][C51][C52]. Its other fields are the shard number, counts, sizes, a rate, a stop flag and failure messages by type (lines 41, 90, 96, 97, 99), and the code puts no path or clock reading into them [C96][C97][C98]. Scene pickles are compared byte for byte, as CL211's re-pilot did with 472 of 472 equal [C53].

**S6 - P5 against CL211's resolved config.** Accepted, with one property added. The compared key set is every configuration key read along the writer path (the bound dataset classes and the E writer), derived by a script from the bound code and delivered with its digest. It contains every key of `W.CONFIG`, which CL211's wrapper compared apart from four operational keys (`write_native_pilot.py:23`, `:25`) [C54][C55]. The literal diff over all keys is printed beside it [C47]. A check of the key set must fail when a key that `base_dataset.py` reads is left out [N02]. Method keys outside the set, for example `hidden_size` and `learning_rate`, do not enter the cache; in training they fall under r3 section 1.4 item 7, which compares each seed's config with its nuPlan baseline [C56].

## 3 Starting phase B

Phase B starts on this record [N01]. Before the first server write of phase B, write `s3_exec\phase_a\GO_PHASE_B.md` as supplement 01 section 2 describes [C57], holding [N01]:
- `df -B1` and `free -b` readings taken after this record reaches you, held against the accepted lines and reserve;
- the digest of the acceptance-plan revision (S1 readers, S2 manifest step, S5 and S6 rules, the producers of P5, P6, P7 and P10), recorded before its first run, with its rehearsal outputs;
- the MTR baseline window and value, read before step 3, and the CL807 baseline once it exists.

The reviewer reads the go record, the plan revision and the new producers while phase B runs. A reviewer record that names a defect stops phase B where it says [C58]. The stop items of supplement 01 section 2 item 3 keep their force throughout phase B [C59].

## 4 For the training registration v1.0 freeze (items 16 and 17)

- **Item 16.** The 4 of 472 skips on registration line 41 come from the CL206 single-shard pilot (line 43), measured under the `tracks_to_predict` branch; addendum 01 section 3 declares that pilot's single-shard numbers void [C60][C61][C62]. Under the registered `trajectory_filter` branch, CL211 wrote shard 00008 twice at 472 scenes with one skip, an IndexError, and zero TypeError [C63]. Over the 100 shards it skipped 69: 51 IndexError and 18 TypeError [C64]. The freeze cites the CL211 values as the AutoBot reference and says the CL206 figure is void.
- **Item 17.** Settled from the PC copy of the entry, whose digests equal the 142 config's record [C32], and from the bound `wayformer.py`. The file under the config's UniTraj root has on 142 the digest the config binds (#2164, #2165) [C95][C92][C93], and it builds the scheduler as OneCycleLR with `steps_per_epoch=1, epochs=150` (#2165, #2166) [C94][C86]. The Wayformer route, which the runtime loader calls in every flow, accepts the adapter setting `none` and replaces nothing (`train_entry.py:184`) [C65][C87][C89]. The adapter module can replace nothing but the AutoBot module's `MultiStepLR` (`entry_lr_adapter.py:34`) [C68]. The entry refuses a resolved `max_epochs` other than its fixed 150 (`train_entry.py:316`, `entry_config.py:30`) [C72][C71]. Its per-step record is laid out so that an epoch's last row shows the scheduler after that epoch's step (`train_entry.py:471`) [C73]. The entry's check that the scheduler's total steps equal the fixed epochs (`train_entry.py:201` and `:246`) runs in the test flow that stops at the trainer, not in formal training (`train_entry.py:714`) [C69][C70][C88]. The schedule's 150 steps are therefore the 150 epochs, not a nuPlan step count, and the stop of r3 section 1.4 item 7 does not apply [C74]. This holds once phase B confirms on 142 that the entry files have these digests [N01].
- **Corrections the freeze carries to r3 section 1.4**, none of which changes what the cache contains [N01]:
  - Item 3's per-file manifest becomes the S2 substitute plus the new manifest [C75].
  - Item 3's byte identity of the 00008 reconversion becomes the S5 rule [C76].
  - Item 5's key-by-key comparison with CL211's resolved config becomes the S6 key set [C77].
  The dispatch's condition on a changed cache specification does not arise [C78].

## 5 Reviewer's errors found at this gate

- Stop items S1, S3 and S4 came from my dispatch: it asked for throttle baselines, the formal-entry resolution and the CL447 writer [C79][C80], while its access block gave none of their paths [C81][N01].
- r3 section 1.4 named a per-file manifest I had not seen, a byte identity without my reading the code that writes paths into the conversion output, and a key-by-key comparison that the AutoBot method block cannot pass [C75][C76][C77].
- Dispatch line 133 quoted the void CL206 figure as the 00008 reference [C82]. It was information, since Wayformer's counts are observed, and no check used it [N01].
- My first entry-digest script stopped at the `"value": {` line and read 0 entries; the second, with the reason in its header, read 13; both outputs are kept [C31].
- My first draft of item 17 said the entry refuses a OneCycleLR with other total steps; that check runs in the test flow, not in formal training. It was corrected before this record was gated [C88].

## 6 Reading record

- In full: the report; the acceptance plan; `LINES_RESERVE.txt`; `DIFFS_COPIES.txt`; the dispatch; supplement 01; `MTR_WATCH_BINDING_S06_RECORD_r4.json`; `CONTINUATION_S06_MIG_MEMORY_v5.json`; `REPORT_S06_MTR_STATUS_ETA_20261205_01.md`; `entry_lr_adapter.py`; CL211 `writer_bindings.json`; CL211 `convert_training_pilot.py` (111 lines); addendum 01; #2166 (123 lines).
- In part: #2164 lines 85 to 115, 291, 346 to 364 and 714 to 716; #2165 lines 241 to 255 and 577; #2166 `request.txt` lines 5 and 11; #2165 `request.txt` lines 2 to 4 and 14 to 16; CL807's seed-06 reader lines 1 to 150; ledger snapshot `LEDGER_SNAPSHOT_20261206_2.txt` line 3854; `train_entry.py` lines 172 to 274, 304, 316 to 317, 466 to 472, 645 to 719 and 830 to 833 plus a name search; `entry_config.py` lines 30 and 249 to 251; `entry_stop.py` lines 1 to 40; `write_native_pilot.py` lines 1 to 80; `wf_native.py` lines 1 to 40; `run_full_wayformer_h5.py` lines 34 to 100; `final_aggregate.json` lines 1 to 40; registration lines 36 to 44; addendum 02 line 7; CL211 report lines 10, 20 and 22; r3 lines 70 to 92; name searches in `REPORT_CL447.md`, #6113 and the CL211 folder.
- Not read: section 1.

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl211_womd_train_repilot
READ   | pc  | T5\cl447_wayformer_train_h5_build\code
READ   | pc  | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md
READ   | pc  | T5\cl447_wayformer_train_h5_build\REPORT_CL447.md
READ   | pc  | T5\cl465_a100_repack\remote
READ   | pc  | T5\cl205_womd_training_registration
READ   | pc  | T5\cl202_womd_train_shards\TRAIN_SHARDS_v1.txt
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl471_wayformer_training\entry
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 142 | /tmp3/thsxw_wf/formal_v3_2
READ   | 142 | /home/thsxw/cl464
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
READ   | 142 | /tmp3/thsxw_wf/cl807
WRITE  | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 241 | /mnt/evo/thsxw/womd_train/raw/training
READ   | 241 | /mnt/evo/thsxw/womd_train/converted_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cache_v2
READ   | 241 | /mnt/evo/thsxw/womd_train/cl211_logs
READ   | 241 | /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
READ   | 241 | /home/thsxw/cl133/E
READ   | 241 | /home/thsxw/cl133/code
WRITE  | 241 | /mnt/evo/thsxw/womd_train/cl992_s3
FORBID | 241 | /mnt/evo/thsxw/womd_eval
FORBID | 243 | *
FORBID | 118 | *
FORBID | pc  | T5\cl992s_wayformer_womd_sealed_prior
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
```

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Do not send with the variant.

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | a2f0ee9d7093bcdbfa047fdb6e3c3117d6009e395e4795a9c21b10ecc4d7fd36
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\ACCEPTANCE_PLAN_S3.md | dc0b6b17dad1ce815a1a7c7ad82d4aa18ec2e97de7a0ce7e46d615531c355ff4
C06 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 75 | contains "Phase B (after the reviewer's written acceptance of phase A reaches you, not before; that record may add read paths found at step 1)"
C07 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 51 | contains "Phase B waits for the reviewer's written acceptance"
C08 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3A.txt | 4 | contains "08 证书今晚约 21:30 结束，不必作基准对象"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\CLAIMS_REPORT_CL992_S3_PHASE_A.txt | 154 | contains "RESULT: PASS"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 15 | contains "510000000000 B"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 19 | contains "-> 90000000000 B"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 37 | contains "one fewer process per 10%% breach window, pause at 0"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\REHEARSAL_S3.txt | 52 | contains "cases=49 satisfied=49 not_satisfied=0"
C14 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 55 | contains "The reviewer gates the phase A delivery and the go record while phase B runs"
C15 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 86 | contains "if the MTR nuPlan step-time median rises more than 10% above its baseline, or the certificate throughput falls more than 10% below its baseline, reduce the number of writer processes or pause"
C16 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 102 | contains "MTR_NUPLAN_S20261006_NAS_A0002.json"
C17 | line | T5\cl807_wayformer_noise_production\MTR_WATCH_BINDING_S06_RECORD_r4.json | 57 | contains "/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/timing_rank0.jsonl"
C18 | line | T5\cl807_wayformer_noise_production\MTR_WATCH_BINDING_S06_RECORD_r4.json | 56 | contains ""timing_inode": 83100216"
C19 | line | T5\cl807_wayformer_noise_production\MTR_WATCH_BINDING_S06_RECORD_r4.json | 29 | contains "/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl"
C20 | line | T5\cl807_wayformer_noise_production\REPORT_S06_MTR_STATUS_ETA_20261205_01.md | 25 | contains "额外供数间隔均值约 **0.130 秒/微批**"
C21 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 34 | contains "base=Path('/tmp3/thsxw_wf/cl807')"
C22 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 61 | contains "pairs={p.stem:p for p in d.glob('*.json')"
C23 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 84 | contains "events(stdoutpath,'CL807_SHARE')"
C24 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 95 | contains "basis='same_method_version_nonresumed_share_wall'"
C25 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 35 | contains "target=base/'production_s20261006_r1'"
C26 | line | T5\cl807_wayformer_noise_production\CONTINUATION_S06_MIG_MEMORY_v5.json | 26 | contains ""prediction_entry_sha256": "a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c""
C27 | line | T5\cl807_wayformer_noise_production\CONTINUATION_S06_MIG_MEMORY_v5.json | 86 | contains ""reuse_partial_share": "N1b_a0_S""
C28 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 89 | contains "if e.get('resumed_windows',0):continue"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6113_10.4.42.241\stdout.txt | 102 | contains "=== names matching manifest/sha256 under converted_v2 (depth 2)"
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\stdout.txt | 6 | contains "35777 /mnt/evo/thsxw/womd_train/cl211_logs/archive_source_sha256.txt"
C31 | sha | T5\cl992_wayformer_womd_training_package\code\compare_entry_digests_02.py | 70195ac959ac583999c5c9a9888c6cc9f41a5a60d657f00420d0d6756d904911
C32 | output | T5\cl992_wayformer_womd_training_package\records\COMPARE_ENTRY_DIGESTS_02.txt | regex ^SUMMARY entries 13 match 13 diff 0$ | exactly 1
C33 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | 60 | contains "Its blind spot is a same-size byte change in the 99 shards not reconverted"
C34 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 124 | contains "`converted_v2` against the manifest"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6112_10.4.42.241\stdout.txt | 43 | contains "54508478464  98% /mnt/evo"
C36 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 22 | contains "ENTRY = kv.get('entry_dir', '/home/thsxw/wf_train/entry')"
C37 | line | T5\cl471_wayformer_training\entry\train_entry.py | 830 | contains "if args.stop_after == 'data':"
C38 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 241 | contains "=== find writer/entry modules by name (no venv)"
C39 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 242 | contains "=== bound UniTraj sources sha256"
C40 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447.md | 1 | contains "在 243 上构建 Wayformer"
C41 | line | T5\cl211_womd_train_repilot\full_code\writer_bindings.json | 2 | contains ""e_dir": "/home/thsxw/cl133/E""
C42 | line | T5\cl211_womd_train_repilot\full_code\writer_bindings.json | 10 | contains ""run_dynamic_autobot_sample.py": "74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c""
C43 | line | T5\cl447_wayformer_train_h5_build\code\run_full_wayformer_h5.py | 37 | contains "WRITER_SHA = '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c'"
C44 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6113_10.4.42.241\stdout.txt | 487 | contains "68c04b688838ec38a2131dadec01bdc801abcb15061940e257adc81feb131008  writer_bindings.json"
C45 | sha | T5\cl211_womd_train_repilot\full_code\writer_bindings.json | 68c04b688838ec38a2131dadec01bdc801abcb15061940e257adc81feb131008
C46 | line | T5\cl211_womd_train_repilot\full_code\write_native_pilot.py | 16 | contains "assert sha(full)=='e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f'"
C47 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\scripts\s3checks.py | 52eec094d4dddbd1bafc1f2619c302ffe7e8e4da72491e4c078436477f05cb27
C48 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\REPORT_CL992_S3_PHASE_A.md | 63 | contains "`raw_identity.jsonl` identical after unifying the output-root prefix"
C49 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 82 | contains "identity['converted_file']=str(out/filename)"
C50 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 94 | contains "result['elapsed_seconds']=time.monotonic()-started"
C51 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 95 | contains "result['output_bytes']=sum(p.stat().st_size for p in out.iterdir() if p.is_file())"
C52 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 98 | contains "result['raw_identity_sha256']=sha(out/'raw_identity.jsonl')"
C53 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 22 | contains "场景 pickle 472/472 逐字节相同"
C54 | line | T5\cl211_womd_train_repilot\full_code\write_native_pilot.py | 23 | contains "operational={'method','starting_frame','load_data_workers','use_cache'}"
C55 | line | T5\cl211_womd_train_repilot\full_code\write_native_pilot.py | 25 | contains "assert resolved[key]==val,(key,'CL76/nuPlan preprocessing mismatch')"
C56 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 93 | contains "每颗与同号 nuPlan 基线逐键比较，允许的差异只限第 1.2 节标“配置改键”的五项"
C57 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 43 | contains "Before phase B writes anything on a server, write"
C58 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 56 | contains "If a reviewer record names a defect, stop phase B where that record says"
C59 | line | T5\cl992_wayformer_womd_training_package\SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START.md | 31 | contains "No stop item."
C60 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 41 | contains "单分片实测：4/472 跳过（TypeError 3、IndexError 1）"
C61 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 43 | contains "单分片实测（CL206，分片 00008）：472 个场景、跳过 4"
C62 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 16 | contains "是在 `tracks_to_predict` 分支下测得的，**全部作废**"
C63 | line | T5\cl211_womd_train_repilot\REPORT_CL211.md | 20 | contains "已知 IndexError 空地图异常 1，已知 kalman TypeError 0"
C64 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 7 | contains "`find_true_segments` 空掩码 IndexError 51，`get_kalman_difficulty` TypeError 18"
C65 | line | T5\cl471_wayformer_training\entry\train_entry.py | 184 | contains "the wayformer route takes multistep_lr_adapter none only"
C66 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 32 | contains "WRITER PROCESSES at the start of step 6: 4."
C67 | line | T5\cl992_wayformer_womd_training_package\records\COORDINATOR_MESSAGE_2026-12-06_S3A.txt | 4 | contains "MTR nuPlan 06（到约 12-08）与约 21:30 起在 MIG 上的 CL807 07"
C68 | line | T5\cl471_wayformer_training\entry\entry_lr_adapter.py | 34 | contains "real_class = importlib.import_module(LR_SCHEDULER_MODULE).MultiStepLR"
C69 | line | T5\cl471_wayformer_training\entry\train_entry.py | 201 | contains "UPSTREAM_ONECYCLE = {'max_lr': 0.0002, 'total_steps': 150"
C70 | line | T5\cl471_wayformer_training\entry\train_entry.py | 246 | contains "is not the fixed %d epochs"
C71 | line | T5\cl471_wayformer_training\entry\entry_config.py | 30 | contains "FIXED_MAX_EPOCHS = 150"
C72 | line | T5\cl471_wayformer_training\entry\train_entry.py | 316 | contains "if cfg.method.max_epochs != entry_config.FIXED_MAX_EPOCHS:"
C73 | line | T5\cl471_wayformer_training\entry\train_entry.py | 471 | contains "the last row of an epoch shows the lr and scheduler after that epoch's scheduler step"
C74 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 93 | contains "若配置、入口或绑定代码把调度总步数或训练终止条件写死为 nuPlan 的数，开训前停报"
C75 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 76 | contains "现存 `converted_v2` 与 CL211 留在 241 的逐文件清单相符"
C76 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 77 | contains "须与 `converted_v2` 中的 00008 逐字节相同"
C77 | line | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md | 83 | contains "与 CL211 写 `cache_v2` 时解析出的写出配置逐键比较"
C78 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 13 | contains "If the S1 text finally signed changes the cache specification"
C79 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 66 | contains "Throttle baselines: the MTR nuPlan step-time median and the certificate throughput over the latest window before you start"
C80 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 68 | contains "configuration resolved through the Wayformer formal entry"
C81 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 151 | contains "/tmp3/thsxw_wf/formal_v3_2"
C82 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 133 | contains "skipped 4 (3 TypeError, 1 IndexError)"
C83 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_a\records\LINES_RESERVE.txt | 24 | contains "10000000000 B"
C84 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 138 | contains "q['before_batch_s']+=r.get('before_batch_s',0.)"
C85 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206_2.txt | 3854 | contains "CL807 GPU 段只用 GPU 0 MIG"
C86 | line | T5\cl471_wayformer_training\remote\ssh142_log\2166_10.2.15.142\stdout.txt | 55 | contains "OneCycleLR(optimizer, max_lr=0.0002, steps_per_epoch=1, epochs=150,"
C87 | line | T5\cl471_wayformer_training\entry\train_entry.py | 264 | contains "rt.route_record, rt.build_dataset, rt.build_model = load_wayformer_route(values)"
C88 | line | T5\cl471_wayformer_training\entry\train_entry.py | 714 | contains "events(optimizer_construction_check(rt, rt.build_model(cfg), cfg))"
C89 | line | T5\cl471_wayformer_training\entry\train_entry.py | 658 | contains "rt = load_runtime(values)"
C90 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 143 | contains "endpath=run/'run_end_record.json'"
C91 | line | T5\cl807_wayformer_noise_production\records\read_s06_mtr_status_eta_20261205_01_142.sh | 122 | contains "run=out/'runs'/rid"
C92 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 291 | contains ""unitraj/models/wayformer/wayformer.py": "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873""
C93 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 254 | contains "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873  unitraj/models/wayformer/wayformer.py"
C94 | line | T5\cl471_wayformer_training\remote\ssh142_log\2165_10.2.15.142\stdout.txt | 577 | contains "UniTraj_dea7c744_worker_patch/unitraj/models/wayformer/wayformer.py:190:"
C95 | line | T5\cl471_wayformer_training\remote\ssh142_log\2164_10.2.15.142\stdout.txt | 715 | contains ""value": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch""
C96 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 41 | contains "result=dict(shard=number,raw_bytes=raw.stat().st_size,scenarios=0,converted=0,failures=0,failure_reasons={})"
C97 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 90 | contains "result['failure_reasons'][reason]=result['failure_reasons'].get(reason,0)+1"
C98 | line | T5\cl211_womd_train_repilot\full_code\convert_training_pilot.py | 97 | contains "result['failure_rate']=result['failures']/result['scenarios'] if result['scenarios'] else None"
N01 | nocode | a requirement on the executor or the reviewer's procedure, or a statement of what a check covers, not an assertion about what existing code does
N02 | nonacceptance | names must-fail cases the executor writes into its own plan revision; the cases themselves are in that plan, not here
```
