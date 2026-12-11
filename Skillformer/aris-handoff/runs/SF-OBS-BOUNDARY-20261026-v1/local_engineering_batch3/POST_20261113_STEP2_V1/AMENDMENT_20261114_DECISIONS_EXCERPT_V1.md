# AMENDMENT_REQUEST.md excerpt: 2026-11-14 user decision entry (verbatim copy for review)

## 2026-11-14 — 用户决定：批次 E 的并行数、Q-b 切换的保护、补 1e-4 覆盖（已决定；落实设计待复审）

- **用户原话**（2026-11-14T10:13:32Z，台北时间 18:13，应用记录时间；用户在选择题中所选的选项，问题和选项原文照录）：
  1. **并行数。** 问题："How much parallelism should batch E and later batches use on GPU0? The only measured pair on 241 ran at about one third of the combined single-run speed, and time-limit truncation has been the most expensive failure so far." 回答："只 E-det 并行，其余串行 (Recommended)"。选项说明："Only the E-det pair runs 2 at once; batch E (incl. Q stage 1) stays serial; E stage 2 and the formal grid use 2 lanes only if E-det releases them by its registered rule."
  2. **Q-b 保护。** 问题："If the six Q stage-1 runs fail on only one head while the other head's three runs all pass, what should happen? The current rule switches both heads to the lower Q-b grid automatically, which can favour half of the predicted pattern." 回答："加保护：停下由我决定 (Recommended)"。选项说明："Auto Q-b only when both heads have accepted stability failures; one-head failure gives STOP_REPORT, and you choose common Q-b or per-head grids from V0-only evidence; the lock waits for all six runs."
  3. **E 的补充。** 问题："Which optional additions should go into batch E? Under Q there is no evidence at 1e-4 yet (L at 1e-4 without QK failed), and any numeric failure among the 72 formal runs blocks limited_support. Each addition changes the frozen roster (new version, re-review)." 回答："补 1e-4 覆盖 (Recommended)"。选项说明："Add Q runs at 1e-4: full × both main heads × seeds 1001–1003 (6 runs) to E."
- **改变的内容（相对 DELEGATED_DECISIONS_V5）：**
  - D6 的并行：批次 E（含 Q 第一段）只用 1 条；只有 E-det 那一对同时跑 2 条；E 第二段和正式网格只有在 E-det 按登记规则放行后才用 2 条。
  - D3 第 6 条：只有两个主 head 都有经验收的稳定性失败，才自动走 Q-b；只有一个 head 失败时停下报告，由用户依据只含 V0 的证据决定共同 Q-b 或分 head 网格（后者另需修订）；锁定等六条都有结果。
  - D3 的名单：增加 6 条 1e-4 覆盖 run（q=full × raw_waypoint、output_only_frozen_D × 种子 1001–1003，U 步），属于 E 的工程证据，不进入 Q 锁定、正式学习率选择、U 或 B。
- **落实：** 第 2b 包设计 `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/PACKAGE2B_DESIGN_ADDENDUM_V1.md`（名单 v2、锁定工具 v3、执行链的 E 版本），送 Codex 设计复审。"锁定等六条都有结果"的适用范围作为待确认的解读列在设计第 4.2 节。
- **不变：** 研究合同、确证性假设、数据角色、U 与其规则、B 的访问规则、重试规则、Q-a 与 Q-b 的网格本身；Q 下 joint 的身份仍待用户决定。本记录随第 2 步预注册写入包一并写入，由用户确认一次。
