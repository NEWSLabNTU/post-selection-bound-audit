# CL v0.98 第二段交付报告：D0（只本地）

状态：**可审查的本地候选。** 没有连接服务器，没有登记 SSH 尝试，没有部署，没有停服、迁移或重启。D0 的两步都没有批准。工具另存在 `d0\`，T0＋T1 的工具和已绑定文件没有改（清单 89 项复核相符）。交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_T0T1_execution.md`（d91d5584…）第二部分、`APPROVAL_NOTE_CL_v0_98.md`（366c7006…）第 4 点、提示 B 部分、补充裁定 1 和 2。

## 1. 做了什么

| 文件 | 内容 |
|---|---|
| `remote_lib_d0.py` | 两步共用的只读库，按片段复制自 CL97 库（读取规则、进程扫描、`own_session_gap` 不变） |
| `remote_d0_preflight.py` | 第 1 步，零写入 |
| `remote_d0_execute.py` | 第 2 步，全部写入和唯一一次信号都在这里 |
| `d0_common.py` | 判据、绑定生成、L1 补丁、L3 配置生成 |
| `run_d0_preflight.py`、`run_d0_execute.py` | 两个 runner，复用 `runner_common_cl98.py`（未改） |
| `tests\` | 夹具和变异检查 |

## 2. 两个设计决定（请审）

1. **第 2 步的 stdin SHA 要到第 1 步之后才有。** stdin 必须带第 1 步的身份读数，所以现在定不了。批准第 2 步时绑定两个 SHA：`D0_EXECUTE_BINDING.json` 和 `run_d0_execute.py` 写定的远端文件 SHA；runner 校验这两个，再打印由它们算出的 stdin SHA。
2. **L1、L3 的新文件写在停服之前，并先做一次加载核对。** 提示把它们写在备份那一步。提前后，写失败或身份算错时服务还没被碰。

## 3. 读源码时发现的事

1. **SIGINT 可能根本不起作用。** 如果守护进程启动时继承了「忽略 SIGINT」，Python 不会安装默认处理器，信号被静默忽略，计划的停服只会等到超时。非交互 shell 用 `&` 启动的后台进程就是这种情况。**这不是假设：我的 WSL 夹具一开始就恰好处在这种状态，SigIgn 位是开的。** 服务器上的守护进程怎样启动的，本地证据不足，所以预检读 `SigIgn`、`SigCgt`、`SigBlk`，不符合就不产出绑定；第 2 步停服前还会再读一次。如果预检读到它确实被忽略，D0 需要你另行裁定停服方式。
2. **`_config_identity` 不是配置文件 SHA。** 它只含 `project_root`、`reserve_free_bytes`、`budgets`、`legacy_committed`。所以新身份由数据库里现存的 `config_json` 机械加一个阶段得出，再由第 7 步在服务器上用新代码实际算一遍比对，不符就在停服前停。
3. **守护进程不用 conda 解释器。** G2 读到它的 argv 是 `/usr/bin/python3`。迁移要用同一解释器，所以 D0 两步都用它运行，这与 T0、T1 不同。这个解释器是否能跑 `-B -I -S -` 只有 argv 这一项间接证据，第 1 步会实测。
4. **`fixed_overhead_bytes`：** 按 18:26 第二部分取 0。本次测试代码、配置、审批文件、备份和部署证据都按基础设施处理，不计入这个阶段。第 2 步写的 `execute.jsonl`、备份和新日志在 `L/d0_cl98/`，属于这一类。

## 4. 测试结果

| 范围 | 结果 |
|---|---|
| D0 夹具（WSL，私有 tmpfs 和 PID 命名空间） | 93 项，0 失败。`test_results\d0_fixture_tests.json` |
| 变异检查（对照组全部干净） | 37 条，拦住 35 条。`test_results\mutation_d0.json` |
| 真实本地列示空跑 | 第 1 步退出 5，无 attempt 目录，stdin SHA 相符；第 2 步因无绑定退出 3 |

**夹具里跑的是真实账本：** 真实 `cross_stage_ledger.py`（81af7620…）和它的一行补丁，在 Unix socket 上真实服务；真实 L2 库；真实远端脚本。替身只有 `production_entry.py`，用来制造异常。

**提示 B4 要求的场景都有覆盖：**

| 场景 | 结果 |
|---|---|
| SIGINT 正常退出 | 全流程完成；旧 HELD 逐字段不变；新阶段上限和 fixed 正确；补丁后账本真能接受新阶段 |
| 超时不退 | 退出 7，恰好一次 SIGINT，没有其他信号，进程留着，不备份不迁移不重启 |
| 身份漂移 | 新 PID、同 PID 不同 start_ticks、`boot_id` 不符：都在 SIGINT 前停 |
| socket 残留 | 退出 7，不删 socket，不迁移 |
| 迁移失败回滚 | 逻辑状态不变，服务停着，不重启，备份保留 |
| 重启失败 | 带日志报告，只启动一次，数据库保持迁移后状态 |

**另外覆盖：** 代码、配置、状态、HELD 行变化；新路径已存在；新客户端出现；身份算错；stdout 中断；提交后回读不符时从备份恢复；SigIgn 开着；两个守护进程；有 ACTIVE；本会话 sshd 缺口。

**没拦住的 2 条（判为冗余，不是缺口）：**

| 变异 | 为什么没被拦住 |
|---|---|
| 信号位读错 | `interrupt_caught` 判据同样会拒绝 |
| 远端不判两个守护进程 | 本地 `exactly_one_daemon` 判据同样会拒绝 |

**测试过程中的问题：** 第一轮变异对照组崩溃，脚本正确地判为全部未拦住。修好布局后又查出两处真缺口（PID 复用、重启次数没有直接计数），已补测试，这些改动都不影响工具 SHA。

## 5. 未复现项

- 没有连接服务器。真实守护进程的掩码、WAL 状态、DB 大小都不知道；真实 `production_entry.py` 导入的兄弟模块在 WSL 跑不了（替身代替），它的 `serve` 分支我只读了源码。
- 备份从停服后的文件字节复制，夹具的 DB 很小，大文件没测。
- SSH 断开用 stdout 故障模拟，没有真实断开。
- 新守护进程长期存活没有验证。

## 6. 这份交付不能说明的

D0 工具通过不等于服务器可以迁移；第 1 步可能读到任何结果。D0 之后 T2–T6 仍会停在 `load_runtime`，那是另一个问题（`T0T1_REPORT_CL_v0_98.md`）。

路径、上限、写域：`READ_WRITE_LIST_D0.md`。申请：`D0_EXECUTION_REQUEST_DRAFT.md`。SHA：`FINAL_SHA_D0.txt`。
