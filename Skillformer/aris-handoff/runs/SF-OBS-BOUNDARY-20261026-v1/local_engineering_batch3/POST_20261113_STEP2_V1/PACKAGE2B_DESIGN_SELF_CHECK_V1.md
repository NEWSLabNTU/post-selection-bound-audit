# Package 2b design: self-check v1 (2026-11-14)

中文摘要：在送 Codex 设计复审之前，我逐条用对抗用例检查 PACKAGE2B_DESIGN_ADDENDUM_V1.md。发现 4 处缺口，已直接改进设计文本：
- 锁登记后，Q1 的输入冻结；
- E-det 报告必须属于已锁定的路径；
- joint 决定之前，Q2 的主行可以先跑；
- "等六条都有结果"这一读法的代价写明。
其余用例都由现有规则覆盖。有两项须由用户或复审确认：第 4.2 节的读法，以及 joint 身份。

## 1. Adversarial cases
| # | case | expected | where the design covers it |
|---|---|---|---|
| 1 | Q1 NUMERIC failure on the 2nd row; the rest of Q1 and all Q1c rows not started | batch pauses; 10 rows NOT_STARTED_PAUSED; lock UNRESOLVED; a continuation requeues them | 3 (order), 4.1 row 1, 2a 3.7 |
| 2 | failures on both heads, one Q1 row still NOT_STARTED | UNRESOLVED (broad reading); the continuation finishes it, then Q-b | 4.1, 4.2 |
| 3 | failures on both heads; a Q1 row UNKNOWN that cannot be settled | UNRESOLVED and reported; never an automatic Q-b | 4.2 costs (fixed in v1: cost written) |
| 4 | one head fails, the other head's three pass | STOP_REPORT head_discordant; the user rules from V0-only evidence | 4.1, 4.3 |
| 5 | one head fails, the other head has an OTHER failure without OOM evidence | STOP_REPORT with both reasons; no ruling can produce a lock (H row present) | 4.1, 4.3 limits |
| 6 | a ruling replayed after a later evidence reread changed a Q1 history | the pending SHA differs, so the ruling is refused | 4.3 (pending_lock_sha256) |
| 7 | a ruling for another plan's pending record | refused (e_plan_sha256) | 4.3 |
| 8 | ruling "Q-a" or a ruling on a non-head-discordant stop | refused | 4.3 limits |
| 9 | a tier-B ruling on a Q1 row arrives after a lock is registered | refused, reported; the lock verifies against its bound inputs | 4.4 (fixed in v1: frozen inputs) |
| 10 | a second, byte-different lock for the same plan | refused by the registry | 4.4 |
| 11 | a Q2b batch prepared while the registered lock says Q-a | admits() refuses: the segment is not unlocked | 4.4, lock v2 admits |
| 12 | a Q2 batch at max_parallel 2 using the Edet_Qa report under a Q-b lock | refused: the report must belong to the locked path | 5 (fixed in v1: same path) |
| 13 | E-det release 1 (e.g. overlap 83 %) | Q2 batches at 1 lane; nothing else changes | 5, DD5 D3 E-det |
| 14 | a Q1 or Q1c batch spec with max_parallel 2 | refused by prepare v2, common v26 and stage v20 | 5 |
| 15 | joint decision still pending at stage 2 | Q2 main rows may run; joint rows are refused until a pinned decision exists | 7 (fixed in v1: written) |
| 16 | Q1c NUMERIC failure while Q1 passed all six | rule 7: stop and report; the lock stays Q-a; no stage-2 approval before the user rules | 3 |
| 17 | a plan v2 (roster v1) given to entry v3, or plan v3 to entry v2 | refused by schema | 3 |
| 18 | the E plan's ledger folder touched by attempt_ledger_v1 | refused: the folder is owned by v2 | 2 |
| 19 | 2b upload while the calibration batch still runs | separate entry folders, one action at a time (occupancy); E cannot start before U is approved, which needs the calibration evidence | 2 |
| 20 | path-not-taken rows (Q2a under Q-b) | registered with empty histories; never admitted (admits); reported as not on the locked path | 6.1 |
| 21 | E-nf target checkpoint changed or deleted on the server | UNEVALUABLE_PIN_MISMATCH for that target; the job continues | 8 |
| 22 | E-nf writes into a run's training directory | forbidden; the test lists the directories before and after | 8, test 8 |
| 23 | E-nf loading prefix checkpoints read as D7 snapshot reading | not a snapshot: prefix products are the registered E-nf input (DD5 D3); still a per-action approval | 8 |
| 24 | a hand-edited E plan | refused: the plan must equal make_e_plan_v1's output | 6.1 |
| 25 | a frozen 2a byte changes by accident during 2b work | test 10: sha256sum -c of P2A_FROZEN_SHAS and the 2a suites | 9 |

## 2. Reasoning checks
- **The lock's input is unchanged.** It is still the six registered Q1 rows. Q1c is a separate segment, so the Q1 roster SHA and the meaning of Q-a and Q-b stay as registered (decision 10.1).
- **The protection only narrows automatic switching.** Every case that v2 decided as Q-a still gives Q-a. Cases that v2 decided as Q-b give Q-b, STOP_REPORT or UNRESOLVED. No case moves to a less conservative outcome.
- **Parallelism only narrows.** DD5 D6 allowed up to 2 for E; the user's decision keeps 1, except the E-det pair, which is the registered measurement itself.
- **Q1c adds obligations and removes none.** Its rows add gates and stop conditions; no registered row, gate or count is removed.
- **Time** (planning note, not a rule): stage 1 has 12 serial runs. At U = 38,400 the 241 calibration evidence will give the per-run time; from the earlier 19,200-update measurement (about 1 h 50 min), 12 runs would be roughly 45-50 h. A 72 h window fits one batch; the user may also split Q1 and Q1c into two batches.

## 3. Items for the reviewer and the user
1. The reading of "the lock waits for all six runs" (addendum 4.2). The broad reading is implemented until confirmed.
2. Joint identity under Q: needed before any batch with joint rows. It is not needed for stage 1.
