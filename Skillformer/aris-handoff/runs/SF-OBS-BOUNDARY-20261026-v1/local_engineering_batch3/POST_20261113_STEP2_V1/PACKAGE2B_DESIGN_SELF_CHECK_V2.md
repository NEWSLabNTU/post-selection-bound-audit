# Package 2b design: self-check v2, after review round 1 (2026-11-14)

中文摘要：
- 设计复审第 1 轮（CODEX_REVIEW_ATTEMPT18）为 BLOCK。4 项阻断我都对照代码核实过，全部成立：
  - B1：训练器的 evaluate 遇到第一个非有限批就抛出；
  - B2：锁定表第 3 行漏看失败 head 上的停止行；
  - B3：eng_gates_v2 把待裁定的 B 层 OOM 归为 OTHER_STOP_REPORT；
  - B4：报告的 release 1 只说明不能并行，不等于可以继续。
- 修法写在 PACKAGE2B_DESIGN_ADDENDUM_V2.md，并推广到同类情形（第 1 节）。推广中多补了一处：Q1c 的停止现在机械地阻断第二段，不再只靠流程。
- 新的对抗用例见第 2 节。第 1 版自查保持原样。

## 1. Each finding, verified and generalized
| finding | verified against | fix | generalization |
|---|---|---|---|
| B1 | formal_s6_train_v8.evaluate lines 180-210: raises when the batch has any non-finite record or the running ADE total is not finite | C10 counting loop: every record, no ADE, completeness check, per-target and pooled numerator and denominator | No E-nf code imports a trainer fail-stop helper (evaluate, check). The time limit comes from stage v20, and a stopped job gives no partial count |
| B2 | addendum v1 4.1 row 3 tested only the other head | every H row on either head goes into the reasons; a ruling needs reasons exactly [head_discordant] with H and U recomputed empty | Every decision row (Q-b included) lists the full H set. A ruling's admissibility is recomputed from the bound inputs, never read from the pending record |
| B3 | eng_gates_v2 line 388: no ruling gives stop_reason MEMORY_LIKE_USER_RULING inside OTHER_STOP_REPORT; STOPS includes OTHER_STOP_REPORT | W = rows awaiting an authorized ruling; U = O ∪ W blocks the lock; registration only with U empty | I checked all 12 STOP_REASONS. Only MEMORY_LIKE_USER_RULING has a later registered event; the others have none. EVIDENCE_INCOMPLETE with its reread unused was already pending (CONDITIONAL). The E-det triple state uses the same partition (W counts as PENDING). Engineering decision 8 requires a reviewed version for any new such reason |
| B4 | edet_report_v2 docstring: stages 1-3 invalid gives reproducibility "not_established" and release 1; decision 13; D3 rule 7 | triple state COMPLETE_VALID / PENDING / INCOMPLETE, separate from the release; INCOMPLETE blocks Q2 | I looked for every place where a conservative default could be read as permission. Pending locks: never admitted (unchanged). Q1c stops: v1 relied on procedure, so v2 adds a mechanical stage-2 gate with a per-row, history-bound user record. E-nf time-out: no partial report |

## 2. New adversarial cases
| # | case | expected | where |
|---|---|---|---|
| 26 | raw [F, H(OTHER_FAILURE), P], output [P, P, P] | STOP_REPORT, reasons head_discordant + raw H row; COMMON_Q_B refused | 4.1, 4.3 |
| 27 | raw [F, P, P], output [H(TIME_LIMIT), P, P] | as 26 with the output H row | 4.1, 4.3 |
| 28 | raw [F, F, P], output [F, W, P] | UNRESOLVED; W reported; no registration | 4.1, 4.4 |
| 29 | case 28 then REGISTERED_OOM | INFRA_RETRY_ONCE, continuation retry admitted; after its closeout the lock decides (Q-b) and registers | 4.1, 4.4, test 3b |
| 30 | case 28 then NOT_OOM | H row MEMORY_LIKE_RULED_NOT_OOM; Q-b with reported_stops | test 3b |
| 31 | case 29 retry also ends in a tier-A OOM | INFRA_RETRY_SPENT (H); the lock decides Q-b with it reported; no second retry | registered limit |
| 32 | a forged pending record claiming H empty | the ruling check recomputes H from the bound histories, so it is refused | 4.3 |
| 33 | E-det pair member NUMERIC failure | INCOMPLETE; Q2 refused at 1 and at 2 lanes; stop reported | 5, test 5b |
| 34 | E-det solo never started (pause) | INCOMPLETE (decision 13: no re-admission); Q2 refused | 5 |
| 35 | E-det complete, bitwise identical, throughput 1.1× | COMPLETE_VALID, release 1; Q2 at one lane | 5 |
| 36 | E-det complete, one row's recorder truncated after its reread | INCOMPLETE | 5 |
| 37 | Q1c row failed; the user's proceed record bound to an older history SHA | refused | 3 |
| 38 | V0 has N = 2,049 records with EVAL_BATCH 64 | the final partial batch is visited and records_examined = 2,049 | 8 |
| 39 | finite predictions at 1e300 (the error sum overflows) | 0 non-finite records | 8 |
| 40 | the E-nf job hits its supervised deadline | no report and a failed action; no partial proportion is ever produced | 8 |

## 3. Still open
- The reading of addendum 4.2: the reviewer supports the broad reading; it still needs the user's confirmation.
- Joint identity under Q: needed before any batch with joint rows.
