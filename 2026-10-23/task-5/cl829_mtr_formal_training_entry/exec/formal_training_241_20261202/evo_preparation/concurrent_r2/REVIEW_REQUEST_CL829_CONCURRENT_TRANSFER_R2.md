# CL829 transfer R2: concurrent relocation and input copy, with allocated destination space

Tier 2 - A wrong transfer ordering could consume shared space or strand a partial copy; preserve source/HDD data, allocated partial inputs and phase records for recovery.
Action: none

This requests review of the owner's correction to the transfer ordering. The serial copy job is paused; the new R2 files are local candidates and have not been executed. The scientific release, a0002 designation, three exact training configurations, input manifest and installation packet retain their existing scope [C01][C02][C03][C04][N01].

## Actual interruption state

SSH 5482 records termination of this task's serial runner 546036 and relocation child 546040, with no surviving target PID. The relocation log held its start event, without a completed source-hash or copy event. Both SSD source trees remained plain directories; their aside paths, both proposed HDD destinations and the MTR EVO destination were absent. Therefore no outgoing copy or SSD-source release had occurred. The old runner's interrupt-time exit-code file contains zero; absent phase receipts mean it is not a successful copy result [C03].

The earlier a0001 stop remains the authorized storage disposition. Its records stay preserved. R2 neither restarts a0001 nor adds a training attempt; after R2 copy success, installation and a0002 startup use the already accepted inputs and existing commands [C01][C02][C04][N01].

## Exact change to the copy step

Replace the interrupted serial orchestration with one finite concurrent job, parallel_copy_r2.py. It calls the existing, unchanged relocate_old_candidate.py for the two outgoing trees. A simultaneous incoming worker copies the same 200 MTR files into their allocated EVO destinations. The incoming byte-copy loop retains the existing size, frozen digest, fsync, rename and read-only-file completion requirements [C05][C06][C08][N01].

| Stage | Outgoing work | Incoming allocation/copy |
|---|---|---|
| Initial | Old SSD data still occupies its blocks | Allocate the first genuine input files, covering the net additional input footprint; start their copy worker |
| First tree | Source-before / HDD-copy / source-after comparison, then the accepted old-path handoff and SSD release | Incoming copy proceeds using already allocated files; immediately after the outgoing child completes, allocate the newly available capacity before starting the second tree |
| Second tree | Same existing comparison and handoff | Continue incoming copy concurrently; allocate through the rest of the 200-file manifest at the release boundary |
| Finish | Both accepted relocation ledgers exist | Wait for the incoming worker and require all 200 verified copies before the final copy receipt |

These are two simultaneous transfer directions, not a loop over a benchmark subset. New remote execution code consists of the finite transport coordinator and its additive launch wrapper [C05][C06]. Model, numerical kernel, training reader and scientific configuration bytes retain their accepted bindings [C04].

The new stage entry installs one new file under the existing control directory and starts a separate finite runner. Existing staged files and the interrupted runner/logs are retained. Use the new entry after its review; do not rerun the old stage or serial begin entry [C06][N01].

```powershell
python -B D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\stage_and_start_parallel_r2.sh --timeout 120
```

## Space ownership and its limit

The input requires 207,710,120,718 logical bytes; the two old trees accounted for 189,259,329,536 allocated file bytes. The net additional footprint is 18,450,791,182 B. Rounding this initial claim to complete real input files selects 17 files totaling 18,525,229,964 B. They are required MTR files, not unrelated filler files [C07].

The coordinator uses posix_fallocate on the actual .part files before handing a complete file to the incoming worker, and records allocated block counts. Incoming writes open those files as r+b, retaining their extents. At an outgoing release boundary, allocation can end partway through the next file, so a file-boundary gap is not deliberately left free for hours [C05][C09][C10]. The API's allocation contract protects successful allocated ranges from later writes failing for lack of free space; see the primary [Linux man-pages documentation](https://man7.org/linux/man-pages/man3/posix_fallocate.3.html) [N02].

This is not an atomic reservation of the whole shared volume. Source release and destination allocation are separate operations, with a short race between them. Other users retain access to unallocated free space. A failed allocation stops this finite job and preserves its current source/HDD copies and partial inputs; R2 does not claim that future shared capacity is guaranteed before allocation succeeds [C05][N01][N02].

