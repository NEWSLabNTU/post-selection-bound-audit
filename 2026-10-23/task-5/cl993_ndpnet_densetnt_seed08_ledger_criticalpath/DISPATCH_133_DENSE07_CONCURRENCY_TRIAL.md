# DenseTNT 20261007 ledger on the 133 RTX 5090: one-hour same-card trial beside the 20261006 ledger, then concurrent or serial

Tier 1 - The new ledger shares a card, a runtime directory and a disk with the 20261006 ledger, which cannot resume and has run since 12-06 14:58:52; a resource failure caused by the new run could cost that progress. Recovered by the preconditions, the rule that ends the new run first, and the walk and evidence files bound below.
Action: run

Written 2026-12-07 00:36 by the NDPNet/DenseTNT coordination session under the skills release `T5\cl635_skills_release_active` [C01]. Apply research-core and the check discipline `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C02] from its line `---` to the end. Subagents are allowed; re-derive their conclusions with a saved script and record their tool calls.

## What the owner released (relayed 12-07)

The owner wrote that the DenseTNT 06 ledger runs at about 46 hours per seed and 828 MiB by the 00:17 reading; that after DenseTNT 07 finishes training, the two ledgers should first be tried on the same 133 card and their speed read over one hour; that if each still runs at no less than 60 % of the single-ledger speed they run together, and otherwise one after the other; and that the result goes to the coordinator 科研（5） for the critical-path table.

This releases, for DenseTNT seed 20261007 alone: the transfer of its terminal weight and completion receipt, its full label-free ledger on the 133 RTX 5090, the one-hour comparison, and the branch the comparison selects. NDPNet, seed 20261008, noise ledgers, evaluation truth and scoring stay outside this release.

## Readings this rests on (executor readings)

- 00:17: the 06 ledger had committed 668,074 rows in 1,077 windows after 33,514 s; its writer held 828 MiB; a co-tenant process 3314439 held 26,206 MiB; the project volume had 169,821,151,232 bytes available [C03].
- The 06 database was 5,864,214,528 bytes at that reading [C04]; use its growth per row for the disk margin.
- 12-06 15:53: the 06 writer used about one full CPU core (user ticks 318,172 to 319,084 over about 9 s at 100 ticks per second) [C05][C06][C07], with 32 CPUs allowed [C08]; on the card its own SM share read 10–21 % against 72–92 % for the co-tenant [C09][C10]. The co-tenant PID was 3643790 then and 3314439 at 00:17 [C10][C03].

## When

Start when the DenseTNT 07 completion receipt on 118 shows exit 0 (its training was estimated to end 12-07 19:30–20:23). Read the two 118 files and nothing else there; do not move, rename or lock them, since the seed 20261008 launcher may watch the same receipt.

## Properties

1. **Weight identity.** Read the 07 counterparts of the two files named for 06 in the 06 transfer dispatch [C11], record length and SHA-256 on 118, relay them through the same route, and place the weight at `$W/checkpoints/densetnt/20261007/last.pt`, the path the entry reads [C12]. Bind the receipt to exit 0, seed 20261007, epoch 30, the order digest the entry holds for 07 [C13], 387,903 members, batch 16, 24,244 updates per epoch and 727,320 updates, as for 06 [C14].
2. **Same entry, same environment.** Run the bound `run_ledger_133.sh` [C15] and `predict_ledger_133.py` [C16] unchanged, with the 06 `PYTHONPATH` target and card UUID [C17]. Copy the 06 launcher [C18] with the seed changed, a new runtime directory and a detached session; record the launch identity.
3. **Preconditions, read-only, before the launch.** The 06 ledger is live; the card has free memory for one more writer of about 828 MiB plus a margin you derive and state; the volume has room for the remaining growth of both ledgers plus a margin you derive and state. If any fails, do not launch; report.
4. **Single speed S.** Rows per second of the 06 ledger alone, from two readings at least 60 minutes apart, the second within 10 minutes before the 07 launch, taken while the transfer runs so the card does not wait. Use the read-only counting query of your 00:17 reader [C19].
5. **First window of 07.** After its first committed window, read that window back: model, seed and checkpoint digest in the metadata; every action the shared action code gives for that window, with its consumed identities, outgoing and incoming ids; finite paths of shape 6 × 60 × 2 and six scores; top index equal to the argmax. If the readback does not agree, stop 07 as in property 7 and report; 06 continues.
6. **Concurrent hour.** Readings of both ledgers at the 07 first commit and 60 minutes later give R06 and R07 in rows per second. At each of the four readings record the co-tenant processes and utilisation, both writers' memory and CPU ticks over a short interval, the load average and available bytes. 07 starts at the head of the window list while 06 is well past it, and window sizes differ; for context also report the early 06 rate (66,477 rows after 3,171.9 s including load, 12-06 15:51:44) [C20].
7. **Decision.** If R06 ≥ 0.6 × S and R07 ≥ 0.6 × S, and the disk margin of property 3 still holds at the second reading, both continue. Otherwise run serially:
   - stop 07 by its own launch identity; never signal the 06 processes (launch PID 631115 [C21]) or the co-tenant;
   - keep the partial 07 output and runtime directory under names with a trial suffix; they are never the formal 07 ledger, which is one uninterrupted run (the entry refuses an existing output directory [C22]);
   - deploy a detached waiter without a time limit that starts 07 with the same launcher once 06 has written exit code 0 and its receipt [C23]; if 06 ends otherwise, the waiter does not launch and records why.
8. **Walk and evidence.** Follow the walk [C24] and keep every row of the evidence list [C25]. Re-check the walk rows against your delivered launcher before it runs; a row that does not hold is a stop and report.

Engineering choices are yours. Before the first run on 133, record your acceptance plan for the launcher, the reader and the decision script, and its digest.

## Deliver to `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency`

- Raw outputs of every reading, transfer and launch, with server and PC clocks.
- A short result note for 科研（5）: S, R06, R07, the two ratios, the branch taken, and estimated end times of both ledgers under that branch with their basis.
- Launcher, reader, decision script, waiter if deployed, acceptance plan and digest, wrapper log, and a scope record of agent tool calls if agents were used.

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/20261007
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007
READ | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261006
READ | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry
READ | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1
```

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.txt | 1 | contains ""available_bytes": 169821151232, "gpu_processes": "631116, 828 MiB\n3314439, 26206 MiB\n""
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.txt | 1 | contains ""elapsed_seconds": 33514.214665, "pid": 631115, "live": true, "exit_code": null, "committed_rows": 668074, "committed_windows": 1077, "sqlite_bytes": 5864214528"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 1 | contains ""ticks": [318172, 429, 0]"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 20 | contains ""ticks": [319084, 429, 0]"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 21 | contains "HZ 100"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 1 | contains "Cpus_allowed_list:\t0-31"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 5 | contains "631116     C     21"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 15 | contains "3643790     C     92"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | 10 | contains "formal_20261006/last.pt and formal_20261006.complete.json"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\bound\run_ledger_133.sh | 10 | contains "--checkpoint "$W/checkpoints/$MODEL/$SEED/$NAME""
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 53 | contains "20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | 12 | contains "727,320 Adam updates"
C15 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\bound\run_ledger_133.sh | e4d54efac8f44dd1635cab9797c748378e2a72763104f040a54e99b58346d00b
C16 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 3 | contains "export PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8"
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 60b206a87d2244bff10d1b35178d56343b8fac5a23ed2e069589ed1ae0e5672c
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.sh | 12 | contains "select count(*),count(distinct window_id) from predictions"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\diagnose_count.txt | 1 | contains ""time": "2026-12-06T15:51:44.721904+08:00", "elapsed_seconds": 3171.862503, "pid": 631115, "live": true, "exit_code": null, "committed_rows": 66477"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.txt | 1 | contains ""pid": 631115"
C22 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 26 | contains "args.output.mkdir(parents=True,exist_ok=False)"
C23 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 15 | contains "exit_code.txt"
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\WALK_DENSE07_CONCURRENCY_133_20261207.md | 9baa4acad15faed1733ca7a6bd619578938ff362436a8631d83763dfc63bd649
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\EVIDENCE_DENSE07_CONCURRENCY_133_20261207.md | 0a0f7aee6cbf4d0ed7d8e3dec5d8e40175dc7416cbb068f8b0316c7cb0dd9b25
```
