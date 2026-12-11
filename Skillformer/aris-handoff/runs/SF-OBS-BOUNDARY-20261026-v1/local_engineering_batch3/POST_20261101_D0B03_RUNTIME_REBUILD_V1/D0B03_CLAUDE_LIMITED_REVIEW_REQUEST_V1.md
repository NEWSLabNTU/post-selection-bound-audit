# d0b03 首批 8 个 D0 本地重建：Claude 有限核对请求 v1

请做只读、有限范围的跨模型核对，结论只写 `PASS` 或 `BLOCK`，并列出 blocking/non-blocking。不要连接服务器，不要修改文件，不要打开数值数组，不要读取 T7 的 `terminal.json`、`ps` 或目录。

## 背景与边界

上一批 `full_d0_batch02_runtime_v3` 在首个父日志 SSH 前因 Windows 本机证据路径 252 字符触发 `WinError 206`；用户已决定旧 bundle 不再使用，并要求用短 batch id `d0b03` 重建。服务器上的 `scaleout_rchar_v4_v2` 工具已经上传，本包不重传工具。`first8-v3-t7-coexist-hold` 仍由用户保持；本包没有服务器动作，也没有初始化真实 policy。

## 固定审查对象

- spec：`D0B03_RUNTIME_BATCH_SPEC_V1.json`，SHA `67871c8a20be8148e6f0516e1281991f31a9c63f29dfa124b1a548c0a08b16e0`；
- plan：`../SCALEOUT_BATCHES_20261031/d0b03/bundle/plan.json`，SHA `206385b43a96aa1771781e6161af0e2e65233e4f10835f6537223ea82e4bc97c`；
- control script：`../SCALEOUT_BATCHES_20261031/d0b03/control_upload.sh`，SHA `6252bf1a45dfd5eaa7cf7be31d2fee255c416f0e1b4272093add39709763804a`；
- manifest：`../SCALEOUT_BATCHES_20261031/d0b03/control_upload_manifest.json`，SHA `fbf5f8f31fb48ca5b84b48941c3dd29e1870610d9562f5a4d5d0b6734fe174ca`；
- 执行请求：`D0B03_FULL_BATCH_EXECUTION_REQUEST_V1.md`，SHA `72b0dba3ef10b13064b4b2834ef2f1126f3c2121c8337def91885f77090c091a`；
- init 草案：`D0B03_RUNTIME_POLICY_INIT_V1.json`，SHA `d5c4f91ea04e72b7dfcebee2fa3cd78b735b9b571ab75bd39373cb7832e90226`；
- 等长边界测试：`test_d0b03_real_length_boundary_v1.py`，SHA `66bcbb656c2cd3d3384a4fef43947c4d16fd81a69b895604df5b791c58d134a1`；
- 测试结果：`D0B03_REAL_LENGTH_BOUNDARY_RESULT_V1.json`，SHA `fd4a373abfe12aad83f5d648a8c32ecfe357472e7cc31fd03a58285b81b6062a`；
- 准备报告：`D0B03_LOCAL_PREPARATION_REPORT_V1.md`，SHA `948fd701b22cc9d878b49c10144ead30a3ef6f1d69c1efaff346687106e5d637`。

固定依赖：gate v9 `79ec1f7b…71ae`、runner v3 `b8d0f995…8f68c`、driver v13 `630d26c4…fad9`、时钟 `88db68b6…7a03`、D0 ledger revision 8 `b894caf4…ad24`。

## 请重点核对

1. batch id、8 个父日志、latest ledger、worker/control/plan/manifest 的路径与 SHA 绑定是否一致；旧 runtime-v3 是否没有被复用。
2. 真实 `validate_plan` 是否确实得到 `00:17+08:00` cutoff；`3000 s` 单父日志本机上限是否足以推出最后一个实际启动者严格早于 `01:07` 返回、早于 `01:10` 三分钟。
3. 边界测试是否真的以与真实 batch 目录相同的 123 字符路径运行到真实 `run_batch` 的 worker SSH 创建点，而不是缩短目录；是否只替换最终 SSH `Popen`、没有联网。
4. 8 个父日志的四类真实本机证据路径是否分别为 227/228/232/230 字符、最大 `232 < 240`；计算是否采用 driver 的真实 attempt 目录命名。
5. 8/8 `worker_argv → worker_request(path,SHA) → extraction_argv` 是否一致，且 `CUDA_VISIBLE_DEVICES=` 恰好一次、值为空。
6. 请求与 init 是否绑定最终 SHA；真实 policy 与权威 ledger 是否未改，当前确实仍未初始化或授权 `d0b03`。
7. 门槛、顺序和失败停止规则是否与用户要求一致；是否存在会再次在 worker SSH 前触发 Windows 路径错误的 blocking 问题。

本次 PASS 只能允许用户决定是否初始化全锁条目；不能授权服务器、数据读取、提取、GPU、训练、K、A4 或 calib04。
