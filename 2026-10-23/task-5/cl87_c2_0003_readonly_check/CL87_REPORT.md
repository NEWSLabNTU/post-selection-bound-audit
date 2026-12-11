# CL v0.87 报告：C-2 第 3 批（train-s02-batch-0003）失败的一次性只读取证

执行日期 2026-10-30。本机时钟 UTC+08:00；服务器时间均为服务器时钟 CST（Asia/Taipei，+0800），由驱动或脚本的 `t_ns` 换算，标「服务器」；毫秒一律截断，不四舍五入，与运行报告 §3.2 的登记写法一致。

依据：提示 v2 与批准附言（附言优先）。本报告只陈述读到的内容，以及它能或不能说明什么；不对失败原因下结论，不给路线建议。

## 0. 摘要

- P1、本地工具与测试、只读审查表、一次只读 SSH 均按 v2 与附言完成。SSH 登记为 `evidence\check\attempt_01`，**远端退出码 0**，stdout 127,048 B、87 行，末行为 `done`，stderr 0 B；12 个小节全部运行，`item_errors` 为空。
- 未重试，未另开连接，未调用 `accept_residual`，未运行驱动任何模式，未向服务器写入。三个旧证据目录运行前后逐文件 SHA 不变。
- 服务器上 `BATCH_RECEIPT.json` 全文取得（14,197 B），SHA 等于登记值 9af605d4…。
- `steps.exit_proof_WRITE.result` 读数：`attempts` 1、`systemctl_show` 为 `LoadState=not-found` / `ActiveState=inactive`、`scope_members` []、`outer_pid_alive` false、`product_references` []、`receipt_plan_sha256_matches` false、`swap_peak_zero` false、`ok` false。
- 观测时（服务器 14:20:31）产物目录仍为 7 个文件，名称与大小同第 4 次轮询，**观测时未见 `supervisor_receipt.json`**。
- 故障 boot 判定为当前 boot（7658771b…）。用户日志可读；系统日志与内核日志对本账号只可见自身条目（journalctl 提示原文见 §4.10），`dmesg` 无权。在可读范围内，窗口内未找到含 oom 等关键词的行。

## 1. 绑定与执行记录

### 1.1 提示、附言、§1 依据（全 SHA 比较，全部相符）

| 文件 | SHA-256 | 结果 |
|---|---|---|
| `cl87_c2_0003_readonly_check\PROMPT_CL_v0_87_c2_0003_forensics_readonly_v2.md` | 63b8d8cea2669d7c77cc110280287f152f40489bb8ed83b710ad383a201eee11 | 相符 |
| `cl87_c2_0003_readonly_check\APPROVAL_NOTE_CL_v0_87.md` | dea298ef0f439d7534380d91532512da6fc1da0bf6be6e1fa104dbbd1b7c50b4 | 相符 |
| `cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json` | 4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79 | 相符 |
| `cl83_driver_v4_1\serial_driver.py` | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 | 相符 |
| `…\task_CL76_supplement_v1\d_parent.py` | 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03 | 相符 |
| `…\supervisor.py` | 4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f | 相符 |
| `…\run_full_autobot_h5.py` | e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f | 相符 |
| `…\v4_rules.py` | a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b | 相符 |
| `…\verify_full_h5.py` | a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd | 相符 |
| `…\expected_set.py` | 99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568 | 相符 |
| `…\ledger_client.py` | b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805 | 相符 |
| `…\shared_budget.py` | 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4 | 相符 |
| `…\base_dataset_provenance.py` | 8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6 | 相符 |
| `…\dev_filter_confirm.py` | c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0 | 相符 |
| `cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` | b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f | 相符 |
| `cl83_4_stage_c\STAGE_C_RUN_REPORT.md` | 6e5210989a692d939cc519d3f822418311fc9e8348d7aa817fdb172f19a50279 | 相符 |
| `cl83_4_c2_tools\evidence\polls\poll_003.json` | 743e1be3644358c4b073117d7829d37219d03a9910c6603c80da16d115d4da89 | 相符 |
| `cl83_4_c2_tools\evidence\polls\poll_004.json` | 44414615cb2d01c155b012dce3c9604dbf5e75b4ff4841bd4d8ed3f3f76ae6fe | 相符 |
| `cl83_4_c2_tools\evidence\launch\attempt_01\stdout.jsonl` | a938e3b71d2166e7d93e24afeeeee742e030209bc8f17a7bde04e8cea5d44eaa | 相符 |
| `cl83_4_c2_tools\poll_c2.py` | 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21 | 相符 |
| `cl83_3_stage_b\APPROVAL_NOTE_CL_v0_83_3_stage_B.md` | 6ba7c266e76798786cc76f7cff93f57f988151907316e0b17ac354b7a0f4a0f3 | 相符 |
| `cl83_4_stage_c\APPROVAL_NOTE_CL_v0_83_4_stage_C.md` | 3ec50e4da6c2292557e0cbbe7ffbb644dc84b83c408add45c3ed8a4fd3f72ae7 | 相符 |

- 清单 `code_files` 11 项与本地副本逐项全 SHA 相等，见 P1 第 9 项。
- runner 在 SSH 前又按全写比较核了一次，22 项相等，记入 `PAYLOAD.json` `step2.bindings`。
- 提示 v1（d5cda8f6…）原件保留，未使用。

### 1.2 本任务产物

| 文件 | SHA-256 |
|---|---|
| `P1_SOURCE_FINDINGS.md` | 08a9d9b7198a8d18c4ac3fb16acdf2e9a50bdf82a287a7e5ed90359d2164d57d |
| `READONLY_REVIEW_TABLE.md`（只读审查表，SSH 前写成，之后未改） | 1e7c24b430ed52f0a7dcbbb0acc6d8eff1c6b7a2d38acf0dd132cfd38a61b56b |
| `remote_forensics_0003.py`（远端脚本；**= stdin SHA**） | 0e9cfadf111e7fc3d8416e93a9d841254d847b114e2814ac9097835a22c9dcc5 |
| `run_forensics_0003.py`（runner；`EXPECTED_STDIN_SHA` 绑定上一行） | e80c95b9ae7c9eec4abab7eebd142d1b94e90c5b3551e2b77197f106c9e4efea |
| `snapshot_old_evidence.py` | ca3fc0966664c79c7884784f73f2035dbc9e1145f862c14c796ed0f6672418bf |
| `tests\test_remote_forensics_0003.py` | 0c3ccb2f4b49fd678058577dd6c2244681b5a721b8db92bd1e530c06f8d6c64d |
| `tests\test_run_forensics_0003.py` | f7b215ceed3d64d3543ee9e125ae304de6d558d2efc9304d2dcd38b0cfe730e8 |

- **禁用 token 扫描**：命中 0；`subprocess.Popen(`、`socket.socket(`、`.sendall(` 各 1 处；`open(` 只有 2 处，均为 `'rb'`；唯一发送为 `b'{"op": "status"}\n'`。
- **`py_compile`**：通过。
- **只读审查表**：保留于 `READONLY_REVIEW_TABLE.md`，逐条列出每个 `open()` 及其模式、28 条命令行、socket 发送内容与代入值校验，§6 为执行方的 13 条实现取舍。附录 A 摘其要点。

