# CL829: old-data relocation, EVO inputs and formal training continuation

Tier 2 - A wrong cutover could lose training time or bind the scored run to different inputs; recovery preserves the original run, byte-verified data copies and explicit attempt disposition.
Action: none

This is the requested concrete plan for review (4), not an execution release. The candidate files and commands below are prepared locally. The latest observation still shows the original first-seed process training; the new remote migration/preparation directories were absent at the explicit inventory. No proposed migration, source release, stop or replacement launch has been executed [C01][C02][C03][C04][N01].

**Recommended disposition:** relocate the two named old-data trees to HDD with byte verification and old-path aliases; copy the certified MTR inputs to EVO; keep outputs, checkpoints, controls and the existing PC receiver on their current HDD/PC routes. Because the first seed has no published checkpoint and storage paths enter its resume binding, request an explicit storage-driven replacement of its partial a0001 by a0002, with the same seed and full 40 epochs. This is a new attempt under the same registered scientific identity, not a checkpoint resume. Current execution continues until the reviewer disposes of this proposal [C01][C03][C04][C12][C23][C24][N01].

## 1. Exact paths, space and copy-time estimate

| Object | Source | Proposed destination |
|---|---|---|
| Old development/data tree | /mnt/evo/thsxw/unitraj_av2_v1/data | /home/thsxw/cl829_evo_relocated_20261202/unitraj_av2_v1/data |
| Old WOMD training-side tree | /mnt/evo/thsxw/womd_train | /home/thsxw/cl829_evo_relocated_20261202/womd_train |
| Formal MTR inputs | /home/thsxw/cl722_supp06_20261129/products/<shard>/lzf/{0.h5,file_list.pkl} | /mnt/evo/thsxw/mtr_formal_241_evo_20261202/products/<shard>/lzf/{0.h5,file_list.pkl} |
| New candidate entry/configuration files | local candidates directory | /home/thsxw/mtr_formal_241/evo_preparation_20261202 |
| Finite copy job and receipts | proposed commands in this folder | /home/thsxw/mtr_formal_241/evo_switch_20261202 |

The two old trees contain 3,021 and 51,259 regular file paths, respectively. Their unique file allocation totals 189,259,329,536 B; their logical copy size totals 189,146,487,938 B. The metadata walk found no external hard-linked inode and no special file. The second tree contains the existing cache_v2 directory link to /home/thsxw/cl417_evo_relocated/womd_train/cache_v2. That relationship is retained without copying its target [C05].

The input manifest contains the exact 100 H5 files and 100 file lists bound by the current formal configuration: 207,710,120,718 B, including 207,510,681,779 B of H5. Its expected digests come from the bound frozen root record [C06][C07]. Membership, orders, anchors and certificate bytes remain at their existing locations [C06][C07][C11].

EVO is Samsung SSD 970 EVO Plus 2TB, /dev/nvme1n1p1, mounted at /mnt/evo. HDD is ST8000VN002-2ZM188, /dev/sdb1, mounted at /home. At the later explicit capacity observation, EVO had 54,512,091,136 B free and HDD had 2,797,216,772,096 B free. After the proposed releases and input copy, arithmetic leaves about 36.1 GB on EVO. Earlier observations had more free space; this is a shared volume, so the execution uses a fresh capacity reading, not a promised reservation [C03][C06][C08].

HDD traffic for copying old data out, hashing the destination, and copying MTR inputs in totals about 586.0 GB. Historical relocation evidence gives roughly 11–43 MB/s under differing HDD loads, implying 3.79–14.80 hours of HDD traffic. Plan approximately 4–15 hours for migration, then replace that estimate with the finite job's actual elapsed times. This is an engineering estimate; the earlier relocation also documented much longer verification when idle I/O priority starved. The candidate reuses normal best-effort ionice class 2, priority 7 [C08][C09][C15][N02].

The old-data candidates were not referenced in the account's live-file/mapping snapshot. cl417_exposure was referenced and the environment was mapped by active processes; both are outside the relocation source list. The old development data and original WOMD training data remain preserved data, including future NDPNet/DenseTNT use [C05][C10][C14][N01].

## 2. Concrete copy, verification, path handoff and SSD release

