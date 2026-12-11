# Claude 复审 159 与 calib08 证据抽查 160 归档

合同：`SF-OBS-BOUNDARY-20261026-v1`  
归档状态：`RECORDED / NO_EXECUTION_AUTHORIZED`

## 1. 复审 159：全量工具 rchar v4 repair-v2

- 总判定：`BLOCK`；2 项 blocking，4 项 non-blocking。
- canonical response SHA-256：
  `6e5b9667252b28bace23019ef2f88fe74adbe67f81be492f99e808a760fae054`。
- trace：
  `.aris/traces/experiment-bridge/2026-10-27_run02/159-full-scale-tools-rchar-v4-repair-v2-claude-cross-model-rereview.*`
- trace request/meta SHA-256：
  `e328fdb0222a7981b1fa03f9d73491257a428a20e769c4c29d399bd03421b19f` /
  `7b4ffa5724b3739adbaac81c15f58e2e03cb5ff5934ab2a2eba334030296e8bd`。
- reviewer 自报：Anthropic `claude-opus-5-5`；相对 Codex 实现作者记作
  cross-family；会话不是 fresh。该 reviewer 提出过 rchar 方向、做过前次审查，并明确
  承认此前 B1 修复建议范围偏窄，存在直接利益关系。
- B1：driver v12 加载 v11 后未把 `_v11.__file__` 绑定为 v12，导致 runner 要求 v12 SHA、
  真实 `validate_policy` 却按 v11 SHA 比较，真实批次必然在输出和 SSH 前失败关闭。
- B2：生产验收入口 `validate_full_batch_acceptance_v3.py` 以普通 import 加载公式，未固定
  公式字节。
- reviewer 运行了 Windows/WSL 本地测试与额外探针，并读取本地 plan、ledger、manifest、
  summaries、batch_sources 和只读 policy；未连接服务器、未读 DB/地图/真实或 mini 数据、
  未打开已有数值数组、未查 GPU、未修改 policy。

本 BLOCK 不授权任何服务器动作或实验。用户随后只批准再修 B1、B2、新通用 GPU 工具及
两条真实 gate/runner 到 SSH 启动边界的本地测试；若下一次 Claude 重审仍 BLOCK，必须
停止并询问用户。

## 2. 证据抽查 160：calib08

- 判定：`PASS_NO_ANOMALY_FOUND`；0 项 blocking，3 项 non-blocking。
- canonical response SHA-256：
  `d1e85aad0620f0e73d052bcb3e56c889fcb56b722d99ab94c93b21fe93c2664e`。
- trace：
  `.aris/traces/experiment-bridge/2026-10-27_run02/160-calib08-evidence-claude-cross-family-check.*`
- trace request/meta SHA-256：
  `317b5978abf429536fe06871e63b036e28d8ced6f38d1715396e3e09e7982717` /
  `4e7627d504315c1b105ec1fd446bcd949a1960d3d014894a2ffa78d3e0ac5c34`。
- reviewer 自报：Anthropic `claude-opus-5-5`；cross-family；会话不是 fresh。
- 范围只是 calib08 上传、提取、账本、释放条件的本机工程证据抽查；不是完整工具代码
  复审、科学结论或新授权。reviewer 未连接服务器、未打开数组或排除文件、未运行 GPU。
- 用户要求另行登记：Claude 确认复审 158 漏掉 runner 与 GPU 请求 v2 的绑定错配。

## 3. calib08 占用与 GPU v2 终态

- 用户放弃 calib08 GPU 请求 v2；该请求状态为
  `ABANDONED_BY_USER / DO_NOT_EXECUTE / DO_NOT_RETRY`。
- 用户从本条决定消息发出时恢复另一主线服务器批准行。本机接收并登记的实际恢复时刻为
  `2026-11-01T17:09:30.5278287+08:00`。
- `calib08/RELEASE_RECORD.md` 当前 SHA-256：
  `0a52e57071f1e7b0a72f1a59646de5740e612ac8ef81e9ace0275e4c039f697e`。
- `calib08/GPU_STATUS_V2_ABANDONMENT_AND_ACTUAL_RELEASE_RECORD_20261101.md` SHA-256：
  `04dec1bd2c09cb64962d812dd19d87fc14275e8d434d24d27faa354e0eb364ee`。
- 没有为放弃动作连接服务器或重试 GPU 查询；真实 policy 未为本轮修复而修改。
