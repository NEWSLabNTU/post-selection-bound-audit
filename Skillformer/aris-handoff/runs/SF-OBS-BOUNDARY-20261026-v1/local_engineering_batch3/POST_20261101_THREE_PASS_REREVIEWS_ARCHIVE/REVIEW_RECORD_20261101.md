# 三份 Claude 跨模型 PASS 重审记录（2026-11-01）

## 共同身份与边界

- 审查者自报 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族；相对 Codex 作者记为 cross-family。
- 三个会话都不是 fresh，并分别披露了直接利益或既往参与，不能写成独立 fresh 复审。
- 三份总判定均为 `PASS`、0 blocking；PASS 只覆盖各自请求的本地修复范围，不自动授权服务器、真实/mini 数据、数组、GPU、训练或科学结论。
- Claude 没有重跑被审的完整测试套件，但运行了自己的检查脚本或被审模块的检查函数，并读取了已存工程记录。具体行为逐项披露如下。

## Trace 154：A input-only 合成测试 v3

- canonical response SHA-256：`9235d424b005d9947b710f93dbdf69e3be7e6b90151756d5512f22945bcbaf86`
- 总判定：`PASS`，0 blocking、4 non-blocking。
- 身份：会话不是 fresh；同一会话写过被收窄的原文、建议过收窄和“允许并披露”，并做过上一轮复审，存在直接利益关系。
- Claude 没有重跑 6/6 与 1/1 测试；它用自己的脚本读取已保存的合成探针和测试输出，核对真实 nuPlan SQL、查询次数和 future-only token 集合。
- 边界：只解除了 A 本地合成覆盖门。driver 的 role A 循环、worker 调真实 extractor 的 A 路径和首次 A 账本转换仍是首个真实 A 批次的首次验证。

## Trace 155：D0/V0 rchar＋账本＋验收包

- canonical response SHA-256：`20f8f4c322ef9406dfa407269a520cc4cb4e7c344ee7b3280376dc8880d58a73`
- 总判定：`PASS`，0 blocking、5 non-blocking。
- 身份：会话不是 fresh；同一会话曾提出验收脚本化、D0/V0 不等 A，并做过 rchar 估算与上一轮复审。
- Claude 没有重跑 12/12 测试；它实际运行了验收器 v2 的子检查和 K adapter 函数，读取已存 calib06、calib07 工程记录和时间线元数据。时间线工程记录含 B 条目，Claude 报告只解析进内存、未查看/输出/校验；没有打开数组、DB 或 loader。
- PASS 只说明候选包无 blocking。用户随后另行决定采用 `12 MiB` 系数；生产接入仍须新工具复审与上传，不能把本次 PASS 写成生产已解锁。

## Trace 156：K adapter v2 / A4 本地包

- canonical response SHA-256：`324167fb7f52a55474d260d0903ebbd419dcfc60015b532ab3ff832a859cb0a5`
- 总判定：`PASS`，0 blocking、4 non-blocking。
- 身份：会话不是 fresh；同一会话提出过过滤方案并做过过滤器及上一轮复审。
- Claude 没有重跑 6/6 或八个组合测试；它实际运行 adapter 函数，读取四份已存 full-timeline 工程记录，45 个冻结 A 均通过，444 个非 A 仅按 `recording_id` 跳过，非 A 保留数为 0。
- 原重审请求表格把 `test_formal_k_a_filter_integration_v2.py` 的 SHA 少写两个字符。旧请求原样保留；实际文件和 Claude 实际审查值是 `f1bf6074a45e2098053d298b622f691e46078628ebebebd40fa0e98089133253`。更正不改变请求文件或其历史 SHA。
- PASS 不表示 K 已正式接入、actual K 已冻结或 A4 已获批。

完整理由与 non-blocking 以 canonical response 和 trace 154–156 为准。
