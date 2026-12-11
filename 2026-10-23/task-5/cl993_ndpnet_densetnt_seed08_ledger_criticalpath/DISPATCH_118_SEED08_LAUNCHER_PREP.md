# Seed 20261008 for NDPNet and DenseTNT on 118: launcher preparation for schedule B

Tier 1 - A launcher that starts the wrong seed, card or recipe would waste up to about four GPU-days of a card; this dispatch prepares, rehearses locally and reads 118 and nothing more, so a defect costs one round. Recovered by the reviewer gate and the separate launch release, which binds the delivered bytes.
Action: read-only

Written 2026-12-06 14:58 by the NDPNet/DenseTNT coordination session under the skills release `T5\cl635_skills_release_active` [C01]. This dispatch asks for launcher code, an acceptance plan, a local stand-in rehearsal and read-only readings of 118. It starts nothing on 118, sends no signal to a running process and writes nothing on 118. The launch itself comes in a separate release after the reviewer gates your delivery.

## Why this is needed now

The owner approved the third seed at 14:39: “同意，但是要加快进度” [C02]. The approved schedule is B [C03]:
- GPU1 (`GPU-911e7491-9515-5b40-860a-2a3e24c60be8`) runs NDPNet 20261008 after DenseTNT 20261007 completes;
- GPU0 (`GPU-24d17003-cd42-7adc-fa80-2da689e6f151`) runs DenseTNT 20261008 after NDPNet 20261007 completes.

The existing controllers cannot do this unchanged:
- NDPNet `run_serial.sh` exports GPU0 by UUID [C04], and `launch_118_r2.sh` fixes the output root `formal_06_07` and refuses an existing root [C05][C06].
- DenseTNT `seed_control.py` fixes `SEEDS=(20261006,20261007)` [C07]. `seed_worker.py` refuses any other seed [C08]. `seed_preflight.py` fixes GPU1 by UUID and index "1" and the launch root `serial_20261006_20261007` [C09][C10][C11].

The earliest estimated end of DenseTNT 20261007 is 12-07 19:30–20:23 [C12]. This is extrapolated from the 11:27 executor reading, not measured. The release must be signed before then, so please deliver as soon as the items below are complete. A waiter that starts each seed when its condition holds keeps the card from idling at night.

## Properties the launchers must have

I state properties. You write the code, the acceptance plan and the checks, with one row per property: check script path and SHA-256, the value it compares against and the origin of that value, one case that must pass, one single-field violation that must fail. Record the plan digest before the first rehearsal run. Up to three extra rows are welcome, each naming the loss it prevents.

1. **Same recipe as 06/07; seed, card, output root and private caches are the sole differences.**
   - NDPNet: entry `train_womd.py` as bound in `launch_118_r2.sh` [C13]; the 100 stores against `full_build_receipt.json`; `--batch-size 8 --accumulate 4 --workers 2`; completion by the existing `train_seed.py verify` rule [C14].
   - DenseTNT: the reference digests and pack inventory of `seed_preflight.py` [C15][C16]; batch 16 and workers 0 [C17]; completion by the existing checkpoint rule, epoch 30 and 30 × 24,244 Adam steps [C18][C19].
   - Seed 20261008 uses `/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008.jsonl` with the full 64-character digest written in claim C20 below (line 73 of `seed_windows_118.txt`, the record of the 118 order files) [C20].
   - Must fail: a different order digest, a store or pack mismatch, or a changed entry digest stops before any GPU work.
