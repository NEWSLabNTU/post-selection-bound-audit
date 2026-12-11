# CL v0.72 启动记录（中途记录，最终报告为驱动停止后的 `SERIAL_RUN_REPORT.md`）

> 后续：驱动已于服务器时间 10-27 18:11:14 在第 8 批停止（FAILED_HELD_CLOSED），见 `SERIAL_RUN_REPORT.md`。下文是启动时的记录，未改。

## 当前状态

- **驱动已启动**：PPID=1、自成会话，SSH 已断开。
- **启动时间**：本机 UTC 2026-10-27 16:47:57。
- **驱动进程**：PID 2114188，start_ticks 659673309，PGID = SID = 2114188。
- **命令行**：`serial_driver.py run <控制目录>/serial_config_v0_72.json 22602f06… train-s02-batch-0007 train-s02-batch-0001`。
- **启动后已观测到的进展**（驱动日志前 4 行）：
  - `driver_start`：配置 SHA `22602f06…`，版本 `cl63-serial-v3`；
  - 第 7 批 `batch_start`，未来义务 571,199,918,080 B；
  - WRITE 外壳 `h5-train-s02-batch-0007-e6873295` 启动；
  - worker 在命名空间内启动（Landlock ABI 4）。
- **驱动 stderr**：0 B。
- **loginctl**（启动前后相同）：State=active，Linger=no，user manager 为 running，会话数 1,800。
- **后台只读轮询**：每 30 分钟一次（`evidence\polls\`），每完成一批报一行。

缩写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。

## 1. 代码（本地换绑与改动；全部测试 PASS，输出在 `evidence\local_tests\`）

| 文件 | SHA | 说明 |
|---|---|---|
| `verify_full_h5.py` v2.1 | `ba6e0e534e725d27522192bbdbad8fc9de64be9e13683fdc780361053fa6f89b` | 由 v2（`cb95728f…`）改来，见下文 |
| `supervisor.py` v2 | `4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f` | 来自 stage1r2，未改 |
| `serial_driver.py` v3 | `7103ddedb8662671fbd0c91b2ba1be713941506af6e392f0cf157392672271f4` | 见下文 |
| `dev_filter_confirm.py` | `c2751410…` | 未改 |
| d_parent / run_full / base_dataset_provenance / shared_budget / ledger_client | 阶段 0 原值 | 未改 |

**verify v2.1 相对 v2 的改动：**
- 插入 6 行，改 `VERSION` 一行；原第 224–230 行逐字保留，只是缩进进了 `else:` 分支。
- `compare=false` 时只跳过样本比较，并把 `section_1_1` 和 `sample_comparison` 记为 NOT_APPLICABLE；其余检查照常执行。

**驱动 v3 的改动：**
- 无样本批次的范围检查，要求 verification 中明确写有 NOT_APPLICABLE；
- 每批回执和进度行新增：`worker_rusage` / `ru_maxrss`、int 形式条数与清单、H5 字节、WRITE/VERIFY 外壳墙钟、verification 版本。

**v2.1 测试（`test_verify_v2_1`）：**
- **逐行比对**：忽略缩进时，v2 的 274 行全部保留。
- **`compare=true` 回归**：4 种情形下 v2 与 v2.1 的输出除 `version` 外逐字段相同。情形包括：带留存比较的 PASS、串行驱动路径的 PASS、样本记录不等、签名失败。
- **`compare=false`**：
  - 样本在全量中无对应时判 PASS，§1.1 记为 NOT_APPLICABLE；同一输入下 v2 判 FAIL（`no_counterpart`=9）；
  - 签名不符、其他键 dtype 改变、出现重复 pair 时，仍判 FAIL。

**驱动测试**：CL63/v0.66 的全部用例重跑通过，另增两项：
- 20 批全序列：每批回执和进度行都带有上述 v2 字段；
- dev 的 verification 没有明确写 NOT_APPLICABLE 时，退出证明失败 → hold → CLOSED_RESIDUAL。

**r2 回归**：`test_supervisor_v2` 重跑 PASS。

**配置模板**：`SERIAL_CONFIG_TEMPLATE_v0_72.json`（`91ba75d2…`）。相对 v0.66 模板只改了目录（改为 `task_CL72_h5_serial`）和 `code_sha256`。

## 2. 只读预检（一次 SSH；本机 UTC 16:43:13–16:45:46，退出码 0，stderr 0 B）

| 项 | 结果 |
|---|---|
| nvidia-smi（第一行） | returncode 0 |
| 生产账本（只读 RPC `status`） | 20 批的 recording 与索引 token 全部 COMMITTED；第 1 批 `3d00322a…` 的 task_id、stage、output_root 与记录一致；非终态记录只有旧 HELD `973eb53b…`；CL62 `809f58f1…` 为 CLOSED_RESIDUAL；r2 `c8f9bda2…` 为 COMMITTED |
| 18 个样本 `file_list.pkl` | 全部存在，SHA 已取得并填入配置 |
| 其余 126 个有预期 SHA 的绑定文件 | 全部一致，读取前后 stat 稳定 |
| dev 允许名单 | 2,915 个文件都存在，SHA 一致 |
| 必须不存在的 22 个路径 | 都不存在 |
| 新鲜 free | 8,051,711,963,136 B |
| 四闸干跑（第 7 批，外部在途取配置值） | 实时 7,975,123,156,991 B；完成 7,437,016,059,903 B；autobot_h5：已提交 70,072,086,528 + 已预占 1,073,741,824 + 固定 4,294,967,296 + 未来 571,199,918,080 ≤ 上限 1.1 TB，加上本批 33,092,820,992 后同样通过 |

**由我替你作出的两项决定**（依据见 `evidence\preflight\DECISIONS.json`）：
1. **隔离账本在途量保留配置值 42,422,243,329 B。**
   - `immutable=1` 读到 40,333,881,345 B。差额完全来自 WAL：16 个账本的内容只在 WAL 里，2 个账本的主文件停留在写入 WAL 之前的状态；按 v0.60 逐账本核算，结果逐字节吻合。
   - 没有新增账本，没有进程引用它们，读取前后文件也没有变化。
   - 全部账本文件和 WAL 的最后修改时间都在 10/25，早于 v0.60 那次读取。
   - 配置值更大，更保守；两种口径下四闸都通过。
2. **解释器“缺失”判为误报。** 该路径存在，是 conda 环境中的符号链接；阶段 1 和 r2 用的是同一路径。

## 3. 部署与启动（一次 SSH；本机 UTC 16:47:49–16:47:57，退出码 0，stderr 0 B）

- **代码目录**：`P/code/task_CL72_h5_serial/`，9 个代码文件加 `inputs/` 下 3 个派生文件。每个文件写入前后都核了 SHA，权限 0444。
- **控制目录**：`P/runtime/task_CL72_h5_serial/`，配置文件为 `serial_config_v0_72.json`（`22602f06…`）。
- **启动方式**：驱动自带的 `launch` 子命令：`start_new_session=True`，stdin 为 `/dev/null`，日志 `driver-train-s02-batch-0007-1793119436038957522.{stdout,stderr}.log` 在控制目录。
- **服务器写入范围**：只有上述两个目录。驱动运行后还会写各批产物目录和账本记录。
