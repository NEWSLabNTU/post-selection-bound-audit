# CL v0.83.4 阶段 C 运行报告（launch 后的只读轮询）

执行日期 2026-10-30（本机 UTC+08:00；服务器时钟 CST +0800，比本机慢约 237–238 s）。启动经过见 `STAGE_C_LAUNCH_REPORT.md`（716bc00d…）。

launch 之后共做两段只读轮询、4 次只读 SSH，每次退出码都是 0。观测结果：

- **第 2 批**（train-s02-batch-0002）：BATCH_RECEIPT `status` COMMITTED、`status_label` "PASS + COMMITTED"，账本行为 COMMITTED。
- **第 3 批**（train-s02-batch-0003）：BATCH_RECEIPT `status` FAILED_HELD_CLOSED、`status_label` "FAILED_BEFORE_JUDGEMENT + CLOSED_RESIDUAL"、`failure` "Stop: exit proof failed after WRITE"，账本行为 CLOSED_RESIDUAL。
- **驱动**：随后写出 `driver_stop`；第 4 次轮询时驱动进程已不存在。
- **其余三批**：第 4、5、1 批未开始。

按提示 §0 与批准附言，本报告交付后即停：不再起新段，不另开 SSH，不碰驱动。

措辞限制：
- 本报告只写观测到的结果。
- 各批是否 COMMITTED，以 BATCH_RECEIPT 与账本 status 为准。
- **本次 C-2 未完成**，五批未全部提交。
- 第 3 批失败的原因本报告不作推断（§3.2 列出已观测与未观测的项）。
- dev 残留验收、训练集冻结、训练均未批准，也未做。

## 0. 结论摘要

| 项 | 结果 |
|---|---|
| **五批提交情况**（附言第 4 条，与驱动退出分开写） | **1 / 5 已提交**：<br>• 0002 COMMITTED（PASS + COMMITTED，账本 COMMITTED，written 25,576,890,368）；<br>• 0003 未提交（FAILED_HELD_CLOSED / CLOSED_RESIDUAL，written 25,492,054,016）；<br>• 0004、0005、0001 未开始：日志无 `batch_start`、progress 无行、账本无行、产品目录不存在。<br>**不能写「五批均已提交」** |
| **驱动退出情况** | 驱动日志末行为 `driver_stop`（0003，服务器时钟 11:17:00.708）。第 4 次轮询（11:37:15.825）读 `/proc/3907255/stat` 失败，即驱动进程已不存在。驱动 stderr 始终 0 B。进程的实际退出码未观测 |
| 轮询 | 两段：<br>• 第 1 段，基线 13，本机 09:39:39.726 起，第 3 次轮询因新增 0002 行退出；<br>• 第 2 段，基线 14，本机 11:11:12.891 起，第 4 次轮询因新增 0003 行且驱动不存在而退出。<br>4 次只读 SSH 退出码均为 0，无失败、无 `result: null` |
| 第一次轮询（附言第 1 条） | 驱动自身启动检查已通过；第 2 批已开始，账本 token 5e3dbde3… ACTIVE。已在会话中单独报告 |
| 基线更新（附言第 2 条） | 13 → 14（逐条核完 0002 行之后）；0003 行非 COMMITTED，按规则停，不再更新 |
| dev-v1 残留目录 | 4 次观测的文件名与大小逐项相同（14 个文件，22,548,758,476 B） |
| 停止原因 | 第 3 批不是 COMMITTED，且驱动不存在（提示 §0；附言第 2、3 条及审查方附注）。报告后停 |

## 1. 规则与实际执行的对应

| 规则 | 实际执行 |
|---|---|
| 用户指令 5 / 提示 §0：退出码 0 后在同一目录运行 `python -B poll_c2.py 1800 6 13` | launch 远端退出码 0。本机 09:39:39.726 在 `cl83_4_c2_tools` 下运行该命令（PowerShell，只加 `PYTHONIOENCODING=utf-8`；启动时只读查得 VPN Connected） |
| 附言第 1 条 / 提示 §0：第一份本地证据生成后就读取并报告，不另开 SSH、不终止轮询；目录出现不单独作为依据 | `poll_001.json` 于本机 10:09:41 写出，10:09:47 读取后即在会话中报告。判断依据为账本行、批次身份与驱动日志。轮询未被终止 |
| 附言第 2 条：基线按逐条核完的实际行数更新；重复、顺序不符或证据矛盾则报告后停 | 第 1 段退出时新增 1 行（0002），逐项核对后基线更新为 14（§3.1）。第 2 段退出时新增 1 行（0003），该批非 COMMITTED，停 |
| 附言第 3 条及审查方附注：6 h 是每段上限；某次轮询 SSH 失败时读到即报告，同段内工具按计划的下一次只读读取允许继续；超时、连续失败或结果不明则报告后停 | 两段都在 6 h 内因新增行退出（第 1 段约 1.5 h，第 2 段约 0.5 h）。4 次轮询均无失败 |
| 提示 §0：COMMITTED 且驱动仍存活时以基线加 1 再运行轮询，直至第 1 批结束；任一批不是 COMMITTED 时报告后停，不再轮询、不干预驱动 | 0002 后以基线 14 起第 2 段；0003 非 COMMITTED，停。未起第 3 段，未另开 SSH，未向驱动发送信号 |
| 提示 §0：因驱动不存在退出时，报告最后一次观测（进度、日志尾部、stderr、账本 status）后停 | 见 §3.2、§5、附表 R2、R3、R6 |
| 附言第 4 条：五批提交与驱动退出分开记；不为补一句退出结论额外开 SSH | §0 与 §2 分开写；未为退出结论另开 SSH |
| 提示 §0：轮询只读取，不写入服务器 | 轮询工具 `poll_c2.py`（543a7eb7…）只读 `/proc`、控制目录、产品目录清单与账本 RPC `status`。本会话没有向服务器写入任何内容 |

本阶段与服务器的连接合计 5 次：launch 1 次，轮询 4 次。

## 2. 驱动退出情况（与五批提交分开写）