relocate_old_candidate.py is derived from the existing CL417 relocation procedure. Its source admission is the two exact paths above. For each tree it hashes the source, uses rsync -a, hashes destination and source again, and compares file sets, sizes, file digests and link targets. Directory symlinks are included in the manifest; os.walk does not follow them, and rsync is invoked without link dereferencing. This preserves cache_v2 without duplicating its existing HDD target [C14][C26].

After successful verification and the existing open-file check, the procedure renames the SSD source aside, installs the old-path symlink to the verified HDD copy, checks that path handoff, and releases the aside tree's SSD allocation. Its manifest, comparison result, elapsed time and free-space delta remain in each relocation control directory. These source-release operations are candidate actions awaiting review, not permission inferred from the user's request to prepare a plan [C14][C27][C28][N01].

copy_mtr_inputs_candidate.py then copies the 200 manifest files into a fresh EVO tree, verifies each temporary file's size and frozen SHA-256, renames it into place, and records the copy receipt. It retains the existing MTR HDD originals. The normal formal entry subsequently performs its existing full input-binding read; the proposal adds no second numerical acceptance suite [C07][C16][C29][N01].

Proposed invocation order after the existing review issues the cutover authorization; run from the PC workspace [C15][C17][C18][C19][C20][N01]:

```powershell
$proposalRoot = 'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation'
$sshWrapper = 'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py'
python -B $sshWrapper 10.4.42.241 --script "$proposalRoot\stage_evo_candidates.sh" --timeout 120
python -B $sshWrapper 10.4.42.241 --script "$proposalRoot\stop_a0001_candidate.sh" --allow-term-own --timeout 90
python -B $sshWrapper 10.4.42.241 --script "$proposalRoot\begin_evo_copy_candidate.sh" --timeout 120
```

The copy command starts one finite background job using the existing nohup style. It records its PID, stdout/stderr and exit code; it is not a new receiver daemon. The execution session reads its two relocation ledgers and MTR_INPUT_COPY_RECEIPT.json. After an exit code of zero and matching copy receipts, the next proposed commands install the immutable candidate packet, run the existing lightweight configuration/application parsers, and launch the replacement [C15][C17][C18][C19][N01]:

```powershell
python -B $sshWrapper 10.4.42.241 --script "$proposalRoot\install_evo_candidates.sh" --timeout 120
python -B $sshWrapper 10.4.42.241 --script "$proposalRoot\start_20261006_evo_candidate.sh" --timeout 120
```

The finite copy job stops on a failed phase. Existing originals and failed/partial copy evidence stay available for ordinary engineering recovery. No other user's files, active exposure data, environment, evaluation contents or PC checkpoint payload are a space-release target in this plan [C14][C15][C16][N01].

## 3. Three exact configuration candidates and binding differences

The proposed remote configuration prefix is /home/thsxw/mtr_formal_241/evo_preparation_20261202 [C11].

| Seed | Candidate filename | SHA-256 |
|---|---|---|
| 20261006 | MTR_WOMD_S20261006_EVO_CANDIDATE.json | 1cce2e75ce99d819b855370728ba8a7d12893c9e7132e3320e7e1c0fca7f80ae [C30] |
| 20261007 | MTR_WOMD_S20261007_EVO_CANDIDATE.json | 8c7b460ea209ac00fd03fcfbd6654bce19364e1a674091fcfcec7a083b72a094 [C31] |
| 20261008 | MTR_WOMD_S20261008_EVO_CANDIDATE.json | a2782e7f87c70e47bdb708ce90fe97243c5b5cc2ae8643e58bf480eb09b9ae54 [C32] |

For each seed, the storage changes are cache_path and the 100 train_data_path/h5_dir pairs. The WOMD root admission constant in mtr_ordered_data.py changes from the HDD product prefix to the exact EVO product prefix; its new file digest is rebound. The other entry files and upstream model/operator/environment bindings are copied unchanged. ENTRY_STORAGE_PATH.diff contains that one-line runtime-source change [C11][C13][C25].

The application binding changes to a new candidate file. For the first seed, its application row, attempt registration, output identity, control-stop path and mount-error record are updated for a0002. The original registration is retained, and the new registration adds a0002 beside a0001. The other seeds retain a0001. Two descriptive status/notice fields identify the new files as unapproved candidates [C11][C12][C30][C31][C32].

