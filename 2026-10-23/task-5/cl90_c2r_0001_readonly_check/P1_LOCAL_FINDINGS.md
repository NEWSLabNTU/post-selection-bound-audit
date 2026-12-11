# CL v0.90 P1：第 0001 批失败只读核查的本地核清

执行日期 2026-10-31（本机 UTC+08:00）。依据：批准附言 `APPROVAL_NOTE_CL_v0_90_P1.md`（bde2403f…，优先）与提示 `PROMPT_CL_v0_90_c2r_0001_readonly_check.md`（fa3c3979…）。

本次只在本地工作：没有连接服务器，没有运行 runner 的真实路径，没有登记 SSH 尝试（`evidence\check\` 不存在）。标记：**已核** / **未读** / **未找到** / **待 P2** / **覆盖未证**。本文不判断失败原因。

路径简写：`SD` = `cl83_driver_v4_1\serial_driver.py`；`DP`、`SV`、`RW`、`ES`、`VF`、`VR` = `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\` 下的 `d_parent.py`、`supervisor.py`、`run_full_autobot_h5.py`、`expected_set.py`、`verify_full_h5.py`、`v4_rules.py`；`CFG` = `cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json`；`S87` = `cl87_c2_0003_readonly_check\evidence\check\attempt_01\stdout.jsonl`；`P11` = `cl88_1_c2r_tools\evidence\polls\poll_011.json`。

## 0. 结果摘要

| 项 | 结果 |
|---|---|
| 启动时两个绑定 SHA | 全写比较，都相等 |
| 提示 §1 全部依据 | 全写比较，都相等（§6 清单）；提示中的前缀值未用作核验值 |
| 第 0001 批身份 | 逐项与 `P11` 原始行相等（§1） |
| **WRITE 单元完整名** | **`h5-train-s02-batch-0001-202935bb.scope`**（§1.1） |
| 最终 stdin SHA | **`442f668648cb9ea8530bc91e67225a6e861a8cb909663f8fcb9dcb4e8e138735`** |
| 夹具 | 远端脚本 109/109，runner 30/30，变异检查 14/14（`FIXTURE_RESULTS.md`） |
| 既有证据 | 五个证据目录 278 个文件，P1 前后清单都是 1e0d0ab9…（§6.3） |

## 1. 第 0001 批身份（已核）

| 项 | 值 | 来源（`P11`） |
|---|---|---|
| batch_id | `train-s02-batch-0001` | `result.new_lines[-1]`（progress 第 19 行） |
| run_tag | `run-1793357096154027779` | 同上 |
| token | `675f6a5dba724b13a7c382cb01884083` | 同上；`result.ledger.run_tokens` |
| 回执 SHA | `c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1` | 同上；`result.receipts["3"].sha256` |
| 回执路径 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json` | progress 行 `receipt_path` |
| 产物根 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full` | 账本行 `output_root`；`CFG` 第 2154 行 |
| task_id | `cl63-train-s02-batch-0001-autobot-full` | 账本行；`CFG` 第 2167 行 |
| WRITE 单元标识（无后缀） | `h5-train-s02-batch-0001-202935bb` | 驱动日志 `shell_start` |
| WRITE plan SHA | `f3734edfafd4f1f07dc22c5a89de1aef9f741a9983be27096d6ab8c363f7382b` | 同上 |
| 驱动日志 | `driver-run-train-s02-batch-0003-1793357095920211722.stdout.log` | `result.driver_log.name` |

服务器时刻由 `t_ns` 换算（UTC+08:00）：`shell_start` 10-30 23:52:21.647；`shell_end` 10-31 00:01:29.031（returncode -9，killed_by_parent null）；`exit_proof` 00:01:29.598（ok false）；`driver_stop` 00:01:31.824。

**易混点：** 驱动日志文件名里的 `batch-0003` 来自本次运行的第一批，不是误指。旧 0003 的日志是另一个文件（`…batch-0002-1793324090620804401`），脚本不读。

### 1.1 单元完整名（附言第 1 条）

提示第 23 行引用的 `shell_start` 标识不带后缀。绑定的 `DP`（1f6d777b…）写明：

- 第 57 行 `'systemd-run', '--user', '--scope', '--unit=' + unit`：创建方式是 scope。
- 第 69 行 `('/' + unit + '.scope') in (entry / 'cgroup').read_text()`：按 `<unit>.scope` 匹配 cgroup。
- 第 110 行 `'systemctl', '--user', 'kill', '--signal=SIGKILL', unit + '.scope'`。
- 第 140 行 `'systemctl', '--user', 'show', unit + '.scope', '-p', 'ActiveState', '-p', 'LoadState'`。

因此查询用 `h5-train-s02-batch-0001-202935bb.scope`。**已核**（源码层）。

服务器当前是否仍能查到这个单元：**待 P2**。CL87 对旧 0003 的同形查询返回 `LoadState=not-found`（`S87` 第 57 行）。

## 2. CL87 基线（提示 §2.1，全部取自 `S87` 原始行）

同一次读取，boot_id `7658771b-7493-4a22-b3c4-0ed353b1a808`（第 7 行）；`date` 为 `2026-10-30T14:20:31+0800 CST`（第 4 行）；`/proc/uptime` 6818528.28（第 8 行）；内核 `6.8.0-136-generic`（第 9 行）；uid 1000090（第 3 行）；失败 boot 判定等于当前 boot（第 19 行）。

三个路径都来自已校验的 `ControlGroup`，并与 uid 模板相同（第 60–62、67 行）。

| 级别 | 完整路径 | 行 | 服务器时间 |
|---|---|---|---|
| `user-1000090.slice` | `/sys/fs/cgroup/user.slice/user-1000090.slice` | 68 | 14:20:31.971811 |
| `user@1000090.service` | `/sys/fs/cgroup/user.slice/user-1000090.slice/user@1000090.service` | 69 | 14:20:31.971937 |
| `app.slice` | `/sys/fs/cgroup/user.slice/user-1000090.slice/user@1000090.service/app.slice` | 70 | 14:20:31.972053 |

| 文件 / 字段 | user-1000090.slice | user@1000090.service | app.slice |
|---|---|---|---|
| `memory.events` low | 0 | 0 | 0 |
| high | 0 | 0 | 0 |
| max | 714714 | 714714 | 714714 |
| oom | 152 | 152 | 152 |
| oom_kill | **11** | **10** | **10** |
| oom_group_kill | 0 | 0 | 0 |
| `memory.events.local` low / high / max / oom / oom_kill / oom_group_kill | 全 0 | 全 0 | 全 0 |
| `memory.swap.events` high / max / fail | 0 / 0 / 14708 | 0 / 0 / 154 | 0 / 0 / 13 |

**CL87 是否读过以下项：**

| 项 | user-1000090.slice | user@1000090.service | app.slice |
|---|---|---|---|
| `InvocationID` | 未读 | 未读 | 未读 |
| `ActiveEnterTimestamp` / `…Monotonic` | 未读 | 未读 | 未读 |
| `ActiveState` | active（第 62 行） | active（第 61 行） | active（第 60 行） |
| `ControlGroup` | 第 62 行 | 第 61 行 | 第 60 行 |

- `S87` 全文中 `InvocationID` 只出现在第 57 行（旧 0003 scope，值为空）；`ActiveEnterTimestamp` 出现 0 次。
- cgroup2 挂载选项：CL87 **未读**。`S87` 中 `mountinfo`、`memory_localevents` 都出现 0 次。

**没有历史基线的影响（附言第 3 条）：** 第二次读取只能给出当前值。三级生命周期是否自 14:20:31 起连续，以及读取当时是否有 `memory_localevents`，都不能由当前值补成已证。

**CL87 报告的写法：** `CL87_REPORT.md` 第 453 行写「oom_kill 10/10/11」和「fail 14708/154/13」，两组的级别顺序相反（前者 app → slice，后者 slice → app）。同一报告第 374、376 行的表与原始行一致。本文以原始行为准，未改旧报告。

## 3. 覆盖范围（提示 §2.2）

**源码说明的预期：**
- `SD` 第 416–418 行调用 `DP.shell_command`；`DP` 第 57–60 行为 `systemd-run --user --scope --unit=<unit> -p MemoryMax=… -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- unshare …`。
- 命令没有 `--slice`。默认 slice 由 systemd 用户管理器决定，本地绑定源码不证。

**已有运行记录说明的实际位置：** `SV` 第 124–128、256–257 行把 `/proc/self/cgroup` 记入回执的 `cgroup` 字段。本地有 11 份同形单元的回执，都在 `user@1000090.service/app.slice/` 之下：

| 回执（相对 task-5） | `cgroup` 末段 | SHA-256 |
|---|---|---|
| `cl61_h5_contract\stage1\evidence\final\files\product\supervisor_receipt.json` | `h5-train-s02-batch-0006-0ff0ca3c.scope` | 9daf96183b23f85b3323b4c66f5eaa0edac6ab9cf0c8671ac5424aa5b318ce77 |
| 同目录 `supervisor_receipt_verify.json` | `h5-train-s02-batch-0006-77b77920.scope` | 2f619c706bc1cd11518f97bed41fea307b79a96f9774b425192143e6194e35ee |
| `cl61_h5_contract\stage1r2\evidence\final\files\product\supervisor_receipt.json` | `h5-train-s02-batch-0006-17ec5923.scope` | 932789d97ea2aaa8605aa2e28406cf4d76ded2f390ade9548f159c2e04b110ad |
| 同目录 `supervisor_receipt_verify.json` | `h5-train-s02-batch-0006-34e8515b.scope` | f92abb25cecae1fd9c1a4a6197e9f3da7a62a70735deb3906947bf39835a84ef |
| `cl63_serial_driver\launch_v0_72\evidence\final\files\data\h5\train-s02-batch-0007-autobot-full\supervisor_receipt.json` | `h5-train-s02-batch-0007-e6873295.scope` | c60af803604baf576d9c4ccd96348b7a97b49a408285c331ff910ccded656276 |
| 同目录 `supervisor_receipt_verify.json` | `h5-train-s02-batch-0007-99afca45.scope` | 074460ffcd793d3341df1fda78da78b9c3e7347a9ded0110b284d5e1e435b834 |
| `…\train-s02-batch-0008-autobot-full\supervisor_receipt.json` | `h5-train-s02-batch-0008-7a347d8d.scope` | b6bb8c9cb51d1c122bc4566ea172e58a22bb5818b5c6bb50c4460729eb296e73 |
| `cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505a…\run-1793167860839823478\supervisor_receipt_accept_expect.json` | `h5-train-s02-batch-0008-257f581f.scope` | 587aeae47c1d399f36a384860dcc68691f0d883d0f54bfda38d1fdaef7aeaea3 |
| 同目录 `supervisor_receipt_accept_verify.json` | `h5-train-s02-batch-0008-664971f8.scope` | bb6caa61faf0b1c59944cb32ad17b40b2473e1be10653b313c9c1cd01fd04ca4 |
| `cl81_b0_supplement\stage_b\evidence\files\supplement\c8f9bda2…\run-1793245244169009649\supervisor_receipt_supp_expect.json` | `h5-train-s02-batch-0006-96c4a660.scope` | 88855d2033af75fcf5cc290cf7c2683bc997a23361f3b09db021172a440b2634 |
| `cl81_b0_supplement\stage_b\evidence\files\supplement\12840f22…\run-1793247736289514083\supervisor_receipt_supp_expect.json` | `h5-train-s02-batch-0007-648f5f96.scope` | e78f48c02a6dd91f339edbc0cb418de7e6cb4727390c4fd02a7c319288cdf8f3 |

**第 0001 批自身：覆盖未证。**
- 上表都是别的批次和更早的运行，最近一份的 run_tag 对应 2026-10-29 12:22。
- 0001 观测时未见 `supervisor_receipt.json`（`P11`），所以这个直接记录不存在。
- `SV` 第 264、279–280 行的 `worker_started` 与 `heartbeat` 行不带 cgroup 路径，回执的 `lines_head` / `lines_tail` 也就不会有。
- P2 可能的线索只有用户日志 `-o json` 中实际出现的字段；若没有，保留「覆盖未证」，不为此扩查（附言第 3 条）。

**三个祖先各自覆盖的范围：**

| 级别 | 覆盖 | 是否覆盖 WRITE |
|---|---|---|
| `app.slice` | 用户管理器 `app.slice` 下的单元 | 同形历史记录都在此之下；0001 覆盖未证 |
| `user@1000090.service` | 用户管理器及其全部单元，含 `app.slice` 之外的（若有） | 同上（上级） |
| `user-1000090.slice` | `user@` 之外还有该账号的会话。CL87 自身的 SSH 进程就在 `session-20477.scope`（`S87` 第 14 行），不在 `user@` 下 | 同上（上级） |

基线的算术事实：`user-1000090.slice` 的 oom_kill 比 `user@` 多 1；`user@` 与 `app.slice` 相等。把这个差值读成「发生在 `user@` 之外」，需要层级计数语义成立，而挂载选项未读，所以这里只记数字。

## 4. 第 0001 批残留验收的入口与缺项（提示 §2.3）

**不调用验收。** 下表沿用 CL87 P1 的 24 行与编号，行号已对绑定源码逐项重核。「现有证据状态」只写本地可知的；须读服务器的标「待 P2」。

| # | 条件 | 来源行号 | 正常提交要求 | accept_residual 要求 | 本批现有证据状态 |
|---|---|---|---|---|---|
| 1 | WRITE 综合退出证明 `ok` | `SD` 864–867、429–452；`DP` 133–150 | 要求 | 不要求 | 已产生，结果 false（`P11` 驱动日志 `exit_proof` 00:01:29.598）；底层字段待 P2 |
| 2 | WRITE supervisor 回执存在且 `plan_sha256` 相符 | `SD` 432–433 | 要求（经 #1） | 不要求 | 观测时未见（`P11` `products`，服务器 00:17:59） |
| 3 | WRITE 回执 `cgroup_final["memory.swap.peak"] == "0"` | `SD` 434 | 要求（经 #1） | 不要求 | 观测时未见（回执未见） |
| 4 | WRITE `returncode == 0`，或 `train_write_accept` 九项成立 | `SD` 869–874、456–474、483–485 | 要求 | 不要求 | 已存在：`returncode` -9（`P11` `shell_end`）。`write_accept` 未执行：第 867 行在其前抛出 |
| 5 | EXPECT shell 退出证明 `ok` 且 `returncode == 0` | `SD` 875–885 | 要求 | 改为 ACCEPT_EXPECT（#12） | 未启动（`P11` 驱动日志本批无 EXPECT `shell_start`；progress `expect_shell_seconds` null） |
| 6 | `judge_expected` 结果 PASS | `SD` 886–892、662 起；`VR` 152、157、240 起 | 要求 | 要求（对 ACCEPT_EXPECT 产出，`SD` 1549–1551、1560–1561） | 观测时未见（无 `expected_set.json`；`verification_status` FAILED_BEFORE_JUDGEMENT） |
| 7 | VERIFY shell 退出证明 `ok` 且 `returncode == 0` | `SD` 893–904、436–449 | 要求 | 改为 ACCEPT_VERIFY（#10） | 未启动 |
| 8 | `product_checks`：文件数 ≤ 16、无非常规条目、单文件 ≤ 预留 | `DP` 238–268；`SD` 493 | 要求 | 不要求 | 部分已存在（`P11`）：8 个文件，最大 10,791,865,942 B，预留 14,026,940,416 B。非常规条目待 P2（stat） |
| 9 | WRITE / VERIFY 回执无 OOM、无 swap | `DP` 249–255、261；`SD` 494–495 | 要求 | 不要求 | 观测时未见 |
| 10 | `verify_receipt_status == 'WORKER_EXIT_0'`、`verification_status == 'PASS'` | `SD` 494–495；验收路径 `SD` 1564 | 要求 | 要求 ACCEPT_VERIFY 报告 PASS 且 `version == 'v2.2'` | 观测时未见 |
| 11 | `write_pair` | `SD` 491–492 | 要求 | 不要求 | 观测时未见（回执与 `gate_report.json` 都未见） |
| 12 | EXPECT 回执 `WORKER_EXIT_0` 且 `receipt_clean` | `SD` 497–499、325–333；验收路径 `SD` 1556、1562–1563 | 要求 | 要求（ACCEPT_EXPECT 回执） | 观测时未见 |
| 13 | 两次快照相等；`actual_allocated_bytes ≤ reservation`；`commit` | `SD` 911–925 | 要求 | 不要求（`SD` 1453–1460 `StatusOnly`） | 未到该步（progress `tree_state_sha256` null） |
| 14 | `cfg['acceptance']` 中有该 `batch_id`，且 `token`、`output_root`、`expected_tree_state_sha256` 相符；`sequence` 条目相符 | `SD` 1474–1479 | 不适用 | 要求 | **已存在：`CFG` 第 6 行起的 `acceptance` 只有 train-s02-batch-0008 一项（token b7e7505a…）。没有 0001** |
| 15 | 配置登记的 `close_receipt` SHA 相符 | `SD` 1492 | 不适用 | 要求 | 已存在：配置中没有本批的 `close_receipt` 绑定 |
| 16 | (a) 产物目录存在且非符号链接 | `SD` 1496–1497 | 不适用 | 要求 | 待 P2（`P11` 时列得出清单） |
| 17 | (a) close_held 记录 token 相符、`CLOSED_RESIDUAL`、`files_modified_or_deleted is False`、`residual` 等于期望和当前 `tree_state` | `SD` 1503–1510 | 不适用 | 要求 | 回执 `steps.close_held` 待 P2。当前 `tree_state`：不在 §3 清单内（P2 只有 stat），本次不取 |
| 18 | (b) 账本 `CLOSED_RESIDUAL`；`actual_written_bytes == close.committed_residual_bytes`；`task_id`、`output_root` 相符 | `SD` 1514–1523 | 不适用 | 要求 | 部分已存在（`P11` `run_tokens`）：`CLOSED_RESIDUAL`，actual 10,810,093,568，task_id 和 output_root 与 `CFG` 第 2167、2154 行相同。`committed_residual_bytes` 待 P2 |
| 19 | (b) `worker_exit_proof.mode == 'PID_START_IDENTITY_EXITED'` | `SD` 1524–1525 | 不适用 | 要求 | 待 P2 |
| 20 | (b) 无进程引用产物目录 | `SD` 1517、1526–1527 | 要求（经 #1） | 要求 | 回执 `exit_proof_WRITE.result.product_references` 的历史读数待 P2。当前进程扫描不在 §3 清单内，本次不取 |
| 21 | 裁定文件（可选 `--ruling`）`validate_ruling` 无问题 | `SD` 1530–1539；`VR` 210 起 | 不适用 | 仅在给出 `--ruling` 时要求 | 本任务不涉及裁定 |
| 22 | (c) ACCEPT_EXPECT 读产物的 `checker_plan.json` | `ES` 171–172 | 正常 EXPECT 也读 | 要求（worker 内读取） | 已存在（`P11`：1,199 B）；内容与 SHA 待 P2 |
| 23 | (c) ACCEPT_VERIFY 读 `file_list.pkl`、`provenance.jsonl` | `VF` 199–200 | 正常 VERIFY 也读 | 要求（worker 内读取） | 已存在（`P11`：8,641,325 B、7,306,464 B）；内容本任务不读（附言第 2 条） |
| 24 | (d) 验收 shell 前后产物身份不变，`tree_state` 等于期望值 | `SD` 1568–1571 | 不适用 | 要求 | 未到该步；不在 §3 清单内 |

**差异（照实列出，不作判断）：**
- 正常提交要求、`accept_residual` 不要求：#1–#4、#8、#9、#11、#13。
- `accept_residual` 要求、正常提交不适用：#14–#19、#21、#24。

**入口与缺项：**
- 当前配置的 `acceptance` 只覆盖第 0008 批。按 `SD` 第 1474–1479 行，以 0001 的参数调用时，`target` 为空，走第 1479 行退出。
- `checker_plan.json` 存在只说明满足 #22 这一项前提，不等于可验收，也不据此宣布唯一方案只能重写。
- 缺项（按现有本地证据）：`acceptance` 条目和 `close_receipt` 绑定（#14、#15）；`expected_tree_state_sha256` 的值（来源 `close_held.residual`，待 P2；progress 行的 `tree_state_sha256` 为 null）。#16–#20、#22 的服务器侧状态待 P2。

## 5. 读取清单与工具（提示 §2.4）

- 完整读取清单与只读审查表：`READ_LIST_CL90.md`。
- 夹具结果：`FIXTURE_RESULTS.md`。
- 派生 diff：`DIFF_tools_cl87_to_cl90.diff`（1e2c59aa…，2,008 行）。
- 最终 stdin SHA：`FINAL_STDIN_SHA.txt`。

### 5.1 需要用户在批准 P2 前看到的执行解释

提示未写明，由执行方定下；都已落在脚本中，并绑定 stdin SHA。任一项要改，stdin SHA 就会变。

1. **驱动日志。** 提示第 56 行要「WRITE 单元已有的 stdout / stderr 文件」。源码显示 WRITE 没有 stdout 文件：stdout 是接到驱动的管道（`DP` 第 97 行），驱动只记录部分行（`SD` 第 412–415 行）。所以脚本读 `C/driver-run-train-s02-batch-0003-1793357095920211722.stdout.log`，只返回 `batch_id` 等于 0001 的行，其他行只计数；同名 `.stderr.log` 取尾部。这个文件在 0001 的控制目录之外，按精确文件名单独列入白名单。
2. **账本配置。** 发送 `status` 前读一次 `C/serial_config_c2r_v4_1.json`，核 SHA 等于 0dc9a652…、`endpoint` 等于绑定值。这是 CL87 做法的继承，也在 0001 控制目录之外。
3. **`nvidia-smi`。** 提示 §3 未列，CL87 §0 把它列为标准规则第一步，继承保留。进程表原样记录。
4. **日志过滤比 CL87 更严。** 附言第 1 条要求只交命中本次单元或既定关键词的行，所以 `-u systemd-oomd` 和 `_SYSTEMD_UNIT=user@<uid>.service` 也加了同一组 `-g`。CL87 的窄窗查询并入同一个跨日窗口（附言定的唯一窗口）。
5. **批准行。** runner 常量取提示第 3 行「批准 CL v0.90：0001 失败只读核查」。附言说 P2 批准行另给；如用词不同，只改 runner 常量，stdin SHA 不变。
6. **相对 CL87 不再读的项：** `native.log`、`writer_identity.json`、`provenance.jsonl` 末行、`progress.jsonl`、`C/` 顶层清单、其他批次目录、进程与引用扫描、`oomctl`、oomd 配置、`memory.stat` / `memory.pressure` 等。提示 §3 未列，或附言第 2 条不允许。

### 5.2 P2 仍未解决、已知拿不到的项

- 第 0001 批 WRITE 的实际 cgroup：见 §3，可能保留「覆盖未证」。
- 本账号此前无权读取系统 / 内核日志和 dmesg（CL87 记录）；P2 只记录，不绕路。
- 三级生命周期和挂载选项没有历史基线：P3 不能写「始终没有重建」。按提示 §4.1，这会影响能否落入「没增加」一类。

## 6. 完整输入 SHA 清单（全写，本次实际计算）

### 6.1 提示与附言绑定的输入

| 文件（相对 task-5） | 字节 | SHA-256 | 读取方式 |
|---|---|---|---|
| `cl90_c2r_0001_readonly_check\APPROVAL_NOTE_CL_v0_90_P1.md` | 3,292 | bde2403f2366ee22f16e27d799e12a5d1b4a541a088136c3ec007ac704621d43 | 全文 |
| `cl90_c2r_0001_readonly_check\PROMPT_CL_v0_90_c2r_0001_readonly_check.md` | 10,276 | fa3c39798c123b17a69d5df8e8b82e033f825e9d568355cc7607e2193d9a537d | 全文 |
| `cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md` | 25,865 | 307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e | 全文 |
| `cl88_1_c2r_tools\STAGE_C_LAUNCH_REPORT.md` | 11,249 | 7b76d182acc132ce0aa9edb509effc6be436f9cc1ca11407487397899c0006db | 只核 SHA |
| `cl88_1_c2r_tools\evidence\polls\poll_009.json` | 20,160 | 35ce0ce1ebc4f5222a5918eb28560fbd718f6b363a950fc37ce66902292c4592 | `date`、行数、驱动、0001 账本行 |
| `cl88_1_c2r_tools\evidence\polls\poll_010.json` | 20,535 | d3387998b3f24426d2f86056edd9a3608f1ac2626d653eb48258ecedf4f7dcc1 | 同上 |
| `cl88_1_c2r_tools\evidence\polls\poll_011.json` | 26,904 | 1703613d4ed13810054c4efea9cd1bf8a6433bd975a58e0ad26661b35e1d7a7e | 按字段全量 |
| `cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` | 109,118 | 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2 | `acceptance`、`sequence`、`resume`、`execution_list`、`endpoint` 等 |
| `cl87_c2_0003_readonly_check\CL87_REPORT.md` | 47,473 | 235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d | 第 360–389 行与关键词 |
| `cl87_c2_0003_readonly_check\evidence\check\attempt_01\stdout.jsonl` | 127,048 | 79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d | 按节解析 |
| `cl87_c2_0003_readonly_check\P1_SOURCE_FINDINGS.md` | 32,609 | 08a9d9b7198a8d18c4ac3fb16acdf2e9a50bdf82a287a7e5ed90359d2164d57d | 全文 |
| `cl87_c2_0003_readonly_check\remote_forensics_0003.py` | 48,748 | 0e9cfadf111e7fc3d8416e93a9d841254d847b114e2814ac9097835a22c9dcc5 | 全文 |
| `cl87_c2_0003_readonly_check\run_forensics_0003.py` | 22,480 | e80c95b9ae7c9eec4abab7eebd142d1b94e90c5b3551e2b77197f106c9e4efea | 全文 |
| `cl87_c2_0003_readonly_check\PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md` | 29,349 | 63b8d8cea2669d7c77cc110280287f152f40489bb8ed83b710ad383a201eee11 | 全文 |
| `cl87_c2_0003_readonly_check\APPROVAL_NOTE_CL_v0_87.md` | 6,627 | dea298ef0f439d7534380d91532512da6fc1da0bf6be6e1fa104dbbd1b7c50b4 | 全文 |
| `cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json` | 3,961 | 4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79 | `code_files` |
| `cl83_driver_v4_1\serial_driver.py` | 102,583 | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 | 第 320–504、795–939、1450–1604 行与定位检索 |
| `…\task_CL76_supplement_v1\d_parent.py` | 17,776 | 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03 | 全文 |
| `…\supervisor.py` | 15,003 | 4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f | 定位检索（第 124–134、256–259、264、279–281、323–325、333 行） |
| `…\run_full_autobot_h5.py` | 18,427 | e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f | 第 248–319 行 |
| `…\v4_rules.py` | 12,155 | a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b | 定位检索 |
| `…\verify_full_h5.py` | 14,079 | a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd | 第 195–202 行 |
| `…\expected_set.py` | 20,358 | 99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568 | 第 166–175 行 |
| `…\ledger_client.py` | 2,311 | b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805 | 只核 SHA |
| `…\shared_budget.py` | 2,474 | 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4 | 只核 SHA |
| `…\base_dataset_provenance.py` | 55,011 | 8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6 | 只核 SHA |
| `…\dev_filter_confirm.py` | 7,039 | c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0 | 只核 SHA |

`PAYLOAD_MANIFEST` 的 `code_files` 11 项与本地副本逐项相等（runner 测试 `every binding equal now, manifest code_files 11/11`）。

### 6.2 派生和定位用到的其他文件

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `cl87_c2_0003_readonly_check\snapshot_old_evidence.py` | 1,402 | ca3fc0966664c79c7884784f73f2035dbc9e1145f862c14c796ed0f6672418bf |
| `cl87_c2_0003_readonly_check\tests\test_remote_forensics_0003.py` | 25,059 | 0c3ccb2f4b49fd678058577dd6c2244681b5a721b8db92bd1e530c06f8d6c64d |
| `cl87_c2_0003_readonly_check\tests\test_run_forensics_0003.py` | 8,619 | f7b215ceed3d64d3543ee9e125ae304de6d558d2efc9304d2dcd38b0cfe730e8 |

另有 §3 表中的 11 份历史回执（只读 `cgroup` 与 `schema` 字段，SHA 见该表）。定位 cgroup 位置时，还在 task-5 全目录做过一次内容检索；除上述文件外，命中内容未被引用。

### 6.3 既有证据未变

`snapshot_old_evidence.py` 覆盖 `cl83_2_c2_tools\evidence`、`cl83_3_c2_tools\evidence`、`cl83_4_c2_tools\evidence`、`cl87_c2_0003_readonly_check\evidence`、`cl88_1_c2r_tools\evidence`，共 278 个文件。

- `evidence\old_evidence\BEFORE_P1.sha256`：1e0d0ab94ef5e873ce490346a7475579f2e09ad53dc9e0ed4e0a5587fb4773b5
- `evidence\old_evidence\AFTER_P1.sha256`：1e0d0ab94ef5e873ce490346a7475579f2e09ad53dc9e0ed4e0a5587fb4773b5

## 7. 提示 / 附言与实际产出的对应

| 要求 | 产出 |
|---|---|
| 提示 §2.1 基线 | 本文 §2 |
| 提示 §2.2 覆盖范围 | 本文 §3 |
| 提示 §2.3 验收条件表 | 本文 §4 |
| 提示 §2.4、附言「读取清单」 | `READ_LIST_CL90.md` |
| 附言第 1 条：跨日窗口、完整单元名、boot 不明跳过 | 脚本 `WINDOW`、`UNIT_FULL`；夹具 A、B |
| 附言第 2 条：收窄回执引用 | 脚本 `guard`、`reference_class`；夹具 A、M |
| 附言第 3 条：生命周期分别记录、不补值 | 脚本 `s_comparability`；夹具 A、B |
| 附言第 4 条：不沿用旧绑定、误指拒绝 | 脚本 `identity_problems`、`guard`；runner `identity_check`、`STALE_TOKENS`；夹具 M |
| 最终 stdin SHA | `FINAL_STDIN_SHA.txt` |

未做：P2、P3、任何 SSH、任何服务器读写、残留验收。