- **驱动日志**（`driver-run-train-s02-batch-0002-1793324090620804401.stdout.log`）：第 4 次轮询时共 38 行，末行原文：`{"batch_id": "train-s02-batch-0003", "event": "driver_stop", "ledger_state": "CLOSED_RESIDUAL", "status": "FAILED_HELD_CLOSED", "t_ns": 1793330220708942896, "verification_status": "FAILED_BEFORE_JUDGEMENT"}`，即服务器时钟 11:17:00.708。
- **第 4 次轮询（11:37:15.825）**：工具对 PID 3907255 的观测为 `{"alive": false}`，没有 state / ppid / sid 字段。按 `poll_c2.py` 第 40–44 行，这表示读 `/proc/3907255/stat` 时出现 OSError，即该 PID 已不存在；若 PID 仍在而 start_ticks 不符，会带有 state 等字段。
- **驱动 stderr**：4 次轮询均为 0 B。
- **代码与未观测项**：按驱动代码（4ef75682，第 1445–1448 行），批次结果非 COMMITTED 时，驱动写 `driver_stop` 后 `run()` 返回 1。进程的实际退出码、退出时刻本次未观测。

## 3. 各批结果

### 3.1 train-s02-batch-0002：COMMITTED

**`batch_end` 行原文**（`progress.jsonl` 第 14 行，第 3 次轮询读到；`t_ns` 对应服务器时钟 10:54:18.596）：

```json
{"A_count": 37291, "S_count": 37292, "batch_id": "train-s02-batch-0002", "class_I_count": 1, "committed_bytes": 25576890368, "expect_ru_maxrss_kib": 886216, "expect_shell_seconds": 956.92, "failure": null, "future_autobot_h5_bytes": 105770061824, "h5_bytes": 25517982268, "int_form_kalman_count": 214, "kind": "batch_end", "ledger_state": "COMMITTED", "manifest_sha256": "f1141028ecbdbe814636b3be539fed00594038ddf3c9b41e3ee939658a63b512", "receipt_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json", "receipt_sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2", "records": 37292, "reservation_bytes": 32432517120, "run_tag": "run-1793324090858532204", "status": "COMMITTED", "status_label": "PASS + COMMITTED", "t_ns": 1793328858596825863, "token": "5e3dbde305b14ebca3652c817aadcb1c", "tree_state_sha256": "2965dec52696f96b3b156c20660eeeb71b6bff0677d74dede3512c424c2fa03e", "verification_status": "PASS", "verification_version": "v2.2", "verify_ru_maxrss_kib": 908920, "verify_shell_seconds": 218.71, "write_ru_maxrss_kib": 1513504, "write_shell_seconds": 1773.94}
```

**BATCH_RECEIPT 字段原文**（轮询工具从 `receipt_path` 读出）：
- `status` "COMMITTED"，`verification_status` "PASS"，`status_label` "PASS + COMMITTED"，`ledger_state` "COMMITTED"；
- `ledger_errors` null，`failure` null，`hold_error` null；
- `measured`：

```json
{"EXPECT": {"memory.peak": "12884901888", "other_reaped": null, "receipt_schema": "cl61-supervisor-receipt-v2", "shell_seconds": 956.92, "wall_seconds": 956.224251282, "worker_exit": 0, "worker_rusage": {"ru_inblock": 69222192, "ru_majflt": 243, "ru_maxrss_kib": 886216, "ru_minflt": 258772, "ru_oublock": 22392, "ru_stime_s": 13.726894, "ru_utime_s": 546.94587}}, "VERIFY": {"memory.peak": "12884901888", "other_reaped": null, "receipt_schema": "cl61-supervisor-receipt-v2", "shell_seconds": 218.71, "wall_seconds": 218.277572676, "worker_exit": 0, "worker_rusage": {"ru_inblock": 49852840, "ru_majflt": 322, "ru_maxrss_kib": 908920, "ru_minflt": 157094, "ru_oublock": 72, "ru_stime_s": 7.109895, "ru_utime_s": 80.20828}}, "WRITE": {"memory.peak": "12884901888", "other_reaped": null, "receipt_schema": "cl61-supervisor-receipt-v2", "shell_seconds": 1773.94, "wall_seconds": 1773.284115544, "worker_exit": 1, "worker_rusage": {"ru_inblock": 170819096, "ru_majflt": 4547, "ru_maxrss_kib": 1513504, "ru_minflt": 5966007, "ru_oublock": 50290048, "ru_stime_s": 100.190827, "ru_utime_s": 861.474285}}}
```

**逐条核对（据此把基线更新为 14）**：
- **批次身份**：batch_id 0002，为顺序 0002 → 0003 → 0004 → 0005 → 0001 的第一个；run_tag 为本次 `run-1793324090858532204`；token 5e3dbde3… 与第 1、2 次轮询中 ACTIVE 的 token 相同。
- **基线行**：第 3 次轮询中 `progress.jsonl` 的前 13 行与本地基线副本 `progress.jsonl.server`（074964ee…）逐行相同；batch_id 无重复。
- **回执**：status / verification_status / status_label / ledger_state 如上，三个 error 字段均为 null。
- **账本**：token 5e3dbde3… 为 COMMITTED，actual_written_bytes 25,576,890,368，等于 `committed_bytes`；autobot_h5 的 committed_bytes 由 439,482,978,304 增至 465,059,868,672，增量正好是这个数。
- **驱动**：读到这一行时仍存活。

**产品目录**（第 3、4 次轮询相同，16 个文件，合计 25,576,843,740 B）：0.h5 25,517,982,268；checker.stderr 654；checker.stdout.json 5,349,733；checker_plan.json 1,482；expected_set.json 11,463,019；file_list.pkl 18,721,385；full_sample.json 1,873,213；gate_report.json 1,268；identities.json 181,100；native.log 3,937,828；provenance.jsonl 17,274,475；supervisor_receipt.json 7,258；supervisor_receipt_expect.json 6,530；supervisor_receipt_verify.json 6,854；verification.json 36,400；writer_identity.json 273。

**阶段时刻**（驱动日志，服务器时钟）：
- batch_start 10:01:36.525；
- WRITE 10:01:36.745–10:31:10.685，returncode 1，killed_by_parent null，exit_proof ok；
- EXPECT 10:31:10.746–10:47:07.670，returncode 0，exit_proof ok；
- VERIFY 10:47:08.342–10:50:47.049，returncode 0，exit_proof ok；
- batch_end 10:54:18.655。

**一项观测（不作推断）**：WRITE 的 `worker_exit` 为 1，EXPECT、VERIFY 为 0，该批仍判为 PASS + COMMITTED。驱动代码对这种情形有专门的接受条件：`write_accept`（4ef75682，第 456–458 行）的说明是「WRITE exit 1 is accepted only when the writer finished and its sole failure is the bound checker rejecting the product against its expectation」。本地留存的 v4 阶段 C 轮询（`cl75_driver_v4\stage_c\evidence\polls\poll_020.json`）中，12 个 COMMITTED/PASS 批里有 0013、0019 两批 WRITE `worker_exit` 也是 1，dev-v1 亦然。三个角色的 `memory.peak` 12,884,901,888 在那批记录中也普遍出现。该项不属于提示与附言列出的停止条件；回执、账本与字节数彼此一致，因此未停。

