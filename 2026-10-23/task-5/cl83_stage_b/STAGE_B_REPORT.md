# CL v0.83 阶段 B 报告：v4.1 deploy（一次 SSH）

结果：远端退出码 **3**：部署前判据被拒，没有部署，也没有启动。按完整日志核对（见 §3.3），这次调用**未进入写入**。调用一次后即停：没有重试，没有跑 preflight、launch 或轮询，没有另开 SSH，也没有处理任何进程。

本报告只记录观察到的事实，不做裁定。是否重试、是否调整识别规则，都由用户另批。

---

## 1. 绑定关系：提示、附言与实际运行

| 对象 | 期望 SHA-256 | 本地实测 | 结果 |
|---|---|---|---|
| `cl83_stage_b\PROMPT_CL_v0_83_stage_B_deploy.md`（4,239 B） | 29c20e0c26a8a74fe808f130097ee3a018a677578f662b2545ded34dbbe0ccb2 | 同左 | 相符 |
| `cl83_stage_b\APPROVAL_NOTE_CL_v0_83_stage_B.md`（3,102 B） | 770191ec4761ef00e0dfabee08a0251bc61a85170f33eceb7d0151411fb74a90 | 同左 | 相符 |

附言绑定的提示 SHA 为 29c20e0c…ccb2，与上表一致。提示与附言之间未见冲突项。附言第 3 项（“只有完整日志确认部署前拒绝，才能写‘未进入写入’”）和第 4 项（后续未执行项标“未运行”）按附言执行，见 §3.3 与 §5。

| 提示 / 附言要求 | 实际 |
|---|---|
| 先核全部完整 SHA，缩写从已绑定报告取全值（附言 1） | §2，13 个文件逐一做全长比较 |
| 重算 deploy stdin，须等于 8c8a0d22…395f（提示 §0、附言 1） | §2.2，全长相等 |
| 只调用一次 deploy（提示 §0、附言 2） | 调用一次，即 `attempt_01` |
| 不 preflight / launch / 轮询，不另开 SSH，不处理进程（附言 2） | 均未做 |
| 无论结果都留证据、交报告后停，不重试（附言 3） | 本报告后停 |

## 2. SSH 前的本地核验

### 2.1 依据文件的全 SHA

缩写的全值从已绑定文件取，按全长 64 位比较，不只比前缀。

| 文件 | 全值 | 全值来源 | 实测 |
|---|---|---|---|
| cl83_2_c2_tools\REPORT.md | d77ed128c28d58e9f0ed38ccf9685a3c73040bd9978382808f9c86a871bf8cbc | 提示原文全值 | 相符 |
| cl83_2_c2_tools\remote_c2_v4_1.py | 98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907 | 提示原文全值 | 相符 |
| cl83_2_c2_tools\run_c2_v4_1.py | 6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c | 提示原文全值 | 相符 |
| cl83_2_c2_tools\poll_c2.py | 543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21 | 提示原文全值 | 相符 |
| cl83_2_c2_tools\PROMPT_CL_v0_83_2_c2_tools_patch_local.md | a527f3deef3c7e3fa45990c6ee323795f247fdc9a1dd2fc6baccf7109d96232d | REPORT.md d77ed128（唯一一处全值） | 相符 |
| cl83_2_c2_tools\APPROVAL_NOTE_CL_v0_83_2.md | 437fb9e66d52283f81d34d80fcd22c5a9fee53b87e13344fa89c3f430347902e | REPORT.md d77ed128 | 相符 |
| cl83_1_c2_tools\PROMPT_CL_v0_83_1_c2_tools_local.md | 70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e | REPORT.md d77ed128 | 相符 |
| cl83_1_c2_tools\APPROVAL_NOTE_CL_v0_83_1.md | 1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38 | REPORT.md d77ed128 | 相符 |
| cl83_1_c2_tools\APPROVAL_NOTE_CL_v0_83_1_SUPP1.md | 4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4 | REPORT.md d77ed128 | 相符 |
| cl83_driver_v4_1\serial_driver.py | 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70 | 见注 | 相符 |
| cl83_driver_v4_1\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json | b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f | REPORT.md d77ed128 | 相符 |
| cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json | 4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79 | 见注 | 相符 |
| cl83_driver_v4_1\ruling\RESUME_EXCEPTION_RULING_dev-v1.json | 790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87 | 见注 | 相符 |

