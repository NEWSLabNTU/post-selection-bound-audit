# Package-2 design: carry-forward after round-2 PASS (2026-11-14)

中文摘要：设计复审第 2 轮通过（CODEX_REVIEW_ATTEMPT14，815e8340…）。这次通过只针对设计，不批准任何未实现的代码、校准批次或服务器动作。复审提出的几条非阻断意见要带进实现，这里逐条记下。自查文件 V2 保持原样，以本文件的更正为准。

Approved design: PACKAGE2_DESIGN_ADDENDUM_V2.md (a8cec68e...), with self-check V2 (ee94d032...). Review: CODEX_REVIEW_ATTEMPT14/RESPONSE_TEXT.md (815e8340...), input 4383b7d2....

## Items carried into implementation
1. **Continuation listing (3.5):** "a row with any attempt must be listed" applies only to rows included in that continuation batch. Completed or decided rows elsewhere in the plan are not rescheduled.
2. **Current state (3.7):** the current state is the history version plus its transition record's `pending_launch`. The history bytes do not change at register_launch; that row must still read as pending, never as empty and launchable. The ledger API returns (history, pending) together, and every admission check uses both.
3. **Implementation acceptance tests:** design tests 1-9 are implementation acceptance tests. They include the pending-launch path before C7 exists and the no-SSH withdrawal path (tests 2 and 6 of the self-check table), and test 8, the real producer-to-bundle path.
4. **Correction to self-check V2, section 2:**
   - For a FAILED row, the checkpoint observation is the observed SHA when the file is present, and None when it is observed absent.
   - UNOBSERVED is not absence and never appears for a terminal run.
5. **Correction to self-check V2, case 18:**
   - With pending rows only, compute_u_v4 refuses and produces no U output.
   - When verified stop conditions also exist, the approved precedence returns STOP first: STOPPED_REPORT with U = null.
   - Either way U is never selected. The tool is not changed to match the shorthand.
6. **UNKNOWN and unevidenced pending launch:** these stay blocked and are reported. Nothing in 2a clears them, registers a replacement identity, or retrains to escape them. Any recovery procedure needs its own review and authorization.
7. **Transport failures:** they do not consume the reread. Each further readback is a separately approved action, and an actually returned second EVIDENCE_INCOMPLETE closes the attempt.
