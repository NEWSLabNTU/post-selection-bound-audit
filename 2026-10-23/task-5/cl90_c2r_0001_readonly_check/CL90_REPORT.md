# CL v0.90 P3 报告：C-2R 第 0001 批失败的一次性只读核查

执行日期 2026-10-31。依据优先级：P2 附言（8f815848…）> fix2 附言（2dc70fd2…）> fix 附言（bcac418d…）> P1 附言（bde2403f…）> 提示（fa3c3979…）。

时间未特别标注的都是服务器时钟（CST，+0800），由 `t_ns` 换算；毫秒截断。本机时钟单独标「本机」。本报告只陈述读到的内容及其能或不能说明什么，不判断失败原因，不给未来失败概率，不给路线建议。

## 0. 摘要

- **一次 SSH，已成功。** `evidence\check\attempt_01`：退出码 0，stdout 63,882 B、49 行、0 行不可解析，末行 `done`，13 节全部 `ran`，stderr 0 B。未重试，未另开连接。
- **计数结论：可比性不足，不能据此排除或归因。** 三个祖先的 `oom_kill` 与 CL87 相同（slice 11、user@ 10、app.slice 10）。缺少生命周期连续性证明、基线时的计数语义和第 0001 批的实际 cgroup 记录，所以不能写「没增加」那一类结论（§2）。
- **同期变化的计数：** `memory.events` 的 `max` 三级都增加 33,864（714,714 → 748,578）。这不是 `oom_kill`，也不能定位到第 0001 批。
- **回执：** 全文取得，SHA 等于 c8a2e2e0…。`returncode` -9，`killed_by_parent` null，`exit_proof` ok false（字段见 §3）。
- **产物：** 产物根存在，8 个常规文件，`checker_plan.json` 存在。`supervisor_receipt*.json`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json` 都确认不存在。
- **验收入口：** 当前配置的 `acceptance` 没有第 0001 批。未调用验收，缺项见 §5。
- **本账号看不到的部分：** 系统与内核日志只可见本账号条目，`dmesg` 无权。这些位置「未找到」不等于没有发生。
- **未做：** EXPECT、VERIFY、残留验收、重跑；未改资源、账本或产物。读取脚本未向服务器写文件。

## 1. 绑定与执行记录

### 1.1 绑定（全写比较，全部相符）

| 文件 | SHA-256 |
|---|---|
| `APPROVAL_NOTE_CL_v0_90_P2.md` | 8f81584820375403f037ade3c1cca78cd39740143d8a60a13d6bdc1d0e9ca98e |
| `remote_c2r_0001_readonly_fix2.py`（= stdin） | 607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b |
| `run_c2r_0001_readonly_fix2.py` | ae3def295893001c7ddd61b30e9661fc5ed1abb29466b0d38408a5424ea5ab46 |
| `APPROVAL_NOTE_CL_v0_90_P1_fix2.md` | 2dc70fd2084b43b95b630e31f7ca7b56889ba3d89b50e9d50e73b494435c0c9c |
| `APPROVAL_NOTE_CL_v0_90_P1_fix.md` | bcac418db20cce4d756b74f508a0c8cc648611e915423b3f6be017eba5e529d8 |
| `APPROVAL_NOTE_CL_v0_90_P1.md` | bde2403f2366ee22f16e27d799e12a5d1b4a541a088136c3ec007ac704621d43 |
| `PROMPT_CL_v0_90_c2r_0001_readonly_check.md` | fa3c39798c123b17a69d5df8e8b82e033f825e9d568355cc7607e2193d9a537d |

SSH 前三个主文件又核了一次。runner 第 2 步也在两次运行中都通过：29 项绑定相等，清单 `code_files` 11/11，身份与 `poll_011` 一致，token 扫描无命中，`py_compile` 通过。

### 1.2 现场确认与 SSH

| 步骤 | 本机时间 | 结果 |
|---|---|---|
| 不带 `--confirmed` 扫描 | 09:20:59–09:21:08 | 退出码 5，无 attempt 目录，`problems` []，`scan_20261031T012058.966928.json` |
| 用户确认 | — | 原话逐字记入 `PAYLOAD.json` 的 `confirmation_verbatim`，并见 §8 |
| 带 `--confirmed` 扫描 | 09:31:21 起 | `problems` []，VPN Connected，路由经 `NEWSLAB442`（本机地址 192.168.42.5），到服务器 TCP 0 条，`scan_20261031T013121.234636.json` |
| SSH | 09:31:33.050–09:31:35.427 | 退出码 0，`note` null |

- 两次扫描都列出 WSL 进程（`wsl.exe`、`wslhost.exe`），第二次的 PID 与第一次不同。用户确认它们属于仅本地任务。ssh 系列客户端 0 个；命令行含服务器地址或账号的进程 0 个。
- 服务器侧首行 09:27:35.361，`done` 行 09:27:36.124。由起止时刻夹出：本机比服务器快 237.69 s 至 239.30 s。
- 既有证据清单（五个目录）SSH 前后都是 1e0d0ab94ef5e873ce490346a7475579f2e09ad53dc9e0ed4e0a5587fb4773b5。

### 1.3 证据文件

| 文件（`evidence\` 下） | 字节 | SHA-256 |
|---|---|---|
| `check\attempt_01\stdout.jsonl` | 63,882 | 344a3ccf132093f6312fadb9783f15a4f90dc5b7a0998808d448501a139b8eff |
| `check\attempt_01\stderr.txt` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `check\attempt_01\PAYLOAD.json` | 21,390 | b70d910ce0ca7bc6c564c71d0814844f0c06f68c5d9fe7759f030a0799eac144 |
| `check\attempt_01\attempt.json` | 544 | 848ac9097945c9a741d37cfd77a00306373f753f38887d17e180719e51b6ebc8 |
| `check\attempt_01\SSH_EXIT.json` | 1,893 | 4bf2ce84b826ca6bb1517de80fe842a7faa1f49ea218f6d3a304288cccf017b7 |
| `check\attempt_01\stdin.sha256` | 65 | ce083fa129bd212db8809b47350e5f2a2e7d6ab2cf20fb7778b56df6dc1ed469 |
| `local_scan\scan_20261031T012058.966928.json` | 48,225 | 0ef4d4087a44c8d50b423a661781156a08f6e846555e90bcf8522baf380f46d7 |
| `local_scan\scan_20261031T013121.234636.json` | 48,482 | e65580ccb4802b7b5043b2796011328afb1440808348cd930924df53e0b5d230 |

下文「第 N 行」指 `stdout.jsonl` 的行。

## 2. OOM 计数结论（提示 §4.1）

### 2.1 结论

**可比性不足：不能据此排除或归因。**

- 三个祖先的 `oom_kill` 增量都是 0，所以不落入「有增加」。
- 「没增加」要求四个前提同时成立，其中连续性、历史语义和第 0001 批覆盖三项未闭合（§2.3），所以也不落入。
- 不写「该范围内没有新增内核 OOM 杀进程」，不写「排除内存问题」，也不反证为 oomd 所致。

### 2.2 计数（基线：CL87 stdout 第 68–70 行，10-30 14:20:31；本次：第 19–21 行，10-31 09:27:35）

| 字段 | user-1000090.slice | user@1000090.service | app.slice |
|---|---|---|---|
| `memory.events` low | 0 → 0 | 0 → 0 | 0 → 0 |
| high | 0 → 0 | 0 → 0 | 0 → 0 |
| max | 714,714 → 748,578（+33,864） | 714,714 → 748,578（+33,864） | 714,714 → 748,578（+33,864） |
| oom | 152 → 152 | 152 → 152 | 152 → 152 |
| **oom_kill** | **11 → 11（+0）** | **10 → 10（+0）** | **10 → 10（+0）** |
| oom_group_kill | 0 → 0 | 0 → 0 | 0 → 0 |
| `memory.events.local` 六字段 | 全 0 → 全 0 | 全 0 → 全 0 | 全 0 → 全 0 |
| `memory.swap.events` high / max | 0 / 0 → 0 / 0 | 0 / 0 → 0 / 0 | 0 / 0 → 0 / 0 |
| fail | 14,708 → 14,708 | 154 → 154 | 13 → 13 |

- 没有任何字段小于基线。按裁定，这不能排除重置后又增加。
- `max` +33,864 发生在两次读取之间，这段时间还有 0003-r2、0004、0005 和该账号的其他进程，不能定位到第 0001 批。
- `oom_kill` 不等于全部内存问题，增量 0 也不用于推断 -9 的来源。

### 2.3 可比性逐级

| 前提 | 观测 | 能支持什么 | 状态 |
|---|---|---|---|
| 同一 boot | boot_id 两次都是 7658771b-7493-4a22-b3c4-0ed353b1a808（第 7 行）。两次 `/proc/uptime` 差 68,824.63 s，与 `date` 差约 68,824 s 相合 | 两次读取在同一 boot 内 | **已核** |
| 路径 | 三级路径都来自已校验的 `ControlGroup`，与基线和 uid 模板相同（第 12–14、18 行） | 路径文本相同；不证明目录未被重建 | 已核（仅路径文本） |
| 生命周期 | 见下表。CL87 未读 `InvocationID`、`ActiveEnterTimestamp`，无基线 | 三个单元当前这次激活开始于 CL87 之前（10-13 00:05:20，早 17 天） | **辅助证据，不足以证明连续** |
| 内存控制器计数状态 | 未读，本次也不扩查。按裁定，控制器可被关闭和重新启用，路径不变也不能证明未重置 | 无 | **未证** |
| 层级计数语义 | 当前挂载选项 `rw,nsdelegate,memory_recursiveprot`，无 `memory_localevents`（第 11 行）。CL87 未读挂载选项 | 当前读取是层级语义；基线时的语义无直接证据 | **当前已核，历史未证** |
| 第 0001 批 WRITE 在范围内 | 见 §2.4 | 分级见 §2.4 | **覆盖未证** |

| 单元 | ActiveState | ActiveEnterTimestamp | Monotonic（µs） | InvocationID |
|---|---|---|---|---|
| `user-1000090.slice` | active | Tue 2026-10-13 00:05:20 CST | 5298417762821 | 994d48420be24a8d8e5a6471530eb679 |
| `user@1000090.service` | active | Tue 2026-10-13 00:05:20 CST | 5298417896426 | d2d520fb5ea9421a83f1ad85fc462829 |
| `app.slice` | active | Tue 2026-10-13 00:05:20 CST | 5298417892477 | 946ad3d25d964c44954a74d9091adc8a |

- 三个 `blank_fields` 都为空。
- 用 boot 起始（uptime 推得 08-12 16:18:22.947）加 Monotonic，三者都算到 10-13 00:05:20，与 `ActiveEnterTimestamp` 相合。这只说明两个字段自洽。
- `InvocationID` 只是本次观测，今后可作基线，不能回溯证明此前未变。

### 2.4 每个祖先的覆盖范围与判断

第 0001 批没有记录 scope 实际 cgroup 的直接证据：
- `supervisor_receipt.json` 确认不存在，所以没有回执里的 `cgroup` 字段。
- 单元已 `not-found`，`ControlGroup=`、`Slice=` 为空（第 32 行）。
- 日志 JSON（第 42 行）的 `_SYSTEMD_CGROUP` 是用户管理器自身的 `…/user@1000090.service/init.scope`，`_SYSTEMD_USER_SLICE=-.slice` 同样属于发日志的进程，都不是该 scope 的位置。

现有的间接证据：
- 日志由 `systemd[1722553]` 发出（`_SYSTEMD_UNIT=user@1000090.service`），`USER_UNIT` 为本单元，`USER_INVOCATION_ID` 4b44e14d0bdd43329854234ba53b4625。CL87 记录的用户管理器也是 PID 1722553（只比了 PID，没比 start ticks）。
- 命令没有 `--slice`（回执 `serial.runs.WRITE.command`）。
- P1 §3 的 11 份同形历史回执都落在 `app.slice` 之下，但都不是本批。

| 祖先 | 覆盖 | `oom_kill` 增量 | 第 0001 批是否在内 | 判断 |
|---|---|---|---|---|
| `user-1000090.slice` | 该账号的会话和用户管理器。本次 SSH 就在 `session-20885.scope`（第 10 行） | +0 | 由「用户管理器的单元」间接支持；无直接记录 | 可比性不足 |
| `user@1000090.service` | 用户管理器及其全部单元 | +0 | 同上 | 可比性不足 |
| `app.slice` | 用户管理器 `app.slice` 下的单元 | +0 | 只有其他批次的同形历史支持 | 可比性不足 |

基线 slice 与 user@ 相差 1（11 对 10），本次仍相差 1。把这个差值读成「发生在 user@ 之外」需要历史语义成立，这里只记数字。

## 3. 第 0001 批回执与 exit_proof（第 24 行 base64 解码，SHA 与登记值 c8a2e2e0… 相等）

### 3.1 字段原文

`steps.shell_WRITE`（00:01:29.030）：
```json
{"killed_by_parent": null, "last_line": {"kind": "heartbeat", "memory_current_max": 12884901888, "swap_current_max": 0, "t_ns": 1793376082388564061}, "returncode": -9, "stderr_tail": "Running scope as unit: h5-train-s02-batch-0001-202935bb.scope\n"}
```

`steps.exit_proof_WRITE.result`（00:01:29.598）：
```json
{"attempts": 2, "ok": false, "outer_pid_alive": false, "product_references": [], "receipt_plan_sha256_matches": false, "scope_members": [], "swap_peak_zero": false, "systemctl_show": "LoadState=not-found\nActiveState=inactive"}
```

`steps.hold`（00:01:29.629）：
```json
{"actual_written_bytes": 10810093568, "reserved_bytes": 14026940416, "state": "HELD", "token": "675f6a5dba724b13a7c382cb01884083"}
```

`steps.close_held`（00:01:31.686）：
```json
{"artifact_id": "26266035a907499eadc49cc20947376d", "committed_residual_bytes": 10810093568, "files_modified_or_deleted": false, "released_unused_bytes": 3216846848, "residual": {"actual_allocated_bytes": 10810093568, "entry_count": 9, "file_count": 8, "logical_file_bytes": 10810069986, "tree_state_sha256": "25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0"}, "state": "CLOSED_RESIDUAL", "token": "675f6a5dba724b13a7c382cb01884083", "worker_exit_proof": {"current_pid_start_ticks": null, "mode": "PID_START_IDENTITY_EXITED", "worker_pid": 2067865, "worker_start_ticks": 685283870}}
```

顶层与 `serial.runs.WRITE`：
- `status` FAILED_HELD_CLOSED；`failure` "Stop: exit proof failed after WRITE"；`verification_status` FAILED_BEFORE_JUDGEMENT；`ledger_state` CLOSED_RESIDUAL；`ledger_unsettled` false；`ledger_errors` []。
- `elapsed_seconds` 550.1；`measured.WRITE.shell_seconds` 547.38；`reservation_bytes` 14,026,940,416。
- `steps` 依次为 `budget_four_gates`、`reserve`、`authorize_write`、`mkdir`、`shell_WRITE`、`exit_proof_WRITE`、`hold`、`close_held`。
- `outer` `{"pid": 2067865, "start_ticks": 685283870}`；`line_count` 56；`wall_seconds` 21600；`receipt_path` `…/train-s02-batch-0001-autobot-full/supervisor_receipt.json`。
- 命令的资源参数：`MemoryMax=12884901888`、`MemorySwapMax=0`、`TasksMax=64`、`CPUQuota=100%`。
- `lines_tail` 三个心跳（00:01:02.365、00:01:12.377、00:01:22.388）的 `memory_current_max` 都是 12,884,901,888，与 `MemoryMax` 数值相同，`swap_current_max` 都是 0。驱动日志只留了一个心跳：23:57:12，11,302,879,232。

### 3.2 能说明 / 不能说明

- -9 是被等待的外层进程的退出状态。`killed_by_parent=null` 只说明驱动自己的两条杀进程路径没有执行。
- `receipt_plan_sha256_matches`、`swap_peak_zero` 为 false，与本次「回执确认不存在」一致，但按 `make_proof`（`serial_driver.py` 第 432–434 行），回执缺失、不可解析或字段不符都会得到 false。
- 心跳数值与 `MemoryMax` 相同，这与 -9 是否有关，现有证据不能说明。最后一次心跳到 `shell_end` 之间的 6.642 s 内，只有用户管理器的 `Consumed` 一条记录。

### 3.3 与旧 0003（CL87）逐项对照（只列异同，不推断原因相同）

| 项 | 0001 | 旧 0003 | 异同 |
|---|---|---|---|
| `status` / `failure` / `verification_status` / `ledger_state` | FAILED_HELD_CLOSED / exit proof failed after WRITE / FAILED_BEFORE_JUDGEMENT / CLOSED_RESIDUAL | 同左 | 同 |
| `returncode` / `killed_by_parent` | -9 / null | -9 / null | 同 |
| 资源参数 | 12884901888、SwapMax 0、Tasks 64、CPU 100% | 同左 | 同 |
| `ok` / `outer_pid_alive` / `scope_members` / `product_references` | false / false / [] / [] | 同左 | 同 |
| `receipt_plan_sha256_matches` / `swap_peak_zero` | false / false | 同左 | 同 |
| `systemctl_show` | not-found / inactive | 同左 | 同 |
| **`attempts`** | **2** | **1** | **异** |
| `shell_end` 到 `exit_proof` | 0.568 s | 0.030 s | 异 |
| `worker_exit_proof.mode` | PID_START_IDENTITY_EXITED | 同左 | 同 |
| 尾部心跳 `memory_current_max` | 12,884,901,888 | 12,884,901,888 | 同 |
| `shell_seconds` | 547.38 | 1,356.61 | 异 |
| 用户日志 CPU 用时 | 6min 10.461s | 14min 48.965s | 异 |
| `Consumed` 行与 `shell_end` 的先后 | 晚 0.021 s（00:01:29.051 对 .030） | 早 0.107 s（11:16:55.300 对 .407） | 异 |
| 最后心跳到 `shell_end` | 6.642 s | 4.531 s | 异 |
| `line_count` | 56 | 137 | 异 |
| 预留 / 残留字节 | 14,026,940,416 / 10,810,093,568 | 32,348,696,576 / 25,492,054,016 | 异 |
| 残留文件数 | 8 | 7 | 异 |
| **`checker_plan.json`** | **存在** | **观测时未见** | **异** |
| `supervisor_receipt.json`、`checker.*`、`gate_report.json` | 确认不存在 | 观测时未见 | 同（都没有） |
| 可读日志内 oom 关键词 | 未找到 | 未找到 | 同（都受权限限制） |
| `-k`、oomd 查询 | `-- No entries --`，退出码 1、1 | `-- No entries --`，退出码 1、0 | oomd 退出码异 |
| `dmesg` | Operation not permitted | 同左 | 同 |
| 第 0001 批本次未读的项 | oomd 配置、进程扫描、`memory.peak`、`memory.pressure`、swap 快照 | CL87 读过 | 无法对照 |

## 4. 产物状态

`PROD` = `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full`。**产物根存在**（dir，非符号链接，mode 0o40755，mtime 00:00:55.201），因此「产物根不存在」的异常**未触发**。

| 名 | size | blocks×512 | mtime | 状态 |
|---|---|---|---|---|
| `writer_identity.json` | 273 | 4,096 | 23:52:24.458 | 只 stat |
| `full_sample.json` | 805,872 | 806,912 | 23:52:24.521 | 只 stat |
| `identities.json` | 70,800 | 73,728 | 23:52:24.585 | 只 stat |
| `0.h5` | 10,791,865,942 | 10,791,870,464 | 23:59:58.707 | 只 stat，未读，未哈希 |
| `provenance.jsonl` | 7,306,464 | 7,307,264 | 23:59:58.708 | 只 stat，未读 |
| `native.log` | 1,378,111 | 1,380,352 | 23:59:58.708 | 只 stat |
| `file_list.pkl` | 8,641,325 | 8,642,560 | 00:00:00.221 | 只 stat，未反序列化 |
| `checker_plan.json` | 1,199 | 4,096 | 00:00:55.201 | 全文，SHA 7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22 |

8 个都是常规文件，nlink 1，mode 0o100644，非符号链接。

| 点名项 | 状态 |
|---|---|
| `supervisor_receipt*.json` | `confirmed_absent` |
| `checker.*` | `confirmed_absent` |
| `gate_report.json` | `confirmed_absent` |
| `expected_set.json` | `confirmed_absent` |
| `verification.json` | `confirmed_absent` |

**`named_hash_summary`：** `complete: true`，但 `files_attempted` 0、`bytes_read` 0。这只表示这个空哈希组的检查做完了，不表示证据齐全。`checker_plan.json` 单独判断：全文取得，`complete: true`。

**位置：** 按 `run_full_autobot_h5.py` 第 251–291 行，写出顺序依次是 `writer_identity`、`full_sample`、`identities`、原生写入、`native.log`、`file_list.pkl`、`checker_plan.json`，然后运行检查器，再写 `checker.stdout.json`、`checker.stderr`。本批文件止于 `checker_plan.json`，所以只能写：**可能处于写入后段或后续核对附近。** `checker_plan.json` 的 mtime 比 `shell_end` 早 33.8 s。

**checker_plan：** `mode` READ_ONLY_PRODUCTION，`model_window_frames` 81，`target_artifact.sha256` 0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486。该值未与现存 `0.h5` 比对（`0.h5` 不读）。

**残留数字（只是算术相符）：**
- 逻辑字节合计 10,810,069,986，等于 `residual.logical_file_bytes`。
- 文件 blocks×512 合计 10,810,089,472，加目录 4,096 为 10,810,093,568，等于 `residual.actual_allocated_bytes`、`committed_residual_bytes` 和账本 `actual_written_bytes`。
- `tree_state_sha256` 未重算，不声称当前仍等于 25a1e50d…。

**账本（第 48 行）：** token 675f6a5d… 行 `CLOSED_RESIDUAL`，actual 10,810,093,568，reserved 14,026,940,416，`token_row_state` present。`stages.autobot_h5`：cap 1,100,000,000,000，committed 573,636,825,088，fixed 4,294,967,296，reserved 1,073,741,824。committed 等于本批 `reserve` 时的 562,826,731,520 加本批残留。服务器配置 SHA 0dc9a652…，等于绑定值。

## 5. 验收条件表（沿用 P1 §4 的编号与行号；未调用验收）

路径简写同 `P1_LOCAL_FINDINGS.md`。「正常」= 正常提交；「验收」= `accept_residual`。

| # | 条件 | 来源行 | 正常 | 验收 | P2 后本批证据状态 |
|---|---|---|---|---|---|
| 1 | WRITE 综合退出证明 `ok` | `SD` 864–867、429–452；`DP` 133–150 | 要求 | 不要求 | 已产生，false（§3.1） |
| 2 | WRITE 回执存在且 plan 相符 | `SD` 432–433 | 要求 | 不要求 | **确认不存在**；`receipt_plan_sha256_matches` false |
| 3 | `memory.swap.peak == "0"` | `SD` 434 | 要求 | 不要求 | 回执不存在；`swap_peak_zero` false |
| 4 | `returncode == 0` 或 `train_write_accept` | `SD` 869–874、456–474、483–485 | 要求 | 不要求 | -9；`steps` 中无 `write_accept` |
| 5 | EXPECT 退出证明且 rc 0 | `SD` 875–885 | 要求 | 改为 ACCEPT_EXPECT | 未启动 |
| 6 | `judge_expected` PASS | `SD` 886–892；`VR` 152、157、240 | 要求 | 要求 | `expected_set.json` 确认不存在 |
| 7 | VERIFY 退出证明且 rc 0 | `SD` 893–904、436–449 | 要求 | 改为 ACCEPT_VERIFY | 未启动 |
| 8 | 文件数 ≤ 16、无非常规、单文件 ≤ 预留 | `DP` 238–268；`SD` 493 | 要求 | 不要求 | 已存在：8 个常规文件，最大 10,791,865,942 ≤ 14,026,940,416 |
| 9 | WRITE / VERIFY 回执无 OOM、无 swap | `DP` 249–255、261；`SD` 494–495 | 要求 | 不要求 | 回执不存在 |
| 10 | `WORKER_EXIT_0` 且 `verification_status` PASS | `SD` 494–495、1564 | 要求 | 要求 ACCEPT_VERIFY PASS | `verification.json` 确认不存在；状态 FAILED_BEFORE_JUDGEMENT |
| 11 | `write_pair` | `SD` 491–492 | 要求 | 不要求 | 回执与 `gate_report.json` 都确认不存在 |
| 12 | EXPECT 回执 `WORKER_EXIT_0` 且 clean | `SD` 497–499、325–333、1556、1562–1563 | 要求 | 要求 | 不存在 |
| 13 | 两次快照相等、allocated ≤ 预留、commit | `SD` 911–925 | 要求 | 不要求 | 未到该步 |
| 14 | `cfg['acceptance']` 含该批且字段相符 | `SD` 1474–1479 | 不适用 | 要求 | **缺：只有 0008；服务器配置 SHA 等于绑定值** |
| 15 | 配置登记的 `close_receipt` SHA 相符 | `SD` 1492 | 不适用 | 要求 | **缺：本批无此绑定** |
| 16 | 产物目录存在且非符号链接 | `SD` 1496–1497 | 不适用 | 要求 | 已存在（第 33 行 `dir`） |
| 17 | close_held 字段相符、residual 等于期望和当前 `tree_state` | `SD` 1503–1510 | 不适用 | 要求 | 记录已存在（token、CLOSED_RESIDUAL、`files_modified_or_deleted` false、residual）；**当前 `tree_state` 未计算** |
| 18 | 账本 CLOSED_RESIDUAL、actual == committed、task / root 相符 | `SD` 1514–1523 | 不适用 | 要求 | 已存在：都是 10,810,093,568；task 与 root 相同 |
| 19 | `worker_exit_proof.mode` | `SD` 1524–1525 | 不适用 | 要求 | 已存在：`PID_START_IDENTITY_EXITED`，PID 2067865 |
| 20 | 无进程引用产物目录 | `SD` 1517、1526–1527 | 要求 | 要求 | 00:01:29 的历史读数 []；**当前进程扫描不在清单内，未取** |
| 21 | 裁定文件（可选） | `SD` 1530–1539；`VR` 210 | 不适用 | 仅给出时 | 本任务不涉及 |
| 22 | ACCEPT_EXPECT 读 `checker_plan.json` | `ES` 171–172 | 也读 | 要求 | 已存在，SHA 7e71010c… |
| 23 | ACCEPT_VERIFY 读 `file_list.pkl`、`provenance.jsonl` | `VF` 199–200 | 也读 | 要求 | 已存在（只 stat，内容未读） |
| 24 | 验收前后产物身份不变、`tree_state` 等于期望 | `SD` 1568–1571 | 不适用 | 要求 | 未到该步 |

**缺项清单：**
1. `acceptance` 中没有 0001 条目（#14），按 `SD` 第 1474–1479 行，以 0001 的参数调用会在第 1479 行退出。
2. 没有 0001 的 `close_receipt` 绑定（#15）。
3. 配置中没有 0001 的 `expected_tree_state_sha256`。现有来源值是 `close_held.residual.tree_state_sha256` 25a1e50d…，它只是候选来源，尚未登记。
4. 当前 `tree_state`（#17、#24）和当前进程引用（#20）未取得。
5. ACCEPT_EXPECT、ACCEPT_VERIFY 的结果（#6、#10、#12）不存在，本任务也不运行。

`checker_plan.json` 存在只满足 #22 这一项前提，不等于可验收，也不据此宣布唯一方案只能重写。

## 6. 读取清单与完整性

最终 stdin SHA：`607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b`。读取命令全文见 `READ_LIST_CL90_fix2.md` §2，实际 argv 逐条在 `stdout.jsonl` 的 `argv` 字段。

| 节 | 项 | 结果 |
|---|---|---|
| `nvidia_smi` | 两条（第 1–2 行） | 完整。RTX 5090，7,251 / 32,607 MiB，GPU-Util 0%；1 个其他账号的计算进程 7,086 MiB，原样保留在证据中。时间邻近不是因果证据 |
| `binding` | 身份自查 | `identity_ok` true，`problems` [] |
| `identity_time` | uid、date、时区、boot、uptime、内核、cgroup | 完整；内核 6.8.0-136-generic，`Asia/Taipei` |
| `comparability` | 挂载选项、三级生命周期 | 完整；`blank_fields` 都为空 |
| `boot_binding` | list-boots 两条、判定 | 完整；失败 boot = 当前 boot。系统列表带权限提示 |
| `cgroup_counts` | 三级各三文件 | 完整 |
| `batch_control_dir` | 清单 3 项、回执、plan、stderr、引用表 | 完整；回执 SHA 相等；plan SHA 相等 f3734edf…；stderr SHA bdcb62fd… |
| | 回执引用表 | 13 条（on_read_list 2、out_of_bounds_not_followed 10、scope_root 1），只做文本分类，未打开 |
| `driver_logs` | stdout | 完整（27,033 B）；本批 8 行，其他 102 行只计数 |
| | stderr | 0 B；范围是整次驱动运行共享的日志，不是 0001 独有 |
| `unit_state` | scope 属性 | 完整；`LoadState=not-found`，以下值不读作运行时属性。**请求 25 项返回 22 项，`MemoryPeak`、`OOMPolicy`、`OOMScoreAdjust` 未输出** |
| `product_0001` | stat、`checker_plan`、哈希组 | 完整（见 §4） |
| `journal_user` | 关键词、单元 JSON | 完整；窗口内只有 `Consumed` 一条关键词命中；单元 JSON 2 条（`Started`、`Consumed`），无 `RESULT`、`EXIT_*` 字段 |
| `journal_system` | `-k`、oomd、用户管理器、窗口关键词 | **权限受限**（见下） |
| | `dmesg -T` | **无权限**：`dmesg: read kernel buffer failed: Operation not permitted` |
| `ledger_status` | 配置、status | 完整；响应 766,140 B，SHA b7ad9c2c…；只保留本 token 行与 `autobot_h5` 汇总 |

**权限不足与读法：**
- `journal_system` 各条的 stderr 都有 `You are currently not seeing messages from other users and the system`。`-k` 和 oomd 查询的 `-- No entries --` 只覆盖本账号可见条目。
- 这些行和 `dmesg` 行的 `complete: true` 只表示输出未被截断。`done` 的 `item_errors` {} 也不代表没有权限问题。
- 退出码 0、空组 `complete`、当前时间戳都不作历史证明。

没有路径因符号链接被拒绝，没有超限项。

## 7. 未决与需要用户裁定的事项（只列标题）

1. 第 0001 批残留（token 675f6a5d…，CLOSED_RESIDUAL）的处理。
2. OOM 证据仍为可比性不足：是否需要、以何种权限取得内核日志或其他证据。
3. 本次的三级 `InvocationID` 是否作为今后比较的基线。
4. CL92 P2：按批准附言，在本报告交付后另批。

## 8. 执行偏差与登记

- **用户确认原话（逐字）：**「已处理，VPN 已连接。其他 SSH 会话、tmux 和闲置终端均已处理；当前仍在运行的 CL v0.93（本地登记补齐，停在等待确认）与 CL v0.92 P1（本地工具准备，WSL 中运行其变异检查）均为仅本地任务，按各自批准不连接服务器，不在本次确认的阻止范围内。」
- **运行环境：** 从 PowerShell 在 cl90 目录运行 Windows Python 3.9.13；额外设了 `PYTHONIOENCODING=utf-8` 和控制台 UTF-8。这些设置不改变 stdin。
- **cl90 外的写入：** 因 900 s 超时使用后台运行，harness 在会话 `tasks\` 目录留下一份输出 `bbeii65q4.output`（runner 控制台内容，含扫描摘要）。其余文件都在 cl90 内：`evidence\check\attempt_01\`、`evidence\local_scan\` 和本报告。
- **解码：** 回执 base64 用内联 Python 在内存中解码，未落盘。解码后 SHA 等于 c8a2e2e0…。
- **旧记忆：** 会话启动时记忆索引被自动载入上下文。本次绑定值和结论都取自已核文件与证据，未使用其中的版本，也未向记忆目录写入。
- **服务器侧：** 远端脚本只做读取和一次账本 `status` RPC。一次 SSH 登录本身会产生会话记录和该 `session-20885.scope`，这不是脚本写入。
- **未验证：** `tree_state` 未重算；`0.h5` 的 SHA 未核；夹具测试未重跑（按批准，以交付证据为准）。

## 9. 停止

本报告交付后停止。`evidence\check\attempt_01` 保留原样。
