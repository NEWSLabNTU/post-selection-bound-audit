# Claude 有限差异与真实边界核对请求 v1

请做一次只读跨模型核对并给出 `PASS` 或 `BLOCK`（blocking/non-blocking 分列）。会话是否 fresh、审查者身份和模型家族须如实记录。不要连接服务器、不要读取真实数据/mini/数组/T7 文件、不要修改 policy/账本/代码。

## 核对范围

1. `rcharv4tools04` 相对 tools03 是否真的只改 batch id 和 plan 绑定，script、8 文件、目标目录与门槛是否不变；
2. tools04 请求是否正确固定“不早于 23:00、23:20 前 PASS 才继续”；
3. `full_d0_batch02_runtime_v3` 是否确实绑定 batch_sources_v3、worker/driver v13、当前时钟和 ledger rev8；
4. 真实 driver 的 cutoff 是否为 23:37，3,000 秒上限是否足以推出最后一个实际启动者严格早于 00:27、早于 00:30 三分钟；
5. 请求是否诚实描述 1,800 秒高负载等待、FAILED_PRESERVED/no-data 路径、8 个不保证完成、无重试和逐动作批准；
6. 重跑正式 v4 本地测试，确认真实 gate v9/runner v3/real run_batch 到两个 SSH 创建边界，真实时钟通过，8/8 CUDA token 恰好一次且为空，且未连接服务器或改真实 policy/ledger；
7. 两份 init 草案是否与各自 request/plan/manifest/runner/driver/gate/ledger SHA 一致。

## 主要对象

- 总报告：`LOCAL_PREPARATION_REPORT_V1.md`；
- tools04 请求 / init：`RCHARV4TOOLS04_UPLOAD_EXECUTION_REQUEST_V1.md` / `RCHARV4TOOLS04_POLICY_INIT_DRAFT_V1.json`；
- 首批请求 / init：`FIRST_8_D0_FULL_BATCH_EXECUTION_REQUEST_V3.md` / `FIRST_8_D0_RUNTIME_POLICY_INIT_V3.json`；
- 正式测试：`test_tools04_and_first8_ssh_boundaries_v4.py`；
- PASS 结果：`RCHARV4TOOLS04_POLICY_TO_SSH_BOUNDARY_RESULT_V4.json`、`FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V8.json`；
- tools04 batch：`SCALEOUT_BATCHES_20261031/rcharv4tools04/`；
- runtime batch：`SCALEOUT_BATCHES_20261031/full_d0_batch02_runtime_v3/`。

明确边界：这只是本地准备核对，不授权初始化真实 policy、服务器动作、提取、GPU 或训练。