2. **Seed and card binding.** NDPNet 20261008 runs on GPU1 by UUID and nowhere else; DenseTNT 20261008 runs on GPU0 by UUID and nowhere else; the binding is set inside the launched process tree, not inherited from the SSH session. Must fail: the GPU0 UUID given to the NDPNet waiter.
3. **Start condition for NDPNet 20261008.** DenseTNT 20261007 has a completion receipt written by the existing supervisor with exit 0, epoch 30, the 20261007 order digest and 727,320 Adam steps, and GPU1 has no compute process. If the DenseTNT supervisor ends without that receipt, or the receipt fails the check, the waiter starts nothing, records why and exits. At the 11:27 reading the 20261007 receipt was absent [C21].
4. **Start condition for DenseTNT 20261008.** The NDPNet `formal_06_07` supervisor printed `SEED_COMPLETE` for 20261007 from its own verify step [C14][C22], the supervisor process has exited, and GPU0 has no compute process. A `FAILED_SEED` line [C23], or the supervisor ending without `SEED_COMPLETE`, means no start, a recorded reason and exit.
5. **Isolation from the running runs.**
   - Own output roots, logs, pid and identity files.
   - Private TMPDIR and caches. The current NDPNet runner shares `$R/tmp` and `$R/cache` [C24], and NDPNet 20261007 (GPU0) and 20261008 (GPU1) will run at the same time from about 12-07 to 12-11 [C03].
   - Duplicate-run guards recognise seed 20261008 and do not misfire on the running 20261007 processes.
   - Nothing is written under `formal_06_07` or `serial_20261006_20261007`; no running process is signalled.
6. **Unattended and identifiable.**
   - Each waiter is detached from the SSH session and survives its loss.
   - It records its pid, start ticks, boot id and every state change with the time.
   - It waits without a time limit: the wait is bounded by the life of the supervisor it watches (item 3 or 4). If you add any limit, state its basis.
7. **Resources recorded, not guarded by a threshold.** At deployment and at each start, record: free bytes of the checkpoint volume (`/` held 43,341,139,968 bytes at the 12-02 22:40 reading [C25]) and of `/mnt/renegade` [C26]; host memory; CPU count; GPU memory used.
   - Expected checkpoint writes are about 131 MB per NDPNet checkpoint file [C27] and about 6 MB for DenseTNT `last.pt` [C28].
   - Report the readings. Do not stop a run on a derived margin.
8. **Input identity without slowing the running training.** The 06/07 launch hashed all 100 NDPNet stores before spawning [C29]. The same stores and packs are being read by the running training. Choose an identity check that establishes the inputs before GPU work, and report its duration and disk read. Do not run a long hashing pass on `/mnt/renegade` concurrently with training without measuring its effect.
9. **First-run evidence kept.** For each new seed: the first optimizer update record (as `ADAMW_UPDATED` / `FIRST_ADAM_UPDATE` do now), the per-epoch memory and time records the entries already write, and the completion receipt. NDPNet 20261006 reached reserved 22.92 GiB on GPU0 [C30]; report the first-epoch peak of NDPNet 20261008 on GPU1. Seed 20261008 was measured on GPU0 in short windows at allocated/reserved 16.573/22.691 GiB [C31].

## Read-only readings of 118 (step 1)

Use the established 118 transport with a fresh PC receipt. One pass, read-only:
- `nvidia-smi` cards and compute processes;
- both supervisors and their children (`ps`);
- the last lines of both supervisor logs; NDPNet 20261006 and 20261007 progress; DenseTNT 20261007 epoch count;
- `df -B1` for `/`, `/home` and `/mnt/renegade`; `nproc`; `free -b`;
- SHA-256 on 118 of every file the new launchers will bind, including `order_20261008.jsonl` [N01].

Report each with its observation time. No other host is read under this dispatch.

## Rehearsal and delivery

Rehearse the waiters locally with stand-ins of the supervisor outputs and `nvidia-smi`, through the same waiter code that will run on 118. Cover:
- the success path of each waiter, in the real order: DenseTNT 07 receipt, then NDPNet 08 start; NDPNet 07 `SEED_COMPLETE`, then DenseTNT 08 start;
- each must-fail case of items 1–4;
- SSH loss;
- a receipt that appears while GPU1 still shows a process.

State what the stand-ins make identical that is different on 118.