CONFIG_STORAGE_DIFF.json records 212/206/206 changed leaves, including the 200 physical-path leaves per seed. Its producer rejects changes outside the explicit storage, descriptive and first-attempt identity list. Frozen members, root/artifact identities and digests, sample orders, anchors, seed values, native backward, strict mode, FP32/medium, batch 64, accumulation 4, 40 epochs, optimizer and scheduler settings retain their source values. Output/checkpoint roots remain on HDD and the PC receiver code, archive roots and replica protocol bindings retain their accepted values [C11][C12][C33].

Absolute input paths are part of binding_config_sha256: train_roots and cache_path are not excluded. The existing resume consumer compares that binding along with manifest, source and seed. Accordingly a changed storage configuration cannot silently pass as the old checkpoint's original binding [C23][C24].

## 4. Current first seed and shortest feasible continuation

At the latest runtime read, a0001 still had PID 1352964, epoch 1, batch index 764, global step 191: 765 recorded microbatches, or 48,960 sample exposures. The latest explicit checkpoint inventory was empty; lineage held its run_start, and no archive request was pending [C03]. Zero complete epochs can be credited. The runner and original output remain preserved [C03][C04].

The proposed stop uses the existing own-process SIGTERM path after checking PID ownership, exact train/config arguments and the absence of a checkpoint. It is an abandonment of a storage-bound partial attempt, not a claimed complete-epoch controlled stop. The original runner's exit record, stdout/stderr, exposure and step records remain the evidence. If a checkpoint appears before that precondition is checked, this prefix-only stop candidate refuses and its actual state returns to the same reviewer for disposition [C20][C03][C04][N01].

After explicit reviewer designation, a0002 starts with a fresh process environment through the accepted launcher, from the same seed, on the assigned GPU UUID. It completes the full 40 epochs; the discarded prefix is not subtracted from its training. Training losses are not a selection criterion. The startup command reuses the earlier resource/budget and serial-process checks, with the new config paths and digests. Seeds 07 and 08 continue serially under the accepted normal terminal/receipt rules and the reviewed new configuration bindings [C01][C12][C19][N01].

Waiting for an HDD epoch checkpoint would add delay and still leave the storage-binding mismatch. The proposed fresh, explicitly designated attempt avoids adding a storage-equivalence resume layer. The current job remains running while this disposition is pending [C01][C03][C04][C23][C24][N01].

## 5. Frozen-order throughput measurement and two-week budget

Use the replacement's real formal training, loader, frozen seed order, batch settings, callbacks and existing timing logs. Do not run a separate short training, cycle a small subset, clear the host cache or repeat S1. read_evo_throughput.py reads the existing logs and order identifiers; it performs no model training [C21][N01].

The early provisional window is the first 2,048 consecutive microbatches, 131,072 samples. The actual frozen prefix spans 27 roots, as measured from its order file; it is not presented as a 100-root throughput result. The definitive first-epoch window uses 7,602 microbatches and 486,484 samples across the complete registered input, including its 20-sample last microbatch. The first full epoch is scientific training already required, not an extra benchmark. The script reports inclusive timing and the warm portion separately, and uses inclusive elapsed time for the engineering projection [C03][C08][C21][N01].

After the actual new run directory is read back, invoke the staged read-only summarizer with the executor-computed overhead seconds. Repeat with --complete-epoch when that first epoch exists. Overhead covers original-attempt time, migration, initialization outside the timed batches, and the 120 epoch-publication transfers, tensor checks, discovery and acknowledgements. Per-epoch receipts remain the existing attached PC single-file operation [C01][C08][C21][N01].

The full replacement workload is 3 x 40 x 7,602 = 912,240 microbatches. Fourteen days gives 1.325966851 s/microbatch before overhead. For conservative planning, count from the original first launch; this anchors the two-week endpoint to December 16 at 19:27:39 Taipei. CAPACITY_AND_BUDGET.json keeps separate migration, initialization, transfer, request-discovery and digest/ack assumptions [C08][C34].

