# 稳定化部署链进度 V6（2026-11-08，实现者 Claude Opus 5.5）

- **Codex 复审 fix3**（`CODEX_FIX3_REVIEW_RESPONSE_V1.md`）：BLOCK，4 项，全部属实，归为三类（`CODEX_FIX3_VERIFICATION_V1.md`）。
- **用户决定："Fix + propose rule"**（`USER_FIX4_DECISION_VERBATIM_20261108_V1.md`）。从下一次复审起，只影响本地可选失败证据标签的问题记为 non-blocking，部署之后离线修复。
- **按类修复：**
  - A：原子发布 checkpoint 和 provenance（run v14）；
  - B：对缺席证据的多个声明必须一致（artifacts v5）；
  - C：进度增量约束。
- **测试中修正 2 处：** 一个不可能的夹具；一个从 fix2 起就存在的时序相关不稳定测试。
- **当前交付：** 链 v20；run v14；artifacts v5；stage v16；草案 `DEPLOY_DRAFTS_V5`。
- **测试：** 4 组全部 PASS；不稳定测试修正后重复运行通过。
- **待办：** 交 Codex 复审（`CODEX_FIX4_REVIEW_REQUEST_V1.md`）。
- **服务器动作：** 0 次。policy、预注册、合同均未改动。