注：cl83_2 的 REPORT.md 没有写出 4ef75682 / 4e340c5c / 790968ed 这三项的全值。全值取自两份已绑定文件，二者一致：已绑定的 cl83_1 PROMPT（70e83812…，第 6 行），以及已绑定的 runner run_c2_v4_1.py（6940244a…）第 46–48 行的常量 `B[...]`。

### 2.2 重算 deploy stdin（不连接）

方法：在本地用 `importlib` 载入已绑定的 runner，调用它自己的 `build_payload(mode)` 和 `script_for(payload)`，再取 SHA-256。载入期间把 `subprocess.run` 替换为一个会直接抛错的桩函数，结果没有发生任何调用（`subprocess_calls 0`）。runner 内部的 `bound()` 会对各项依据文件再做一次全 SHA 校验，全部通过；远端脚本只在 `__name__ == '__main__'` 时运行，本地载入不执行。

| 模式 | 重算 stdin SHA-256 | 字节 | 对照 REPORT §4.2 |
|---|---|---:|---|
| **deploy** | **8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f** | 774,977 | 全长相等（字节数也相等） |
| preflight | ba9850fbeb3f6206ad98ad5e27dd8802c437a66ccc7eb860dff76aec299d80ee | 95,197 | 相等（只作参照） |
| launch | 753f8e27b324feda44f97cb600477b6522b27d3a58f0d3943435696f461c7ae8 | 95,193 | 相等（只作参照） |

运行后 attempt.json 记录的 `stdin_sha256` = 8c8a0d22…395f，与重算值一致。

### 2.3 其他本地前置观察（只读）

- 运行前 `cl83_2_c2_tools\evidence\deploy\` 不存在，因此本次是 attempt 1，授权行不带次数。
- PowerShell 下 `ssh` 解析为 `C:\Windows\System32\OpenSSH\ssh.exe`。Python 为 3.9.13（`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`），其 `shutil.which('ssh')` 也指向这个 ssh。
- 授权行作为 argv 传入后，与 `\u6279\u51c6 CL v0.83.2 \u9636\u6bb5 B\uff1adeploy` 逐码点相等（本地 `python -c` 自检，未连接）。

## 3. 实际运行

### 3.1 命令与时刻

```text
cwd: D:\Codex\2026-10-23\task-5   （PowerShell）
python -B cl83_2_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.2 阶段 B：deploy"
```

工具发出的 SSH（runner 第 37–40 行，未改动）：`ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -`

| 项 | 值 |
|---|---|
| 本地壳层起点 | 2026-10-29T21:14:51.1994+08:00 |
| runner 记录的 SSH 起点（UTC） | 2026-10-29T13:14:51.511250+00:00 |
| runner 记录的 SSH 终点（UTC） | 2026-10-29T13:14:54.749954+00:00（共 3.24 s） |
| 本地壳层终点 | 2026-10-29T21:14:54.7647+08:00 |
| **远端退出码（attempt.json `exit_code`）** | **3** |
| `note` | null（没有本地超时） |
| stdout / stderr 字节 | 215,112 / 0 |
| Python 进程退出码 | 0（runner 的 `main` 不把远端退出码当作自己的退出码，这是工具的既有行为） |

### 3.2 远端事件序列（stdout.jsonl 共 6 行，每行都是 JSON）

`nvidia_smi` → `identity` → `server_clock` → `process_scan`（label `pre_deploy`）→ `pre_deploy_verdict` → `done`

- nvidia_smi：returncode 0，stderr 为空。时刻 Thu Oct 29 21:10:55 2026；RTX 5090，驱动 580.105.08；显存 18688MiB / 32607MiB，GPU-Util 50%。占用 GPU 的进程有 Xorg 2027、minddrive python 1741505 与 2358906、CarlaUE4 1845812、gnome-shell 3337544。
- identity：user `thsxw`，uid / euid 1000090，host `newslab-server243`，python `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，tool_version `cl-v0.83.2`。
- server_clock：`2026-10-29T21:10:55 CST +0800`，time_ns 1793279455599250004，比本地时钟约慢 236 s（与已知偏差一致）。
- done：`{"deployed": false, "launched": false, "reason": "pre-deploy criteria"}`

