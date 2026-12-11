# Package 2d: carry-forward after code review PASS (2026-11-15, Taipei)

中文摘要：
- 第 2d 包代码复审第 1 轮 PASS（CODEX_REVIEW_ATTEMPT33，输入 b19dcd09…；复审方 GPT-6 Codex，跨家族，由用户转交）。没有阻断项。
- 冻结清单 P2D_FROZEN_SHAS_20261115.txt：28 个代码、测试和夹具清单文件，逐个核对 OK。复审时的 35 项文件清单 P2D_REVIEW_FILES.json 复核后无一改动。
- 这次通过只说明代码可用于 b2 的代码包上传和发射，不批准任何具体服务器动作、动作窗口或 U 结果。
- 第 1 项要在真实 bind 之前完成，属于 u_extension_view 的新修订，需要单独复审。上传和发射用不到 bind，所以不挡这两步。

1. **Before the first real `bind` (after b2's C7, before any U is shown to the user):** a reviewed revision u_extension_view_v2. It must:
   - (NB5) compare `check["amendment_excerpt_sha256"]` with the re-derived constant, and refuse any other mismatch in the check-record metadata; add a metadata-mutation refusal test;
   - (NB4) add a regression that runs the real producer build_u_inputs_v1t on an extended history into `view` and `bind`, instead of a bundle built by the test.
   The frozen v1 files stay as recorded; v2 gets its own derive or diff and review.
2. **Wording (NB4, NB6).** The following must never be described as having passed:
   - the full stage v19t check_batch on 241;
   - the C7 evidence-readback walk;
   - the ten-hour GPU runs;
   - recomputation against the live H sources.
   The walk's synthetic approvals and injected transport show no real upload or launch. The 124,380 s window is a generated requirement, not an authorization.
3. **Usability (NB4 section 2.2).** prepare_step2_v1t lets the ledger's LedgerError surface as a traceback. It still refuses before writing; a normalized message can come with the next revision of the prepare tool.
4. **Execution.** The b2 bundle upload and launch each need:
   - their concrete bindings;
   - a per-action review;
   - the user's token;
   - a fresh probe and inspection, VPN and clock records;
   - an authorization expiry that covers the 124,380 s window plus margins, stated in the request.
5. **U confirmation (design carry-forward item 5).** The package shown to the user keeps all of the following together:
   - the full ledger history;
   - the view check;
   - the binding;
   - the output and report;
   - the original timeout and the approved exception;
   - the v6.2 disclosures.
   A bound STOPPED_REPORT is no U, and batch E stays blocked.