### 1.3 本地夹具测试（SSH 前）

- **远端脚本**（WSL Ubuntu 22.04，Python 3.10.12，非 root）：**51/51**。四类各有实例：
  - 成功：`writer_identity.json` 完整；
  - 缺失：`FileNotFoundError` errno 2 逐字记录，后续照常；
  - 无权限：`PermissionError(13, 'Permission denied')` 逐字记录且继续；
  - 超限：`complete: false`、`cap_hit: true`，head/tail 标记正确，2 MiB 分 32 块，逐块 SHA 相符。
  - 另覆盖：boot 未确定时第 10、11 节 skipped；`-g` 不可用时的脚本内过滤；非当前 boot 不跑 dmesg；夹具目录前后无新增或变化的条目；末行 `done`；各行 JSON 可解析。
- **runner**（Windows Python 3.9.13，注入 ssh、列表与 `which`）：**19/19**。
- 结果文件在 `evidence\local_tests\`：`remote_fixture_tests.summary.json` 4e3da47765f1815f0087c9fabc174defde10475e76f277674115b2b2ebe8277d，`runner_tests.summary.json` 520ae8fe0f5b99e1a9ba3f365c9864b4869c5d2f532f0df65afa64cfa2fd7e76。
- 测试过程中修正了远端脚本两处缺陷：`item()` 参数名冲突；`FORBIDDEN_ARGS` 未覆盖 `--opt=value`。修正后全部重跑，绑定的是修正后的最终版。

### 1.4 会前确认

- **runner 第一次运行**（不带 `--confirmed`，本机 14:22:06–14:22:17）：只读列出连接相关进程（408 个进程）、VPN、路由与 TCP 后退出 5，未建 attempt 目录。列表存于 `evidence\local_scan\scan_20261030T062206.216395.json`。
  - 精确名 ssh、plink、putty、bash、wsl、tmux 等：0 个。
  - 关键词命中 2 个：`wslservice.exe`（WSL 服务）；Claude 渲染进程（命令行功能开关串误命中）。
  - python：只有 runner 本身。
  - VPN `NEWSLAB442` 为 Connected；10.4.42.0/24 经 `NEWSLAB442`，本机地址 192.168.42.6。
  - 无到 10.4.42.243 的 TCP 连接；`ssh` 解析为 `C:\Windows\System32\OpenSSH\ssh.exe`。
- **用户在本会话中的确认原话（逐字）**：「确认 (a)(b)」。
- **runner 第二次运行**（`--confirmed "确认 (a)(b)"`，本机 14:23:32–14:23:41）：重做第 1–3 步。列表内容同上（411 个进程），存于 `scan_20261030T062332.222677.json`；额外停止条件全部不触发（`problems` []）。确认原话写入 `PAYLOAD.json` `confirmation_verbatim`。

### 1.5 SSH

- 命令行（与 `poll_c2.py` 第 22–25 行相同）：`ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -"`，stdin 为远端脚本，本地超时 900 s。
- 本机起止：14:23:41.414 → 14:24:44.088（UTC 06:23:41.414 → 06:24:44.088）。
- 服务器起止：首行 `t_ns` 为 14:20:31.103，`done` 行为 14:20:32.234（CST）。
- 本机与服务器时钟差：由起止时刻夹出，本机比服务器快 190.3 s 至 251.9 s（≈；与 CL v0.73 记录的约 236 s 相容）。
- 退出：远端退出码 **0**，`note` null；stdout 127,048 B；stderr 0 B；runner 退出码 0。

### 1.6 证据目录全部文件

