# Package 2c (E-nf) design: self-check v2, after review round 1 (2026-11-14)

中文摘要：
- 第 1 轮复审（CODEX_REVIEW_ATTEMPT24）的 2 项阻断，我都对照代码核实过，成立。
  - B1：冻结的 codec 加载函数在第 286–296 行用请求里的数据清单去比对 codec 的出处。
  - B2：冻结的 eng_gates 把"未开始"和"剩余一次登记重试"也归为未决类别。
- 修法写在设计 V2（PACKAGE2C_ENF_DESIGN_V2.md，f69518f1…）。
- 推广检查（第 2 节）：2b 里已有两处类似的"证据落定"与"训练义务"之分，即 E-det 三元组和 Q1c 门，它们本来就分开处理，无须修改。

## 1. Findings verified
| finding | verified in | fix |
|---|---|---|
| B1 | formal_training_boundary_v17.load_codec_checkpoint: `expected_data` is formed from `scope["request"]["data_artifacts"]` and compared with the producer provenance's `data_sha256`. The rest of the function uses only the scope's freeze hash, old_sha256 and the codec entry | the frozen function is called on a scope view whose request data_artifacts are the producer's SHA-only D0/V0 records. No other field changes, so every other check runs as frozen. The records cannot be loaded (no path). The gate binds their V0 to the loaded V0, and prepare binds them to the E requests' artifacts (the identities the codec already passed in every E run) |
| B2 | eng_gates_v2/v3: PENDING = CLOSABLE (NOT_STARTED, UNKNOWN_CONFIRM_FIRST, INFRA_RETRY_ONCE, TRANSPORT_REREAD, AWAITING_EVIDENCE_READBACK) + LOW_END_AWAITING_REFERENCE; EVIDENCE_INCOMPLETE is conditional | eligibility splits into settled evidence (refuse: pending launch, TRANSPORT_REREAD, AWAITING_EVIDENCE_READBACK, UNKNOWN, EVIDENCE_INCOMPLETE with the reread unused) and recorded training obligations (NOT_STARTED, INFRA_RETRY_ONCE, tier-B awaiting a ruling: each needs a pinned EVALUATE_AS_IS record bound to the row's history, which discharges nothing) |

## 2. Generalization
- **Other places where a PENDING class is read as "unsettled".**
  - edet_triple_state_v1 already separates evidence closeout from training recovery (2b review B4 and round-2 B1).
  - The Q1c stage-2 gate requires PASS or a per-row proceed record, which is the same pattern as EVALUATE_AS_IS.
  - Lock v3 treats every non-final class as unresolved, which is the user-confirmed broad reading.
  - No other consumer needs a change.
- **Other frozen functions that compare request data with stored provenance.** load_codec_checkpoint is the only one the E-nf worker calls. The training helpers that compare data (data_sha256 in provenance writing) are not called by E-nf.
- **LOW_END_AWAITING_REFERENCE.** It cannot occur at E-nf time: its reference row is in the same segment and is settled by then. If it did occur, the row is unsettled and refused.

## 3. New adversarial cases
| # | case | expected |
|---|---|---|
| 15 | codec producer provenance names another D0 artifact SHA | refused by the frozen function (binding differs) |
| 16 | codec_producer_data V0 differs from the loaded V0 | refused by enf_gate |
| 17 | codec_producer_data carries a path | refused by enf_gate (SHA-only records) |
| 18 | all target heads are raw_waypoint | no codec is loaded; codec_producer_data is still validated |
| 19 | a NOT_STARTED row with an EVALUATE_AS_IS record | UNEVALUABLE_NOT_STARTED; the ledger row stays NOT_STARTED; the requeue stays outstanding in the report |
| 20 | INFRA_RETRY_ONCE row with a prefix and a record | PREFIX with the outstanding retry named; the ledger row is unchanged |
| 21 | an EVALUATE_AS_IS record after a new ledger event on that row | refused (history SHA) |
| 22 | an E-nf retry | new entry b<k> and attempt k; the first result kept |
| 23 | an all-unevaluable report | accepted as ALL_UNEVALUABLE, never shown as zero |