| Planning case, not achieved performance | Migration | Other initialization | Binary transfer for 120 reference-sized checkpoints | Request discovery | Tensor/ack work | Compute allowance |
|---|---:|---:|---:|---:|---:|---:|
| Faster network, 20 MiB/s | 4 h | 1 h | 1.25 h | 10 h | 1 h | about 1.249 s/microbatch |
| Slow network, 0.8 MiB/s | 15 h | 3 h | 31.15 h | 20 h | 4 h | about 1.028 s/microbatch |

Both rows also charge the 2.28 hours already elapsed at the explicit capacity observation. Transfer arithmetic uses the existing 783,998,557 B reference checkpoint; actual formal checkpoint sizes and measured receipt times replace it. Discovery rows represent the existing ten-minute polling schedule's mean/worst-case arithmetic, not a proposed daemon [C08][N02].

The two-week outcome is **not established before migration**. Even removing the earlier measured inter-batch time would not by itself establish it. The largest confirmed current target is the input/storage wait. If the migrated run's inclusive full-epoch estimate still misses the deadline and batch processing remains dominant, the single proposed next resource change is coordinated quieter GPU-0 execution windows, keeping the assigned card and training recipe. No other process is stopped by this proposal. If the measured residual is instead inter-batch work, report that evidence before choosing a different change; the current callback timers include HDD log fsync and CPU work, not pure physical read time [C01][C08][C21][C35][N01].

## Acceptance, evidence and scope

| Property | Existing or proposed evidence | Failure disposition |
|---|---|---|
| Old data and path relationships survive | source-before / HDD-copy / source-after file-and-link manifest equality; old-path handoff | Mismatch/open files: no source release; preserve the first failure [C14] |
| EVO MTR data has the registered content | exact 200-file manifest, target byte hashes, then existing formal read binding | Do not substitute members or rebuild inputs [C07][C16][N01] |
| Numerical recipe and identities are explicit | complete configuration diff, new first-attempt designation, actual startup record | Unexpected field change or absent designation: no launch [C11][C12][C19][N01] |
| Current prefix is not misreported as restored training | actual empty inventory, own-process stop evidence, retained a0001, fresh a0002 | A newly appeared checkpoint needs its actual disposition [C03][C20] |
| Deadline assessment uses actual required work | provisional prefix then inclusive full first epoch, plus recorded overhead | Report a budget miss; do not reduce samples/epochs or tune science to the curve [C08][C21][N01] |

The candidate shell/Python files received static Linux parsing in SSH 5476. The final payload update, finite I/O inner shell and expanded throughput reader were parsed in SSH 5477. The local staged payload also matched the current source bytes. These are syntax/readback checks, not completed remote install, copy or numerical training tests [C03][C04][C22].