| 文件 | SHA-256 |
|---|---|
| `evidence\check\attempt_01\PAYLOAD.json` | 96bc0d71786b92c0b4b01022b008954ecab4454efcbb01f21a692bc0f24774bd |
| `evidence\check\attempt_01\stdin.sha256` | d5d8eabb1167b046aae8e223337e21b18729c61c43913474d1306efb59e82d59（内容即 0e9cfadf…dcc5） |
| `evidence\check\attempt_01\stdout.jsonl` | 79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d |
| `evidence\check\attempt_01\stderr.txt` | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855（0 B） |
| `evidence\check\attempt_01\attempt.json` | 5b7537fb91439e3d69cd41423bbd9bb1cf8335937c5c2d01d3041689672beabf |
| `evidence\check\attempt_01\SSH_EXIT.json` | 8e5d39cfc4a7f5449a13f1d4c7db6937e2cd3a34b504b7d67fe7389db403afbe |
| `evidence\decoded_from_attempt_01\BATCH_RECEIPT.json`（由 stdout 的 base64 分块拼回） | 9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f（= 服务器原件，= 登记值） |
| `evidence\decoded_from_attempt_01\driver-run-train-s02-batch-0002-1793324090620804401.stdout.log`（同上） | 6fa909baddc84e2ed15e07e35eedcdc388428c6cf62b39f83cc0b64fd47f3d6a（= 服务器原件） |
| `evidence\local_scan\scan_20261030T062206.216395.json` | 7f6c6d77c63d555e4eeeee0a10f569b10f2d31749c703109cbe722a0adcecc8f |
| `evidence\local_scan\scan_20261030T062332.222677.json` | df079f657b1eeda6547f894cbdad758a01cb196f5c98ccf50d191a99add53dc7 |
| `evidence\old_evidence\BEFORE_P1.sha256` | 584103793af33e5750bbd8aa9a06d3bd6be0bf6b5d4eb439cd1f55197b27c35b |
| `evidence\old_evidence\AFTER_SSH.sha256` | 584103793af33e5750bbd8aa9a06d3bd6be0bf6b5d4eb439cd1f55197b27c35b |
| `evidence\local_tests\`（10 个文件） | remote_fixture_A.calls 947295c3…、A.stdout 077c50e8…、B.calls 30677218…、B.stdout 6fa797e6…、C.calls 0e553536…、C.stdout f1bcc204…、remote console 8b61b181…、remote summary 4e3da477…、runner console 2d4497ec…、runner summary 520ae8fe… |

### 1.7 三个旧证据目录运行前后未变

清单覆盖 `cl83_2_c2_tools\evidence\`、`cl83_3_c2_tools\evidence\`、`cl83_4_c2_tools\evidence\`，共 156 个文件，格式为逐文件 `SHA  路径`、排序。

- P1 开始前：清单 SHA 584103…c35b。
- SSH 后：逐字节相同。
- runner 在 `PAYLOAD.json`（SSH 前）与 `SSH_EXIT.json`（SSH 后）各算一次，均为 584103…c35b，`old_evidence_unchanged` true。

## 2. 提示、附言与实际产出的对应

| 要求 | 出处 | 落实 |
|---|---|---|
| 先核全 SHA，任一不符即停 | v2 §1 | §1.1，22 项全写比较相符 |
| P1 九项，逐项行号原文，标源码已证 / 列为 P2 读取项 | v2 §2 | `P1_SOURCE_FINDINGS.md`；v2 与源码行号不符处列于其附表（signal 注册第 234–235 行等），未改原提示 |
| 工具新建于本目录，不改现有文件 | v2 §3.1 | 新建 3 个脚本、2 个测试；未改任何现有文件 |
| 远端每节一行 JSON、独立 try/except、末行 done | v2 §3.1 | 实际 87 行，13 节顺序同 §3.2，末行 `done` |
| 读取上限、分块、`complete`/`cap_hit`/head-tail | v2 §3.1 | 全部有上限的输出带三标记；本次均为 `complete: true`、`cap_hit: false` |
| 命令白名单、只读保证、只读审查表、绑定 stdin SHA | v2 §3.1，附言第 4 条 | `READONLY_REVIEW_TABLE.md`；runner `EXPECTED_STDIN_SHA` = 0e9cfadf… |
| runner 五步顺序，授权行逐字，退出码 2/4/5 | v2 §3.1 | 照做；第 3 步为两次运行（§1.4） |
| 四类夹具测试 | v2 §3.1 | §1.3，51/51、19/19 |
| boot 不定则跳过依赖 boot 的日志，不回退 | 附言第 1 条 | 实现并经场景 B 测试；本次 boot 已确定，未触发 |
| dmesg 只在故障 boot = 当前 boot 时用，≤ 200 行，不可靠即跳过 | 附言第 2 条 | 已执行，返回无权（§4.11） |
| 用户日志第一条只交命中行 | 附言第 3 条 | `-g` 可用；只交 1 条命中行 |
| 受约束替换（uid、boot_id、ControlGroup） | 附言第 4 条 | 均经格式与路径校验；本次三级 ControlGroup 均 `pass` |
| 非终态按 state 计数；新增 systemd 属性不存在则原样登记 | 附言 | §4.12、§4.8 |
| 会前确认、一次 SSH、失败不另开连接 | v2 §0、§3.3，附言 | §1.4、§1.5；一次 SSH，退出码 0 |
| 交 `CL87_REPORT.md` 后停 | v2 §4，附言 | 本文件 |

## 3. P1 结论（全文见 `P1_SOURCE_FINDINGS.md`）

1. **进程层级与单元参数**：
   - 驱动 `Popen` 的直接子进程为 `systemd-run`（`d_parent.py` 第 97–98 行），`returncode` 是该 PID 的 `wait()` 结果（第 126 行），`-9` 按 Python 约定即被信号 9 终止。
   - 可能产生 `-9` 的候选，不排序：outer PID 本身收到 SIGKILL；或监督器（命名空间 PID 1）收到 SIGKILL 后经 `unshare --fork` 转发，转发行为属 util-linux 实现，本地源码不证；服务器版本为 util-linux 2.37.2。
   - 源码已证：worker 单独被信号终止时，监督器自身的返回值为正整数（0、1、2、90）。
2. **`killed_by_parent`**：只在 validation kill 与 `outer_wall_timeout` 两条路径赋值；本次调用未传 `kill_after`；传入的 wall 为 22,200 s，本批实际 1,356.6 s。`null` 只表示这两条路径未执行，不识别信号来源。
3. **退出证明**：
   - `d_parent.exit_proof` 四个条件、15 s 收敛；`make_proof` 追加 `receipt_plan_sha256_matches` 与 `swap_peak_zero`，第 450 行以综合值覆盖 `ok`。
   - 驱动日志的 `exit_proof` 事件只含 `ok`（第 451 行）；底层字段只在 `steps.exit_proof_WRITE.result` 中。
4. **supervisor 回执**：`'xb'` 写一次（第 318–322 行），之前依次为 `kill_all`、回收、`cgroup_final`、`product_listing`；信号处理只覆盖 SIGHUP/SIGTERM/SIGINT（第 234–235 行）。现有事实为「观测时未见」。
5. **驱动对输出行的记录**：
   - 非心跳行全记，心跳约每 30 行记一行；
   - `steps.shell_WRITE` 只有 `returncode`、`killed_by_parent`、`last_line`、`stderr_tail`；
   - `unit`、`command`、`outer`、起止时刻与 `lines_tail` 在 `serial.runs.WRITE`。
6. **WRITE worker 写出顺序**：`writer_identity.json` → `full_sample.json` → `identities.json` → `0.h5`/`provenance.jsonl`（原生写入） → `native.log` → `file_list.pkl` → `checker_plan.json` → `checker.stdout.json`/`checker.stderr` → `gate_report.json` → `supervisor_receipt.json`（监督器）。检查器是 WRITE worker 的子进程。
7. **账本结算**：`hold(actual = tree_state.actual_allocated_bytes)` → `close_held(worker_pid = outer.pid, worker_start_ticks = outer.start_ticks)`；`worker_exit_proof` 由服务器常驻账本生成。
8. **验收条件表**：24 行，见 P1 文件。P2 之后各行的本批证据状态更新见下表；未列的行状态不变。

| # | 条件 | P2 后本批证据状态 |
|---|---|---|
| 1 | WRITE 综合退出证明 | 已产生，结果 false（`steps.exit_proof_WRITE.result.ok` false，字段见 §4.4） |
| 2–3 | WRITE 回执存在且 `plan_sha256` 相符；`swap.peak` "0" | 观测时未见（14:20:31 产物目录无 `supervisor_receipt.json`）；`receipt_plan_sha256_matches` false、`swap_peak_zero` false |
| 8 | 文件数 ≤ 16、无非常规条目、单文件 ≤ 预留 | 已存在：P2 `stat_table`，7 个常规文件，无非常规条目，最大 `0.h5` 25,450,915,281 B。预留为 32,348,696,576（`reservation_bytes`） |
| 16 | 产物目录存在且非符号链接 | 已存在（`stat_table.dir`：type dir，`symlink` false） |
| 17 | close_held 的 `token`/`state`/`files_modified_or_deleted`/`residual` | 已存在（`steps.close_held.result`：token 611e9a08…，state CLOSED_RESIDUAL，`files_modified_or_deleted` false，`residual.tree_state_sha256` 9631bc5d…） |
| 17 | 当前 `tree_state` 等于 `residual` | 本任务未读：`tree_state` 由服务器常驻代码定义，本任务未计算。P2 读到的文件数 7、逻辑字节 25,492,032,726，文件 blocks×512 合计 25,492,049,920 加目录 4,096 等于 25,492,054,016，三数与 `residual` 相同 |
| 18 | 账本行 CLOSED_RESIDUAL；`actual_written_bytes == committed_residual_bytes` | 已存在：账本 status 611e9a08… 为 CLOSED_RESIDUAL，`actual_written_bytes` 25,492,054,016；`close_held.result.committed_residual_bytes` 25,492,054,016 |
| 19 | `worker_exit_proof.mode` | 已存在（`PID_START_IDENTITY_EXITED`，`worker_pid` 3943235，`worker_start_ticks` 680615584，`current_pid_start_ticks` null） |
| 20 | 无进程引用产物目录 | 已存在：exit proof `product_references` []；本次观测时本账号进程引用扫描 0 个。其他账号进程不在扫描范围内 |
| 22 | 产物 `checker_plan.json` | 观测时未见 |
| 23 | 产物 `file_list.pkl`、`provenance.jsonl` | 已存在（大小同第 4 次轮询；内容除 `provenance.jsonl` 末 2 行外本任务未读） |

9. **本地副本即部署代码**：11 项全部相等。

## 4. P2 逐节（以 `evidence\check\attempt_01\stdout.jsonl` 为准）

本次全部小节与条目 `complete: true`、`cap_hit: false`，没有 `error` 行，也没有 `skipped` 行。各节的取回方向：
- `native.log`：头部取 64 KiB、尾部取 64 KiB，均 `bytes_cap_hit: true`；所求的 20 行与 120 行完整取得。
- `provenance.jsonl`：尾部取 8 KiB，所求 2 行完整取得。
- `BATCH_RECEIPT.json` 与驱动 stdout 日志：各 1 块，为全文。

### 4.1 nvidia_smi（14:20:31，完整）

- GPU：RTX 5090，19,610 MiB / 32,607 MiB，GPU-Util 82%，P1。
- GPU 进程：Xorg 2027（4 MiB）；gnome-shell 3337544（123 MiB）；`/mnt/disk1/teacup1117/envs/minddrive/bin/python` 1630924（6,722 MiB）与 3968060（6,046 MiB）；`…/CarlaUE4-Linux-Shipping` 3969997（6,583 MiB）。
- 原样记录。他人作业与第 3 批的时间邻近不是因果证据。

### 4.2 identity_time（完整）

- 账号：uid / euid 1000090，用户 thsxw，主机 newslab-server243；远端 Python 3.10.22（conda-forge）。
- 时间：`date` 为 2026-10-30T14:20:31+0800 CST。`timedatectl show`：`Timezone=Asia/Taipei`、`NTP=no`、`NTPSynchronized=no`、`TimeUSec=Fri 2026-10-30 14:20:31 CST`、`RTCTimeUSec=Fri 2026-10-30 14:21:52 CST`。`/etc/timezone` 为 `Asia/Taipei`。
- 系统：内核 6.8.0-136-generic；Ubuntu 22.04.5 LTS；systemd 249（249.11-0ubuntu3.23，`+PCRE2`）。
- 工具版本：**`unshare from util-linux 2.37.2`**；`systemd-run` 249。
- 本次 boot：`boot_id` 7658771b-7493-4a22-b3c4-0ed353b1a808；`/proc/uptime` 6,818,528.28 s，据此本次 boot 起始约为 2026-08-12 16:18:22.947 CST。
- 本脚本所在 cgroup：`0::/user.slice/user-1000090.slice/session-20477.scope`。
- 内存快照：`/proc/swaps` 为 `/swapfile` 2,097,148 KiB，已用 2,097,132 KiB。`free -b`：Mem total 64,885,178,368，available 39,274,127,360；Swap total 2,147,479,552，used 2,147,463,168。均为本次观测时的快照。

### 4.3 boot_binding（完整）

- `journalctl --user --list-boots`：1 行 ` 0 7658771b74934a22b3c40ed353b1a808 Tue 2026-10-13 00:05:20 CST…Fri 2026-10-30 11:37:16 CST`。
- `journalctl --list-boots`：同一行，stderr 提示「Hint: You are currently not seeing messages from other users and the system. Users in groups 'adm', 'systemd-journal' can see all messages.」
- 判定依据：当前 boot 起始（2026-08-12 16:18:22）早于窗口起点 10:54:18；可读 list-boots 中无更晚的 boot；当前 boot 出现在两份列表中。
- 结果：**`failure_boot` = 7658771b74934a22b3c40ed353b1a808，`failure_boot_is_current` true**。第 10、11 节均以 `--boot=7658771b74934a22b3c40ed353b1a808` 显式绑定。

### 4.4 batch_control_dir（完整）

**控制目录清单**：`C/train-s02-batch-0003/` 下只有 `run-1793324090858532204/`（目录 mtime 11:17:00.183），其中 3 个文件：

| 文件 | 大小 | mtime（服务器） | 说明 |
|---|---|---|---|
| `BATCH_RECEIPT.json` | 14,197 | 11:17:00.184 | 全文取得，SHA 9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f，**等于登记值** |
| `plan_write.json` | 4,212 | 10:54:18.792 | 全文取得，SHA 16ae6ec0412bae62bcf085ea552b46588ce2c4118a5a3878d7a119823db4b21c（= 登记 plan SHA） |
| `shell_write.stderr` | 62 | 10:54:18.814 | 全文：`Running scope as unit: h5-train-s02-batch-0003-22dd2d1e.scope` |

- `C/` 顶层 24 个名字，与第 4 次轮询 `control_listing` 逐项相同。
- `C/train-s02-batch-0002/` 顶层只有 `run-1793324090858532204`。

**BATCH_RECEIPT 点名字段原文**：

`steps.shell_WRITE`（t_ns 1793330215408046293，11:16:55.408）：
```json
{"killed_by_parent": null, "last_line": {"kind": "heartbeat", "memory_current_max": 12884901888, "swap_current_max": 0, "t_ns": 1793330210876213311}, "returncode": -9, "stderr_tail": "Running scope as unit: h5-train-s02-batch-0003-22dd2d1e.scope\n"}
```

`serial.runs.WRITE`（`compact_run` 保留的字段）：
- `unit`：`h5-train-s02-batch-0003-22dd2d1e`
- `command`：`systemd-run --user --scope --unit=h5-train-s02-batch-0003-22dd2d1e -p MemoryMax=12884901888 -p MemorySwapMax=0 -p TasksMax=64 -p CPUQuota=100% -- unshare --user --map-root-user --mount --pid --fork --mount-proc -- /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I /mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1/supervisor.py /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793324090858532204/plan_write.json`
- `outer`：`{"pid": 3943235, "start_ticks": 680615584}`
- `started_unix_ns`：1793328858793010836（10:54:18.793）；`ended_unix_ns`：1793330215407912762（11:16:55.407）；时长 1,356.615 s
- `returncode` -9；`killed_by_parent` null；`wall_seconds` 21600；`plan_sha256` 16ae6ec0…；`receipt_path` `…/train-s02-batch-0003-autobot-full/supervisor_receipt.json`
- `line_count` 137
- `lines_head`：`{"kind": "worker_started", "landlock_abi": 4, "worker_pid_in_namespace": 2}`；`{"kind": "heartbeat", "memory_current_max": 9584640, "swap_current_max": 0, "t_ns": 1793328859121584372}`（10:54:19.121）
- `lines_tail`，3 个心跳：11:16:30.850、11:16:40.862、11:16:50.876，均为 `memory_current_max` 12884901888、`swap_current_max` 0
- `stderr_tail`：`Running scope as unit: h5-train-s02-batch-0003-22dd2d1e.scope\n`

`steps.exit_proof_WRITE.result`（t_ns 1793330215437783884，11:16:55.437），全部字段：
```json
{"attempts": 1, "ok": false, "outer_pid_alive": false, "product_references": [], "receipt_plan_sha256_matches": false, "scope_members": [], "swap_peak_zero": false, "systemctl_show": "LoadState=not-found\nActiveState=inactive"}
```

`steps.hold`（11:16:57.405）：`{"actual_written_bytes": 25492054016, "reserved_bytes": 32348696576, "state": "HELD", "token": "611e9a08aea748da82d08b5ffd6a941d"}`

`steps.close_held`（11:17:00.174）：
```json
{"artifact_id": "7556a083028048c9a066986af7d16b82", "committed_residual_bytes": 25492054016, "files_modified_or_deleted": false, "released_unused_bytes": 6856642560, "residual": {"actual_allocated_bytes": 25492054016, "entry_count": 8, "file_count": 7, "logical_file_bytes": 25492032726, "tree_state_sha256": "9631bc5d3c3a90d87fea1ad34752fee4708d6cc6d5987c1c94a3979df3164ae7"}, "state": "CLOSED_RESIDUAL", "token": "611e9a08aea748da82d08b5ffd6a941d", "worker_exit_proof": {"current_pid_start_ticks": null, "mode": "PID_START_IDENTITY_EXITED", "worker_pid": 3943235, "worker_start_ticks": 680615584}}
```

回执顶层其余字段：
- `status` FAILED_HELD_CLOSED；`failure` "Stop: exit proof failed after WRITE"；`verification_status` FAILED_BEFORE_JUDGEMENT；`ledger_state` CLOSED_RESIDUAL；`ledger_actual_written_bytes` 25,492,054,016；`ledger_unsettled` false；`ledger_errors` []；`hold_error` null。
- `measured` `{"WRITE": {"shell_seconds": 1356.61}}`。`run_entry` 第 1351–1358 行只在当时 `load_json` 能读出 supervisor 回执时才填 `memory.peak`/`worker_exit` 等；该函数在文件缺失与不可解析时都返回 None，回执本身也不区分这两种情况。
- `elapsed_seconds` 1361.5。
- `steps` 依次为：`budget_four_gates`（passed true）、`reserve`、`authorize_write`、`mkdir`、`shell_WRITE`、`exit_proof_WRITE`、`hold`、`close_held`。无 `write_accept`、`shell_EXPECT` 等步骤。

### 4.5 driver_logs（完整）

- `driver-run-train-s02-batch-0002-1793324090620804401.stdout.log`：11,200 B，38 行，全文取得，SHA 6fa909ba…。
- 同名 `.stderr.log`：0 B。
- `progress.jsonl`：17,451 B，共 15 行。第 14 行为 0002 的 `batch_end`（COMMITTED，receipt c00634d7…），第 15 行为 0003 的 `batch_end`（`receipt_sha256` 9af605d4…）；全文见 stdout。

**驱动日志第 3 批段，每一行**（服务器时钟）：

| 行 | 时刻 | 事件原文要点 |
|---|---|---|
| 28 | 10:54:18.675 | `batch_start`，`future_autobot_h5_bytes` 73421365248，run_tag run-1793324090858532204 |
| 29 | 10:54:18.792 | `shell_start` WRITE，unit `h5-train-s02-batch-0003-22dd2d1e`，plan 16ae6ec0…，`wall_seconds` 21600 |
| 30 | 10:54:19.121 | `supervisor_line` `{"kind": "worker_started", "landlock_abi": 4, "worker_pid_in_namespace": 2}` |
| 31 | 10:59:09.499 | `supervisor_line` heartbeat `memory_current_max` 10555289600，`swap_current_max` 0 |
| 32 | 11:04:09.887 | 同上，`memory_current_max` 12884901888，`swap_current_max` 0 |
| 33 | 11:09:10.284 | 同上，12884901888，0 |
| 34 | 11:14:10.668 | 同上，12884901888，0 |
| 35 | 11:16:55.407 | `shell_end` WRITE，`returncode` -9，`killed_by_parent` null |
| 36 | 11:16:55.437 | `exit_proof` 全文：`{"batch_id": "train-s02-batch-0003", "event": "exit_proof", "ok": false, "role": "WRITE", "t_ns": 1793330215437763666}` |
| 37 | 11:17:00.708 | `batch_end`，failure "Stop: exit proof failed after WRITE"，CLOSED_RESIDUAL，FAILED_HELD_CLOSED，FAILED_BEFORE_JUDGEMENT |
| 38 | 11:17:00.708 | `driver_stop`（同上字段） |

- 驱动日志第 3 批段中未见 `supervisor_exit` 或 `supervisor_error` 行；`worker_started` 是唯一的非心跳 supervisor 行。
- 驱动日志中最后一次记录的心跳为第 34 行。回执 `lines_tail` 的最后一行为 11:16:50.876 的心跳。

### 4.6 product_0003（完整）

`H5/train-s02-batch-0003-autobot-full/`：目录 mtime/ctime 11:16:26.882，mode 0o40755，nlink 2，blocks×512 4,096。各条目 `lstat`（均为常规文件，nlink 1，mode 0o100644，非符号链接，ctime 等于 mtime）：

| 名 | size | blocks×512 | mtime（服务器） | 第 4 次轮询 size | 相同 |
|---|---|---|---|---|---|
| 0.h5 | 25,450,915,281 | 25,450,921,984 | 11:16:25.436 | 25,450,915,281 | 是 |
| file_list.pkl | 18,037,402 | 18,038,784 | 11:16:26.882 | 18,037,402 | 是 |
| full_sample.json | 1,931,715 | 1,933,312 | 10:54:25.841 | 1,931,715 | 是 |
| identities.json | 191,300 | 192,512 | 10:54:25.912 | 191,300 | 是 |
| native.log | 3,763,824 | 3,764,224 | 11:16:25.438 | 3,763,824 | 是 |
| provenance.jsonl | 17,192,931 | 17,195,008 | 11:16:25.436 | 17,192,931 | 是 |
| writer_identity.json | 273 | 4,096 | 10:54:25.760 | 273 | 是 |

- 合计：7 个文件，与第 4 次轮询的名与大小逐项相同。逻辑字节 25,492,032,726，等于 `close_held.residual.logical_file_bytes`。文件 blocks×512 合计 25,492,049,920，加目录 4,096 为 25,492,054,016，等于 `residual.actual_allocated_bytes`。`residual.file_count` 7、`entry_count` 8。
- **观测时未见**：`supervisor_receipt.json`、`checker_plan.json`、`checker.stdout.json`、`checker.stderr`、`gate_report.json`。
- `native.log`（head 20 / tail 120，64 KiB 各取一次）：
  - 首行 `0/3826 data processed`，其后为 `Warning: object type in data is not a selected type for scene_id=…` 行；
  - 末行 `3820/3826 data processed`，其前 119 行同为该类 Warning。
  - `base_dataset_provenance.py` 第 121–122 行每 `max(int(len/10),1)` 个场景打印一次进度，本批即每 382 个。该行只是这条打印，不据此判断写入是否完成。
- `writer_identity.json` 全文：`{"entry_sha256": "e7f999e0…23e0f", "pid": 2, "provenance_base_sha256": "8eb457b6…27b6", "writer_sha256": "74afc0e0…79e9c"}`（全写见 stdout）。
- `provenance.jsonl` 末 2 行：`group_name` 为 `train-s02-batch-0003_sample-0-3825-9` 与 `…-3825-10`，`scenario_id` 2c324fe1c1e2579d（全文见 stdout）。
- 对照目录：
  - `train-s02-batch-0002-autobot-full` 16 个文件，与第 4 次轮询逐项相同，含 `supervisor_receipt.json` 7,258 B 与 `checker_plan.json`、`gate_report.json`；
  - `dev-v1-autobot-full` 14 个文件，与第 4 次轮询逐项相同。

### 4.7 own_processes_and_references（完整）

- 本账号（uid 1000090）进程 15 个：
  - 账本守护进程 python3 893054（PPID 1，starttime 629264735，state S，与 stage C 记录的 PID 与 start_ticks 相同）；
  - 用户管理器 systemd 1722553 及其子进程 (sd-pam) 1722555、pipewire、pipewire-media-session、snapd-desktop-integration、dbus-daemon、xdg-document-portal、xdg-permission-store、fusermount3、gvfsd、gvfsd-fuse；
  - 本次会话的 sshd 2724497、sh 2724586、python 2724587（本脚本）。
- 其他账号进程 1,049 个：`other_users: "out_of_scope"`，只计数。
- 引用 `H5/train-s02-batch-0003-autobot-full` 或 `C/train-s02-batch-0003` 的进程：**0 个**。cgroup 含 `h5-train-s02-batch-0003-22dd2d1e` 的进程：**0 个**。因此未记任何 cmdline。
- 无权读取：(sd-pam) 1722555、fusermount3 1722791、sshd 2724497 的 `fd` 与 `maps`，`PermissionError(13, 'Permission denied')`，逐字记于 `unreadable`。本脚本自身（2724587）fd 4 的 readlink 返回 `No such file or directory`：列出时存在，读取时已不存在。

### 4.8 unit_and_manager（完整；不存在的属性 systemd 不输出，原样登记，不作为故障）

- **`h5-train-s02-batch-0003-22dd2d1e.scope`**：
  - `LoadState=not-found`、`ActiveState=inactive`、`SubState=dead`、`Result=success`；`ControlGroup=`、`Slice=`、`InvocationID=` 为空；
  - `MemoryMax=infinity`、`MemoryHigh=infinity`、`MemorySwapMax=infinity`、`MemoryCurrent=[not set]`、`TasksMax=74039`、`CPUQuotaPerSecUSec=infinity`、`RuntimeMaxUSec=infinity`、`TimeoutStopUSec=1min 30s`、`KillMode=control-group`、`KillSignal=15`、`FinalKillSignal=9`、`SendSIGKILL=yes`、`ManagedOOMSwap=auto`、`ManagedOOMMemoryPressure=auto`、`ManagedOOMMemoryPressureLimit=0`；
  - 未输出：`MemoryPeak`、`OOMPolicy`、`OOMScoreAdjust`。
  - 以上是 systemd 对 not-found 单元的输出，不读作该 scope 运行时的属性。依据 v2 §0：「单元或 cgroup 已消失就如实记录，不重建、不推测其曾经的属性」。
- **`list-units --all 'h5-*'`**：`0 loaded units listed.`
- **用户管理器**：`Version=249.11-0ubuntu3.22`、`DefaultTimeoutStopUSec=1min 30s`、`DefaultTasksMax=74039`、`DefaultOOMPolicy=stop`；未输出 `DefaultOOMScoreAdjust`、`DefaultMemoryPressureThresholdUSec`、`DefaultMemoryPressureWatch`。
- **`app.slice`**（用户管理器）：`ControlGroup=/user.slice/user-1000090.slice/user@1000090.service/app.slice`、`MemoryCurrent=5656576`、`MemoryMax/High/SwapMax=infinity`、`TasksMax=infinity`、`ManagedOOMSwap=auto`、`ManagedOOMMemoryPressure=auto`、`ManagedOOMMemoryPressureLimit=0`、`LoadState=loaded`、`ActiveState=active`；未输出 `OOMPolicy`。
- **`user@1000090.service`**：`OOMPolicy=continue`、`ControlGroup=/user.slice/user-1000090.slice/user@1000090.service`、`MemoryCurrent=14077952`、`MemoryMax/High/SwapMax=infinity`、`TasksMax=infinity`、`ManagedOOMSwap=auto`、**`ManagedOOMMemoryPressure=kill`**、`ManagedOOMMemoryPressureLimit=2147483648`（systemd 原样输出）、`OOMScoreAdjust=0`、`ActiveState=active`、`SubState=running`。
- **`user-1000090.slice`**：`ControlGroup=/user.slice/user-1000090.slice`、`MemoryMax/High/SwapMax=infinity`、`TasksMax=162886`、`ManagedOOMMemoryPressure=auto`、`ManagedOOMMemoryPressureLimit=0`、`ActiveState=active`。
- 三级 ControlGroup 均通过附言第 4 条校验。
- **系统管理器**：`Version=249.11-0ubuntu3.23`、`DefaultOOMPolicy=stop`；未输出 `DefaultOOMScoreAdjust`。
- **`systemd-oomd.service`**：`LoadState=loaded`、`ActiveState=active`、`SubState=running`、`ExecMainStartTimestamp=Thu 2026-10-15 06:25:09 CST`。
- **`oomctl dump`**（退出码 0，97 行；只保留全局头部与 `user-1000090.slice` 分支）：
  ```
  Dry Run: no
  Swap Used Limit: 90.00%
  Default Memory Pressure Limit: 60.00%
  Default Memory Pressure Duration: 20s
  System Context:
          Memory: Used: 23.9G Total: 60.4G
          Swap: Used: 1.9G Total: 1.9G
  Swap Monitored CGroups:
  Memory Pressure Monitored CGroups:
          Path: /user.slice/user-1000090.slice/user@1000090.service
                  Memory Pressure Limit: 50.00%
                  Pressure: Avg10: 0.00 Avg60: 0.00 Avg300: 0.00 Total: 27min 51s
                  Current Memory Usage: 11.9M
                  Memory Min: 0B
                  Memory Low: 0B
                  Pgscan: 807054716
                  Last Pgscan: 807054716
  ```
  「Memory Pressure Monitored CGroups」下另有 10 个他人分支，只计数、不记内容。`Total` 与 `Pgscan` 为累计值。
- **配置文件**（合计 ≤ 64 KiB，全文在 stdout）：
  - `/etc/systemd/oomd.conf` 的 `[OOM]` 三行均为注释（`#SwapUsedLimit=90%`、`#DefaultMemoryPressureLimit=60%`、`#DefaultMemoryPressureDurationSec=30s`）；
  - `/etc/systemd/oomd.conf.d` 不存在；
  - `/usr/lib/systemd/system/user@.service.d/10-oomd-user-service-defaults.conf` 为 `[Service] ManagedOOMMemoryPressure=kill`、`ManagedOOMMemoryPressureLimit=50%`；
  - `/usr/lib/systemd/system/user@.service.d/timeout.conf` 为 `TimeoutStopSec=5`；
  - `/etc/systemd/system/user@.service.d` 不存在；
  - `/usr/lib/systemd/system/user-.slice.d/10-defaults.conf` 为 `TasksMax=33%` 等；
  - `/etc/systemd/system/user-.slice.d` 不存在。
  - `oomctl` 显示的 `Default Memory Pressure Duration: 20s` 来自何处，不在 §3.2 读取清单内，本任务未读。

