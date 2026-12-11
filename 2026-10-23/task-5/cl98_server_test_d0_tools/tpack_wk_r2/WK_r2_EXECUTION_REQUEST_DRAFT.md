# CL v0.98 WK r2（B）：workers 0/2/4/8 等卡短测，执行申请（草稿，未批准）

依据：
- `PROMPT_CL_v0_98_WK_local_v1.md`（54da938b…）
- 09:01 裁定（f14209a9…）
- 第一版申请 `tpack_wk\WK_EXECUTION_REQUEST_DRAFT.md`（fa338853…），这一版的口径全部来自它
- 第一版的终止报告 `tpack_wk\STATUS_READ_07_REPORT_WK_CL_v0_98.md`（19e23de5…）
- 本次修复的批准原文 `APPROVAL_NOTE_CL_v0_98_WK_r2_local.md`（3c5f31ce…）

**与第一版相比只改了四处：**
1. `meminfo()` 读到上限或文件末尾，不再信任报告的大小；
2. 新的部署目录和写域；
3. 新的批准行；
4. 新的 stdin。

其余内容不变，原样沿用第一版申请第 2–8 节：
- 13 段计划、568 步、窗口文件 7eeabda0…；
- 选档规则（90 %、M ＝ min 的一半、进程树 PSS 合计）；
- 时限：等卡 86,400 s，每 1,800 s 查一次；运行阶段 14,400 s，整体计；
- 每段预占 768 MiB；
- 停止与终态表。

**三项裁定按你的确认原样执行：**
- 运行阶段 14,400 s 是整体时限；
- 没有完整主机内存读数的档不合格；
- B1 受干扰只剔除该档，作业继续。

**不加**「4 档超 M 跳过 8 档」的分支。

## 1. 申请批准的两件事（各自独立）

| 步骤 | 批准行（argv 第 1 个参数，逐字） | stdin SHA-256 | 次数 |
|---|---|---|---|
| 启动 | `批准 CL v0.98：WK r2 等卡短测启动` | `2e64e532b065e08f1dd8dc5c23a74d1e1a2594ad311f3b2ea3631bb77b3e8565` | 一次 SSH，900 s |
| 状态读取 | `批准 CL v0.98：WK r2 状态读取` | `2322e6f56fb8986b3f40a038752c4d87922b5e3d64f8742351b5730b9356126e` | 每次读取另批，每次一次 SSH |

第一版的两条批准行和 stdin（a86da079…、5e8efd40…）作废，不再使用。

流程与以前相同：
1. 先核绑定，做本机列示，不带 `--confirmed`；
2. 列示干净后，由你确认现场；
3. 带 `--confirmed "<你的原话>"` 发一次。

不重试、不重连、不发信号、不清理、不处置他人进程。失败、255、超时或状态不明时，保存证据、报告后停。**未知状态不得触发第二次启动。**

## 2. 这次改了什么

| 项 | 第一版 | r2 |
|---|---|---|
| `meminfo()` | 经 `bounded_read`：读到的字节数必须等于 `lstat` 报告的大小。`/proc/meminfo` 报 0，所以必然失败 | 新函数 `read_to_end`：先过同样的路径检查（普通文件、无符号链接、在读取清单内），再读到文件末尾或上限加 1 字节；超过上限视为没有内容 |
| 部署目录 | `P/code/task_CL98_wk`（已存在，作业已结束） | `P/code/task_CL98_wk_r2` |
| 写域 | `P/runtime/task_CL98_wk`（空，已存在） | `P/runtime/task_CL98_wk_r2` |
| 批准行 | `…：WK 等卡短测启动`、`…：WK 状态读取` | `…：WK r2 等卡短测启动`、`…：WK r2 状态读取` |
| 绑定 | — | 新增本次的批准原文和第一版的 read_07 报告 |

- **运行身份不变：** `wk-b1-w0-f` … `wk-rest` 这 13 个身份在第一版里都没有预占过，账本里没有它们的行；启动 SSH 会再查一次。
- **其他文件与第一版逐字节相同：** `remote_wk_start.py`、`wk_cpu.py`、窗口文件，以及 A 的全部文件。差异见 `DIFF_WK_to_WK_r2.diff`。

## 3. 第一版留下的东西（不读、不写、不清理）

- `P/code/task_CL98_wk`：作业 1950836 已结束；`job/` 下有终态；`configs/`、`logs/` 为空。
- `P/runtime/task_CL98_wk`：空目录。
- 账本里没有第一版的预占。已计费仍是 1,218,224,128 B，这是 read_07 当时的读数，以执行时的实读为准。

清理不在申请范围内。

## 4. 本机验证

**真实 /proc 核对：**
- 在 WSL 的真实 `/proc` 上，逐个调用 tpack_wk_r2 和 cl99_formal 中所有读 /proc 的函数，**36/36 通过**，结果在 `test_results\proc_real.json`。
- **第一版的 `meminfo()` 在这里复现了服务器上的失败**，r2 的版本读出了真实的 MemTotal。
- **cl99_formal 没有发现问题。** 只做了核对，没有改动。核对过的函数有：
  - `session_of`：读 `/proc/<pid>/stat`，第 6 字段是会话；
  - `run_tree_pids`；
  - `gpu_owner`、`Sampler.read_vm_hwm`；
  - `process_facts`：读 stat、cmdline、cgroup；
  - boot_id；
  - rev10 的 `read_namespace_identity`、`read_worker_identity`、`settle_held.process_state`，以及 `landlock_shell_candidate` 的三个函数。

**其他测试：**

| 测试 | 结果 |
|---|---|
| B 的 WSL 夹具 | 133/133，其中 full 组改为读真实的 `/proc/meminfo` |
| A 的 WSL 夹具 | 47/47 |
| Windows 规则测试 | 217/217 |
| Windows 真实入口 | 7 通过、1 跳过（Windows 上的 spawn worker，原因同第一版） |
| 变异测试 | 见 `REPORT_WK_r2.md` |

**本机仍然没有验证的（同第一版）：**
- 真实 Lightning、GPU、0007 根；
- workers > 0 的真实 DataLoader。

**不在申请范围内：** 正式训练、清理第一版目录、任何结果登记。
