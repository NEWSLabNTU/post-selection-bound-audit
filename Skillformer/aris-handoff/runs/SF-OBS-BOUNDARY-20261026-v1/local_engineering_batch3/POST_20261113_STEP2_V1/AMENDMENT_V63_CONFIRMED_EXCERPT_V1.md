# Excerpt of AMENDMENT_REQUEST.md: the v6.3 decision, review and confirmation (verbatim; 2026-11-16)

## 2026-11-16 — 用户决定：批次 E 单条时限统一放宽到 10 小时（修订 v6.3 起草中）
- **选项文件：** runs/.../POST_20261113_STEP2_V1/E_RUN_CAP_OPTIONS_V1.md（A 维持 6 小时；B 只放宽 output_only 和 joint；C 统一 10 小时）。
- **用户原话：** "C: uniform 10 h"（2026-11-16）。
- **起草：** AMENDMENT_V63_E_RUNCAP_DRAFT_V1.md。
  - 内容：批次 E 中所有训练 U = 38,400 步的行，单条上限统一为 36,000 秒；E-det 和其余规则不变；正式网格沿用同一常数，在登记协议参数时写入。
- **状态：** 待 Codex 方法复审。复审通过后，须用户确认文本才生效；之后才做实现的设计与复审。
- 2026-11-16：修订 v6.3 方法复审 PASS（CODEX_REVIEW_ATTEMPT38，没有阻断项）。V2（AMENDMENT_V63_E_RUNCAP_DRAFT_V2.md，SHA 092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f）只按非阻断意见改写措辞，规则不变。待用户确认 V2 文本。
- **用户确认文本（原话）：** "确认 v6.3 092461d79bdc"（2026-11-15T16:29:46Z，应用记录时间）。确认的是草案 V2，SHA-256 `092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f`。
- **状态：修订 v6.3 已生效（方法文本）。** 下一步是实现的设计与复审（第 2e 包：s2e 派生链、准备工具钉 v6.3）。每个服务器动作仍单独批准。