### 4.9 cgroup_memory（完整；三级路径均来自已校验的 ControlGroup，与 uid 模板相同）

标注规则：
- `memory.events*`、`memory.swap.events`、`pids.events` 为**自该 cgroup 建立以来的累计值**。`memory.events` 含子孙，`.local` 只含自身。
- `memory.pressure` 的 avg 为观测时的滚动平均，`total` 为累计停顿微秒。
- `memory.current`、`memory.stat`、`/proc/meminfo`、`/proc/loadavg` 为**本次观测时的快照**。
- `memory.peak` 为该 cgroup 建立以来的峰值。
- 以上**均无故障前基线**，不归因于第 3 批。

| 量 | user-1000090.slice | user@1000090.service | app.slice |
|---|---|---|---|
| memory.events（累计，含子孙） | low 0, high 0, max 714714, oom 152, oom_kill 11, oom_group_kill 0 | low 0, high 0, max 714714, oom 152, oom_kill 10, oom_group_kill 0 | low 0, high 0, max 714714, oom 152, oom_kill 10, oom_group_kill 0 |
| memory.events.local（累计，自身） | 全 0 | 全 0 | 全 0 |
| memory.swap.events（累计） | high 0, max 0, fail 14708 | high 0, max 0, fail 154 | high 0, max 0, fail 13 |
| memory.max / high / swap.max | max / max / max | max / max / max | max / max / max |
| memory.oom.group | 0 | 0 | 0 |
| memory.current（快照） | 81,907,712 | 14,069,760 | 5,656,576 |
| memory.peak（建立以来） | 51,130,589,184 | 36,612,542,464 | 36,604,076,032 |
| memory.pressure total（累计 µs，some / full） | 2,193,186,895 / 2,184,946,737 | 1,671,532,886 / 1,671,246,751 | 1,315,840,820 / 1,315,783,904 |
| memory.pressure avg10/60/300 | 0.00 | 0.00 | 0.00 |
| pids.max / pids.events | 162886 / max 0 | max / max 0 | max / max 0 |
| cgroup.procs 行数（快照） | 0 | 0 | 0 |

