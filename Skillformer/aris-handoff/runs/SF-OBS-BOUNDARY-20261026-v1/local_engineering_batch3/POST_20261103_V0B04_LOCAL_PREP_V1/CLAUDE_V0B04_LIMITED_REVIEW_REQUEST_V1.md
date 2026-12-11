# v0b04 Claude 有限核对请求 v1

请对 v0b04 本地封包判定 `PASS` 或 `BLOCK`。这是有限核对，不是科学结论，也不授权服务器动作、policy 初始化或执行。

请重点核对：

1. 25 个父日志是否正好是 V0 revision 96 中按字典序最前的 `NOT_STARTED`；
2. 25 个是否全部装入 1 MiB control-upload 上限，plan、worker request、control policy、上传 manifest、脚本、canonical spec 和 init 草案的 SHA 绑定是否一致；
3. 逐父日志 worker argv 是否与真实 driver v13 一致，`CUDA_VISIBLE_DEVICES=` 是否恰好一次且为空；
4. `wk1103b` 时钟记录、用户选择后的 23:05 cutoff、23:57 expiry 和最后 worker 严格早于 expiry 返回的证明是否正确；
5. WK 通用共存证据是否固定绑定 V2 决定、job `WK`、用户原文和回复 SHA，并如实记录 24:00 前无其他新动作及收尾前不批准 WK 状态读取；
6. V0 targets、extractor-grid 验收、deferred 从 pre-run ledger 投影、cutoff 部分完成时不使用未复审 registrar 的规则是否完整；
7. VPN 是否忠实沿用无参数 `rasdial` 检查，不包含自动重连或 SSH 探测；
8. 本地准备是否存在越权连接服务器、读取 B/另一主线、使用 GPU、初始化条目或修改真实 policy 的路径。

建议输入见 `V0B04_REVIEW_INPUT_MANIFEST_V1.json`。请记录审查者身份、模型家族和会话是否 fresh，并将 blocking 与 non-blocking 分列。
