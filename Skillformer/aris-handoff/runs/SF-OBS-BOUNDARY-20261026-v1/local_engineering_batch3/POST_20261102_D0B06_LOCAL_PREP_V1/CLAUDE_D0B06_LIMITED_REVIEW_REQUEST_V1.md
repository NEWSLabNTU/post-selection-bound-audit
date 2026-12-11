# Claude cross-family limited review request: D0B06 local runtime bundle

请以只读方式复审本地 `d0b06` 40-parent D0 bundle。输入清单为：

- `D0B06_REVIEW_INPUT_MANIFEST_V1.json`
- SHA-256：`4284f23f174602de813f5932e56f1dda36ae03e80a6a64bf5aa6554292670f6d`

请先逐项核对 manifest 中原件 SHA，再给出 `PASS` 或 `BLOCK`，并把 blocking 与 non-blocking 分开。记录 reviewer 身份、模型家族及会话是否 fresh。

## 审查范围

1. 40 个父日志是否精确来自 D0 revision 104 的 `NOT_STARTED`，字典序、无重复，且历史首个 D0 `2021.05.14.00.01.18_veh-30` 不在其中；城市是否为 Boston 17 / Pittsburgh 11 / Singapore 12。
2. request spec、canonical batch spec、plan、120 个上传控制文件、manifest、control script 的 SHA/路径/角色/账本绑定是否一致；control script 是否低于 runner v4 的 1 MiB 载荷上限。
3. 新时钟记录是否由真实 driver v13 接受；`server_offset=-242`、`round_trip≈1.093` 是否满足 `offset-ceil(round_trip)-30>=-300`；plan 是否固定该记录及其 SHA。
4. 时间计算是否正确：start deadline 23:00，next mainline action 00:30，clock basis local，cutoff 22:55；最后一个实际启动父日志在 3000 秒本机上限内须早于 23:45 返回；policy expiry 23:50 不早于 cutoff+3000 秒，且早于另一主线 00:30 前留有余量。
5. `validate_scaleout_bundle_v2` 与静态检查器结果是否支持：最新 ledger、字典序、每条 worker request/extraction argv/公式/工具 SHA、`CUDA_VISIBLE_DEVICES=` 恰好一次且为空、最长本机证据路径 232<240、历史父日志排除、固定 batch_sources SHA、全部状态 `NOT_STARTED`。
6. 执行请求与全锁 init draft 是否精确绑定 gate v10、runner v4、driver v13、ledger v2、plan、manifest 和请求 SHA；gate v10 的 generic coexistence 口径是否正确：`running=true` 时使用 evidence v1 的五项字段并固定 T8 决定，`running=false` 时五项全部 null。
7. 规划量、粗估物理读、硬上限、无额外等待时间与完整等待上界的表述是否区分清楚；是否如实说明 cutoff 可能留下 `NOT_STARTED`，并保持失败/部分完成 fail-closed。

## 边界

- 这是生成物与绑定的有限复审，不要求重审已通过的 gate/runner/driver/worker 全部代码；若发现生成物会令真实入口拒绝，仍应 BLOCK。
- 允许只读本地已存工程文件并在本地重跑两个校验器；不得连接服务器、读取 DB/地图/mini/数值数组/排除文件/另一主线文件、使用 GPU或修改真实 `execution_policy.json`。
- 当前没有 `scaleout_batch_d0b06` 真实 policy 条目；control-upload、batch-extract、真实数据、K、A4 和训练均未授权。
- 历史三个 canonical 格式失败文件须保留，最终判定只依据 manifest 固定的成功版本，但请核对报告对失败历史的披露是否准确。

若判 PASS，请明确这是 `local bundle / pre-execution binding PASS`，不是服务器动作授权、数据验收或科学结论。