- `memory.stat` 全文在 stdout。
- **`…/app.slice/h5-train-s02-batch-0003-22dd2d1e.scope/`：不存在**（`exists: false`）。
- 系统级快照：
  - `/proc/pressure/memory`：`some avg10=0.00 avg60=0.00 avg300=0.00 total=33489212098`，`full … total=31094603199`。
  - `/proc/pressure/io`：`some avg10=0.77 avg60=2.61 avg300=3.58 …`。
  - `/proc/pressure/cpu`：some `avg300=0.02`。
  - `/proc/meminfo`：MemTotal 63,364,432 kB，MemAvailable 38,279,840 kB，SwapTotal 2,097,148 kB，SwapFree 36 kB，CommitLimit 33,779,364 kB，Committed_AS 69,364,060 kB。
  - `/proc/loadavg`：`5.50 5.01 9.09 2/3783 2724751`。
  - `/proc/sys/vm/overcommit_memory`：`0`。

### 4.10 journal_user（`--boot=7658771b…`，窗口 10:00–11:40，完整）

- **第一条**（`-g` 可用；按附言第 3 条只输出命中行）：1 行命中，`2026-10-30T11:16:55.300501+0800 newslab-server243 systemd[1722553]: h5-train-s02-batch-0003-22dd2d1e.scope: Consumed 14min 48.965s CPU time.`
- **第二条**（`-o json --user-unit=h5-train-s02-batch-0003-22dd2d1e.scope`）：2 条。实际存在的字段：
  - 10:54:18.815：`MESSAGE` "Started /usr/bin/unshare --user --map-root-user --mount --pid --fork --mount-proc -- …/supervisor.py …/plan_write.json."，`JOB_TYPE` start，`JOB_RESULT` done，`CODE_FILE` src/core/job.c，`CODE_LINE` 713，`CODE_FUNC` job_emit_done_message，`MESSAGE_ID` 39f53479d3a045ac8e11786248231fbf，`USER_UNIT` h5-train-s02-batch-0003-22dd2d1e.scope，`USER_INVOCATION_ID` 4ed9c894b95b4b6896112bf221ab063a，`_PID` 1722553。
  - 11:16:55.300：`MESSAGE` "h5-train-s02-batch-0003-22dd2d1e.scope: Consumed 14min 48.965s CPU time."，`CPU_USAGE_NSEC` 888965724000，`CODE_FILE` src/core/unit.c，`CODE_LINE` 2474，`CODE_FUNC` unit_log_resources，`MESSAGE_ID` ae8f7b866b0347b9af31fe1c80b127c0，`USER_INVOCATION_ID` 同上。
  - 两条均**无** `RESULT`、`UNIT_RESULT`、`EXIT_CODE`、`EXIT_STATUS` 字段。