The coordinator's outgoing subprocess gets its own session. An incoming failure or requested interruption sets cancellation and sends TERM to that specific owned child group, including its rsync descendants. It does not address another job or GPU process. The incoming worker checks cancellation while copying. This is finite-job cleanup, not a new monitoring daemon [C05][C11][N01].

## Timing correction

The earlier 4–15 hours was a historical busy-HDD planning range, not a measurement of this new copy. The same-machine transfer still entails about 586.0 GB of HDD traffic: old-data write, old-copy readback and MTR-input read. At sustained 100–150 MB/s that traffic corresponds to about 1.63–1.09 hours, before SSD hashing, metadata work and contention. Concurrent read/write can alter the HDD rate, so R2 makes no speedup guarantee; update the estimate from actual copy progress after authorization [C02][C07][N02].

## Review scope and continuation

The 53 original manifest bindings were recomputed unchanged. The new controller and the Python bodies embedded in its launcher passed local AST parsing. This is static preparation, not a remote allocation, copy rehearsal or a repeat of S1 [C04][C12][N01].

Review the new finite orchestration, allocation-before-copy ordering, retained extents, owned-child cancellation and receipt completion. Credit the existing relocation integrity procedure, frozen input identities, configuration/reader delta and scientific acceptance. Fresh capacity and original source/path state are execution preconditions; the initial allocation occurs before any old-data release [C01][C04][C05][N01].

The proposed success evidence is io_parallel_r2_wrapper_exit.json with exit code zero, io_parallel_r2_exit.json with finished, the two original relocation ledgers, MTR_INPUT_RESERVATIONS_R2.json, and the same 200-file MTR_INPUT_COPY_RECEIPT.json consumed by the installation step. Copy success then returns to the already released installation, a0002 launch and actual frozen-order throughput readback. No proposed R2 entry is to be run before its review disposition [C01][C05][C06][N01].

Closed roles: owner correction; actual paused state and untouched source/destination observations; base release and proposal; original byte bindings; full new controller/launcher and their producers; documented allocation semantics. Pending: R2 review, fresh host capacity, actual extent allocation and concurrent-copy results. Original runtime and scientific checks remain credited [C01][C02][C03][C04][C05][C06][C12][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_EVO_SWITCH_AND_A0002.md | 1ce3bb6cb5097e220ef7e393e3804465f872492df97e36e692073115eba09b71
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PROPOSAL_CL829_EVO_MIGRATION_AND_CONTINUATION.md | e73aa8d9ea544a0f0fa17f32e8f5a2b10805fb3cadd2eb14dced19b8bc6371eb
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5482_10.4.42.241\stdout.txt | 1bdcc41fbd10529e455b65e6ea2670af703ba249277f47794c18748c08138b80
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\BASE_BINDINGS_CHECK.json | 29cbd89d4aa046e106c8923034a6d12dc4b25543d5ceb4a4c4541adbed18dc09
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\parallel_copy_r2.py | 7ef64c8205077e3dad81630f5919693ae1a7a01b891579004dc77991add53ba6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\stage_and_start_parallel_r2.sh | 62dc45ec890a8b1301c991afa89c42e7af5f3729dc6bef115fbac4ba008bcd67
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\CONCURRENT_PLAN_VALUES.json | 8eced5484c6c5af77291dd6474d33cbf24b8fb948c20286d7edb36a167441e1d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
C09 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\parallel_copy_r2.py | 143 | contains "os.posix_fallocate(stream.fileno(), partial, delta)"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\parallel_copy_r2.py | 104 | contains "with source.open('rb') as reader, part.open('r+b') as writer"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\parallel_copy_r2.py | 174 | contains "start_new_session=True"
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\LOCAL_SOURCE_RECORD.json | f6e719310e6652428714e9251d7f83bec86b1d739ae49b58ef5750e81dacf696
N01 | nocode | Owner-requested review-first scope, proposed operating order and future permissions; not a claim that the unapproved R2 transport has run.
N02 | nocode | OS contract supported by the linked primary documentation, its scope limit, and labelled engineering timing arithmetic; no measured performance guarantee is asserted.
```
