# WALK: DenseTNT 20261007 ledger on the 133 RTX 5090 beside the running 20261006 ledger

Tier 1 - The trial shares a card, a runtime directory and a disk with a 46-hour ledger that cannot resume; a resource failure caused by the new run could cost the older run's progress. Recovered by the launch preconditions, the stop rule that ends the new run first, and the evidence list.
Action: none

Written 2026-12-07 00:34 by the NDPNet/DenseTNT coordination session. This walk follows the real run: the bound entry `run_ledger_133.sh` [C01] calls `predict_ledger_133.py` [C02], started the way the 06 ledger was started by `full_launch.sh` [C03]. The 07 launcher itself is the executor's; its rows below are written from the 06 launcher it copies and must be re-checked against the delivered launcher before it runs.

| # | Step (process, file:line) | Inputs | State left for the next step | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|---|
| 1 | Read-only preconditions on 133 (executor's reader) | 06 launch identity; nvidia-smi; df of the project volume; load average | Readings with the server clock | 06 not live; card free memory below the 07 need plus margin; disk below both ledgers' remaining growth plus margin | Before any spend: stop and report | Same reader pattern as `progress_20261207.sh` [C04] |
| 2 | Read the 07 completion receipt and weight on 118 (read-only) | The 07 counterparts of the two 06 files named in the 06 transfer dispatch [C05] | Byte length and SHA-256 on 118 | Receipt absent, exit not 0, epoch not 30 | Before any spend: stop; 118 untouched | 06 transfer [C05] |
| 3 | Relay to `$W/checkpoints/densetnt/20261007/last.pt` on 133 | Step 2 bytes | One new file (about 5.9 MB) | Digest differs after transfer | Before card spend: stop, keep the file, report | 06 transfer route [C05] |
| 4 | 06 solo hour: two progress readings at least 60 min apart, the second within 10 min of step 5 | 06 `predictions.sqlite` read-only [C04] | S = rows per second of 06 alone | Reader gets "database is locked" (seen once at 15:40 [C06]) | Retry is the same reading; no effect on 06 | 00:17 reading [C07] |
| 5 | Launch 07 (executor's launcher, copied from [C03]) | `run_ledger_133.sh densetnt 20261007 cuda:0` [C01]; same `PYTHONPATH` and card UUID as 06 [C08] | New runtime directory and launch identity; detached session [C09] | Output or runtime directory already exists [C10][C11]; seed outside 06/07 [C12] | Before card spend: report | 06 launch [C03]; seed 07 accepted by the entry [C12][C13] but not exercised |
| 6 | Entry start (child process) | Checkpoint metadata check [C13]; input list digest | Model on the card; `predictions.sqlite` created in the 07 output [C14] | Checkpoint metadata differs; out of memory on the card | No rows written; 06 unaffected unless the card is out of memory | 06 start, alone on our side of the card; concurrent start not exercised |
| 7 | Shared runtime directory | `TMPDIR`, caches and `CUDA_CACHE_PATH` all point at `$W/runtime` for both runs [C15] | Temporary files with unique names; shared CUDA cache | Concurrent cache writes | Unknown; watch the first hour | Not exercised |
| 8 | 07 first-window readback | First committed window of 07, read-only | Pass or fail record | Readback differs | Stop 07 (step 11); 06 continues | 06 sample readback on a closed database [C16]; on a live database not exercised |
| 9 | Concurrent hour: readings of both ledgers at the start (after the 07 first commit) and after 60 min; nvidia-smi, load, df at both | Both databases read-only | R06, R07, co-tenant state, memory, disk | A reader lock | Retry is the same reading | Not exercised |
| 10 | Decision | S, R06, R07, disk margin | Branch taken, written with its numbers | — | — | Not exercised |
| 11 | Branch "serial": stop 07 | Signal to the 07 session, never to the 06 session or the co-tenant | 07 exit recorded; rows commit per window, so the database keeps whole windows [C17]; partial output and runtime directory renamed with a trial suffix and kept | Signal reaches the wrong process | A wrong signal can end 06, which cannot resume [C10]; select by the 07 launch identity | Not exercised |
| 12 | Branch "serial": detached waiter, no time limit, starts step 5 again when 06 has written exit 0 and its receipt [C18] | 06 runtime files | 07 runs alone after 06 | 06 exits non-zero | Waiter does not launch; records and reports | Not exercised |
| 13 | Both runs (or 07 after 06) to completion | Shared disk, which other users fill [C19] | Each run writes its receipt and exit code [C18] | Disk full ends the run that fails to write, possibly 06 | 06 restarts from zero (no resume [C10]); no continuous guard exists, so the decision reading re-checks disk | Not exercised for two writers |

Rows 5–13 lie after the first card spend. They are the trial itself and cannot be exercised before it; their cost on failure is bounded by steps 1, 8 and 11, which end 07 before 06 is touched.

```claims
C01 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\bound\run_ledger_133.sh | e4d54efac8f44dd1635cab9797c748378e2a72763104f040a54e99b58346d00b
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 60b206a87d2244bff10d1b35178d56343b8fac5a23ed2e069589ed1ae0e5672c
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.sh | 8 | contains "mode=ro"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | 10 | contains "formal_20261006/last.pt and formal_20261006.complete.json"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_progress_03.txt | 1 | contains "database is locked"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.txt | 1 | contains "committed_rows": 668074, "committed_windows": 1077"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 3 | contains "CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 20 | contains "start_new_session=True"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 26 | contains "args.output.mkdir(parents=True,exist_ok=False)"
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 9 | contains "r.mkdir(exist_ok=False)"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\bound\run_ledger_133.sh | 6 | contains "case "$SEED" in 20261006"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 53 | contains "20261007:'2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 59 | contains "db=sqlite3.connect(args.output/'predictions.sqlite')"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\bound\run_ledger_133.sh | 7 | contains "TMPDIR="$W/runtime""
C16 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\readback.txt | 2 | contains "PASS"
C17 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 112 | contains "db.commit()"
C18 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 15 | contains "exit_code.txt"
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\HANDOFF_NDPNET_DENSETNT_COORDINATION_2.md | 14 | contains "Shared disk capacity changes substantially"
```