- **第三条**（关键词）：与第一条同一行。
- 在可读的用户日志范围内，窗口内未找到含 `oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure` 的行。

### 4.11 journal_system（`--boot=7658771b…`）

本账号的可读范围：各条 stderr 均为「Hint: You are currently not seeing messages from other users and the system. Users in groups 'adm', 'systemd-journal' can see all messages. Pass -q to turn off this notice.」以下结果只覆盖本账号可见的条目。

- **`-k`，关键词**：退出码 1，stdout `-- No entries --`。
- **`-u systemd-oomd`**：退出码 0，`-- No entries --`。
- **`_SYSTEMD_UNIT=user@1000090.service`**：8 行，均为本账号用户管理器关于 0002 三个 scope 与 0003 WRITE scope 的 `Started …` 与 `Consumed … CPU time.`。
  - 10:01:36.770 Started …0002/plan_write.json
  - 10:31:10.669 h5-train-s02-batch-0002-705a4cb7.scope: Consumed 16min 2.391s CPU time.
  - 10:31:10.759 Started …0002/plan_expect.json
  - 10:47:07.658 h5-train-s02-batch-0002-eecad20b.scope: Consumed 9min 21.100s CPU time.
  - 10:47:08.355 Started …0002/plan_verify.json
  - 10:50:47.032 h5-train-s02-batch-0002-36eeaad8.scope: Consumed 1min 27.461s CPU time.
  - 10:54:18.815 Started …0003/plan_write.json
  - 11:16:55.300 h5-train-s02-batch-0003-22dd2d1e.scope: Consumed 14min 48.965s CPU time.
