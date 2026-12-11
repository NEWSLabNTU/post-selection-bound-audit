# CL v0.98 WK 本地开发：交付报告（A：T8 读回，B：workers 短测）

依据：`PROMPT_CL_v0_98_WK_local_v1.md`（54da938b…）、`RULINGS_2026-11-03_0901_WK_impl.md`（f14209a9…），两份文件的 SHA 开工前核过，一致。范围只限本地：没有连接服务器，没有改 rev9 入口字节，没有新增诊断分支。A、B 都没有批准，各自的执行申请另附。

## 1. 交付内容（目录 `cl98_server_test_d0_tools\tpack_wk\`）

| 部分 | 文件 |
|---|---|
| A 工具 | `run_rb.py`（启动 runner）、`remote_rb_start.py`（启动 SSH）、`job_rb.py`（作业）、`run_rb_status.py`（状态读取）、`make_rb_inputs.py` → `RB_INPUTS.json`；读回步骤是 `tpack_t8r2\t8_readback.py` 原字节 |
| B 工具 | `run_wk.py`、`remote_wk_start.py`、`job_wk.py`、`wk_cpu.py`（B2a 消费者和 B2b 顺序比对）、`run_wk_status.py`、`make_wk_window.py` → `wk_window_indices.json` |
| 共用 | `set_stdin_sha.py`、`make_final_sha.py`；状态读取的远端脚本沿用 `tpack_t7r1\remote_t7_status.py` 原字节 |
| 申请 | `RB_EXECUTION_REQUEST_DRAFT.md`（A）、`WK_EXECUTION_REQUEST_DRAFT.md`（B），各含两条批准行 |
| 清单 | `READ_WRITE_LIST_RB.md`、`READ_WRITE_LIST_WK.md`、`FINAL_SHA_WK.txt`（完整 SHA） |
| 差异 | `DIFF_WK_from_T7_T8.diff` |
| 测试 | `tests\`，结果在 `test_results\` |

## 2. stdin 与批准行

| 步骤 | 批准行 | stdin SHA-256 |
|---|---|---|
| A 启动 | `批准 CL v0.98：T8 读回作业启动` | `e9a83ca0425c18752541c7d4e0e919320531cd9adb56ce4abb591eaee5488ca7` |
| A 状态读取 | `批准 CL v0.98：T8 读回状态读取` | `fc28a03cf5f28a613250f39928d8042dd0daac5f16ed81d7dd1998a521a3bbf5` |
| B 启动 | `批准 CL v0.98：WK 等卡短测启动` | `a86da0794068a59d42c37629bff6ff00d65b3210e849865ae653ff4621c31340` |
| B 状态读取 | `批准 CL v0.98：WK 状态读取` | `5e8efd40741f24ce29a800acd940f48ee648dc34bf94e8d973d434d9766605af` |

## 3. 与 T7／T8 工具的差异（详见 diff）

- **`remote_wk_start.py`：** 由 T7 的启动脚本改了 6 处。名字、作业文件改为 `job_wk.py`，另加 T8 的空间下限检查。冻结文件多了 `wk_window_indices.json`，经原有的 static 机制写入。
- **`job_wk.py`：** 以 T7 作业为底。
  - 沿用：查卡、账本、配置规则、恢复、比对，与 T7 相同。
  - 配置规则只多 `load_num_workers`，并按段选用列表文件。
  - 新增：进程树 PSS／RSS 采样、`/proc/meminfo` 现读与 M、B1 的「剔档不停」、B2a、选档、跳过选中 0 档的 B2b 段、运行阶段时限。
  - 计时和 `ledger_after` 取自 T8。
  - 区分他人进程与本运行的 worker：卡上本运行进程树以外的进程才算干扰。
- **`run_wk.py`：** 以 T7 的 runner 为底。
  - 运行表、步骤表、预占 768 MiB、`exp_name` 为 `cl98-wk`。
  - 绑定 rev9 的 12 个文件和两个比对文件的 SHA，与 T8 的做法相同。
  - 本机按规则重算窗口并比对。
- **`remote_rb_start.py`：** 用 T7 启动脚本的原有函数拼成：身份、账本读取、logind、部署、启动。去掉查卡、输入批和写域。新增两项检查：T8 作业已结束，T8 运行根的文件都在且大小相符。
- **`job_rb.py`：** 新写，只取 T7／T8 作业的辅助函数。做三件事：输入全量 SHA 复核，跑一次读回，读回后复核 T8 根不变。
- **`run_rb.py`：** 新写，形式同 `run_t8.py`；`t8_readback.py` 原字节部署。
- **两个状态 runner：** 由 `run_t8_status.py` 改名字、批准行和读取范围；远端脚本不变。
- **`wk_cpu.py`：** 新写；只调用入口自己的函数，见第 5 节。

## 4. 测试结果

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_remote_wk.py`：B 的真实启动、作业、状态脚本 + 替身入口／worker／nvidia-smi／账本；真实 /proc 读进程树 | WSL 私有 tmpfs | 133/133 |
| `test_remote_rb.py`：A 的真实启动、作业、状态脚本 + 替身读回 | WSL 私有 tmpfs | 47/47 |
| `test_run_wk.py`：四个 runner（桩 SSH）、数值与计划、配置规则 × 4 种选档对真实 rev9 配置检查、选档与 M 边界、进程树读数、A 的输入 | Windows | 217/217 |
| `test_wk_entry.py`：真实 rev9 入口（替身模型与 Lightning）写出的运行，由作业读数检查；真实 `tpack_compare`、`wk_cpu.py`、`t8_readback.py` | Windows | 7 通过，1 跳过 |