### 3.2 train-s02-batch-0003：FAILED_HELD_CLOSED / CLOSED_RESIDUAL（未提交）

**`batch_end` 行原文**（`progress.jsonl` 第 15 行，第 4 次轮询读到；`t_ns` 对应服务器时钟 11:17:00.300）：

```json
{"A_count": null, "S_count": null, "batch_id": "train-s02-batch-0003", "class_I_count": null, "committed_bytes": null, "expect_ru_maxrss_kib": null, "expect_shell_seconds": null, "failure": "Stop: exit proof failed after WRITE", "future_autobot_h5_bytes": 73421365248, "h5_bytes": null, "int_form_kalman_count": null, "kind": "batch_end", "ledger_state": "CLOSED_RESIDUAL", "manifest_sha256": null, "receipt_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json", "receipt_sha256": "9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f", "records": null, "reservation_bytes": 32348696576, "run_tag": "run-1793324090858532204", "status": "FAILED_HELD_CLOSED", "status_label": "FAILED_BEFORE_JUDGEMENT + CLOSED_RESIDUAL", "t_ns": 1793330220300080207, "token": "611e9a08aea748da82d08b5ffd6a941d", "tree_state_sha256": null, "verification_status": "FAILED_BEFORE_JUDGEMENT", "verification_version": null, "verify_ru_maxrss_kib": null, "verify_shell_seconds": null, "write_ru_maxrss_kib": null, "write_shell_seconds": 1356.61}
```

**BATCH_RECEIPT 字段原文**：

```json
{"failure": "Stop: exit proof failed after WRITE", "hold_error": null, "ledger_errors": [], "ledger_state": "CLOSED_RESIDUAL", "measured": {"WRITE": {"shell_seconds": 1356.61}}, "status": "FAILED_HELD_CLOSED", "status_label": "FAILED_BEFORE_JUDGEMENT + CLOSED_RESIDUAL", "verification_status": "FAILED_BEFORE_JUDGEMENT"}
```

**核对**：
- 批次身份：batch_id 0003，为 0002 之后的下一批，顺序相符；run_tag 为本次 run_tag；token 611e9a08… 与第 3 次轮询中 ACTIVE 的 token 相同。
- 前 14 行：与第 3 次轮询逐行相同。
- 一致性：`batch_end` 行与回执的 status / ledger_state / failure 一致；账本 token 611e9a08… 为 CLOSED_RESIDUAL。
- 结论：该批不是 COMMITTED，按规则停。

**驱动日志中本批的事件原文**（第 4 次轮询的非心跳尾部，服务器时钟）：
- 10:54:18.675 `batch_start`，future_autobot_h5_bytes 73,421,365,248；
- 10:54:18.792 `shell_start`，role WRITE，plan_sha256 16ae6ec0412bae62bcf085ea552b46588ce2c4118a5a3878d7a119823db4b21c，unit `h5-train-s02-batch-0003-22dd2d1e`，wall_seconds 21600；
- 11:16:55.407 `shell_end`，role WRITE，**returncode -9**，**killed_by_parent null**；
- 11:16:55.437 `exit_proof`，role WRITE，**ok false**；
- 11:17:00.708 `batch_end`，failure "Stop: exit proof failed after WRITE"，ledger_state CLOSED_RESIDUAL，status FAILED_HELD_CLOSED，verification_status FAILED_BEFORE_JUDGEMENT；
- 11:17:00.708 `driver_stop`（同上字段）。

**账本**：token 611e9a08…，task `cl63-train-s02-batch-0003-autobot-full`：
- reserved 32,348,696,576（等于 launch 四闸 future_items 中 0003 的 32,348,696,576）；
- 第 3 次轮询时 ACTIVE，written 0 → 第 4 次轮询时 **CLOSED_RESIDUAL，actual_written_bytes 25,492,054,016**；
- autobot_h5 committed_bytes 465,059,868,672 → 490,551,922,688（增量 25,492,054,016）；
- inflight_unwritten_bytes 33,422,438,400 → 1,073,741,824；
- 非终态行只剩旧 held 973eb53b…。

**产品目录 `train-s02-batch-0003-autobot-full`**（第 4 次轮询，7 个文件，合计 25,492,032,726 B）：0.h5 25,450,915,281；file_list.pkl 18,037,402；full_sample.json 1,931,715；identities.json 191,300；native.log 3,763,824；provenance.jsonl 17,192,931；writer_identity.json 273。其中没有 `supervisor_receipt.json`。对照：0002 在 WRITE 结束后的第 2 次轮询中已有 `supervisor_receipt.json`（7,258 B）。

**驱动代码中 WRITE exit proof 的条件**（只读本地副本 4ef75682，用于说明字段含义，不推断服务器上哪一项不成立）：
- `make_proof`（第 429–452 行）：`ok` = `D.exit_proof(unit, outer, output_root, …)['ok']`，且 WRITE supervisor receipt 存在并 `plan_sha256` 相符，且该回执的 `cgroup_final["memory.swap.peak"]` 为 "0"；
- 第 866–867 行：`ok` 为 false 时，抛出 `Stop('exit proof failed after WRITE')`。

**未观测的项**（轮询工具不读，须另批只读核查才能看到）：
- 服务器上 BATCH_RECEIPT 的 `steps.exit_proof_WRITE.result`，即哪一项条件不成立；
- `steps.shell_WRITE` 的 `last_line` 与 `stderr_tail`；
- returncode -9 的来源；
- cgroup 与内核记录。

本报告不对第 3 批失败的原因作推断。

**同时刻的其他观测**（只记录，不推断与本批的关系）：第 4 次轮询的 `nvidia-smi` 中 GPU 进程除 Xorg 与 gnome-shell 外，还有其他账户的 `…/envs/minddrive/bin/python`（PID 3968060，6046MiB）与 `CarlaUE4-Linux-Shipping`（PID 3969997，7423MiB），显存 13723MiB / 32607MiB，GPU-Util 55%，P1。第 1–3 次轮询中只有 Xorg 与 gnome-shell，157MiB，0%，P8。

### 3.3 train-s02-batch-0004、0005、0001：未开始

依据（第 4 次轮询）：
- 驱动日志末行为 0003 的 `driver_stop`，此后没有任何 `batch_start`；
- `progress.jsonl` 共 15 行，其中没有这三批；
- 账本非终态行只剩旧 held，`run_tokens` 中也没有这三批；
- 产品目录 `train-s02-batch-0004/0005/0001-autobot-full` 不在工具读到的清单中，即不存在；
- 控制目录顶层只新增 `train-s02-batch-0002`、`train-s02-batch-0003` 两项。