- **11:10–11:20，关键词**：1 行，同 §4.10 的 `Consumed` 行。
- **`dmesg -T`**（故障 boot = 当前 boot，故执行）：退出码 1，stderr 逐字为 `dmesg: read kernel buffer failed: Operation not permitted`；0 行，无缓冲区时间戳。
  - 附注（附言第 2 条）：dmesg 墙钟时间不作精确时间证明，最早时间戳不单独证明窗口内日志完整。

### 4.12 ledger_status（完整）

- 连接前，服务器 `serial_config_c2_v4_1.json` 的 SHA 为 b8515647…（与绑定配置相同），endpoint 与绑定值相等。
- 请求 `{"op": "status"}\n`；响应 764,824 B，SHA c51a0fd9…，`ok` true。
- 汇总：`inflight_unwritten_bytes` 1,073,741,824；`stages.autobot_h5` 为 cap 1,100,000,000,000、committed 490,551,922,688、fixed 4,294,967,296、reserved 1,073,741,824。
- 三个 token 的行：
  - **5e3dbde3…**：COMMITTED，actual 25,576,890,368，reserved 32,432,517,120，`train-s02-batch-0002-autobot-full`；
  - **611e9a08…**：CLOSED_RESIDUAL，actual 25,492,054,016，reserved 32,348,696,576，`train-s02-batch-0003-autobot-full`，task `cl63-train-s02-batch-0003-autobot-full`；
  - **973eb53b…**：HELD，actual 0，reserved 1,073,741,824，`train-s02-batch-0001-autobot-sample-gate`。