跳过的一项：Windows 上 2 个 worker 的消费者。spawn 启动的 worker 反序列化数据集时，会正常导入 `unitraj.datasets`，执行入口路由刻意不执行的 `__init__.py`。测试桩没有 `MTR_dataset`，于是报 `ModuleNotFoundError`，见 `test_results\wk_entry_windows.txt`。服务器（Linux、Python 3.10）默认用 fork，预计不会如此，但**workers > 0 的真实 DataLoader 路径本机一次也没有跑通**。

变异测试：见第 7 节。上表是补测之后的最终结果。WSL 两套和 `test_run_wk.py` 都是整套重跑。`test_wk_entry.py` 在 A 修正后整套跑过（7 通过、1 跳过），补反例后又重跑了改动的两个类（TheLeaves、TheWindowSegment）。

## 5. 实现中需要知道的事实

1. **真实入口测试查出 A 的一处错误，已改：**
   - **原写法：** `job_rb.py` 要求 checkpoint 的 `epoch` 为 1。
   - **问题：** Lightning 保存的这个字段从 0 计，一次完整 epoch 之后是 0。
   - **改法：** 改为入口自己的 `cl89_meta.epoch_completed == 1`、`at_epoch_boundary`、步数。
   - **影响：** 不改的话，好的 T8 checkpoint 会被判不合格。
2. **`binding_config_sha256` 含样本列表文件，不含 epoch 数**（`entry_checkpoint.py` 第 333 行）。
   - B1（窗口）与 B2b／B3（805 列表）的绑定不同；
   - 同档的 B2a 配置与 B2b／B3 相同；
   - 不同档之间也不同，跨档不可恢复，符合提示。
3. **launcher 在 Linux 上 exec 成入口**（`entry_launcher.py` 的 `start`），所以作业启动的 PID 就是训练进程，DataLoader worker 是它的子进程，进程树从它算起。
4. **B2a 消费者走的路径：**
   - 按 run_inner 的顺序调用入口函数，入口字节不改；
   - 再调用 Lightning 在 fit 时加 worker_init_fn 的同一个函数 `lightning_fabric.utilities.data._auto_add_worker_init_fn`（同 SHA 本地副本 `data_connector.py` 第 507 行）。这个私有名字只在副本里核过，服务器上没核。
   - 每个叶子都有一行，dict 和 list 也各有一行。对象数组按元素展开，浮点按 hex 记。
   - 认不出的类型、numpy 放不下的 dtype、非字符串键，一律报错，不跳过。
   - 本机测试用的 Lightning 替身不设 `PL_SEED_WORKERS`；真实的 `seed_everything(workers=True)` 会设。