## 4. 账本 status 中本次各 token 的状态变化

见附表 R3（launch 时与 4 次轮询逐次列出）。要点：
- **0002（5e3dbde3…）**：无 → ACTIVE（第 1、2 次）→ COMMITTED（第 3、4 次，written 25,576,890,368）。
- **0003（611e9a08…）**：无 → ACTIVE（第 3 次）→ CLOSED_RESIDUAL（第 4 次，written 25,492,054,016）。
- **旧 held（973eb53b…）**：始终 HELD，reserved 1,073,741,824，written 0。
- **其他行**：每次轮询的 `ledger.ok` 均为 true；`non_terminal` 中除上述外没有其他行。

## 5. 驱动日志非心跳尾部与 stderr

- 4 次轮询的非心跳尾部原文与末行原文见附表 R6。日志行数依次为 5 / 15 / 32 / 38。
- stderr 日志 `driver-run-train-s02-batch-0002-1793324090620804401.stderr.log` 每次都是 0 B。
- 第 1 次轮询的尾部中，有一行（服务器时钟 10:01:36.483）被工具截为末尾 1,500 字符，事件名不可见。该行可见部分为 dev-v1 的 resume 证据，位于 `driver_start` 与 `batch_start` 之间。
- 控制目录中始终没有 `START_REFUSED_*` 文件。

## 6. dev-v1 残留目录每次观测未变

4 次轮询中 `dev-v1-autobot-full` 的清单（文件名与大小）与第 1 次逐项相同：14 个文件，合计 22,548,758,476 B。这个合计与 launch 时记录的 logical_file_bytes 相同。这只是名字与大小的比较，不是 tree_state 核验（附表 R4）。

## 7. 证据文件