### 3.3 “未进入写入”的依据（附言第 3 项）

这一结论不是只凭退出码 3 推出的，依据是完整日志：

- stdout 完整：6 行全部可解析为带 `kind` 的 JSON 对象，以换行结尾；首行 `nvidia_smi`，末行 `done`。
- `pre_deploy_verdict.all_pass` = false；`done.deployed` = false。
- 日志中没有任何写分支事件（`code_deployed` / `config_written` / `deploy_failed` / `deploy_verified` / `preflight_verdict` / `launch_command` / `driver_started`）。
- stderr 为 0 字节，note 为 null。
- 本地另用工具自身的 `deploy_attempt_problems(attempt_01, 8c8a0d22…)` 复核，返回 `[]`，即这次尝试本身的证据足以证明它停在写入之前。

## 4. 部署前 6 项判据（`pre_deploy_verdict` 原文）

```json
{
 "all_pass": false,
 "checks": {
  "code_dir_absent_before_deploy": {"ok": true, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL83_h5_serial_v4_1"},
  "config_file_absent_before_deploy": {"ok": true, "path": "/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/serial_config_c2_v4_1.json"},
  "control_dir_expected_state_before_deploy": {"ok": true, "problem_count": 0, "problems": []},
  "nvidia_smi_rc0": {"ok": true},
  "payload_equals_manifest": {"bad": [], "ok": true},
  "processes_no_other_job_reference_or_unreadable": {
   "confirmation": "CONFIRMED (3 processes; chain ends at pid 2584789 (sshd), effective uid 0)",
   "ok": false,
   "stop_reasons": ["unreadable_same_account"]
  }
 },
 "kind": "pre_deploy_verdict",
 "stop_reasons": ["processes_no_other_job_reference_or_unreadable"],
 "t_ns": 1793279456946384086
}
```

| # | 判据 | 结果 |
|---|---|---|
| 1 | code_dir_absent_before_deploy | 成立 |
| 2 | config_file_absent_before_deploy | 成立 |
| 3 | control_dir_expected_state_before_deploy（问题 0 项，即控制目录与期望状态无差异） | 成立 |
| 4 | nvidia_smi_rc0 | 成立 |
| 5 | payload_equals_manifest（bad 为空） | 成立 |
| 6 | processes_no_other_job_reference_or_unreadable | **不成立**：`unreadable_same_account` |

## 5. 进程扫描（本次只有一次，label `pre_deploy`）

完整原文：`cl83_stage_b\STAGE_B_process_scan_pre_deploy.jsonl`。这是 stdout.jsonl 第 4 行的逐字节拷贝，SHA-256 ca1b65e475caff46d237b46613232b784d26964fa5a0eaada209482d06092ee3，与该行的 SHA 相同。

扫描摘要：`ok` false，`stop_reasons` `["unreadable_same_account"]`，`own_uid` 1000090，`self_pid` 2585246。

### 5.1 own_session_confirmation 与 own_session

`"CONFIRMED (3 processes; chain ends at pid 2584789 (sshd), effective uid 0)"`

| pid | ppid | comm | cmdline | start_ticks | state | 不可读项 |
|---|---|---|---|---|---|---|
| 2585211 | 2584789 | sshd | `sshd: thsxw@notty` | 675675116 | S | cwd / exe / fd / root：denied |
| 2585243 | 2585211 | sh | `sh -c …/unitraj_cu128/bin/python -B -I -` | 675675122 | S | 无 |
| 2585246 | 2585243 | python | `…/unitraj_cu128/bin/python -B -I -` | 675675122 | R | 无 |

三者的 uids 都是 [1000090 ×4]。

### 5.2 user_manager_companion（停止原因所在，原文要点逐项列出）

