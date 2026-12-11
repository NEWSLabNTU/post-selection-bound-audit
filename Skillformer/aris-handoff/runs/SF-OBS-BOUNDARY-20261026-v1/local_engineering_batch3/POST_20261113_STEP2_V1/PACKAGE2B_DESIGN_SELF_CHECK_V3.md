# Package 2b design: self-check v3, after review round 2 (2026-11-14)

中文摘要：
- 第 2 轮复审（CODEX_REVIEW_ATTEMPT19）只有 1 项阻断，我对照 e_roster_v1.check_edet_batch、stage v19 和工程决定 13 核实过，成立：
  - 成对的两条必须一起准入；
  - 单独重试失败的那条违反成对规则；
  - 连同已完成的那条一起重跑，又等于重新准入已有结果的行。
- 修法写在设计 V3 第 5 节：
  - 成对中任何一条跑了没完成，三元组就判"不完整"；
  - 只有两条都没开始，才整对重新排入；
  - 单跑那条按成对规则本来就单独一批，可以单独重排或按登记规则重试一次。
- 我检查了其他有组合约束的地方，只有 E-det 有，所以这条修法不需要再推广。
- 非阻断意见 1、3、5 已写进 V3。

## 1. Finding B1 (round 2), verified and generalized
- **Verified:**
  - e_roster_v1.check_edet_batch admits exactly {edet_pair_a, edet_pair_b} at max_parallel 2, or {edet_solo} alone at 1;
  - stage v19 applies it to every E-det batch and checks continuation eligibility per listed row;
  - decision 13 names pair members (fails, not started, recorder close failure) and forbids re-admitting a decided row.
  A pair member's row-level retry therefore has no lawful batch that keeps the triple.
- **Fix:** section 5 of the V3 design. Evidence closeouts wait. A pair member that ran without completing gives INCOMPLETE, with its row class and retry eligibility reported unchanged. The whole pair is requeued only when neither member started. The solo member may be requeued or retried alone.
- **Generalization:** I searched for other groups whose members must run together.
  - Q1 and Q1c rows: no composition rule; any subset may form a serial batch.
  - Low-end pairs: they are paired only in classification, not in admission; a reference can be retried on its own.
  - Calibration: serial, any subset.
  - E-nf: one job.
  Only E-det has an admission-composition constraint, so the fix is complete.

## 2. New adversarial cases
| # | case | expected |
|---|---|---|
| 41 | pair_a tier-A OOM, pair_b complete | INCOMPLETE; Q2 refused at 1 and 2 lanes; no same-triple continuation generated; a hand-made one refused |
| 42 | pair_a tier-B, then REGISTERED_OOM, pair_b complete | INCOMPLETE before and after the ruling; ruling recorded on the row |
| 43 | both pair members tier-A OOM | INCOMPLETE: both ran without completing (decision 13: a pair member fails) |
| 44 | pair batch refused for GPU (both NOT_STARTED, no attempt) | PENDING; pair continuation at max_parallel 2 admitted |
| 45 | pair_a never started because pair_b's failure paused the batch | INCOMPLETE (partner ran) |
| 46 | solo tier-A OOM, then a successful retry | PENDING, then COMPLETE_VALID if the report validates; windows disjoint |
| 47 | solo OOM twice | INFRA_RETRY_SPENT, INCOMPLETE |
| 48 | E-nf category with every target unevaluable | evaluated 0; pooled proportion null; unevaluable list complete |
| 49 | Q1 row EVIDENCE_INCOMPLETE, rereads 0 / reread used | O (UNRESOLVED) / H (closeout STOP) |
| 50 | a Q1c proceed record used to claim the coverage complete | refused as meaning: the row stays reported with its class; the coverage obligation is unchanged |

## 3. Still open
- The reading of addendum 4.2: the reviewer supports the broad reading; it still needs the user's confirmation.
- Joint identity under Q.
