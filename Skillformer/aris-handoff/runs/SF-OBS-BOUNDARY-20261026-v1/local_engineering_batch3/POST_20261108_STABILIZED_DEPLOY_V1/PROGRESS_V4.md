# 稳定化部署链进度 V4（2026-11-08，实现者 Claude Opus 5.5）

- **API 重审**（`API_DEPLOY_REVIEW_ATTEMPT2`）：结论 hold，2 项 blocking，均已核实属实（`DEPLOY_REVIEW2_VERIFICATION_V1.md`）。
- **用户决定："Fix, Codex reviews"。** 已修复，并把同类缺口推广处理：任何在 worker 写完 provenance 之后发生的失败，都可以回传 provenance 作为可选证据。
- **当前交付：**
  - 链 v18；
  - 训练端 run v12、prefix v3、boundary v12、calibration v11、stage v14；
  - artifacts v3；
  - 草案 `DEPLOY_DRAFTS_V3`。
- **测试：** 4 组全部 PASS。
- **待办：** 把 `CODEX_FIX2_REVIEW_REQUEST_V1.md` 交给 Codex 复审（只读，写入 `CODEX_FIX2_REVIEW_RESPONSE_V1.md`）。
- **作废：** v16、v17 链与 V1、V2 草案已被取代，保留在原处，不再使用。
- **服务器动作：** 0 次。policy、预注册、合同均未改动。复审通过后，upload、launch、readback 仍须逐项批准。