子进程 `(sd-pam)`：pid 1722555，ppid 1722553，start_ticks 529841779，state S，uids [1000090 ×4]，cwd / exe / fd / root 均 denied；only_one true；**exempt false，ok false**。

全部 `checks`：

| 检查项 | 值 |
|---|---|
| child_cgroup_equals_parent | true |
| child_start_ticks_unchanged | true |
| cmdline_exactly_(sd-pam) | true |
| parent_alive | true |
| parent_cgroup_in_user_manager_service | true |
| parent_child_relation_unchanged | true |
| parent_cmdline_has_--user | true |
| **parent_exe_is_system_systemd** | **false** |
| parent_fully_readable | true |
| parent_ppid_is_1 | true |
| parent_same_account | true |
| parent_start_ticks_unchanged | true |
| parent_started_before_child | true |

`failed`：`["parent_exe_is_system_systemd"]`

父进程信息：

| 项 | 值 |
|---|---|
| pid / ppid | 1722553 / 1 |
| **exe**（readlink） | **`/usr/lib/systemd/systemd (deleted)`** |
| cmdline | `/lib/systemd/systemd --user` |
| start_ticks | 529841778 |
| uids | [1000090 ×4] |
| cgroup | `/user.slice/user-1000090.slice/user@1000090.service/init.scope` |
| 不可读项 | 无（`[]`） |

子进程 cgroup：`/user.slice/user-1000090.slice/user@1000090.service/init.scope`，与父进程相同；`cgroup_errors` {}。`readable_project_hits` 和 `readable_target_hits` 都为空。

与 10/24 身份的对照（工具标注为“comparison only, not a condition”；来源 task_D_v0_40 PREFLIGHT_BLOCKER.md 84a7753a / PROC_PREFLIGHT_RAW.json b34a0ad6）：pid 1722555 = 1722555，ppid 1722553 = 1722553，start_ticks 529841779 = 529841779，三项都相等。

**这一项不成立的直接原因**：工具规则 D-g（cl83_2 REPORT.md 第 416 行；remote 脚本第 38 行 `USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd')`，第 432 行做的是精确成员判断）只接受这两个字面路径。服务器上 `readlink /proc/1722553/exe` 的实际值是 `/usr/lib/systemd/systemd (deleted)`，多了 ` (deleted)` 后缀，不在集合内，因此例外不适用，这个 `(sd-pam)` 被计入 `unreadable_same_account`，扫描停止。按 Linux 的行为，进程启动后若其可执行文件被删除或替换，`/proc/<pid>/exe` 的 readlink 会带上 ` (deleted)` 后缀。D-g 的裁定原文是“真实服务器不满足就停，不现场放宽”，本次没有放宽。服务器上 sd-pam 父进程的 exe 此前从未实测记录过；cl83_2 REPORT 中的 `/usr/lib/systemd/systemd` 是测试夹具的值（REPORT 第 265、858、893 行）。

### 5.3 unreadable_same_account（1 项）

即上节的 `(sd-pam)` pid 1722555。条目带 `sd_pam_failed: ["parent_exe_is_system_systemd"]` 与 `only_one: true`，其余字段同上节。

### 5.4 其余各项

