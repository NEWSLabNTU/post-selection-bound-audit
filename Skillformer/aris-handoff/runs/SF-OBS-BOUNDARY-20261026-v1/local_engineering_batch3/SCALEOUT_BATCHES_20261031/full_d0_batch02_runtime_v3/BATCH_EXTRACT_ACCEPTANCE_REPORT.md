# full_d0_batch02_runtime_v3 batch-extract attempt 1 工程验收报告

结论：`ENGINEERING FAILED / STOPPED_DRIVER_ERROR / NO PARENT SSH / NO RETRY / OCCUPANCY HELD`。

## 固定绑定与时序

- 请求 SHA `349285438a8f48fc827514439c6ad6e7e2f95138d99bc1a80523bd1042c9f2fb`；plan SHA `e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f`；runner v3 SHA `b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；driver v13 SHA `630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`。
- approval JSON SHA `bd058b867bcd6fef85b913e3ff10677bb45dc0e7019fd3b686dfc0a7db89b3b7`。
- gate 于 `2026-11-01 23:05:32+08:00` 打开，早于 23:37；runner 于约 `23:05:41` 创建 attempt 根目录，`23:06:41.431650+08:00` 写出 summary，随后 exit `1`；gate 于 `23:06:52+08:00` 关闭。

## 失败事实

- batch summary SHA `c56220b39a64ec169ae8800e708cd1120dfefaf8c508ce236f869ee06671c06e`，schema `skillformer_scaleout_batch_driver_summary_v6`，status `STOPPED_DRIVER_ERROR`。
- 原因：第一个父日志的本机证据目录名触发 `FileNotFoundError: [WinError 206] 文件名或扩展名太长`。失败路径字符数为 `252`；Windows 传统路径处理在创建该目录时拒绝。
- `accepted_parents=[]`、`events=[]`、`unclosed_running_parent=null`。最终账本仍指向 revision 8，SHA `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`，与运行前相同。
- attempt 根目录只有 `policy_used.json`、`plan_used.json`、`clock_measurement_used.json`、`batch_summary.json` 四个文件，子目录数 `0`。

## 未到达的边界

driver 的固定顺序是：先在第 736 行创建 `attempt_dir`，随后才写 limits、把账本转为 RUNNING、生成 `worker_argv.json`，并在第 765 行调用 `worker_fn` 启动 SSH。本次在第 736 行失败。因此：

- 没有启动任何父日志 SSH，故没有父日志 SSH 起止时间；
- 没有服务器 gate 样本或等待时间；
- 没有读取 DB/地图/数组，也没有产生服务器提取输出；
- 没有实际运行时的 `worker_argv → worker_request → extraction_argv` 链可验收，`CUDA_VISIBLE_DEVICES=` 也未被启动；这项要求因前置失败而未满足，不能把静态 bundle 核对冒充实际运行验收。

这不影响此前两次 control-upload 的服务器写入事实；仅说明第三步提取没有跨过本机证据目录创建边界。

## 关闭与处置

runner 返回后先 close 再读证据。close 后全部授权开关为 false、`execution_forbidden=true`。没有重试、清理、自动重连、额外服务器连接或门槛放宽。按用户规则，本批在首次失败后停止，v3 bundle 不再自动使用；是否修复与重跑须用户另行决定。占用 `first8-v3-t7-coexist-hold` 尚未释放。
