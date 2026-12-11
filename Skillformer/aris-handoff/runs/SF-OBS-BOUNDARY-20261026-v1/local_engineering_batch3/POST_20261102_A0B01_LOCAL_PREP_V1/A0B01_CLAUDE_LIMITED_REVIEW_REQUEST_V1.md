# Claude 有限复审请求：第一批 22 个 A `a0b01`

合同：`SF-OBS-BOUNDARY-20261026-v1`  
准备者：Codex  
期望审查者：Claude；请记录具体模型、Anthropic/Claude 家族、相对 Codex 为 cross-family，以及会话是否 fresh。

## 1. 前置范围

批量工具范围回复 SHA-256 `56a0838d63b53130b64f4901d35c6956c2373b16441757368dad1968fe136827` 已由用户决定生效，结论 PASS。它允许每批进入准备和有限复审，不授权服务器或本批执行。

首个 D0 元数据 M1/M2 是另一条独立复审线；其结果不改变本请求的 A0B01 有限复审范围。

## 2. 固定输入

- 报告：`A0B01_LOCAL_PREPARATION_REPORT_V1.md`，SHA-256 `2da11bc3293925e86c084bc0acae275e465d39b4c1eb9d6801c73c0a5ca0ff04`；
- 执行请求（未批准）：`A0B01_FULL_BATCH_EXECUTION_REQUEST_V1.md`，SHA-256 `deebf1fda830c5dd9c002e5960edfe9f3b9c5d30a5702bdb0f3357df0cf66737`；
- 输入 manifest：`A0B01_REVIEW_INPUT_MANIFEST_V1.json`，SHA-256 `66549e7cbc31dfcf3f88de6bc442e9edcc41800242118122246f041958fcab74`；
- plan：`f81d7c62748f111f46997b8e478ed0ad0eb0d4de7acb0412837bacc996b392d3`；
- fixed batch_sources_v3：`e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`；
- A ledger revision 2：`35d2aaa7ce72d66d366464318665f1ae05d92981ea4c1aa7520cc67c29a97e6c`；
- fixed clock：`88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`。

请先逐项核对 manifest 中 SHA；尤其须按上次范围 PASS 的要求独立核对 batch_sources 的固定 SHA，因为 validator v2 不把它硬编码。

## 3. 选择和 bundle 完整性

请确认：

1. revision 2 是 A 账本当前最新 revision，本批恰为其 `NOT_STARTED` 集合按字典序最前 22 个，无重复、无表外父日志；
2. preparer v5 生成 role A bundle；canonical `batch_spec.json` 固定了同一输入并被 validator v2 与 plan 逐字段比较；
3. control script 476,781 B，低于 runner v4 的 1 MiB 载荷上限；
4. validator v2 结果 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`，22 个、最新 ledger revision 2、字典序 true、最长证据路径 232 < 240；
5. 每个 worker request → extraction argv 的 `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空；
6. plan 的 cutoff 17:55 与最后 worker 最晚返回早于 18:45 的证明成立，且固定时钟在整批最晚上界内仍处于 24 小时有效期。

## 4. A input-only 边界

请确认所有 extraction request 均为 `role=A`、`targets=false`，且请求正确规定未来验收必须使用固定 A acceptance validator v2：

- `A_future_read=false`；
- `future_validity=UNCHECKED_A_INPUT_ONLY`；
- 只有 inputs manifest、无 targets manifest；
- 每父日志 `records + formal_exclusions = extractor_grid`。

特别核对请求没有把 `targets_absent=true` 夸大为完整目录证明。“无 targets”的证据边界必须按 scoped PASS 第 3 条写成：extractor v5 A 分支 + 新输出根 + 回执只列 inputs；回执不枚举远端目录。

还须核对时间戳方法披露完整：`A_future_read=false` 不涵盖未来 lidar/ego-pose 时间戳元数据；跨分片冲突、非整数时间戳、缺 ego-pose 行的影响均保留。

## 5. 规划值与未关闭边界

请核对物理读硬上限、预计读盘、5,337 秒无额外等待规划以及其局限。A 若在 cutoff 处部分完成，acceptance validator v2 没有自动部分验收路径，应保持 fail-closed 并另行决定；不得把本地 bundle PASS 写成服务器可运行或科学有效。

## 6. 审查边界和回复格式

只做本地只读有限复审，必要时可用已存元数据重跑 validator；不得连接服务器、读取 DB/地图/mini/数组/另一主线文件，不得使用 GPU，不得修改真实 policy 或执行请求。

请给出 `VERDICT: PASS` 或 `VERDICT: BLOCK`，列出 blocking/non-blocking，记录审查者身份、家族、freshness、实际运行与读取范围。PASS 只允许后续准备全锁 policy 条目和向用户请求逐项批准；不授权 control-upload、batch-extract、K、A4 或训练。