- `project_processes`：`[]`
- `references`：`[]`
- 账本守护进程识别（`ledger_daemons`，1 项）：pid 893054，ppid 1，start_ticks 629264735，state S，uids [1000090 ×4]，不可读项无。cmdline 为 `/usr/bin/python3 -B …/code/task_C_cross_stage_ledger_v1_2/production_entry.py --config …/configs/task_C_cross_stage_ledger_v1_0/production.json serve`。fd_targets 为 `/dev/null`、`…/runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3`（以及 `-shm`、`-wal`），和 `…/launch_v1_2_held_recovery_retry1_20261024_121342/scheduler.stderr`、`scheduler.stdout`。
- `real_uid_own_but_privileged`（1 项）：`fusermount3 -o rw,nosuid,nodev,fsname=portal,auto_unmount,subtype=portal -- /run/user/1000090/doc`，pid 1722791，ppid 1722782，uids [1000090, 0, 0, 0]，cwd / exe / fd / root denied。
- `unrelated_same_account`（9 项）：systemd 1722553、pipewire 1722561、pipewire-media- 1722563、user-session-he 1722565、dbus-daemon 1722672、xdg-document-po 1722782、xdg-permission- 1722785、gvfsd 1722977、gvfsd-fuse 1722982。
- `unrelated_other_users_count`：0
- `blind_spots_other_users`：1,109 项，每项的 cwd / exe / fd / root 都 denied。按 uid 分：0 有 482 项，1000005 有 461 项，128 有 43 项，1000072 有 32 项，1000080 有 14 项，1000074 有 13 项，1000070 有 12 项，1000064 有 12 项，1000088 有 11 项，1000085 有 11 项，其余为少量。全表见 §5 开头的原文文件。
- `exited_during_scan`：126 项。其中 124 项为 zombie，2 项在读取 stat/status 时已消失（pid 2586815、2587087）。按 comm 分：python3 54、chrome-headless 44、ros2 9、pkill 4、dpkg-preconfigu 4、statechart_node 3、env 2、uname 2、python 1，其余少量。按 uid 分：1000005 有 97 项，0 有 27 项，无 uid 的 2 项；**本账号（1000090）为 0 项**。

## 6. 未运行项（部署前即停，附言第 4 项）

以下各项都**未运行**。为补这份报告没有再连服务器。

- 14 个文件与配置的 SHA 与 mode：未运行（未写入）
- `deploy_verified` 原文：未运行
- 35 项判据全表：未运行
- 部署后的进程扫描：未运行（本次只有 `pre_deploy` 一次）
- 账本 RPC status 摘要：未运行。上面 ledger_daemons 的识别结果来自进程扫描，不是 RPC。
- dev-v1 残留树（记录值与实测值）：未运行
- 四闸读数：未运行
- `start_problems` 的问题与 evidence：未运行
- 控制目录与期望状态的差异：只做了部署前那一项判据，`problem_count` 0（§4 第 3 项）。全量观察未运行。

## 7. 各段耗时（服务器 t_ns 差值）

| 段 | 耗时 |
|---|---:|
| nvidia_smi → identity | 0.512 s |
| identity → server_clock | 0.002 s |
| server_clock → process_scan 输出 | 1.343 s |
| process_scan → pre_deploy_verdict | 0.003 s |
| pre_deploy_verdict → done | < 0.001 s |
| 本地记录的整个 SSH（起 → 止） | 3.239 s |

## 8. 证据目录 `cl83_2_c2_tools\evidence\deploy\attempt_01\`（运行后没有改动）

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| PAYLOAD.json | 38,414 | a2ab1dc24076c44a1555ad93e71f84a06e062f74a5de94523457ccd6547cda42 |
| SSH_EXIT.json | 890 | 7bb5f0eeb0099c1cb42acbabbbebdfe659fc2c947f52fa2292445d436cf4881e |
| attempt.json | 441 | 03d0363a1a09dc49cd4aa944568ab58332a0851c2206b6c8ce14e8cc9f1adfbd |
| stderr.raw | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| stdin.sha256 | 66 | be18e3d38d0aa49f487445e4fdb97806bfa9af40d1b300fa41c577e1c323b7f1 |
| stdout.jsonl | 215,112 | d3e0826efba7752a91b7bd4b921347144c506bb4b0c51b081e46f842ba220510 |

本阶段在 `cl83_stage_b\` 新增两个文件：本报告，以及 `STAGE_B_process_scan_pre_deploy.jsonl`（ca1b65e4…2ee3，§5）。本地重算 stdin 和检查日志用的两个脚本放在会话临时目录，没有写入项目目录。工具、配置、驱动、裁定记录和清单都没有改动。

## 9. 停止

交付后停止。按 runner 的门槛（`deploy_attempt_problems` 对 attempt_01 返回 `[]`），这次尝试满足“可再次尝试 deploy”的证据条件：下次是第 2 次，授权行须为「批准 CL v0.83.2 阶段 B：deploy 第 2 次」。不过只要 D-g 的路径集合不变、服务器上该进程的状态不变，这一项判据仍会以同样的方式不成立。是否重试、是否调整 D-g，都由用户另批；本阶段不处理。
