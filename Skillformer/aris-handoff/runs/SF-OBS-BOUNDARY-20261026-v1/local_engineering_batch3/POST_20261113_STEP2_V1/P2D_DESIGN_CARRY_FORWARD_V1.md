# Package 2d design: carry-forward after round-2 PASS (2026-11-15)

中文摘要：
- 第 2d 包设计复审第 2 轮 PASS（CODEX_REVIEW_ATTEMPT32），批准的是 PACKAGE2D_TIMELIMIT_DESIGN_V2.md（87be8447…）。
- 这次通过只批准设计，不批准代码、训练或服务器动作。
- 实现时要带上下面这些非阻断意见。

1. **Binding comparison (NB2).**
   - Compare the returned raw output bytes, and the report canonicalized exactly as the frozen CLI writes it.
   - The H arm regenerates the handoff against the current live policy: a changed source or a failed re-verification refuses the binding. Nothing may be skipped.
2. **Both B2 checks stay in the code (NB3):** exact original-attempt validation (schema v1t constants), and the pre-admission file verification in prepare_step2_v1t. Neither may be reduced to matching the broad failure category.
3. **Tests through the real interfaces (NB5):**
   - preparation, ledger, stage, view and the frozen U;
   - assert that the view preserves every non-exempt history and ruling, and that binding re-validation re-establishes this against the authoritative ledger;
   - distinguish STOPPED_REPORT from refusal, with no numeric U in either case.
4. **Implementation details (NB6):**
   - `entries_root` belongs in the exact config schema of prepare_step2_v1t (beside `v62`) and in every preparation and validation call;
   - t-named modules stay distinct in imports, not only in filenames;
   - the in-process bind call must load the genuine frozen compute_u_v4 dependencies (never a t derivative under an original module name), keeping compute_u_v4's own module-location and pin checks;
   - the frozen-list checks and the unchanged 2a suites are obligations, not yet evidence.
5. **U confirmation (NB7).** The user-facing package carries:
   - the original timeout and the approved exception;
   - the full history and the computation view;
   - the successful check and binding;
   - the v6.2 exposure disclosures.
   A bound STOPPED_REPORT is not a U approval; E stays blocked until a valid numeric U is confirmed through the existing process.
6. **Execution (NB4).** The 124,380 s window needs its own action approval with an adequate expiry and margins.