Deliver in one note with its claims receipt:
- launcher files with SHA-256;
- the acceptance plan and its pre-run digest;
- rehearsal outputs;
- the 118 readings;
- the exact deploy-and-start commands for the release (not run);
- a step list of each waiter from its entry to its last write (process, inputs, state left, failure paths), for the reviewer's walk;
- a list of what each new run keeps and where, for the evidence inventory.

Engineering choices inside these properties are yours. Stop and report if a property cannot hold as written; otherwise continue.

Optional, for the owner to decide in the release: a bounded throughput measurement of both 06 terminal checkpoints on GPU1 between the DenseTNT 07 receipt and the NDPNet 08 start, described in section 4.2 of `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\NOTE_LEDGER_PAUSE_RELEASE_THROUGHPUT_20261206.md` [C33] (in Chinese: 20 minutes of the r4 production branch per model, output to a throwaway directory). Make the NDPNet waiter able to run one extra bounded step before its start, but implement the measurement itself if and when the release includes it.

Apply research-core and the check discipline `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C32] from its line `---` to the end. Subagents are allowed; re-derive their conclusions with a saved script and record their tool calls.

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\seed08_prep
READ | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
READ | 118 | /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
READ | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ | 118 | /home/thsxw/cl820/cl823/venv
```

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
C03 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^Option B: NDPNet 08 on GPU1 end ~12-11 20:09 to 12-11 21:02; DenseTNT 08 on GPU0 end ~12-13 03:05 to 12-13 17:06$ | exactly 1
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | 68 | contains "export CUDA_VISIBLE_DEVICES=GPU-24d17003-cd42-7adc-fa80-2da689e6f151"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 3 | contains "OUT="$R/formal_06_07""
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 7 | contains "Existing run root"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 16 | contains "SEEDS=(20261006,20261007)"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py | 16 | contains "if seed not in (20261006,20261007)"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 17 | contains "card="GPU-911e7491-9515-5b40-860a-2a3e24c60be8""
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 28 | contains "r[0]=="1""
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 16 | contains "launch=base/"serial_20261006_20261007""
C12 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\SCHEDULE.txt | regex ^DenseTNT 07 end ~12-07 19:30 to 12-07 20:23$ | exactly 1
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 23 | contains "ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | 26 | contains "("fit_end", "formal", config["seed"], 32, updates)"
C15 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 54 | contains "77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09"
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_preflight.py | 76 | contains "(100,387903,42949128192)"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_worker.py | 47 | contains ""--batch-size","16","--workers","0""
C18 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 44 | contains "max(steps)!=30*updates"
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\seed_control.py | 41 | contains "count,updates=(387903,24244)"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\seed_windows_118.txt | 73 | contains "9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d  /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008.jsonl"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 26 | contains "DENSE_COMPLETION 20261007 ABSENT"
C22 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | 35 | contains "SEED_COMPLETE"
C23 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | 78 | contains "echo "FAILED_SEED $seed $code""
C24 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\prepare_launcher_118_r2.sh | 66 | contains "TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache""
C25 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\prelaunch_live_118.txt | 14 | contains "43341139968"
C26 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\prelaunch_live_118.txt | 13 | contains "/mnt/renegade"
C27 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\records\checkpoint_trial_118_r2.txt | 2 | contains ""bytes": 131309291"
C28 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 17 | contains ""bytes": 5907303"
C29 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\launch_118_r2.sh | 46 | contains "STORES_VERIFIED"
C30 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\status_once_20261206.txt | 21 | contains ""peak_reserved_GiB": 22.919921875"
C31 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\DELIVERY_118_WOMD_DATA_AND_TRAINING_r2.md | 55 | contains "16.573 / 22.691"
C32 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\NOTE_LEDGER_PAUSE_RELEASE_THROUGHPUT_20261206.md | 3fa9d00ef1be7548311b28654ced85f6b01706a9397d249f03d5fbca5933918b
N01 | nocode | Instruction listing readings for the executor to take on 118; it asserts nothing about what any code does.
```
