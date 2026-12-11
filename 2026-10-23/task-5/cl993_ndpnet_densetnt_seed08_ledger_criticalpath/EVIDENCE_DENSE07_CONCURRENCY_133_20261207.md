# EVIDENCE: what the DenseTNT 20261007 concurrency trial on 133 must keep

Tier 1 - The run decision and the critical-path table rest on readings that exist for one hour and cannot be taken again once the second ledger has started.
Action: none

Written 2026-12-07 00:34 by the NDPNet/DenseTNT coordination session, for the walk `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\WALK_DENSE07_CONCURRENCY_133_20261207.md` [C01]. The entry keeps no timestamps per row [C02], so every rate must come from readings taken at the time.

| Needed by | Evidence | Written by | Obtainable until | Compared by | Status |
|---|---|---|---|---|---|
| The owner's 60 % rule (single speed) | Two 06 readings (time, committed rows), at least 60 min apart, the second within 10 min of the 07 launch | Executor's reader, same query as [C03] | Before the 07 launch: 06 alone on our side of the card | Executor's decision script; coordinator 科研（5） | Captured at launch by the executor's reader |
| The 60 % rule (each ledger) | Readings of both ledgers at the start of the concurrent hour (after the 07 first commit) and 60 min later | Same reader | During that hour | Same | Captured by the reader |
| Reading the result | Co-tenant processes, memory and utilisation at all four readings; the co-tenant changed PID between 12-06 15:53 and 12-07 00:17 [C04][C05] | nvidia-smi | At each reading | Coordinator | Captured by the reader |
| Reading the result | CPU ticks of both writer processes over a short interval at the concurrent readings; the 06 writer used about one full core alone at 12-06 15:53 [C06][C07][C08] | `/proc/<pid>/stat`, as in the executor's 15:53 diagnostic | At each reading | Coordinator | Captured by the reader |
| Disk safety | Available bytes of the project volume at launch and at the decision; 169,821,151,232 B at 00:17 [C09] | df or statvfs | At each reading | Decision script | Captured by the reader |
| 07 weight identity | Byte length and SHA-256 on 118 and on 133; receipt fields | Executor, steps 2–3 of the walk | Kept (files persist) | Executor against the receipt | Kept by the run |
| 07 run identity | Launch record with PID, start ticks, boot id, command, card | 07 launcher, as [C10] | Kept | Executor before any signal | Kept by the run |
| 07 first window | Readback of the first committed window | Executor's readback | Kept in the database | Executor | Kept by the run |
| Decision | Numbers S, R06, R07, the two ratios, disk margin, branch taken, time | Executor's decision script | Kept | Coordinator 科研（5） | Kept by the run |
| Serial branch | 07 trial exit code, committed rows, renamed paths; waiter identity | Executor | Kept | Coordinator | Kept by the run |
| Ledger completion | `receipt.json` with prediction count and database digest, exit code | Entry [C11]; supervisor [C12] | Kept | Coordinator | Kept by the run |

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\WALK_DENSE07_CONCURRENCY_133_20261207.md | 9baa4acad15faed1733ca7a6bd619578938ff362436a8631d83763dfc63bd649
C02 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 61 | contains "CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT"
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.sh | 12 | contains "select count(*),count(distinct window_id) from predictions"
C04 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 6 | contains "3643790"
C05 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.txt | 1 | contains "3314439, 26206 MiB"
C06 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 1 | contains ""ticks": [318172, 429, 0]"
C07 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 20 | contains ""ticks": [319084, 429, 0]"
C08 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\bottleneck_read.txt | 21 | contains "HZ 100"
C09 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\progress_20261207.txt | 1 | contains ""available_bytes": 169821151232"
C10 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 21 | contains "start_ticks="
C11 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 124 | contains "receipt.json"
C12 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2\full_launch.sh | 15 | contains "exit_code.txt"
```
