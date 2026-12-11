# 部署链第一次跨家族复审：意见核实记录

- **复审：** `API_DEPLOY_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`（SHA-256 `cf3e4e36…`）
  - 模型 gpt-6-astra，xhigh 档，使用 ARIS Phase 2.5 原文 prompt
  - 输入 75,651 token，输出 13,085 token，HTTP 200
- **结论：** 保持部署 hold，有 3 项 blocking。
- **核实人：** Claude（实现者）。只核实意见是否属实，不改变 blocking 的判定。

## 复审确认正确的部分

- 合并后的 stage 绑定
- 共享 bundle
- codec identity 的规则
- 训练超参数
- 裁剪
- 最早最小值的选取与前缀持久化
- 第二次复审后在 trainer 内的失败记账修复
- 以真值为准的评估
- "无效证据不改变终态"的做法

## Blocking 逐条核实

1. **前缀存储上限没有真正执行。属实。**
   - `on_validation` 是在 `writer.record()` 写入并删除旧 checkpoint 之后才统计目录大小，因此限制不住写入过程中的峰值。
   - `record_failure` 写失败记录时完全不检查上限。H=19200 时，仅 loss 序列就约 1.7 MB，超过为"曲线加失败记录"预留的 1 MiB。
   - gate 也没有要求 launch 批准文本包含存储上限这一条。
2. **worker 在训练返回之后的失败不写失败记录。属实。**
   - `on_failure` 只在 `train_s6` 内部被调用。`train_s6` 返回之后，以下步骤失败都不会留下失败记录：日志一致性检查、`read_prefix`、`recheck`、最终 checkpoint 序列化、provenance 写出与输出预算检查、写文件。
3. **失败证据的校验过宽。属实。**
   - 正例夹具中，重缩放事件的 update 是 9560，而 last_completed_update 是 4801，两者矛盾，却被接受为 `FAILURE_PREFIX_EVIDENCE`。
   - 校验没有检查事件内容；也没有检查 loss/LR/β1、`ordinary_clip_count`、accounting 和计时这些字段。

## Non-blocking

1. U 冻结工具尚未实现（已知）。另外，raw 失败会使本链在 output_only 之前停下，说明文字里不应写成支持所有"两条前缀"的恢复情形。
2. 成功校验没有交叉核对曲线中的 `rescaled_count` 和 `ordinary_clip_count`。
3. 文档需要区分两种超限情况：服务器端文件超限时是跳过；本地解码时超限则 READBACK_FAILED。
4. 证据范围仅限 CPU 和 TinyModel。

## 按 ARIS 规则

修复后只重审一次；重审仍有 blocking 时停下，交用户决定。重审是付费 API 调用，须用户另行批准。