- 非终态行（ACTIVE/HELD）按 state 计数：`{"HELD": 1}`，不给行内容。

### 4.13 done

`sections` 12 项均为 `ran`；`item_errors` {}；`failure_boot` 7658771b…；`failure_boot_is_current` true。

## 5. 证据能说明 / 不能说明

| 证据能说明（观测支持的陈述） | 证据不能说明 |
|---|---|
| 11:16:55.437 的退出证明记录：`attempts` 1；`systemctl_show` 为 `LoadState=not-found` / `ActiveState=inactive`；`scope_members` []；`outer_pid_alive` false；`product_references` []；`receipt_plan_sha256_matches` false；`swap_peak_zero` false；`ok` false | 两项 false 的底层原因：按 `make_proof` 第 432–434 行，回执缺失、不可解析或字段不符都会得到 false，这些字段不能区分 |
| WRITE 的 outer 为 PID 3943235（start_ticks 680615584），`returncode` -9，`killed_by_parent` null；`close_held.worker_exit_proof` 针对同一 PID 与 start_ticks，mode `PID_START_IDENTITY_EXITED` | SIGKILL 由谁发出、发给链上哪一个进程；`unshare` 2.37.2 是否转发了子进程的信号退出 |
| 回执 `lines_tail` 的三个心跳（11:16:30.850、11:16:40.862、11:16:50.876）与驱动日志自 11:04:09.887 起记录的心跳，`memory_current_max` 均为 12,884,901,888，与命令行 `MemoryMax=12884901888` 数值相同；`swap_current_max` 均为 0。按 `supervisor.py` 第 270–276 行，该值是逐次采样 `memory.current` 的最大值 | 这个数值相同与 `-9` 是否有关；最后一次心跳（11:16:50.876）到 `shell_end`（11:16:55.407）之间发生了什么——这段时间内只有 11:16:55.300 的用户管理器 `Consumed … CPU time.` 一条记录 |
| 观测时（服务器 14:20:31）产物目录 7 个文件，名与大小同第 4 次轮询；观测时未见 `supervisor_receipt.json`、`checker_plan.json`、`checker.stdout.json`、`checker.stderr`、`gate_report.json` | 监督器或 worker 执行到哪一步；回执为何未见；写入器是否完成 |
| 产物 mtime：`0.h5` 与 `provenance.jsonl` 11:16:25.436，`native.log` 11:16:25.438，`file_list.pkl` 与目录 11:16:26.882，均早于 `shell_end` 11:16:55.407 | 11:16:26.882 之后 worker 内部的活动 |
| 逻辑字节 25,492,032,726 与 `residual.logical_file_bytes` 相同；文件 blocks×512 加目录为 25,492,054,016，与 `residual.actual_allocated_bytes` 及账本 actual 相同 | `tree_state_sha256` 是否仍为 9631bc5d…（本任务未计算） |
| 驱动日志第 3 批段未见 `supervisor_exit` / `supervisor_error` 行；`shell_write.stderr` 只有 `Running scope as unit: …` 一行 | 监督器是否曾输出未被驱动收到的内容 |
| 在可读的用户日志范围内（本账号），窗口内与该单元相关的条目只有 10:54:18.815 的 Started 与 11:16:55.300 的 `Consumed 14min 48.965s CPU time.`，未找到含 oom 等关键词的行；该 `-o json` 条目无 `RESULT`/`UNIT_RESULT`/`EXIT_*` 字段 | 是否发生过内核 OOM 或 systemd-oomd 处置：系统与内核日志对本账号只可见自身条目，`dmesg` 无权；在可读范围内未找到，不等于排除 |
| 观测时：systemd-oomd 运行中（自 2026-10-15 06:25:09）；`user@1000090.service` 的 `ManagedOOMMemoryPressure=kill`（drop-in `10-oomd-user-service-defaults.conf`，50%）；`oomctl dump` 列出该 cgroup 受监控 | systemd-oomd 是否在 10:54–11:17 对任何 cgroup 采取过动作 |
| 三级 cgroup `memory.events` 自建立以来累计 oom 152、oom_kill 10/10/11，`.local` 全 0；`memory.swap.events` fail 14708/154/13 | 这些累计事件中是否有、有几次属于第 3 批（无故障前基线） |
| 观测时 swap 快照：`/swapfile` 2 GiB，SwapFree 36 kB；scope 命令行为 `MemorySwapMax=0`，心跳 `swap_current_max` 0 | swap 状态与第 3 批的关系 |
| 观测时本账号 15 个进程中无引用第 3 批产物或控制目录者，无 cgroup 含该单元者；该 scope 的 cgroup 目录不存在；`systemctl --user show` 为 not-found | 其他账号进程是否引用（范围外，未扫描） |
| 观测时 GPU 上有其他账号的 minddrive python 与 CarlaUE4 进程（GPU-Util 82%） | 与第 3 批的任何关系（时间邻近不是因果证据） |

## 6. 待用户裁定的事项（只列标题）

1. 第 3 批残留（token 611e9a08aea748da82d08b5ffd6a941d，CLOSED_RESIDUAL）的处理。
2. 是否续跑（0004、0005、0001 未开始）。
3. 是否需要进一步取证。

## 7. 停止

本报告交付后停止。未验收残留，未重写，未续跑，未调整内存或系统服务，未向服务器写入；未另开连接，未重试。`evidence\check\attempt_01` 保留原样。

---

## 附录 A：只读审查表要点（全文 `READONLY_REVIEW_TABLE.md`，1e7c24b4…）

- **`open()`**：第 162 行 `open(path, 'rb')`（`read_capped`）与第 629 行 `open('/proc/<pid>/status', 'rb')`（`proc_uid`），共 2 处，无其他模式。
- **命令**：28 条，均经 `run_cmd` 的白名单与 `FORBIDDEN_ARGS` 检查，以参数列表执行，无 shell，无超时，不发信号。
  - 依次为：`nvidia-smi` ×2；`date`、`timedatectl show`、`uname -r`、`systemctl --version`、`unshare --version`、`systemd-run --version`、`free -b`；`journalctl --list-boots` ×2；`systemctl show` 与 `systemctl --user show`/`list-units` 共 8 条；`oomctl dump`；`journalctl` 用户 3 条、系统 4 条；`dmesg -T`。
  - 代入值只有整数 uid 与校验过的 boot id；ControlGroup 只作为读取路径。
- **socket**：唯一一次 `connect` 到绑定的 `scheduler.sock`，唯一一次 `sendall(b'{"op": "status"}\n')`，读一行响应（≤ 64 MiB）。
