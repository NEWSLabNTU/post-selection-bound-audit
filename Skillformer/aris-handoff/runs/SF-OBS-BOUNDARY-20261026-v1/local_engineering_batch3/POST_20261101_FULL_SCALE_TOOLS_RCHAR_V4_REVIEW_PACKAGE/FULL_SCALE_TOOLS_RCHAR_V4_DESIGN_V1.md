# 全量工具与 rchar v4 接线设计 v1

状态：`LOCAL_REVIEW_CANDIDATE / NOT_UPLOADED / NOT_EXECUTABLE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`  
日期：2026-11-01

## 1. 决定与未改变项

用户已决定采用：

```text
rchar_limit = 4 * (shard_bytes + map_bytes)
              + 512 MiB
              + 12 MiB * pre_run_fixed_max_records
```

本轮只把该决定接入**新版**本地工具；旧版全部保留。物理读公式仍为
`shard_bytes + map_bytes + 2 GiB`，I/O PSI、load、内存、输出、地址空间、单任务时间、
单并发、无自动重试/清理等门槛均不变。calib04 继续锁定；只有本包跨模型复审 PASS、
新工具经单独批准上传并回读 SHA 后，它才可能进入后续全量计划。

## 2. 版本链

- `formal_rchar_formula_v4.py`：唯一公式实现和描述；
- `formal_scaleout_driver_v12.py`：从冻结 `grid_points` 先固定 `max_records`，再推导新上限；
- `formal_scaleout_remote_worker_v12.py`：核对新公式，并把 `--max-records` 传给 supervisor；
- `proc_io_supervisor_v10.py`：沿用 v9 的最终计量/清理逻辑，按新公式 fail-closed，写 v6 回执；
- `formal_parent_receipt_v4.py`：核对 max_records、新公式和 v6 回执，继续不打开数组；
- `formal_scaleout_batch_builder_v3.py`、`prepare_scaleout_batch_v2.py`：生成上述版本绑定的请求；
- `validate_full_batch_acceptance_v3.py`：在 v2 全部验收项上增加公式与 provenance 核对；
- `formal_full_batch_ledger_plan_v3.py`：保留 v2 的首个 D0 deferred 门禁并修复 `-I -B` 启动。

工程 receipt 继续以既有五个资源 limit 字段供 driver 比较；max_records 和公式版本由
receipt spec、supervisor 回执 SHA 和 receipt 顶层 `rchar_formula` 三处绑定，避免破坏现有
driver 结果格式。

## 3. `python -I -B`

所有新入口只把其解析后的固定 sibling 目录显式加入 `sys.path`，不读取环境
`PYTHONPATH`。测试覆盖 formula、driver、worker、supervisor、receipt、builder、preparer、
validator v3、plan v3、首个 D0 import 工具和首批 plan 生成器的 isolated startup。

旧 `validator v2`、`plan v2` 原样保留；正式新调用使用 v3。首个 D0 import v1 本身只用
标准库/显式路径，已在 `-I -B` 启动测试中通过。

## 4. 首个全量 D0 批次计划

`FIRST_FULL_D0_BATCH_LEDGER_PLAN_SPEC_V1.json` 已由当前 D0 ledger revision 8 生成，并经
plan v3 验证为 `PREPARED_LOCAL_ONLY_NOT_EXECUTABLE`：

- 8 个 D0，四城各 2 个；
- 中央物理读规划值：5,808,724,062 B；
- rchar 规划值：9,763,185,905 B；
- 输出规划值：231,604,288 B；
- 峰值 RSS 规划值：1,400,000 KiB；
- 规划墙钟：1,142 s（约 19.0 分钟）；
- 每父日志 gate+parent 的固定最坏上限合计：23,040 s（6.4 小时）。

物理读中央值使用六个已存工程点的 `read/(shard+map)` 中位数；这不是冷盘保证，也不
使用“每页至少读一次”假设。rchar 规划值使用三个**未选定**七点模型逐父日志预测的
最大值；这只是计划约定，真正安全边界仍是新硬上限。墙钟是固定 90 s 门禁/冷却加
简单 active-time 规则，不是实测批次时长。

历史首个 D0 `2021.05.14.00.01.18_veh-30` 明确 deferred，原因仍是 receipt import 未完成；
calib04 `2021.09.13.13.20.43_veh-45` 也明确 deferred。其余未进入首批的 NOT_STARTED
父日志逐条 deferred；实际下一批仍需从当时权威 ledger head 重新生成并单独批准。

## 5. GPU 只读请求

calib08 另有独立的 `CALIB08_GPU_STATUS_EXECUTION_REQUEST_V1.md`。它只查询 GPU 汇总，
不查询进程明细、不写服务器，且必须在 calib08 尚未释放的占用窗口内单独批准。
相关 runner/gate/script 一并送本轮复审；真实 policy 尚未初始化该条目。

## 6. 尚未解锁

本设计、测试和 plan 都不授权上传、服务器连接、真实数据、calib04、全量提取、A 提取、
GPU 查询、loader、K、A4、训练或科学结论。新工具上传必须另写确切路径/SHA 请求并由
用户单独批准；首批运行还需要新鲜时钟记录、运行时 bundle、用户列明 8 个父日志、
预计读盘量与耗时的批准，以及第一批全量的跨模型证据核对。
