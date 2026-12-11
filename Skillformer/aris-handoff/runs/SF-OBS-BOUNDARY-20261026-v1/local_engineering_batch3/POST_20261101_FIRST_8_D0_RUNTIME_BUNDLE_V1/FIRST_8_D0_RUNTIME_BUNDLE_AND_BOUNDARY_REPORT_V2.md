# 首批 8 个 D0 今晚监看 bundle：本地生成与 SSH 边界报告 v2

状态：`LOCAL_PREPARED / BOUNDARY_TEST_PASS / UNAPPROVED / NOT_INITIALIZED / DO_NOT_EXECUTE`。

本报告只覆盖本地控制文件和合成边界测试。没有连接服务器、读取真实数据或 mini、读取 T7 的
`terminal.json`／`ps`／目录、运行 GPU、初始化真实批次 policy 条目或修改真实 D0 账本。

## 1. 版本保留和新 bundle

原先按次日 08:55 生成的 `full_d0_batch01_runtime_v1` 原样保留：

- plan `eab6f7a4b77993f49b7ef46cec7e4d688d3d000ea3979dda3b19efe2c67e7e57`；
- upload manifest `339249c9ad0ee55314b5f17190ed7ec7ebd7cbd0151ffc7c9a0d8ce1e1eea4f9`；
- control-upload script `10a5f7d6c6ddf99d3181f63e5cd7c536385742f731c33cf6b0e46ba40a5c224f`。

按用户更正另建 `full_d0_batch01_runtime_v2`：

- spec `FIRST_8_D0_RUNTIME_BATCH_SPEC_V2.json` SHA-256
  `722cf927caddefa8aa26e5846730aeceb46b748340d12db2b467d740c584113e`；
- plan `bundle/plan.json` SHA-256
  `5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd`；
- upload manifest SHA-256
  `4a4d1353558c7aad9a2ae08f84fabab253bf8bc643ce27cb1a3ca0fd7fe284a6`，固定 24 个控制文件；
- control-upload script SHA-256
  `218ea8c9beebb991b3bc00efa737736df9bec8ae8b0a563b517334bcfbcb75c4`；
- 执行请求 v2 SHA-256
  `bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2`；
- 待初始化 JSON SHA-256
  `c02f5a9612c5e57b428fba40f69e22adfce63a153fbcc2ed1c6a9eec86f3e4dd`。

真实 policy SHA-256 在测试前后均为
`f06bfcd671a2048504b08564871655938a6aa22814ee003dbd0a6528a2bed307`，其中不存在
`scaleout_batch_full_d0_batch01_runtime_v2` 条目。D0 ledger revision 8 SHA-256 在测试前后均为
`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`；8 个计划父日志均仍为
`NOT_STARTED`。

## 2. 时间与容量核对

plan 的固定值为：

- `mainline_time_clock_basis=local`；
- `true_next_mainline_action_utc=2026-11-01T22:25:00+08:00`；
- `true_start_deadline_utc=2026-11-01T22:25:00+08:00`；
- 固定时钟记录 SHA-256
  `88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03`。

真实 driver v12（内部固定 v11）算得：

```text
min(22:25, 22:25 - 2880 s) - 300 s = 21:32:00+08:00
```

本机单个 worker SSH 上限是 `1800 + 1080 + 120 = 3000 s`。因此最后一个实际启动的父日志
只要严格在 21:32 前启动，最晚返回点严格早于 22:22，早于 22:25。这个证明只覆盖最后一个
**实际启动**者；cutoff 时尚未启动的父日志继续为 `NOT_STARTED`，不虚称 8 个一定完成。

预计物理读合计 `5,808,724,062 B`。用户固定的今晚规划口径为：

```text
1,142 s 提取 + 8 × 60 s 冷却 + 8 × 30 s 门禁双样本最小间隔
= 1,862 s = 31 min 02 s
```

它是规划值而非硬上界。批准后只允许在 21:05–21:20 之间启动；21:20 前没有有效批准时，
本 bundle 失效且不得自行改时间。禁入窗口为 20:55–21:05 和 22:25–22:35。

## 3. 真实链路本地边界测试

测试入口 `test_real_first8_bundle_to_worker_ssh_boundary_v4.py` SHA-256
`e77f7bc25ce25bcf58cae261e4a90d0c4e4ea3381922ce5e4b33a54c05a9cb94`，使用 Windows Python
3.9 的 `-I -B` 运行，退出码 0。结果文件
`FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V4.json` SHA-256
`d53ff8a97f0f915f3e5477937473b52cfc45c9e88dc1f6c74a0800eda32d5a40`，状态 PASS。

测试做了两条相互分开的核对：

1. 未改字节的真实 v2 plan 经真实 gate v9 的 policy 副本、真实 driver v12
   `validate_plan`；固定时钟记录被真实 validator 接受，实际 cutoff 恰为
   `2026-11-01T21:32:00+08:00`。
2. 为保护权威账本，复制完整 bundle 和 ledger，仅改测试 plan 的 ledger path/SHA 使它指向副本；
   真实 gate v9、runner v2、driver v12 一路运行到首个 worker SSH `Popen`，只在该边界替换
   `Popen`，捕获到 `C:\Windows\System32\OpenSSH\ssh.exe` 且 `shell=False`，没有创建 SSH 进程。

逐父日志链路核对了：driver 构造的 `worker_argv` 中固定 worker-request path 后紧跟固定 SHA；
本地对应 `worker_request.json` 的 SHA 与之相同；其 `extraction_argv` 中
`CUDA_VISIBLE_DEVICES=` 恰好出现一次、值为空。8/8 均通过。测试结束后 policy 副本重新全锁；
真实 policy、真实 plan 和权威账本均未变化。

历史 v1/v2/v3 测试文件和证据均保留；其中旧 08:55 bundle 的 attempt 3 结果 PASS，但不能代替
本次 v2 bundle 的 attempt 4 核对。

## 4. clean cutoff 与未解锁边界

driver 在 cutoff 前没启动到的父日志不会做 `NOT_STARTED → RUNNING` 转换；已工程接受的记录
保留。driver summary 为 `STOPPED_AT_START_CUTOFF`，入口返回非零，不等于父日志失败，也不能
登记整批 PASS。当前 gate 没有 PARTIAL 枚举，所以请求将这种情况记作
`EVIDENCE_PENDING_INTERPRETATION`，等待用户基于证据决定，禁止自动改成 PASS 或 FAILED。

本地 PASS 不授权任何服务器动作。必须先由 Claude 核对本包并 PASS，之后才可另行初始化完全
上锁的真实条目；仍须用户在有效窗口内逐字批准，才可能依序运行 control-upload、验收、
batch-extract。任何失败、断线、超时、状态不明或门槛不符都停止、不重试、不清理、不放宽。
