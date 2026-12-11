# v0b04 batch-extract 停止报告 v1

结论：`STOPPED_PARENT_FAILURE / HOLD_RETAINED / RESULT_NOT_RECORDED / ALL_GATES_LOCKED`。

## 1. 执行结果

- control-upload：唯一一次运行 exit 0，工程验收 PASS，75/75 个 FINAL 的路径、SHA、mode 400、nlink 1 全部匹配，stderr 0 B；已执行 `record-result PASS`。
- batch-extract：唯一一次 runner exit 1；summary status 为 `STOPPED_PARENT_FAILURE`，reason 为 `worker exit code 2`，没有遗留 RUNNING 父日志。
- 已启动 19 个父日志：前 18 个生成 `ENGINEERING_ACCEPTED` parent receipt；第 19 个 `2021.07.22.17.54.22_veh-17` 转为 `FAILED_PRESERVED`。
- 后续 6 个父日志未启动，ledger 中保持 `NOT_STARTED`。
- 最终 ledger revision 134 SHA-256：`ce45322bb618f1d179919578a97e2f0a5c34827d9049fff7ed26c335128fb92e`。

## 2. 失败证据边界

- 失败父日志本机 worker stdout 只有固定 READY 行；stderr 完整内容为：`REFUSED: Refused: extraction wrapper exit code differs: 4`。
- 本机固定代码 `proc_io_supervisor_v9.py` 将 wrapper exit 4 定义为 `supervisor_error`；因此可以认定发生 supervisor 工程错误，不能据此认定是读盘、rchar、输出或其他某一具体上限超限。
- 本机没有该失败父日志的 `parent_receipt.json`，也没有读取远端 wrapper receipt 或数值产物。精确 supervisor error 原因目前未知；进一步只读回传需要用户另行批准服务器动作。
- 未重试、未清理、未自动重连、未放宽门槛。

## 3. 已接受前缀的工程量

- receipt 数：18；records / formal exclusions / 两者之和：`16,435 / 661 / 17,096`。
- 物理读 / rchar / 输出合计：`19,011,702,784 / 278,299,804,168 / 2,814,073,820 B`。
- 最大 RSS：`1,599,172 KiB`。
- 门禁样本 64 个，其中 hard-fail 10、conservative-fail 26；load1 最大 `17.08`，I/O some/full 最大 `30.03/28.29`，MemAvailable 最低 `29,015,592 KiB`。超限等待样本均保留，启动门槛未放宽。
- 这些是工程证据，不是科学分析；未打开数组、未运行 loader。

## 4. 时间

- control-upload 本机：`2026-11-03T21:18:53.421062+08:00` 至 `21:18:55.905397+08:00`；按固定 offset -243 s 换算服务器约 `21:14:50` 至 `21:14:52`。
- batch-extract 全部 worker SSH 本机：`2026-11-03T21:21:28.450109+08:00` 至 `22:36:30.909965+08:00`；换算服务器约 `21:17:25` 至 `22:32:27`。
- batch summary SHA-256：`4e620e65fe65f84ca30f3e3d36dc91b5a9a009c0a3ab91d9aaae27a426fa82bd`。

## 5. Policy 与占用

- runner 返回后已先执行 close；真实 policy SHA-256：`12264f0aad5054a202730db148c00b6537e52b8f5110160d5a3a8c3ca299cf41`。
- `scaleout_batch_v0b04` 所有授权开关均为 false，`execution_forbidden=true`；batch-extract 状态为 `GATE_CLOSED_RESULT_PENDING`，未登记 PASS 或 FAILED。
- 按用户批准，出现失败时保留 `v0b04-hold`，不释放，等待用户决定。