The full byte inventory is FINAL_BYTE_MANIFEST.json. Source roles closed: current decision and PASS receipt; actual device/space/file/link inventory; source formal configurations; reader, input-binding, checkpoint-binding and logging consumers; inherited relocation procedure; exact candidate sources, packet and diffs; original and latest live-run identity. Unchanged scientific checks and package internals retain their accepted scope. Pending artifacts: migration receipts, target parser output for these new files, replacement startup, post-EVO performance and final chains. They depend on the existing review's cutover authorization, not further speculative correctness tests [C01][C02][C03][C04][C22][C36][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\DECISION_CL829_EVO_AND_TWO_WEEK_BUDGET.md | 88c3d6fda958e02035298179ea7a3d3aa5dc052756dacf738412292263310c8a
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\STEP0_EVO_DECISION.json | cf8d524bdc4ff08336efc59b57a3fe9b10804e82e95556469c9c108b8a8f85fa
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5476_10.4.42.241\stdout.txt | e01eee29b98b2a4b213283328284771b7d870fd527203a065ba887049994db09
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5477_10.4.42.241\stdout.txt | 4e88bd8447224ddedd5fd22e68d4cf3433a4d293c16bfeb137b6778a31c30fc7
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\EVO_MOVE_CANDIDATE_SUMMARY.json | 5a1e6bdc8dfe94b5244969627605f220094f64fc57ecabfee538ee111f67630c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\EVO_INVENTORY.json | 1fd722516a7afc49105baf5b6a6ae4ae553fcb6d1f12f322319a01de8e03c6df
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\MTR_INPUT_COPY_MANIFEST.json | 2412647ac3a04eb4dce66c09113d3bb10058d83d643397456a7e294d8496be73
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\CAPACITY_AND_BUDGET.json | fef40ab0451e3c0d89fb6752297b368f50afeab44619bca5949708806ecd870f
C09 | sha | T5\cl417_exposure_retraining\STATUS_CL417_2026-11-21_2216_restart_on_evo.md | bebef20deac684428287d7e7327d26e0a1f8a1d6e1f7de8b1cdad7d31ddc164e
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\EVO_ACCOUNT_USAGE_SUMMARY.json | 0b069132a719588d8ced895606a76670ce477a7223166e94b0c0952968a987d1
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\CONFIG_STORAGE_DIFF.json | fade91d660c8239d5ccabacb1a9ae1fe003e57c75c99c3239c90c69beaef45cd
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\APPLICATION_AND_REGISTRATION_DIFF.json | 58d85674c9e7a144178284b112842e0085471bac4265917f6c97e8d6e9172407
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\ENTRY_STORAGE_PATH.diff | cbc03597fb654b369cccb43ad32f4de6ae96ee92c12819632e5f3b39e3a2cd1d
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\begin_evo_copy_candidate.sh | 4addf46a3de675ac6d0c1bbec0a77fecaec2fd9232774d70139297210ce6886d
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py | 743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stage_evo_candidates.sh | 8eaf1d529482ef6c8470f6ee96bf1e56f56bf323ff6a2aac56d5134de0698ee3
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.sh | ec5e584ffbac28f65f998de2eba9c41e3014d576d4ab5e64c58d974857e7db64
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh | 368d45ded20c6ee06b8fbdbf88748cfa550c24db7c58cc57242712320e6e2cbb
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stop_a0001_candidate.sh | 9e2c089d5a68b483739d31dff8b58e426a2313c27375d2c3281252f42b25f997
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\read_evo_throughput.py | d2f792975a45ff06cc6f5aadde907cbdea7cb07c0b22d7cee5a22445793d1e23
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\LOCAL_PAYLOAD_CHECK.json | 6b7aa725d416f0558c316c29352a75863e92ea3e95e762ede42d76968471a982
C23 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_checkpoint.py | 343 | contains "kept = {k: v for k, v in values.items() if k not in BINDING_OUT}"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_checkpoint.py | 73 | contains "for key in ('binding_config_sha256', 'manifest_sha256', 'source_sha256', 'seed')"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\mtr_ordered_data.py | 17 | contains "allowed = Path('/home/thsxw/cl722_supp06_20261129/products')"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 34 | contains "for n in sorted(files + [n for n in dirs if os.path.islink(os.path.join(d, n))])"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 80 | contains "os.symlink(DST, SRC)"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 88 | contains "shutil.rmtree(ASIDE)"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py | 47 | contains "assert part.stat().st_size == row['bytes'] and sha(part) == row['expected_sha256']"
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\MTR_WOMD_S20261006_EVO_CANDIDATE.json | 1cce2e75ce99d819b855370728ba8a7d12893c9e7132e3320e7e1c0fca7f80ae
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\MTR_WOMD_S20261007_EVO_CANDIDATE.json | 8c7b460ea209ac00fd03fcfbd6654bce19364e1a674091fcfcec7a083b72a094
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\candidates\MTR_WOMD_S20261008_EVO_CANDIDATE.json | a2782e7f87c70e47bdb708ce90fe97243c5b5cc2ae8643e58bf480eb09b9ae54
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\prepare_proposal.py | 303c69088482bc33955a29268380dcba092146deebc6b1b2a0eeadf845e18dea
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PLANNING_CLOCK.json | 53251b7591be2d906c7eceb275ebb5443606314040a984cb1b78ab009a090f2d
C35 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_budget.py | 396 | contains "os.fsync(handle.fileno())"
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\FINAL_BYTE_MANIFEST.json | a10368a4d971db1a242014658dec4cd7ab509e604c1ef7fa978adbcb44349073
N01 | nocode | Owner-requested scope, proposed review disposition and future operating arrangement; no migration or replacement execution is asserted.
N02 | nocode | Engineering planning arithmetic and explicitly labelled throughput/overhead scenarios, not achieved performance or a new scientific acceptance threshold.
```
