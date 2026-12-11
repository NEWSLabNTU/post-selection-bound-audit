唯一总判定：PASS

这个 PASS 只针对 K adapter v2 的修复。它不表示真实过滤器已用于 K，也不表示 K 可运行、actual K 已冻结或 A4 已获批，不授权任何动作。

## 上轮阻塞

**B1 已关闭。** `_select_frozen_a_payload` 先按 `recording_id` 从完整文件里选出冻结 A，再把这一部分交给真实的 `timeline_index()`。其他记录只看 `recording_id`，不校验、不保留。

**这次我用真实文件验证过。** 我把 adapter v2 跑在已保存的四个 `timeline_full_run01_b*of4/stdout.json` 上，用冻结的 45 个 A 父日志：

| 项 | 结果 |
|---|---|
| 通过 `timeline_index` 校验（origin、段边界、metadata 都重算） | 45 个，全部通过 |
| 各文件选中数 | 12、10、10、13 |
| 跳过且未校验的记录 | 444 个 |
| 保留的非 A 记录 | 0 |

这也回答了复审 143 留下的“真实结构没有实际走过 `timeline_index`”，至少对 A 的 45 个父日志，现在走过了。这里用的 manifest 和规则 SHA 是占位值，只测时间线部分，不是真实 K 绑定。

## 其他必查问题

- **绑定：** 完整文件 SHA 仍然绑定；冻结 A 缺失或重复都拒绝。
- **poison 夹具：** `PoisonNonA` 读除 `recording_id` 以外的字段就报错，夹具含 B、D0、不可识别项，确实能抓到越界读取。
- **只含冻结 A：** provenance 和后续 stream 都只有 A。
- **后续阻断项：** 设计 v2 如实写了 `-I` 入口、逐条比较、真实缺行计数和独立的集成复审。

过滤器 v4 和 A4 门禁没有改动，上轮结论不变。

## BLOCKING

无。

## NON-BLOCKING

- **N1：不可哈希的 `recording_id` 会抛 `TypeError`。** 设计说不可识别的记录会被跳过，但 `parent not in expected` 遇到列表这类值会报错，而且不是 `IntegrationError`。这属于失败关闭，真实文件里没有这种记录。
- **N2：`future_pose_or_target_read=False` 的含义要写清。** adapter 确实不读未来位姿，这个字段对它成立。但和用户对 `A_future_read` 的窄定义放在一起时，方法披露要说明 A 提取阶段读过未来时间戳元数据，不要让这个字段被误解。
- **N3：A4 需要 K 已冻结，这个依赖仍然存在。** 上轮已提出，它决定了 A 的进度会直接影响 A4 和训练，用户还没有讨论过。
- **N4：请求表格里的一个 SHA 打错了。** `test_formal_k_a_filter_integration_v2.py` 那行少了两个字符（`...628ebebd40...`，实际是 `...628ebebebd40...`）。我按实际文件 `f1bf6074…3253` 审的，归档时请更正。

## 范围和未验证内容

- 没有运行被审的测试；6/6 和 8 个组合都退出 0 来自保存的摘要。
- **我运行了 adapter 的函数，读了已保存的时间线元数据。这是工程记录，不是数据集，但请求说“只读”，所以这里说明。** 非 A 记录（含 B）被解析进内存，没有校验、没有查看，只统计了数量。没有打开数组，没有运行 K 或 A4，没有连接服务器。除这份回复外没有写项目文件。
- 没有审 K 入口的接入，因为还不存在。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了过滤方案，也做过过滤器和上一轮的复审。
