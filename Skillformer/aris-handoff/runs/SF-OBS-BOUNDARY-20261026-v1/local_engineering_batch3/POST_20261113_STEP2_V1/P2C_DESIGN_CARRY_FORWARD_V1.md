# Package 2c (E-nf) design: carry-forward after round-3 PASS (2026-11-14)

中文摘要：
- 第 2c 包设计复审第 3 轮通过（CODEX_REVIEW_ATTEMPT26，790e611b…）。批准的设计是 PACKAGE2C_ENF_DESIGN_V3.md（85d02ca5…），连同自查 V3。
- 这次通过只针对设计，不批准任何代码或服务器动作。
- 实现时要带上的非阻断意见，逐条记在下面。

1. **Deadline tests (NB5).** Expiry must be tested in four places: during the final batch, before the final receipt is published, between targets, and at acceptance. A success must never be accepted after the applicable deadline. Bounded parent supervision stays in place; checks before batches alone do not interrupt a running prediction.
2. **Editorial (NB6).** Section 6's "Refuses (v2)" summary is superseded by the section-1 V3 table, which is authoritative. The implementation follows the table, including LOW_END_AWAITING_REFERENCE. The chain table's entry b1 is only the first-action example; the retry-naming paragraph governs later actions.
3. **Report content (NB4).** Each report row carries the selected attempt identity and every outstanding obligation, including the requeue on a never-started latest attempt.
4. **Scope (NB7).** The design's tests are implementation obligations, not results. Every E-nf server action needs its own approval.
