# 稳定化部署链进度 V3（2026-11-08，实现者 Claude Opus 5.5）

- **第一次跨家族复审**（`API_DEPLOY_REVIEW_ATTEMPT1`）：结论 hold，3 项 blocking，均已核实属实（`DEPLOY_REVIEW1_VERIFICATION_V1.md`）。
- **修复：** 用户批准"Fix with this plan"后，按方案修复，详见 `DEPLOYMENT_FIX1_REVIEW_REQUEST_V1.md`。
  - prefix v2 在每次写入前检查存储上限；
  - run v11 把失败记账延伸到 worker 收尾阶段；
  - artifacts v2 严格校验失败记录；
  - 链升到 v17；
  - 草案重新生成为 `DEPLOY_DRAFTS_V2`。
- **测试：** 4 组全部 PASS。
- **待办：** 唯一一次重审尚未发送（付费，须用户批准），发送脚本为 `send_deploy_review_v2.py`。重审仍有 blocking 时停下，交用户决定。
- **服务器动作：** 0 次。policy、预注册、合同均未改动。
- **作废：** `DEPLOY_DRAFTS_V1` 和 v16 链已被 V2 / v17 取代，保留在原处，不再使用。