5. **Windows 的 `perf_counter` 按进程计，** 入口与作业的时钟在本机对不上；Linux 上是同一个系统时钟，夹具测试里核对过。
6. **B 的窗口文件**由本机 numpy 2.0.2 按规则生成、绑定 SHA；runner 每次重算比对，服务器不重算。

## 6. 与提示不同或需要裁定的地方（两份申请里也写了）

1. **B1 受干扰只剔档不停**（按提示 B3），与 T7「受干扰即停整组」不同；B2b／B3 受干扰仍停。
2. **主机内存没有一个完整样本的档，我按不合格处理**（保守）。提示只列了「超过 M」。
3. **「运行阶段 14,400 s」我按从第一段开始、管整个运行阶段理解，** 每段的等待时限是剩余时间。若原意是每段各 14,400 s，请指出。
4. **CPU／磁盘负载不被识别为干扰；** 建议 A 不与 B 的运行阶段同时进行。
5. **旧读数提示内存风险：**
   - MemTotal 63,364,432 kB；
   - swap 曾满；
   - oomd 对 user@ 按 50 % 处理。

   作业不加保护，进程若被结束，按非正常退出或状态不明处理。

## 7. 变异测试

每个变异是在私有副本里放进一个缺陷，相关测试必须失败；未改动的对照副本必须通过。

| 一侧 | 范围 | 结果 | 文件 |
|---|---|---|---|
| Linux（`mutation_check_wk.py`） | B 的剔档、内存与 M、选档规则、B2a/B2b/B3、时限与查卡、启动检查；A 的输入核对、读回判定、启动检查 | **69/69 被捕获**，对照通过 | `mutation_wsl_final.json` |
| Windows（`mutation_local_wk.py`） | 精确比较、M 边界、B2a 比较、僵尸进程、配置规则、真实入口上的读数、CPU 消费者的叶子与路径、A 在真实读回上的判定 | **31/31 被捕获**，对照通过 | `mutation_local.json` 和 `mutation_local_floats.json` |

**补测的过程：**

- **Linux 第一轮** 66/69，见 `mutation_wsl_round1.json`。三个未捕获都是测试或变异本身太弱：
  - 干扰剔档的情景下，算不算那一档结果相同；
  - 比对返回非 0 时，退出码已足以捕获，缺「报差异但退出 0」的情景；
  - 窗口变异只去掉了末尾换行。

  补了测试、改强变异后，三项单独重跑都被捕获（`mutation_wsl_rerun3.json`），**再整轮重跑一次**，69/69。
- **Windows 第一轮的对照失败。** `make_rb_inputs.py` 用自己所在目录找 T8，私有副本找不到。改为从共用 runner 取项目根，输出文件字节不变。
- **Windows 第二轮** 有三个未捕获：持久 worker、dict 行、dtype。补了反例测试后，第三轮只剩「吞吐改用浮点」未捕获：原边界值在浮点下恰好也精确。补了浮点会判反的边界（15.6 对 14.04）后被捕获。

**本机测不到、因此没有列成变异的：**
- `rt.build_model` 不消耗 numpy 随机数，去掉它对摘要没有影响；
- 运行阶段时限在两段之间到期，与在一段之中到期，夹具里无法稳定区分；
- `wk-rest` 的父根改变，替身入口不会改父根。

## 8. 没有做的

没有 SSH，没有部署，没有清理；没有结果登记；正式训练、A、B 都没有批准。
