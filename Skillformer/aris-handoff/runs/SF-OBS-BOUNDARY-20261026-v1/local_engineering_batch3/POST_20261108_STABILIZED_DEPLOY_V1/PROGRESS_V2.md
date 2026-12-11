# 稳定化部署链进度 V2（2026-11-07 夜，实现者 Claude Opus 5.5）

取代 `PROGRESS_V1.md` 中的"剩余工作"清单。

## 状态

- **本地实现全部完成**：训练端、stage、动作链 v16（一条链，覆盖 raw 和 output_only 两个 stage），以及 bundle 构建器和 5 个 DRAFT 计划。
- **测试全部通过**，共 4 组，见 `DEPLOYMENT_REVIEW_REQUEST_V1.md` 第 4 节。
- **自查**发现并修复了 1 个会导致真实 raw 成功回读被误拒的缺陷：前缀 identity 中 codec 的规则两端不一致。另外修了 1 处异常类型问题和 2 处测试问题。
- **复审包已就绪：**
  - `DEPLOYMENT_REVIEW_REQUEST_V1.md`
  - `REVIEW_PACKAGE_V1/diffs/`
  - 发送脚本 `send_deploy_review_v1.py`（默认只做 dry run）
- **尚未发送复审：** 这是付费 API 调用，须用户批准。

## 复审之后的步骤（每一步都要另行批准）

1. 跨家族复审 PASS。若有 blocking，修复后重审一次；仍有 blocking 就停下，交用户决定。
2. 历史 raw rerun 的 ATTEMPT2 回读，释放 `a4_raw_task_20261107_v1` 的占用。在此之前，conflict 规则会拒绝任何新的 launch。
3. 依次执行：
   - upload `a4_stab_bundle_20261108_v1`；
   - raw launch：批准文本须写明前缀服务器存储上限 93,323,264 字节，以及新的 `LOG_SCOPE` 原文；
   - raw readback；
   - output_only launch；
   - output_only readback。
4. U 冻结工具（未实现）：从 policy 中已登记的两臂 `prefix_curve_sha256` 读取曲线，调用 `candidate_u`。

## 未改动

预注册 `0fa06289…`、真实 policy、合同均未改动；hold 有效；服务器动作 0 次。
