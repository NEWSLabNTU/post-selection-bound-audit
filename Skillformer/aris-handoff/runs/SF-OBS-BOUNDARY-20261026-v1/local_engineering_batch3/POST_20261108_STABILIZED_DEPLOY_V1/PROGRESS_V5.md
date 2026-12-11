# 稳定化部署链进度 V5（2026-11-08，实现者 Claude Opus 5.5）

- **Codex 复审 fix2**（`CODEX_FIX2_REVIEW_RESPONSE_V1.md`）：BLOCK，3 项，全部属实（`CODEX_FIX2_VERIFICATION_V1.md`）。B1、B2 出自 Claude 自行加入的 provenance 回传。
- **用户决定：** 按建议补全 provenance，修复在途事件问题，并强调"独立思考、实事求是、细致负责"。
- **本轮做法：** 先推导完整的失败证据模型，再改代码（`CODEX_FIX3_REVIEW_REQUEST_V1.md` 第 2 节）。
- **自查新发现并已修复 2 处：**
  - 事件写入一半的情形；
  - 首次写入失败时，日志字节被漏读。
- **测试发现并已修复 1 处验收器 bug：** 没有失败记录时，末尾不完整行的长度计算出错。
- **当前交付：** 链 v19；run v13；artifacts v4；stage v15；草案 `DEPLOY_DRAFTS_V4`。
- **测试：** 4 组全部 PASS。
- **待办：** 交 Codex 复审（`CODEX_FIX3_REVIEW_REQUEST_V1.md`）。
- **作废：** v16–v18 链与 V1–V3 草案保留在原处，不再使用。
- **服务器动作：** 0 次。policy、预注册、合同均未改动。
