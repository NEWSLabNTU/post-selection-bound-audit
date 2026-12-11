# CL v0.98 WK r2：交付报告（B 的 meminfo 修复）

**依据：** 2026-11-04 的批准原文（`APPROVAL_NOTE_CL_v0_98_WK_r2_local.md`，3c5f31ce…）。

**范围：**
- 只在本地做，没有连接服务器，rev9 入口字节没改。
- 三项裁定、选档口径和其余规则都没有变。
- cl99_formal 只做了核对，没有改动。

**交付后停止，新的启动另批。**

## 1. 交付内容（目录 `cl98_server_test_d0_tools\tpack_wk_r2\`）

| 文件 | 说明 |
|---|---|
| `job_wk.py` | `meminfo()` 改用新函数 `read_to_end`：读到文件末尾或上限加 1 字节，不信任 `lstat` 报告的大小；路径检查不变 |
| `run_wk.py` | 新部署目录 `P/code/task_CL98_wk_r2`、新写域 `P/runtime/task_CL98_wk_r2`、新批准行；新绑定两项：批准原文、第一版 read_07 报告 |
| `run_wk_status.py` | 新批准行和新 stdin |
| 其余工具文件 | 与 `tpack_wk` 逐字节相同（`remote_wk_start.py`、`wk_cpu.py`、窗口文件、A 的全部文件） |
| `WK_r2_EXECUTION_REQUEST_DRAFT.md` | 执行申请，含两条批准行 |
| `DIFF_WK_to_WK_r2.diff` | 与第一版的全部差异 |
| `tests\test_proc_real.py` | 新测试：真实 /proc 核对 |
| `FINAL_SHA_WK_r2.txt` | 完整 SHA 清单 |

**两次 SSH 的批准行与 stdin：**

| 步骤 | 批准行 | stdin |
|---|---|---|
| 启动 | `批准 CL v0.98：WK r2 等卡短测启动` | `2e64e532b065e08f1dd8dc5c23a74d1e1a2594ad311f3b2ea3631bb77b3e8565` |
| 状态读取 | `批准 CL v0.98：WK r2 状态读取` | `2322e6f56fb8986b3f40a038752c4d87922b5e3d64f8742351b5730b9356126e` |

## 2. 真实 /proc 核对（WSL，`test_results\proc_real.json`）：36/36 通过

- **方法：** 在 WSL 的真实 procfs 上逐一调用。调用对象有三个：本进程、一个在自己会话里的子进程、子进程的子进程。函数从各自文件的源码里取出，原样执行，不另写一份。
- **第一版复现了问题：** 第一版的 `meminfo()` 在真实 `/proc/meminfo` 上报 `meminfo was not read whole`，与服务器 11-04 07:06 的终止原因相同。`lstat` 对这个文件报告的大小是 0。
- **r2 读对了：** r2 的 `meminfo()` 和 `read_to_end` 读出了真实的 MemTotal 和 MemAvailable；内容超过上限时视为没有内容。
- **tpack_wk_r2 里调用过的函数：**
  - `job_wk`：`proc_stat_ppid`、`proc_tree`、`proc_kib`（smaps_rollup 的 Pss、status 的 VmRSS）、`proc_kib_state`、`tree_memory`、`gpu_owner`、`Sampler.read_vm_hwm`
  - `job_rb`：`proc_stat_ppid`、`proc_tree`、`proc_kib`
  - 两个启动脚本：`gpu_owner`、`process_facts`（stat、cmdline、cgroup）、`s_identity`（boot_id）
  - `remote_rb_start.check_t8`（stat 中的 ticks）
  - rev9：`entry_ledger.read_namespace_identity`、`read_worker_identity`、`settle_held.process_state`，以及 `landlock_shell_candidate` 的三个函数
- **cl99_formal（只核对）里调用过的函数：**
  - `job_formal`：`session_of`（`/proc/<pid>/stat` 第 6 字段：子进程的会话是它自己，孙进程的会话是子进程）、`run_tree_pids`、`gpu_owner`、`Sampler.read_vm_hwm`
  - `remote_formal_start`：`gpu_owner`、`process_facts`、`s_identity`
  - rev10：`entry_ledger`、`settle_held`、`landlock_shell_candidate` 的同名函数
- **cl99_formal 结论：没有发现问题。** 这些函数都是直接 `open`，然后读到末尾，没有拿大小作比较。

## 3. 测试与变异测试

| 测试 | 结果 |
|---|---|
| `test_remote_wk.py`（WSL；full 组改读真实 `/proc/meminfo`） | 133/133 |
| `test_remote_rb.py`（WSL） | 47/47 |
| `test_run_wk.py`（Windows） | 217/217 |
| `test_wk_entry.py`（Windows，真实 rev9 入口） | 7 通过、1 跳过（Windows spawn worker，原因同第一版） |
| `test_proc_real.py`（WSL 真实 /proc） | 36/36 |
| 变异测试，Linux 侧 | **70/70 被捕获**，对照通过；新增「meminfo 又信任报告的大小」，由读真实 meminfo 的 full 组捕获 |
| 变异测试，Windows 侧 | **31/31 被捕获**，对照通过 |

**Linux 变异测试的波折：** 第一次启动时，我在变异文件里写坏了一行，脚本立即因语法错误退出。我的等待循环只认正常结束，因此空等了约 3 小时。修正后重跑，结果见上表。

## 4. 现在的状态

- 第一版的目录 `task_CL98_wk` 和 `task_CL98_wk` 写域留在服务器上，没有动；作业 1950836 已结束；账本里没有第一版的预占。
- r2 没有部署，没有 SSH，没有批准。第一版的两条批准行和 stdin 已作废。
