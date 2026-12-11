# Package 2e design: carry-forward after round-2 PASS (2026-11-16)

中文摘要：
- 第 2e 包设计复审第 2 轮 PASS（CODEX_REVIEW_ATTEMPT40），批准的是 PACKAGE2E_RUNCAP_DESIGN_V2.md。
- 只批准设计，不批准代码字节或服务器动作。
- 实现时带上下面这些非阻断意见。

1. **Bundle and payload (NB2).** Verify the complete bundle {name: sha256} map against chain s2e's, and the supervisor v17 and remote v18 payload bytes. The renamed local control modules naturally differ in name and hash.
2. **Validation kept (NB3).**
   - The existing positive-integer checks and the request/authorization limits equality stay.
   - The unchanged roster and plan validation must still reject unregistered update counts.
   - The cap rule runs inside prepare build (live and frozen regeneration) and again in common.
3. **Timing wording (NB4).** 36,000 s is the hard run budget, setup and finalization included, not ten hours of training. The boundary, the worker reserve, the stage supervision deadline and the authorization expiry remain effective limits.
4. **Q2b split (NB5).**
   - make_e_plan_v1.segment_rows returns rows sorted by run id, not in D6 execution order. split_check builds and validates the intended D6 order before comparing the concatenated lists.
   - It keeps the disjoint-coverage, intact-head-pair, reference-ordering, common lock/gates and joint-last checks.
   - The second batch is generated from the then-current authoritative ledger, with its own continuation evidence. There is no preauthorized continuation past a pending or stopped first-batch row.
5. **Windows (NB6).** The W bounds and approval protections stay unchanged. The 16-row envelope (600,960 s) is only conditionally admissible; the 21-row one (784,260 s) is not. Each split batch needs its own feasible window, expiry, launch deadline and per-action review.
6. **Tests are obligations, not evidence (NB7).** They need consistent U = 38,400 fixtures and joint identity evidence. The U = 19,200 suites stay as separate regressions.