- **轮询证据**：`cl83_4_c2_tools\evidence\polls\` 共 4 个文件，SHA 见附表 R1。
- **两段轮询工具的控制台输出**：未写入证据目录，原文见附表 R8。
- **launch 证据**：`evidence\launch\attempt_01\` 的 6 个文件在轮询结束后复核，SHA 与启动报告 §9.1 相同。
- **整棵证据树**：轮询结束后对 `cl83_2_c2_tools\evidence\`、`cl83_3_c2_tools\evidence\`、`cl83_4_c2_tools\evidence\` 再做一次逐文件比较（以 launch 前的快照为基准）：
  - v0.83.2、v0.83.3 逐项相同，清单 SHA 仍为 702d19f1… 与 622076ea…；
  - v0.83.4 只新增 `launch\attempt_01\` 下 6 个文件与 `polls\` 下 4 个文件，没有消失或改变。
- **其他文件**：工具、驱动、配置、提示、附言、启动报告及其附件的 SHA 均未变；`cl83_4_c2_tools` 下没有 `__pycache__`。

## 8. 停止

按提示 §0（「任一批不是 COMMITTED……报告后停，不再轮询、不干预驱动」「因驱动不存在退出：报告最后一次观测后停」）与批准附言，本报告交付后即停。以下均未做，也不在本次批准范围内：
- 起新的轮询段、另开 SSH；
- 向服务器写入任何内容；
- 处理第 3 批残留；
- 重新启动驱动；
- dev 残留验收、训练集冻结、训练。

以下各项须由用户另行裁定：
- 是否对第 3 批做只读核查（例如读取其 BATCH_RECEIPT 的 `steps`）；
- 第 3 批 CLOSED_RESIDUAL 残留（written 25,492,054,016 B）如何处理；
- 第 3、4、5、1 批是否以及如何续跑。

---

## 附表（由脚本从 `evidence\polls\poll_NNN.json` 与 launch 证据直接生成）

### 附表 R1：`evidence\polls\` 全部文件

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `poll_001.json` | 52977 | `bc642cb1b97427b825fd9c90f39518cc2504dc6e8dc2cc6deff2705969653da1` |
| `poll_002.json` | 53960 | `820a9652c6babbbc4f8503b65b54e57a00267b8f1f86b50219afeb8fb5f56daa` |
| `poll_003.json` | 57365 | `743e1be3644358c4b073117d7829d37219d03a9910c6603c80da16d115d4da89` |
| `poll_004.json` | 59054 | `44414615cb2d01c155b012dce3c9604dbf5e75b4ff4841bd4d8ed3f3f76ae6fe` |

### 附表 R2：逐次轮询（本机时刻为工具记录的 `local_utc` 换算到 +08:00；服务器时钟取远端 `t_ns` 与 `date`）

| poll | 本机发起 | 服务器时钟 | SSH 退出码 | 驱动 | progress 行数 | 驱动日志行数 | stderr 字节 | 账本 ok |
|---|---|---|---|---|---|---|---|---|
| 1 | 10:09:39.919 | 10:05:42.196（2026-10-30T10:05:42 CST +0800） | 0 | 存活：state S，ppid 1，sid 3907255 | 13 | 5 | 0 | True |
| 2 | 10:39:41.164 | 10:35:43.464（2026-10-30T10:35:43 CST +0800） | 0 | 存活：state S，ppid 1，sid 3907255 | 13 | 15 | 0 | True |
| 3 | 11:09:41.792 | 11:05:44.265（2026-10-30T11:05:44 CST +0800） | 0 | 存活：state S，ppid 1，sid 3907255 | 14 | 32 | 0 | True |
| 4 | 11:41:13.192 | 11:37:15.825（2026-10-30T11:37:15 CST +0800） | 0 | 不存活：{"alive": false} | 15 | 38 | 0 | True |

### 附表 R3：账本 status 中本次相关 token 的状态（launch 一行取 launch 的 `ledger_status`，其后各行取轮询的 `ledger`）

| 观测 | 0002 `5e3dbde3…` | 0003 `611e9a08…` | 旧 held `973eb53b…` | 非终态行数 | inflight_unwritten_bytes | autobot_h5 committed / reserved |
|---|---|---|---|---|---|---|
| launch（09:07:08） | —（无此 token） | —（无此 token） | HELD，reserved 1073741824，written 0 | 1 | 1073741824 | 439482978304 / 1073741824 |
| poll 1（10:05:42.196） | ACTIVE，reserved 32432517120，written 0 | —（无此 token） | HELD，reserved 1073741824，written 0 | 2 | 33506258944 | 439482978304 / 33506258944 |
| poll 2（10:35:43.464） | ACTIVE，reserved 32432517120，written 0 | —（无此 token） | HELD，reserved 1073741824，written 0 | 2 | 33506258944 | 439482978304 / 33506258944 |
| poll 3（11:05:44.265） | COMMITTED，reserved 32432517120，written 25576890368 | ACTIVE，reserved 32348696576，written 0 | HELD，reserved 1073741824，written 0 | 2 | 33422438400 | 465059868672 / 33422438400 |
| poll 4（11:37:15.825） | COMMITTED，reserved 32432517120，written 25576890368 | CLOSED_RESIDUAL，reserved 32348696576，written 25492054016 | HELD，reserved 1073741824，written 0 | 1 | 1073741824 | 490551922688 / 1073741824 |

说明：轮询的 `run_tokens` 只含 `progress.jsonl` 各行的 token，`non_terminal` 含全部 ACTIVE / HELD 行；某批进行中时，其 token 只出现在 `non_terminal`。

### 附表 R4：dev-v1 残留目录每次观测（`products["dev-v1-autobot-full"]`，名字与大小；不是 tree_state 核验）

| poll | 文件数 | 大小合计 | 与 poll 1 的清单逐项相同 |
|---|---|---|---|
| 1 | 14 | 22548758476 | True |
| 2 | 14 | 22548758476 | True |
| 3 | 14 | 22548758476 | True |
| 4 | 14 | 22548758476 | True |

poll 1 的清单原文：`[["0.h5", 22508087979], ["checker.stderr", 654], ["checker.stdout.json", 4705887], ["checker_plan.json", 1047], ["file_list.pkl", 16504979], ["full_sample.json", 1029030], ["gate_report.json", 1258], ["identities.json", 145750], ["native.log", 3447955], ["provenance.jsonl", 14788605], ["supervisor_receipt.json", 7179], ["supervisor_receipt_verify.json", 6430], ["verification.json", 31450], ["writer_identity.json", 273]]`

### 附表 R5：各次轮询的产品目录清单（C-2 五批与 dev-v1 之外的项不在工具观测范围内）

- poll 1：`dev-v1-autobot-full` 14 个文件 22548758476 B；`train-s02-batch-0002-autobot-full` 5 个文件 4972331649 B
  - `train-s02-batch-0002-autobot-full`：`[["0.h5", 4966944335], ["full_sample.json", 1873213], ["identities.json", 181100], ["provenance.jsonl", 3332728], ["writer_identity.json", 273]]`
- poll 2：`dev-v1-autobot-full` 14 个文件 22548758476 B；`train-s02-batch-0002-autobot-full` 12 个文件 25565330937 B
  - `train-s02-batch-0002-autobot-full`：`[["0.h5", 25517982268], ["checker.stderr", 654], ["checker.stdout.json", 5349733], ["checker_plan.json", 1482], ["file_list.pkl", 18721385], ["full_sample.json", 1873213], ["gate_report.json", 1268], ["identities.json", 181100], ["native.log", 3937828], ["provenance.jsonl", 17274475], ["supervisor_receipt.json", 7258], ["writer_identity.json", 273]]`
- poll 3：`dev-v1-autobot-full` 14 个文件 22548758476 B；`train-s02-batch-0002-autobot-full` 16 个文件 25576843740 B；`train-s02-batch-0003-autobot-full` 5 个文件 14672365484 B
  - `train-s02-batch-0002-autobot-full`：`[["0.h5", 25517982268], ["checker.stderr", 654], ["checker.stdout.json", 5349733], ["checker_plan.json", 1482], ["expected_set.json", 11463019], ["file_list.pkl", 18721385], ["full_sample.json", 1873213], ["gate_report.json", 1268], ["identities.json", 181100], ["native.log", 3937828], ["provenance.jsonl", 17274475], ["supervisor_receipt.json", 7258], ["supervisor_receipt_expect.json", 6530], ["supervisor_receipt_verify.json", 6854], ["verification.json", 36400], ["writer_identity.json", 273]]`
  - `train-s02-batch-0003-autobot-full`：`[["0.h5", 14660349929], ["full_sample.json", 1931715], ["identities.json", 191300], ["provenance.jsonl", 9892267], ["writer_identity.json", 273]]`
- poll 4：`dev-v1-autobot-full` 14 个文件 22548758476 B；`train-s02-batch-0002-autobot-full` 16 个文件 25576843740 B；`train-s02-batch-0003-autobot-full` 7 个文件 25492032726 B
  - `train-s02-batch-0002-autobot-full`：`[["0.h5", 25517982268], ["checker.stderr", 654], ["checker.stdout.json", 5349733], ["checker_plan.json", 1482], ["expected_set.json", 11463019], ["file_list.pkl", 18721385], ["full_sample.json", 1873213], ["gate_report.json", 1268], ["identities.json", 181100], ["native.log", 3937828], ["provenance.jsonl", 17274475], ["supervisor_receipt.json", 7258], ["supervisor_receipt_expect.json", 6530], ["supervisor_receipt_verify.json", 6854], ["verification.json", 36400], ["writer_identity.json", 273]]`
  - `train-s02-batch-0003-autobot-full`：`[["0.h5", 25450915281], ["file_list.pkl", 18037402], ["full_sample.json", 1931715], ["identities.json", 191300], ["native.log", 3763824], ["provenance.jsonl", 17192931], ["writer_identity.json", 273]]`

### 附表 R6：各次轮询的驱动日志非心跳尾部原文（工具取最后 12 行非心跳、非 supervisor_line 的行，每行截取末尾 1,500 字符）

#### poll 1（服务器时钟 10:05:42.196；日志 `driver-run-train-s02-batch-0002-1793324090620804401.stdout.log` 共 5 行）

````
{"config_sha256": "b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f", "driver_pid": 3907255, "driver_ppid_at_start": 1, "driver_sid": 3907255, "driver_version": "cl75-serial-v4.1", "event": "driver_start", "execution_list": ["train-s02-batch-0002", "train-s02-batch-0003", "train-s02-batch-0004", "train-s02-batch-0005", "train-s02-batch-0001"], "run_tag": "run-1793324090858532204", "start": "train-s02-batch-0002", "t_ns": 1793324090858540580, "through": "train-s02-batch-0001"}
d0f9e526b1d3541a2f38cf5159e46", "output_root": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full", "recorded_residual": {"actual_allocated_bytes": 22548795392, "entry_count": 15, "file_count": 14, "logical_file_bytes": 22548758476, "tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46"}, "recorded_tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46", "ruling_id": "CL83-C2-RESUME-EXCEPTION-dev-v1", "ruling_record": {"bytes": 2662, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/RESUME_EXCEPTION_RULING_dev-v1.json", "sha256_bound": "790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87", "sha256_read": "790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87"}, "ruling_source_0": {"bytes": 2031, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/APPROVAL_NOTE_CL_v0_83.md", "sha256_bound": "6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8", "sha256_read": "6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8"}, "ruling_source_1": {"bytes": 4981, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/PROMPT_CL_v0_83_driver_v4_1_local.md", "sha256_bound": "de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152", "sha256_read": "de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152"}, "token": "9e73a61cde494566b926dd8424c1418b"}}, "t_ns": 1793325696482973542}
{"batch_id": "train-s02-batch-0002", "event": "batch_start", "future_autobot_h5_bytes": 105770061824, "run_tag": "run-1793324090858532204", "t_ns": 1793325696525227169}
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "37fa6f374ae9738134993016a674a728869961770682d36d42b2bd36bfcf592a", "role": "WRITE", "t_ns": 1793325696745251410, "unit": "h5-train-s02-batch-0002-705a4cb7", "wall_seconds": 21600}
````

末行原文：

````
{"batch_id": "train-s02-batch-0002", "event": "supervisor_line", "role": "WRITE", "row": {"kind": "worker_started", "landlock_abi": 4, "worker_pid_in_namespace": 2}, "t_ns": 1793325697074111416}
````

stderr `driver-run-train-s02-batch-0002-1793324090620804401.stderr.log`：0 B，尾部原文 `""`。

#### poll 2（服务器时钟 10:35:43.464；日志 `driver-run-train-s02-batch-0002-1793324090620804401.stdout.log` 共 15 行）

````
{"config_sha256": "b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f", "driver_pid": 3907255, "driver_ppid_at_start": 1, "driver_sid": 3907255, "driver_version": "cl75-serial-v4.1", "event": "driver_start", "execution_list": ["train-s02-batch-0002", "train-s02-batch-0003", "train-s02-batch-0004", "train-s02-batch-0005", "train-s02-batch-0001"], "run_tag": "run-1793324090858532204", "start": "train-s02-batch-0002", "t_ns": 1793324090858540580, "through": "train-s02-batch-0001"}
d0f9e526b1d3541a2f38cf5159e46", "output_root": "/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full", "recorded_residual": {"actual_allocated_bytes": 22548795392, "entry_count": 15, "file_count": 14, "logical_file_bytes": 22548758476, "tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46"}, "recorded_tree_state_sha256": "c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46", "ruling_id": "CL83-C2-RESUME-EXCEPTION-dev-v1", "ruling_record": {"bytes": 2662, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/RESUME_EXCEPTION_RULING_dev-v1.json", "sha256_bound": "790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87", "sha256_read": "790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87"}, "ruling_source_0": {"bytes": 2031, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/APPROVAL_NOTE_CL_v0_83.md", "sha256_bound": "6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8", "sha256_read": "6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8"}, "ruling_source_1": {"bytes": 4981, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/ruling/PROMPT_CL_v0_83_driver_v4_1_local.md", "sha256_bound": "de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152", "sha256_read": "de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152"}, "token": "9e73a61cde494566b926dd8424c1418b"}}, "t_ns": 1793325696482973542}
{"batch_id": "train-s02-batch-0002", "event": "batch_start", "future_autobot_h5_bytes": 105770061824, "run_tag": "run-1793324090858532204", "t_ns": 1793325696525227169}
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "37fa6f374ae9738134993016a674a728869961770682d36d42b2bd36bfcf592a", "role": "WRITE", "t_ns": 1793325696745251410, "unit": "h5-train-s02-batch-0002-705a4cb7", "wall_seconds": 21600}
{"batch_id": "train-s02-batch-0002", "event": "shell_end", "killed_by_parent": null, "returncode": 1, "role": "WRITE", "t_ns": 1793327470685617902}
{"batch_id": "train-s02-batch-0002", "event": "exit_proof", "ok": true, "role": "WRITE", "t_ns": 1793327470717174825}
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "f89f399e060f6a02acee478e1f55a1e3f8ed93ada47c1e9fc2da10067706522b", "role": "EXPECT", "t_ns": 1793327470746610748, "unit": "h5-train-s02-batch-0002-eecad20b", "wall_seconds": 21600}
````

末行原文：

````
{"batch_id": "train-s02-batch-0002", "event": "supervisor_line", "role": "EXPECT", "row": {"kind": "worker_started", "landlock_abi": 4, "worker_pid_in_namespace": 2}, "t_ns": 1793327471068681176}
````

stderr `driver-run-train-s02-batch-0002-1793324090620804401.stderr.log`：0 B，尾部原文 `""`。

#### poll 3（服务器时钟 11:05:44.265；日志 `driver-run-train-s02-batch-0002-1793324090620804401.stdout.log` 共 32 行）

````
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "37fa6f374ae9738134993016a674a728869961770682d36d42b2bd36bfcf592a", "role": "WRITE", "t_ns": 1793325696745251410, "unit": "h5-train-s02-batch-0002-705a4cb7", "wall_seconds": 21600}
{"batch_id": "train-s02-batch-0002", "event": "shell_end", "killed_by_parent": null, "returncode": 1, "role": "WRITE", "t_ns": 1793327470685617902}
{"batch_id": "train-s02-batch-0002", "event": "exit_proof", "ok": true, "role": "WRITE", "t_ns": 1793327470717174825}
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "f89f399e060f6a02acee478e1f55a1e3f8ed93ada47c1e9fc2da10067706522b", "role": "EXPECT", "t_ns": 1793327470746610748, "unit": "h5-train-s02-batch-0002-eecad20b", "wall_seconds": 21600}
{"batch_id": "train-s02-batch-0002", "event": "shell_end", "killed_by_parent": null, "returncode": 0, "role": "EXPECT", "t_ns": 1793328427670321821}
{"batch_id": "train-s02-batch-0002", "event": "exit_proof", "ok": true, "role": "EXPECT", "t_ns": 1793328427701247246}
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "ec32b22bf154f1e980715819ee1076a3a4cc1b2e7446c296aa6a4887208057db", "role": "VERIFY", "t_ns": 1793328428342148139, "unit": "h5-train-s02-batch-0002-36eeaad8", "wall_seconds": 21600}
{"batch_id": "train-s02-batch-0002", "event": "shell_end", "killed_by_parent": null, "returncode": 0, "role": "VERIFY", "t_ns": 1793328647049700765}
{"batch_id": "train-s02-batch-0002", "event": "exit_proof", "ok": true, "role": "VERIFY", "t_ns": 1793328647078626349}
{"batch_id": "train-s02-batch-0002", "event": "batch_end", "failure": null, "ledger_state": "COMMITTED", "status": "COMMITTED", "t_ns": 1793328858655167774, "verification_status": "PASS"}
{"batch_id": "train-s02-batch-0003", "event": "batch_start", "future_autobot_h5_bytes": 73421365248, "run_tag": "run-1793324090858532204", "t_ns": 1793328858675015938}
{"batch_id": "train-s02-batch-0003", "event": "shell_start", "plan_sha256": "16ae6ec0412bae62bcf085ea552b46588ce2c4118a5a3878d7a119823db4b21c", "role": "WRITE", "t_ns": 1793328858792959850, "unit": "h5-train-s02-batch-0003-22dd2d1e", "wall_seconds": 21600}
````

末行原文：

````
{"batch_id": "train-s02-batch-0003", "event": "supervisor_line", "role": "WRITE", "row": {"kind": "heartbeat", "memory_current_max": 12884901888, "swap_current_max": 0, "t_ns": 1793329449887619589}, "t_ns": 1793329449887724516}
````

stderr `driver-run-train-s02-batch-0002-1793324090620804401.stderr.log`：0 B，尾部原文 `""`。

#### poll 4（服务器时钟 11:37:15.825；日志 `driver-run-train-s02-batch-0002-1793324090620804401.stdout.log` 共 38 行）

````
{"batch_id": "train-s02-batch-0002", "event": "shell_end", "killed_by_parent": null, "returncode": 0, "role": "EXPECT", "t_ns": 1793328427670321821}
{"batch_id": "train-s02-batch-0002", "event": "exit_proof", "ok": true, "role": "EXPECT", "t_ns": 1793328427701247246}
{"batch_id": "train-s02-batch-0002", "event": "shell_start", "plan_sha256": "ec32b22bf154f1e980715819ee1076a3a4cc1b2e7446c296aa6a4887208057db", "role": "VERIFY", "t_ns": 1793328428342148139, "unit": "h5-train-s02-batch-0002-36eeaad8", "wall_seconds": 21600}
{"batch_id": "train-s02-batch-0002", "event": "shell_end", "killed_by_parent": null, "returncode": 0, "role": "VERIFY", "t_ns": 1793328647049700765}
{"batch_id": "train-s02-batch-0002", "event": "exit_proof", "ok": true, "role": "VERIFY", "t_ns": 1793328647078626349}
{"batch_id": "train-s02-batch-0002", "event": "batch_end", "failure": null, "ledger_state": "COMMITTED", "status": "COMMITTED", "t_ns": 1793328858655167774, "verification_status": "PASS"}
{"batch_id": "train-s02-batch-0003", "event": "batch_start", "future_autobot_h5_bytes": 73421365248, "run_tag": "run-1793324090858532204", "t_ns": 1793328858675015938}
{"batch_id": "train-s02-batch-0003", "event": "shell_start", "plan_sha256": "16ae6ec0412bae62bcf085ea552b46588ce2c4118a5a3878d7a119823db4b21c", "role": "WRITE", "t_ns": 1793328858792959850, "unit": "h5-train-s02-batch-0003-22dd2d1e", "wall_seconds": 21600}
{"batch_id": "train-s02-batch-0003", "event": "shell_end", "killed_by_parent": null, "returncode": -9, "role": "WRITE", "t_ns": 1793330215407990779}
{"batch_id": "train-s02-batch-0003", "event": "exit_proof", "ok": false, "role": "WRITE", "t_ns": 1793330215437763666}
{"batch_id": "train-s02-batch-0003", "event": "batch_end", "failure": "Stop: exit proof failed after WRITE", "ledger_state": "CLOSED_RESIDUAL", "status": "FAILED_HELD_CLOSED", "t_ns": 1793330220708625129, "verification_status": "FAILED_BEFORE_JUDGEMENT"}
{"batch_id": "train-s02-batch-0003", "event": "driver_stop", "ledger_state": "CLOSED_RESIDUAL", "status": "FAILED_HELD_CLOSED", "t_ns": 1793330220708942896, "verification_status": "FAILED_BEFORE_JUDGEMENT"}
````

末行原文：

````
{"batch_id": "train-s02-batch-0003", "event": "driver_stop", "ledger_state": "CLOSED_RESIDUAL", "status": "FAILED_HELD_CLOSED", "t_ns": 1793330220708942896, "verification_status": "FAILED_BEFORE_JUDGEMENT"}
````

stderr `driver-run-train-s02-batch-0002-1793324090620804401.stderr.log`：0 B，尾部原文 `""`。

### 附表 R7：各次轮询的控制目录顶层清单与 GPU 进程行

- poll 1：控制目录顶层 23 项，相对 launch 时（`driver_started.control_listing`，22 项）新增 `["train-s02-batch-0002"]`，消失 `[]`；GPU 行 `["\|  0%   37C    P8             15W /  600W \|     157MiB /  32607MiB \|      0%      Default \|", "\|    0   N/A  N/A            2027      G   /usr/lib/xorg/Xorg                        4MiB \|", "\|    0   N/A  N/A         3337544      G   /usr/bin/gnome-shell                    123MiB \|"]`
- poll 2：控制目录顶层 23 项，相对 launch 时（`driver_started.control_listing`，22 项）新增 `["train-s02-batch-0002"]`，消失 `[]`；GPU 行 `["\|  0%   37C    P8             15W /  600W \|     157MiB /  32607MiB \|      0%      Default \|", "\|    0   N/A  N/A            2027      G   /usr/lib/xorg/Xorg                        4MiB \|", "\|    0   N/A  N/A         3337544      G   /usr/bin/gnome-shell                    123MiB \|"]`
- poll 3：控制目录顶层 24 项，相对 launch 时（`driver_started.control_listing`，22 项）新增 `["train-s02-batch-0002", "train-s02-batch-0003"]`，消失 `[]`；GPU 行 `["\|  0%   36C    P8             14W /  600W \|     157MiB /  32607MiB \|      0%      Default \|", "\|    0   N/A  N/A            2027      G   /usr/lib/xorg/Xorg                        4MiB \|", "\|    0   N/A  N/A         3337544      G   /usr/bin/gnome-shell                    123MiB \|"]`
- poll 4：控制目录顶层 24 项，相对 launch 时（`driver_started.control_listing`，22 项）新增 `["train-s02-batch-0002", "train-s02-batch-0003"]`，消失 `[]`；GPU 行 `["\| 30%   53C    P1            221W /  600W \|   13723MiB /  32607MiB \|     55%      Default \|", "\|    0   N/A  N/A            2027      G   /usr/lib/xorg/Xorg                        4MiB \|", "\|    0   N/A  N/A         3337544      G   /usr/bin/gnome-shell                    123MiB \|", "\|    0   N/A  N/A         3968060      C   ...117/envs/minddrive/bin/python       6046MiB \|", "\|    0   N/A  N/A         3969997    C+G   ...Linux/CarlaUE4-Linux-Shipping       7423MiB \|"]`

### 附表 R8：两段轮询工具的控制台输出原文（本会话后台外壳捕获；工具退出时打印的 JSON 即 `new` 与 `measured`）

#### 第 1 段

````
VPN_AT_POLL_START 2026-10-30T09:39:39.684+08:00 status=Connected
CWD D:\Codex\2026-10-23\task-5\cl83_4_c2_tools
POLL_SEGMENT_1_START 2026-10-30T09:39:39.726+08:00 args=1800 6 13
{"poll": 3, "server_date": "2026-10-30T11:05:44 CST +0800", "progress_lines": 14, "driver_alive": true, "new": [{"A_count": 37291, "S_count": 37292, "batch_id": "train-s02-batch-0002", "class_I_count": 1, "committed_bytes": 25576890368, "expect_ru_maxrss_kib": 886216, "expect_shell_seconds": 956.92, "failure": null, "future_autobot_h5_bytes": 105770061824, "h5_bytes": 25517982268, "int_form_kalman_count": 214, "kind": "batch_end", "ledger_state": "COMMITTED", "manifest_sha256": "f1141028ecbdbe814636b3be539fed00594038ddf3c9b41e3ee939658a63b512", "receipt_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json", "receipt_sha256": "c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2", "records": 37292, "reservation_bytes": 32432517120, "run_tag": "run-1793324090858532204", "status": "COMMITTED", "status_label": "PASS + COMMITTED", "t_ns": 1793328858596825863, "token": "5e3dbde305b14ebca3652c817aadcb1c", "tree_state_sha256": "2965dec52696f96b3b156c20660eeeb71b6bff0677d74dede3512c424c2fa03e", "verification_status": "PASS", "verification_version": "v2.2", "verify_ru_maxrss_kib": 908920, "verify_shell_seconds": 218.71, "write_ru_maxrss_kib": 1513504, "write_shell_seconds": 1773.94}], "measured": {"train-s02-batch-0002": {"measured": {"EXPECT": {"memory.peak": "12884901888", "other_reaped": null, "receipt_schema": "cl61-supervisor-receipt-v2", "shell_seconds": 956.92, "wall_seconds": 956.224251282, "worker_exit": 0, "worker_rusage": {"ru_inblock": 69222192, "ru_majflt": 243, "ru_maxrss_kib": 886216, "ru_minflt": 258772, "ru_oublock": 22392, "ru_stime_s": 13.726894, "ru_utime_s": 546.94587}}, "VERIFY": {"memory.peak": "12884901888", "other_reaped": null, "receipt_schema": "cl61-supervisor-receipt-v2", "shell_seconds": 218.71, "wall_seconds": 218.277572676, "worker_exit": 0, "worker_rusage": {"ru_inblock": 49852840, "ru_majflt": 322, "ru_maxrss_kib": 908920, "ru_minflt": 157094, "ru_oublock": 72, "ru_stime_s": 7.109895, "ru_utime_s": 80.20828}}, "WRITE": {"memory.peak": "12884901888", "other_reaped": null, "receipt_schema": "cl61-supervisor-receipt-v2", "shell_seconds": 1773.94, "wall_seconds": 1773.284115544, "worker_exit": 1, "worker_rusage": {"ru_inblock": 170819096, "ru_majflt": 4547, "ru_maxrss_kib": 1513504, "ru_minflt": 5966007, "ru_oublock": 50290048, "ru_stime_s": 100.190827, "ru_utime_s": 861.474285}}}, "status": "COMMITTED", "verification_status": "PASS", "status_label": "PASS + COMMITTED", "ledger_state": "COMMITTED", "ledger_errors": null, "failure": null, "hold_error": null}}}
POLL_PROCESS_EXIT 0
POLL_SEGMENT_1_END 2026-10-30T11:09:42.666+08:00

[exited with code 0]
````

#### 第 2 段

````
VPN_AT_POLL_START 2026-10-30T11:11:12.849+08:00 status=Connected
CWD D:\Codex\2026-10-23\task-5\cl83_4_c2_tools
POLL_SEGMENT_2_START 2026-10-30T11:11:12.891+08:00 args=1800 6 14
{"poll": 4, "server_date": "2026-10-30T11:37:15 CST +0800", "progress_lines": 15, "driver_alive": false, "new": [{"A_count": null, "S_count": null, "batch_id": "train-s02-batch-0003", "class_I_count": null, "committed_bytes": null, "expect_ru_maxrss_kib": null, "expect_shell_seconds": null, "failure": "Stop: exit proof failed after WRITE", "future_autobot_h5_bytes": 73421365248, "h5_bytes": null, "int_form_kalman_count": null, "kind": "batch_end", "ledger_state": "CLOSED_RESIDUAL", "manifest_sha256": null, "receipt_path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json", "receipt_sha256": "9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f", "records": null, "reservation_bytes": 32348696576, "run_tag": "run-1793324090858532204", "status": "FAILED_HELD_CLOSED", "status_label": "FAILED_BEFORE_JUDGEMENT + CLOSED_RESIDUAL", "t_ns": 1793330220300080207, "token": "611e9a08aea748da82d08b5ffd6a941d", "tree_state_sha256": null, "verification_status": "FAILED_BEFORE_JUDGEMENT", "verification_version": null, "verify_ru_maxrss_kib": null, "verify_shell_seconds": null, "write_ru_maxrss_kib": null, "write_shell_seconds": 1356.61}], "measured": {"train-s02-batch-0003": {"measured": {"WRITE": {"shell_seconds": 1356.61}}, "status": "FAILED_HELD_CLOSED", "verification_status": "FAILED_BEFORE_JUDGEMENT", "status_label": "FAILED_BEFORE_JUDGEMENT + CLOSED_RESIDUAL", "ledger_state": "CLOSED_RESIDUAL", "ledger_errors": [], "failure": "Stop: exit proof failed after WRITE", "hold_error": null}}}
POLL_PROCESS_EXIT 0
POLL_SEGMENT_2_END 2026-10-30T11:41:14.464+08:00

[exited with code 0]
````
