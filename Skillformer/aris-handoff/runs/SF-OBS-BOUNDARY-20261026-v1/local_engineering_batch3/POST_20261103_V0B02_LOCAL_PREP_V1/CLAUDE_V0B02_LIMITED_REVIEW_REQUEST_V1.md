# v0b02 Claude 有限核对请求 v1

请对 v0b02 本地封包判定 `PASS` 或 `BLOCK`。这是有限核对，不是科学结论，也不授权执行。

重点核对：

1. 10 个父日志是否正好是 V0 revision 66 中 v0b01 后剩余的字典序 `NOT_STARTED` 集合；
2. plan、worker request、control policy、上传 manifest、脚本和 canonical spec 的 SHA 绑定是否一致；
3. `CUDA_VISIBLE_DEVICES=` 是否逐父日志恰好一次且为空；
4. 新时钟记录是否由真实 `validate_clock_measurement` 接受，cutoff/expiry/最晚返回证明是否正确；
5. WK 通用共存证据是否绑定 V2 决定、job `WK` 和回复 SHA；
6. V0 targets、extractor grid、deferred 投影、record-result 后 release 的规则是否完整；
7. 19:41 失效及整体顺延半小时的条件是否忠实执行用户决定；
8. 是否存在任何会越权连接服务器、读取 B/另一主线、使用 GPU或修改真实 policy 的路径。

建议输入见 `V0B02_REVIEW_INPUT_MANIFEST_V1.json`。审查者请记录身份、模型家族和会话是否 fresh；blocking 与 non-blocking 分开列出。
