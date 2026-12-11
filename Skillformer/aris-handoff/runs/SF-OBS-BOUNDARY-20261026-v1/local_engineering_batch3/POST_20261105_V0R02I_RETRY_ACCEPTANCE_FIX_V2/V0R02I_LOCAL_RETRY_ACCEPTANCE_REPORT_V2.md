# v0r02i 本地重跑验收报告 v2（待跨模型重审）

## 状态

- 本地工具结论：`V0_RETRY_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`。
- 当前正式状态：`LOCAL_ENGINEERING_EVIDENCE_PASS_PENDING_CROSS_MODEL_REREVIEW`。
- v1 的 Claude Opus 5.5 fresh 复审判 `BLOCK`，回复 SHA-256 为 `64adda9fd75d2c2ef11bd28b60a12472bb69f0bbcdd9ca9d79a5f98165264dc5`；本版只修该回复的 B1、B2。
- 尚未对真实 policy 执行 batch-extract `record-result PASS`，尚未释放 `v0r02g-clock-hold`。
- 本轮未连接服务器、未打开数值数组、未运行 loader、未作科学分析。

## B1 修复：pre-run result 与执行证据的完整绑定

`validate_retry_bundle_precheck_values` 现在 fail-closed 核对：

1. pre-run result 的 plan SHA 同时等于固定 validation spec、runtime plan pin 和 batch summary 的 plan SHA；
2. retry parent 同时等于 parent order、receipt row 和 runtime job；
3. `latest_ledger_revision` 等于固定 pre-ledger 的 revision；
4. `start_cutoff_utc` 等于由 runtime plan 实算的 cutoff；
5. worker SHA 等于 runtime plan 的 remote worker SHA；
6. 唯一 worker check 的 request SHA 等于 runtime job 的 worker-request SHA。

固定的 retry bundle validator 既按 SHA 读取，也要求路径等于已审查的 `validate_v0_retry_bundle_v2.py`。执行后的 live ledger 已推进到 revision 270，因此仍不重新运行那个要求 revision 268 为最新 ledger 的 pre-run validator；本版核对其固定代码、spec、result 及上述所有运行身份。

## B2 修复：worker request、CUDA 与冻结网格

- 本地 `worker_request.json` 从固定 validation spec 的 `bundle_root` 定位，并通过 full-batch v2 的 `read_json` 读取；SHA 必须等于 runtime plan job 的固定 worker-request SHA `648b2097…6500`，同时执行单硬链接、大小、非符号链接和 canonical JSON 门禁。
- `CUDA_VISIBLE_DEVICES=` 必须在该固定 request 的 extraction argv 中恰好出现一次且值为空。
- 固定 request 的全部九项 expected limits 必须逐项等于固定 `limits.json`。
- `frozen_grid_points_disclosure=1148` 改为从固定 `limits.json` 取得；再与固定 worker request 的 grid 值交叉核对。
- 删除 v1 对 `worker_argv.json` 的自算 SHA 检查；该检查没有外部 pin，且本轮结论不依赖它。

## 实际证据与边界

- 唯一父日志：`2021.07.23.00.10.00_veh-47`；attempt：`v0r02i-2021.07.23.00.10.00_veh-47`。
- driver summary：`COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`；worker exit 0；无自动重试或清理。
- ledger：revision 268 `FAILED_PRESERVED` → 269 `RUNNING` → 270 `ENGINEERING_ACCEPTED`；旧失败 history 保留，新 attempt 绑定 retry approval `8704c9ce…5b8bc` 和 receipt `b2b8c48c…24f6c`。
- records 1,145 + exclusions 4 = 提取器网格 1,149；冻结 `grid_points=1,148` 相差 1，只披露、不解释。
- read ratio `0.313475674`；rchar ratio `0.976273711`；output ratio `0.750853883`；max RSS 1,472,492 KiB；GNU wall 148.20 s。
- receipt 明确 `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。

## 测试

- 解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python 3.9，`-I -B`。
- 编译：exit 0。
- unittest：15/15 PASS，0.838 s。
- 新增负例覆盖：plan、parent、ledger revision、cutoff、worker SHA、worker-request SHA 任一不符；request 字节被改但仍使用旧 pin；request 重新固定但 CUDA 非空。全部拒绝。
- 既有负例继续覆盖 preserved-failure 前态、旧 history、retry approval、非目标 ledger entry 和失败时不发布结果。

## 未纳入本轮修复的 non-blocking 清单

依三级规则，本轮不扩大到 v1 复审列出的 non-blocking：completed attempt 的额外字段全量比较、retry approval 内容复读、spec shape 强化、import-time/error-code 整理及其它未点名负例。报告已更正“唯一语义替换”的旧说法：ledger 转换是 retry-specific 替换；普通 plan-tool 执行后不可重跑，改由固定 pre-run result 及其完整 runtime binding 承担。

## 不作出的结论

- 不授权 loader、下一批、K、A4、训练或 hold 释放。
- 不修改真实 execution policy。
- 不解释网格差异，不检查数组内容，不产生科学结论。
