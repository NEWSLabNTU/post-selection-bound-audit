# d0b04 第二批 12 个 D0 本地准备：Claude 有限核对请求 v1

请做只读、有限范围的跨模型核对，结论只写 `PASS` 或 `BLOCK`，并分别列出 blocking 与 non-blocking。不要连接服务器，不要修改文件，不要打开数值数组，不要读取 T7 的 `terminal.json`、`ps` 或其目录。

## 背景与边界

首批 d0b03 已工程 PASS；本包从最新 D0 ledger revision 24 的 `NOT_STARTED` 中准备第二批 d0b04。目标为四城各 3 个、共 12 个 D0，并将此前锁定的 calib04 `2021.09.13.13.20.43_veh-45` 作为 Pittsburgh 父日志并入；历史首个 D0 `2021.05.14.00.01.18_veh-30` 继续排除。

本包只做本地准备和 SSH 创建边界测试。真实 policy 未修改；`scaleout_batch_d0b04` 尚未初始化。calib04 只有在未来批准中得到用户明确同意后才能随本批解锁；旧 `scaleout_batch_calib04` 条目必须保持上锁且不用。

## 固定审查对象

- spec：`D0B04_RUNTIME_BATCH_SPEC_V1.json`，SHA `ab78e107f88581372dd25569e212e41999159e2589f14ea14833f8bb5403408c`；
- plan：`../SCALEOUT_BATCHES_20261031/d0b04/bundle/plan.json`，SHA `65fc3471858b77a89adf15f2666a72c8b29e2569b193d7f422d150107b65edd7`；
- control script：`../SCALEOUT_BATCHES_20261031/d0b04/control_upload.sh`，SHA `1ea0d353147e67b17a8b8437c8b1b28b82be2daf622d15f9815ec7c279b417b4`；
- manifest：`../SCALEOUT_BATCHES_20261031/d0b04/control_upload_manifest.json`，SHA `5f8f331cf80d1a13678c015d66cbb6f88763a35a17d830164ce6f378bd60337e`；
- upload list：`../SCALEOUT_BATCHES_20261031/d0b04/bundle/upload_list.json`，SHA `44966f4855dbfe0d317de6caa585e12cf6921a40313d0d8638784c5daedce739`；
- 执行请求：`D0B04_FULL_BATCH_EXECUTION_REQUEST_V1.md`，SHA `0f10594b790a3f2ead483ca61b3257b4734a3c7e10ec9b005a8a318aed5d49b0`；
- init 草案：`D0B04_RUNTIME_POLICY_INIT_V1.json`，SHA `ed3074b66c4307377f548644ad97ebbded53e8abb22d91182422012477f5b474`；
- 等长边界测试：`test_d0b04_real_length_boundary_v1.py`，SHA `6f4c80877f7dadf1239a6ca549255ba95988828e7c55da6d7f99c774c010d99e`；
- 测试结果：`D0B04_REAL_LENGTH_BOUNDARY_RESULT_V1.json`，SHA `bcc7a9056f19e2824306ae0530a71ceefc4ee2af62449d1f201237b120454833`；
- 准备报告：`D0B04_LOCAL_PREPARATION_REPORT_V1.md`，SHA `5960dbf3a911c4592a3a284da94c43b91c6c0c5d681bc385a0eec42c7b386051`。

固定依赖：gate v9 `79ec1f7b…71ae`、runner v3 `b8d0f995…8f68c`、driver v13 `630d26c4…fad9`、时钟 `88db68b6…7a03`、D0 ledger revision 24 `0b90bf0d…aed2`、batch_sources_v3 `e0a8c6af…61fd`。

## 请重点核对

1. 12 个父日志是否全部是 revision 24 的 D0/`NOT_STARTED`，是否四城各 3 个，calib04 是否计为 Pittsburgh，历史首个 D0 是否被排除。
2. batch id、plan、36 个控制文件、worker/control request 和 manifest 的路径、内容 SHA、固定工具绑定是否一致；control script 是否为 `244,766 B <= 262,144 B`。
3. 预计物理读与耗时的逐父日志表、合计 `13,638,126,155 B` 和 `2,041 s` 是否按报告所述规划式计算；是否明确标为非上界。
4. 真实 `validate_plan` 是否得到 `12:07+08:00` cutoff；`3000 s` 单父日志本机上限是否足以推出最后一个实际启动者严格早于 `12:57` 返回、早于 `13:00` 三分钟；固定时钟是否覆盖整批。
5. 边界测试是否用与真实 batch 目录等长的 123 字符目录，经过真实 gate v9、runner v3、driver v13、`run_batch` 到 worker SSH 创建点；是否只替换最终 `Popen`、没有联网。
6. 12 个父日志的四类本机证据路径是否为 227/228/232/230 字符，最大 `232 < 240`；12/12 `worker_argv → worker_request(path,SHA) → extraction_argv` 是否一致，`CUDA_VISIBLE_DEVICES=` 是否恰好一次且值为空。
7. init 草案是否绑定最终 plan/request/manifest/runner/driver/gate SHA；真实 policy 和权威 ledger是否未改，旧 calib04 条目是否仍全锁。
8. 请求是否把 calib04 的未来明确用户同意设为启动前提，且旧 calib04 条目不用；等待、cutoff、`FAILED_PRESERVED`、未启动与失败停止规则是否与现有工具链一致。

本次 PASS 只能允许用户决定是否初始化完全上锁的 d0b04 条目；不能授权服务器连接、控制上传、数据读取、提取、GPU、训练、K、A4 或其他父日志。
