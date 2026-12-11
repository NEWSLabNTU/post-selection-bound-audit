# CL v0.75 阶段 C：预检、四闸干跑与启动记录（中途记录；最终报告为 `SERIAL_RUN_REPORT_v4.md`）

缩写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`。时间一律为服务器时间（CST，UTC+08:00）。

## 1. 当前状态

**驱动已启动，且 SSH 已断开。**

| 项 | 值 |
|---|---|
| 启动时刻 | 14:58:19 |
| 进程 | PID 2528170；PPID **1**；SID = PGID = 2528170（自成会话）；start_ticks 664799646 |
| 命令行 | `…/unitraj_cu128/bin/python -B -I P/code/task_CL75_h5_serial_v4/serial_driver.py run P/runtime/task_CL75_h5_serial/serial_config_v4.json 0fb017ff… train-s02-batch-0009 train-s02-batch-0001` |
| 驱动日志 | `driver-run-train-s02-batch-0009-1793170699399727385.{stdout,stderr}.log`，在控制目录 |
| 首行 | `driver_start`：版本 `cl75-serial-v4`，run_tag `run-1793170699599229445`，`driver_ppid_at_start` 1；stderr 0 B |

**只读轮询**：`stage_c\poll_c.py`，间隔 1,800 s，每次一个只读 SSH，结果写入 `stage_c\evidence\polls\`。

## 2. 一次 SSH（14:49:06.718 → 14:58:24.441，退出码 0，stderr 0 B）

| 项 | 值 |
|---|---|
| 远端脚本 `stage_c\remote_stage_c.py` | `4cebace281e84b35182b70fb6e559d810be1b4f312476de8811624ae625e12bf` |
| 本地启动器 `stage_c\run_stage_c.py` | `c3a3254cbf566703646e817b1ea274da9e13b85af2eae7bf343da73dfc6e62cf` |
| 授权行 | `run_stage_c.py "批准 CL v0.75 阶段 C"` |
| stdin SHA | `e2a26d37c0d36bbffd2293034e5ca903cb245a8d5cc7150dc7ad4caaab5b5e58` |
| 解释器 | `python -B -I -`：不写字节码，但需要 site-packages，因为部署的 `v4_rules` 依赖 numpy |
| 本机时钟（仅作对照） | 06:53:02Z → 07:02:20Z |

**SSH 前的本地验证**：
- `test_decide_c.py`：PASS。基准观测通过；17 个判据各有一个变体，每个只让对应判据失败；另含"只有 B 失败"与"A、B 都失败"两例。
- `rehearse_stage_c_wsl.py`：PASS。
  - 关闭启动时，整个观测阶段在 WSL 中运行完毕，exit 3；树、隔离账本文件不变，没有生成 `-wal`/`-shm`；账本请求只有 `status`。
  - 启动路径用真实驱动的 `launch`，驱动在自己的 `start_problems` 处拒绝，写出 `START_REFUSED`。

## 3. 预检判据（预先写定；22 项全部成立后才启动）

| 判据 | 结果 |
|---|---|
| `nvidia-smi` 第一步执行，rc 0 | 成立 |
| 服务器配置 SHA = `0fb017ff…`；`load_config` 通过；`code_sha256` = v4 manifest（11 个文件）；`resume.start` = 第 9 批 | 成立 |
| 代码目录恰好 15 个文件，0444，SHA 与 manifest `2afe0f9f…` 相同 | 成立 |
| 控制目录 = B-3 结束时的状态（配置 + 12 个验收文件 + 4 个目录）；ACCEPTANCE 记录 = `e85e1ae1…` | 成立 |
| RPC `status` 正常；非终态只有旧 HELD `973eb53b…`；第 8 批为 CLOSED_RESIDUAL | 成立 |
| 驱动自己的 `start_problems` 为空 | 成立（427.6 s；内容是第 6、7 批 COMMITTED 与产物清单核对，第 8 批 ACCEPTANCE 逐字段对产物与账本核对，以及其后各批无产物、无回执） |
| 其后 18 批的 commit token 全部 ok | 成立 |
| 第 9–20 批、dev、第 2–5 批、第 1 批共 18 个产物目录都不存在 | 成立 |
| 隔离账本：无进程引用；全部以 `immutable=1` 打开；读取前后文件不变 | 成立 |
| 隔离账本新读值 ≤ 配置值 | 成立：40,333,881,345 ≤ 42,422,243,329 |
| 配置中 152 个绑定文件全部存在且 SHA 相同 | 成立（54.2 s） |
| 解释器存在且可执行 | 成立 |
| dev 2,915 个场景全部存在且 SHA 相同 | 成立（68.3 s） |
| user manager = `running`（loginctl：State active，Linger no，会话 1,813 个） | 成立 |
| 四闸干跑 A（驱动在第 9 批的算法）通过 | 成立 |
| 四闸干跑 B（未来义务含第 9 批，即第 9–20 批 + dev + 第 2–5 批 + 第 1 批）通过 | 成立 |

## 4. 四闸干跑：四个量读数

计算用部署的 `shared_budget.evaluate`。

**输入**：

| 输入 | 值 |
|---|---|
| free（statvfs `f_bavail × f_frsize`） | 8,002,355,728,384 |
| 在途 | 生产 RPC 1,073,741,824（即旧 HELD）+ 外部 42,422,243,329 = 43,495,985,153 |
| 外部在途口径 | 取配置值与 `immutable=1` 新读值 40,333,881,345 中的较大者（§8.4） |
| next（第 9 批预占 R9） | 30,887,813,120 |
| 第 9 批之后的未来义务（第 10–20 批 + dev + 第 2–5 批 + 第 1 批） | 511,045,971,968 |

**读数**：

| 量 | A（驱动口径：future = 第 9 批之后） | B（future 含第 9 批） | 界限 |
|---|---:|---:|---|
| 实时：free − 在途 − next | 7,927,971,930,111 | 7,927,971,930,111 | ≥ 4,000,000,000,000 |
| 完成：free − 在途 − future | 7,447,813,771,263 | 7,416,925,958,143 | ≥ 4,000,000,000,000 |
| 阶段上限：committed + reserved + fixed + future | 635,605,561,344 | 666,493,374,464 | ≤ 1,100,000,000,000 |
| 阶段上限：committed + reserved + fixed + next | 155,447,402,496 | 155,447,402,496 | ≤ 1,100,000,000,000 |

A、B 两种口径都通过。
