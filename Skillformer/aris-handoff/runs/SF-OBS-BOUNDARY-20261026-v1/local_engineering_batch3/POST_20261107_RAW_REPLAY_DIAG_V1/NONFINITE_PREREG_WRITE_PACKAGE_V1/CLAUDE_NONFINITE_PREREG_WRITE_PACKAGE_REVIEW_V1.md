# Claude 复审：非有限步方案 A · 预注册写入包 V1

- 审查对象：`NONFINITE_PREREG_WRITE_APPROVAL_PACKAGE_V1.md`（`585c127e…`）、manifest（`510fc811…`）、`prereg_nonfinite_write_v1.py`
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

结论：PASS

## 已复核

1. **文件完整性。** manifest 中 16 个文件的 SHA 全部一致。真实预注册仍为 `d9d617a7…`，大小 46,505 字节，低于工具 1 MiB 的读取上限。
2. **候选字节。** 工具 `render` 的处理步骤：
   - 依次校验基线 SHA 和 patch SHA；
   - 确认 `gradient_clip` 这一上下文只出现一次，并取出 9 条新增行；
   - 以 CRLF 拼接插入。

   我在上一轮已独立按字节插入，得到同一 SHA `b321a1e4…`。`verify` 会检查五项：不允许单独的 LF 或 CR；插入前缀和后缀逐字节一致；删除新增对象后与原 JSON 完全相等；规则此前未登记；SHA 等于 `b321a1e4…`。
3. **审批门禁。** `verify_approval` 要求以下各项全部满足：
   - 审批记录的 SHA 与给定值一致；
   - 固定字段未被改动；
   - `decision=AUTHORIZED`，且 `test_only` 与实际目标相符；
   - 依据复审的 SHA 为 `892379917f…`；
   - 本复审文件的路径与 SHA 已绑定，文中有独立一行 PASS；
   - 批准时间为 UTC；
   - 用户批准原文与模板逐字一致。

   写入时取独占锁，保存快照和准备审计，原子替换前再核对一次原件，替换后用快照复验，最后写提交审计。
4. **本地复跑。** 用本机 Python 3.9.13 加 `-I -B` 运行 `test_prereg_nonfinite_write_v1.py`：12 项 CLI 检查全部 PASS，副本 SHA 为 `b321a1e4…`，真实预注册前后不变。
5. **前一项动作的核对。** occupancy reconcile 的结果已核对：真实 policy 从 `1479ef79…` 变为 `b9a11b97…`。逐条目比较后，只有 `a4_raw_replay_task_20261107_v2` 有变化，且只改了 `remote_occupancy`（改为 RELEASED）和 `cleanup_reconciled_by_evidence` 两个字段。全锁仍在，没有任何授权位为 true。

## Non-blocking

- **N17　写入后要登记。** 写入完成后，要在 tracker 和 AMENDMENT 中登记，把该条目状态改为"已批准并写入"，并记录快照、两份审计、写回后的 SHA，以及 verify 的退出码。下一步把训练器 v4 部署进 bundle 时，boundary v9 的预注册 pin 必须指向 `b321a1e4…`。
