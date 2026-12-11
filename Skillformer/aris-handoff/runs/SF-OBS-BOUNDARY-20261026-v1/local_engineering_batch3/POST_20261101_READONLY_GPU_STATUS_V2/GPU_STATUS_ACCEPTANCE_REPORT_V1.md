# 通用只读 GPU 状态 attempt 1 工程验收报告

结论：`ENGINEERING PASS / GPU NOT IDLE BY REGISTERED MEMORY THRESHOLD / POLICY RELOCKED / OCCUPANCY HELD`。

本结论只覆盖一个时刻的只读聚合状态查询，不是科学结论，不授权 GPU 作业、训练或其他
服务器动作。

## 1. 固定绑定与证据

- request / runner / script / review 161 SHA 分别为：
  `55d6d2d362c20c1e1552d8e3add8237246ef5b668d4d4475039f9a7a52e47881`、
  `31b9d0fc52994fac2dc808a67a4f015c661ce5452375044266a64b87eb57ac13`、
  `61cb6f5dcd485e0ad8c71ee8b609dbaf876203a6fdce73a56b113e092452326c`、
  `fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a`。
- approval JSON SHA：
  `5feb1de70396a8630ba3ddcd4ca7858ffa1a2e259c5e071d4032bfce5bef99d4`。
- `SUMMARY.json` SHA：
  `73fda4d863a9453f4e34992984f87bd7c02f1956dd268b63ea8476a4f37f5333`。
- stdout / stderr SHA：
  `937252fbe132da97c4685ffa7e976359955db3c0da719848f2af1c4f56508c02` / 
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- runner 与远端命令退出码均为 `0`；stderr 为 `0 B`。

## 2. 四项预检

| 门槛 | 实际值 | 判定 |
|---|---:|---|
| load1 ≤ 24.0 | 14.71 | PASS |
| MemAvailable ≥ 8,388,608 KiB | 33,047,900 KiB | PASS |
| I/O PSI some avg60 ≤ 10.0 | 1.95 | PASS |
| I/O PSI full avg60 ≤ 5.0 | 1.90 | PASS |

四项均通过，随后才运行固定的聚合 `nvidia-smi --query-gpu`。

## 3. stdout 完整内容

```text
PREFLIGHT load1=14.71 mem_available_kib=33047900 io_some_avg60=1.95 io_full_avg60=1.90
GPU_STATUS_FIELDS index,name,memory.total_MiB,memory.used_MiB,memory.free_MiB,utilization.gpu_pct,utilization.memory_pct,temperature.gpu_C,power.draw_W
0, NVIDIA GeForce RTX 5090, 32607, 23295, 8816, 96, 71, 70, 500.61
```

快照含义：GPU 0 为 RTX 5090；总显存 `32,607 MiB`，已用 `23,295 MiB`，空闲
`8,816 MiB`；GPU/显存利用率 `96%/71%`，温度 `70°C`，功耗 `500.61 W`。

已登记的启动规则要求显存占用低于 `1,024 MiB`，并且没有其他计算进程。此工具按合同
没有读取任何进程明细，因此后一条件未知；但 `23,295 MiB > 1,024 MiB` 已足以判定本快照
**不满足可启动条件**。这不推断占用者身份，也不证明未来仍会繁忙。

## 4. 请求第 4 节逐项验收

- summary schema：`skillformer_readonly_gpu_status_summary_v2`：PASS。
- summary status：`GPU_STATUS_READ_PASS`：PASS。
- stderr 完全为空：PASS。
- stdout 恰含一行预检、字段标题和一行 GPU 汇总：PASS。
- occupancy window 为 `rcharv4tools02-upload-hold`，hold=true、released=false：PASS。
- `server_write_performed=false`：PASS。
- `process_detail_query_performed=false`：PASS。
- `ssh_connections=1`、`retry_performed=false`、`cleanup_performed=false`：PASS。
- policy close 后三项开关全 false、`execution_forbidden=true`：PASS。

## 5. policy 与占用

- open audit SHA：
  `2b7fd483c71c65f8388ef4a813b6a462cab1fdd7f151f972ef54ee2a5d41499a`。
- close audit SHA：
  `ede914c5d7cb37c61562ba890a77b38d17abf72f92080349dcae9022e55c81f5`。
- close 后 policy SHA：
  `c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`。
- attempts 已消费为 `1`；没有重试权限。

reviewed gate v2 只有 init/open/close 模式，没有 record-result 模式；因此没有手工改写 policy，
其 `result_status` 保持 `EVIDENCE_PENDING_INTERPRETATION`。工程 PASS 记录在本报告、tracker
和 MANIFEST 中，policy 仍完全上锁。

按用户要求，本次验收后不释放 `rcharv4tools02-upload-hold`，等待用户明确决定。
