# Package-2b design: carry-forward after round-3 PASS (2026-11-14)

中文摘要：
- 第 2b 包设计复审第 3 轮通过（CODEX_REVIEW_ATTEMPT20，bab0c1ab…）。批准的是 PACKAGE2B_DESIGN_ADDENDUM_V3.md（c5655297…），连同自查 V3（26740c70…）。
- 用户 2026-11-14T11:33:47Z 确认"等六条都有结果"采用宽读法，已记入 AMENDMENT_REQUEST.md。
- 这次通过只针对设计，不批准任何代码、部署或服务器动作。
- 复审的非阻断意见第 2、4 条要带进实现，下面逐条记下。

## Items carried into implementation
1. **Whole-pair requeue (NB2):** allowed only when both pair members are evidenced as never started and neither has any training attempt. It is never inferred from absent evidence, from UNKNOWN, or from a latest status that follows an earlier training attempt.
2. **E-det regression suite (NB4).** Every section-5 rule gets a test, not only the motivating example:
   - both pair members failing with retry-eligible OOM stays INCOMPLETE, even though each row permits a retry and a two-row batch satisfies check_edet_batch. The triple-level rule rejects the same-triple recovery;
   - evidence-only closeout;
   - whole-pair never-started requeue;
   - solo never-started requeue;
   - solo tier-B REGISTERED_OOM;
   - retry exhaustion.
3. **Design tests 1-10 of addendum V3 section 9** (including 2, 3, 3b, 5b and 8) are implementation acceptance tests.
4. **Broad reading confirmed** by the user; lock v3 implements addendum 4.1 and 4.2 as written.
5. **Joint identity under Q** stays a pending user matter. Joint rows stay gated, and no batch containing them is prepared without a pinned decision record.
