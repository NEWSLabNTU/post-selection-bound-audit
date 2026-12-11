# CL v0.83.2 报告：C-2 工具补丁——(sd-pam) 结构例外与 deploy 重试条件

状态：**DRAFT_NOT_FROZEN**。全部在本机完成：
- 没有 SSH、没有部署、没有启动；
- 没有改 `cl83_1_c2_tools\`、`cl75_driver_v4\`、`cl83_driver_v4_1\`、`cl81_c2_resume\` 中任何已有文件（§7）；
- WSL 演练只写 `/var/tmp/cl832_c2` 与 `/var/tmp/cl831_c2`（后者是 v0.83.1 原测试的回归运行所用），用后均已删除。

本报告交付后停止。阶段 B（deploy）与阶段 C（launch 加只读轮询）各自另批。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`OUT` = `T5\cl83_2_c2_tools`，`OLD` = `T5\cl83_1_c2_tools`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`C` = `P/runtime/task_CL75_h5_serial`。

所有"通过"都只是**夹具测试 / 快照演练**意义上的通过。

---

## 0. 核对

**本任务的两份绑定文件**（均相符，均未改动）

| 文件 | SHA-256 | 字节 |
|---|---|---:|
| `OUT\PROMPT_CL_v0_83_2_c2_tools_patch_local.md` | `a527f3deef3c7e3fa45990c6ee323795f247fdc9a1dd2fc6baccf7109d96232d` | 5,446 |
| `OUT\APPROVAL_NOTE_CL_v0_83_2.md` | `437fb9e66d52283f81d34d80fcd22c5a9fee53b87e13344fa89c3f430347902e` | 4,424 |

**依据**（实算全 SHA，均与提示一致）

| 文件 | SHA-256 |
|---|---|
| `OLD\REPORT.md` | `29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f` |
| `OLD\remote_c2_v4_1.py` | `0946bd5c7c534b27ad19ce072d46fd1d582c64e1d5f93225d0c835ef41792c44` |
| `OLD\run_c2_v4_1.py` | `d32b5a68cf70290b6e0d609fdc60f09476f4972282e6be62c0726200d63d1e0b` |
| `OLD\poll_c2.py` | `08bd66276f4fda1ad1845dda73e834e8c4a2aa19dbedf6168e0029f7e2c95224` |
| `OLD\PROMPT_CL_v0_83_1_c2_tools_local.md` | `70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e` |
| `OLD\APPROVAL_NOTE_CL_v0_83_1.md` | `1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38` |
| `OLD\APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` | `4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4` |
| `T5\task_D_v0_40_c110_real_acceptance\PREFLIGHT_BLOCKER.md` | `84a7753ad2818105f3b8c4d4588d63173708f86c4758618db4a5eebcac44aa19` |
| `T5\task_D_v0_40_c110_real_acceptance\PROC_PREFLIGHT_RAW.json` | `b34a0ad6d878b42310c6221065a8bbb4abe1b4245596c8a7b3ed7b7fbb64bd38` |

**优先级**：本附言 > 本提示。v0.83.1 的提示与两份附言（含补充附言 1–5）继续有效。

**10/24 证据的范围**：`PROC_PREFLIGHT_RAW.json` 只记录了 `(sd-pam)` PID 1722555 本身，和 `fusermount3` 1722791。父进程 1722553 的 exe、cmdline、cgroup **都没有记录**，见 §6 L1。

---

## 1. 结论摘要

**工具改动**：从 `OLD` 复制后修改，只改了三处。

| 改动 | 内容 |
|---|---|
| (a) 进程扫描的 `(sd-pam)` 结构例外 | 不绑定旧 PID |
| (b) deploy 重试条件 | 只有前次被部署前判据拒绝、且证据完整时才可重试；launch 保持一次性 |
| (c) 版本号 v0.83.2 与授权行 | 授权行改为 v0.83.2 |

**逐函数比较**（AST，相对 v0.83.1）
- 远端脚本：
  - 改 4 个：`ProcFS`（加 `cgroup()`）、`scan_processes`、`observe`、`deploy`（后两者只是在 identity 行加了 `tool_version`）；
  - 新增 4 个；
  - 其余 28 个逐字相同，含 `decide_c2_v4_1`、`decide_pre_deploy`、`main`、`launch`；
  - 取自 v4 的 15 个函数仍与 v4 逐字相同。
- 编排：改 `main`，新增 6 个，其余 9 个相同。
- 轮询：只改 `launch_record`。
- 驱动、配置、裁定记录、PAYLOAD 清单一律未动：载荷 SHA 不变，配置仍为 `b8515647…`。

**测试结果**

| 测试 | 结果 |
|---|---|
| 进程扫描 | 42/42 PASS（v0.83.1 的 20 例，其中 1 例期望按新规则改变；另新增 22 例） |
| 判据与启动边界 | 6/6 组 PASS（58 个变体，35 项判据每项至少失败一次） |
| 编排重试 | 17/17 PASS |
| WSL | 11/11 PASS（W0–W10） |
| v0.83.1 原测试，字节相同，在新工具上重跑 | 全部 PASS：进程扫描输出与 v0.83.1 原证据逐字节相同；WSL W0–W8 全过；回归输出与 v0.83.1 相同 |

**仍须注意（§6）**：`(sd-pam)` 的豁免路径需要一个真实的 `systemd --user` 父进程，本地只能在伪 `/proc` 上验证。服务器上父进程是否满足全部结构条件，只有阶段 B / C 的扫描输出能给出。不满足时工具按设计停止并报告。

---

## 2. 改动与条款的对应

行号指 `OUT\remote_c2_v4_1.py`（`98b5b31d…`）与 `OUT\run_c2_v4_1.py`（`6940244a…`）。

### 2.1 (sd-pam) 例外（提示 §1(a)；附言第 1 项）

`scan_processes` 中，本账号进程的 cmdline 若恰为 `['(sd-pam)']`，先放入候选列表；扫描结束后，对每个候选调用 `user_manager_companion`。**全部条件成立、且同形态进程只有 1 个**，才把它的不可读项改为"记录"。

| 条件（来源） | 实现（`user_manager_companion` 的 `checks` 键） |
|---|---|
| cmdline 恰为 `(sd-pam)`（提示 1） | 候选筛选：`cmd == ['(sd-pam)']`；另核 `cmdline_exactly_(sd-pam)` |
| 父进程是本账号的 user manager，可读，有效 UID 为本账号（提示 2） | `parent_alive`、`parent_same_account`、`parent_fully_readable`（父进程的 cmdline / exe / cwd / root / fd 全部可读） |
| 可执行文件为 systemd，并记录实际路径；不能只凭名字（提示 2、附言 1） | `parent_exe_is_system_systemd`：`readlink /proc/<ppid>/exe` 须恰为 `/usr/lib/systemd/systemd` 或 `/lib/systemd/systemd`。实际路径写入输出 `parent.exe` |
| 命令行含 `--user`（提示 2） | `parent_cmdline_has_--user` |
| 真实的 user manager（附言 1；审查方附注所列证据） | `parent_ppid_is_1`；`parent_cgroup_in_user_manager_service`：父进程 cgroup（统一层级 `0::` 行，没有时取 `name=systemd` 行）须为 `/user.slice/user-<uid>.slice/user@<uid>.service` 或其子路径；`child_cgroup_equals_parent`：子进程 cgroup 与父进程完全相同；`parent_started_before_child` |
| 父、子启动标识在扫描前后不变（提示 3） | 候选在循环中第一次读取；扫描结束后重读：`child_start_ticks_unchanged`、`parent_start_ticks_unchanged` |
| 父子关系未变（附言 1） | `parent_child_relation_unchanged`：扫描结束时，子进程的 PPID 仍是同一父进程 |
| 至多一个；第二个同形态进程即停止（提示） | 同形态进程超过 1 个时，加停止原因 `more_than_one_sd_pam`，每个都不豁免 |
| 只豁免"必要信息不可读"：仍尝试读取并记录；可读信息引用受保护目标仍停止；不能整条跳过（附言 1） | 候选的 cmdline / exe / cwd / root / fd 照常读取，不可读项写入 `unreadable`；可读部分照常对目标根和项目根比对，命中即进 `references` / `project_processes`，并且该候选不豁免 |
| 10/24 身份只作对照，写进扫描输出（提示） | `history_comparison`：pid / start_ticks / ppid 各自的 `now`、`recorded_2026_10_24`、`equal`，并标注"comparison only, not a condition"。不参与判定 |
| 任一条不满足 → 按补充附言第 4 条停止并报告（提示） | 不豁免的候选只要有不可读项，就进 `unreadable_same_account`，并附 `sd_pam_failed` 列表 |

**为何足以排除"只凭名字"**
- 名字（comm、cmdline 中的 `systemd`）可以由任何同 UID 进程自设。WSL W9 就是这样：父进程 argv[0] 设为 `/lib/systemd/systemd` 且带 `--user`，仍被拒绝。
- 下面三条，同 UID 的普通进程**都不能自行伪造**：
  - 父进程 `/proc/<pid>/exe` 的 readlink 是内核给出的实际可执行文件；
  - PPID 为 1（只有 PID 1 直接派生或收养的进程才是）；
  - cgroup 位于本账号的 `user@<uid>.service`（由 PID 1 的 systemd 放置；普通进程只能在自己有权委派的子树内移动）。
- 三条同时成立，才认它是本账号真实的 user manager。
- 这是推断，未在服务器上验证：exe 与 cgroup 对同 UID 是否可读、`(sd-pam)` 与 `systemd --user` 是否同在 `init.scope`，见 §6。
- 任一证据读不到，对应条件为假，结果是停止。

### 2.2 deploy 重试（提示 §1(b)；附言第 2 项）

`run_c2_v4_1.py`：`approval_line`、`attempt_dirs`、`strict_jsonl`、`deploy_attempt_problems`、`gate`、`run_mode`。

**前次尝试须全部满足**（`deploy_attempt_problems` 返回空列表）：

| 条件 | 实现 |
|---|---|
| 有完整证据 | 该尝试目录中有 `attempt.json`、`stdin.sha256`、`PAYLOAD.json`、`stdout.jsonl` |
| 退出码恰为 3（附言） | `attempt.json` 的 `exit_code == 3`，且没有 `note`（本地超时会写 note） |
| 对应本次工具与载荷（附言） | 前次 `stdin.sha256` = 本次 stdin SHA。stdin 是载荷加远端脚本全文，所以 SHA 相同即意味着工具和载荷都相同 |
| 输出完整（提示、附言） | 每个非空行都能解析为带 `kind` 的 JSON；首行为 `nvidia_smi`，末行为 `done` |
| 部署前判据拒绝 | 有 `pre_deploy_verdict` 且 `all_pass` 为 false |
| 终态 `deployed=false` | 末行 `done` 的 `deployed` 为 false |
| 没有进入写入分支 | 不含 `code_deployed`、`config_written`、`deploy_failed`、`deploy_verified`、`preflight_verdict`、`launch_command`、`driver_started` |

**授权行与证据**
- 第 n 次 deploy（n ≥ 2）须用新的、带次数的授权行：`批准 CL v0.83.2 阶段 B：deploy 第 n 次`，n 须等于实际尝试序号。授权行与序号写入 `PAYLOAD.json` 与 `attempt.json`。
- 每次调用都由远端重新做部署前检查（远端逻辑未改）。
- 每次尝试一个新目录；旧证据一律不改、不删，测试中核对了重试前后旧目录的哈希。

**纠正 v0.83.1 报告 §4.1**
- 旧编排把"SSH 退出码 255、没有输出"当作"从未连上"：只记 `attempt.json`、不算一次尝试，从而可以再跑。新编排不再这样判定。
- 现在每次尝试都写全部证据文件。255 且无输出时，在 `SSH_EXIT.json` 中注明 `"whether the remote ran is unknown; not taken as 'never connected'"`。
- 超时、断线、缺终态、结果不明，都会使以后的 deploy 被拒绝，并在拒绝信息中逐条列出原因。
- 已写入或部分写入（退出码 0 / 4 / 5，或含写入事件）也被拒绝。

**launch**
- 一次性：只要存在任何一个 launch 尝试目录，不论其结果（包括 255、超时、判据拒绝），都拒绝。
- 审查方附注认为"超时、断线、缺终态或结果不明一律停止"同样适用于 launch，本实现即按此理解（D-j）。

**preflight**：可重复，授权行固定，不带次数。

### 2.3 版本与授权行（提示 §1(c)；附言第 4 项 D-a）

- `TOOL_VERSION = 'cl-v0.83.2'`。远端写入 identity 行；编排写入 `PAYLOAD.json`、`attempt.json`。
- 授权行：
  - `批准 CL v0.83.2 阶段 B：deploy`（第 n ≥ 2 次加 ` 第 n 次`）
  - `批准 CL v0.83.2 只读预检：preflight`
  - `批准 CL v0.83.2 阶段 C：launch`
- v0.83.1 的授权行被拒绝（测试 `test_approval_lines_are_v0_83_2`）。

### 2.4 附言第 3、4 项

- **第 3 项（D-c(2) 不放宽）**：扫描规则未改。
  - 豁免只有三类：当前连接（父链）、精确识别的账本守护进程、上述 `(sd-pam)`。
  - 其他进程照旧：命中项目路径或目标引用，或属于存活、必要信息不可读的同账号进程，就阻断。
  - 工具不 kill、不关闭会话、不终止作业：远端脚本中没有信号或终止调用。
  - 扫描输出逐个列出被拦进程的 PID、cmdline 与命中项，供"必须保留的作业"按 PID 报告。
- **第 4 项**：
  - D-a 已按 v0.83.2 更新；
  - D-c(1)、(3)、D-d、D-f 按 v0.83.1 原样保留；
  - D-e 只是耗时估计，不保证完成时间。

---

## 3. 新文件与 SHA（`OUT\` 下）

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `remote_c2_v4_1.py`（911 行） | `98b5b31dc78b7c80a648ed3ffd9d3bdec25520e511edc4a8de9892804e44d907` | **服务器端脚本** v0.83.2 |
| `run_c2_v4_1.py`（343 行） | `6940244a76497206ebbc9db1cc16314a4dd1bbd701cccd27b6a9955af0cd238c` | **本地编排** v0.83.2 |
| `poll_c2.py`（138 行） | `543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21` | **只读轮询** v0.83.2 |
| `DIFF_tools_v0831_to_v0832.diff` | `b85f73524107751058447c7a4fcefaf81978f2bc2d18300839f7cd894811d102` | 三个工具相对 v0.83.1 的 diff（附录 A） |
| `DIFF_tests_v0831_to_v0832.diff` | `568cd067530bb1211e17a7342076037b4b5476f032596ada8130ef986fc95f34` | 改动过的测试相对 v0.83.1 的 diff（附录 B） |
| `tests\test_proc_scan.py` | `31d81272b5ca4fd605a609ec32501b44b01e922e75ee5502ea7311a4ff058afc` | 42 例 |
| `tests\test_decide_c2_v4_1.py` | `08634bd40f23596ae9ec18b6ae45102f707896928aef251bccaa5e73eaa17c40` | 判据、边界、复用 |
| `tests\test_runner_retry.py` | `322055065cdd9e0a0c1faa90d6a044e904dbdc2bc8743f4897c7af1478c12078` | 重试 / 一次性 / 可重复 |
| `tests\test_unchanged_vs_v0831.py` | `c01818fcd9cbf16c2d4b7efcd312c972120129e22c4e2520b2c1dd484eee6fd0` | 逐函数比较 |
| `tests\rehearse_c2_tools_wsl.py` | `adf4d393b0d48f3776f9f2617088a9c744da6b467e8408a9dcb123a76128bc37` | WSL W0–W10 |
| `tests\check_untouched.py` | `21935fdf7ef0d8f3a1ec7ff9eb7b57acb5fe16b2c4d142f30feedfc1bb8faa67` | 未改动核对（加 `OLD`） |
| `tests\run_regression.py` | `f7e1a968d116e69cb22f7f425c5e75372e5f2d7f8272fdc5356d2fc3e8d6f183` | 与 v0.83.1 相同 |
| `tests_v0831\`（5 个文件） | 与 `OLD\tests\` 逐字节相同：`d97474ec`、`e320d0f4`、`ed79eddc`、`f7e1a968`、`5d70796c` | v0.83.1 原测试的副本，放在新工具目录下即测新工具 |
| `evidence\local\test_proc_scan.out.json` | `b3b15d0068ced7f1ef78d9046682adcb9c7255f0a9e5c8b3b07c114df57c5f17` | 42/42 |
| `evidence\local\test_decide_c2_v4_1.out.json` | `956c7b70e7161b107b7e3f3595ce02b4af973add48dc697a77ef66798f323c7c` | 6/6 |
| `evidence\local\test_runner_retry.out.json` | `e6d1b556cc4906769da465681beb1a8433277b1b9159f32c875beec3496f36ff` | 17/17 |
| `evidence\local\test_unchanged_vs_v0831.out.json` | `31cb7ababc17674774b4a2ee6c8372c77c6e5e0fa619a498d5301fce2d19b619` | PASS |
| `evidence\wsl\rehearse_c2_tools_wsl.out.json` | `d43c235ff744873959dcf68a1a3eb83e07e28f2f5de9476692df1608e5837736` | W0–W10 |
| `evidence\regression_v0831\test_proc_scan.out.json` | `d23ee203cf49c0ca56ea7ffd314d81b9ba18995e6e75a51b2f71513e39675226` | **= v0.83.1 原证据** |
| `evidence\regression_v0831\test_decide_c2_v4_1.out.json` | `f4d6cdc966d3bbc8d4aa986fe8528079933060a2b036c834b3c072e166dc9962` | 6/6；与 v0.83.1 不同只因输出中记录了新工具的 SHA |
| `evidence\regression_v0831\rehearse_c2_tools_wsl.out.json` | `45599f8c0fcee7d9edd9e9c9ebf2bcb4690a62006ee8dc2bad658429f96d4c26` | W0–W8 |
| `evidence\regression_v0831\run_regression.out.json` | `aa40deeecb5cd1d6e20f38d2ce16c72f62296520050e3c0929a63b58e1c7aa40` | **= v0.83.1 原输出** |
| `evidence\regression\`（6 个文件） | 与 v0.83.1 同名文件逐字节相同（`169f73f6`、`7e99a523`、`7b805405`、空文件） | 由 `run_regression.py` 生成 |
| `evidence\untouched_check.json` | `25eba17500337eecad5d05789541e97148bf6cd9434189700315c27097fa9e71` | §7 |

另有：
- 所有 `*.stderr.txt` 均为空（`e3b0c442…`）；
- 各证据中记录的工具 SHA：远端 `98b5b31d`，编排 `6940244a`，与上表相同。

---

## 4. 三种模式：本地命令、远端命令与 stdin SHA

### 4.1 本地命令（在 `T5` 下）

```bash
python -B cl83_2_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.2 阶段 B：deploy"
```

部署前被拒后的重试（第 2 次；以此类推，次数等于尝试序号）：

```bash
python -B cl83_2_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.2 阶段 B：deploy 第 2 次"
```

```bash
python -B cl83_2_c2_tools/run_c2_v4_1.py preflight "批准 CL v0.83.2 只读预检：preflight"
```

```bash
python -B cl83_2_c2_tools/run_c2_v4_1.py launch "批准 CL v0.83.2 阶段 C：launch"
```

```bash
python -B cl83_2_c2_tools/poll_c2.py 1800 6 13
```

- 证据写到 `OUT\evidence\<mode>\attempt_NN\`：`stdin.sha256`、`PAYLOAD.json`、`attempt.json`、`stdout.jsonl`、`stderr.raw`、`SSH_EXIT.json`。
- 门槛不满足时，编排在 SSH 之前就以 SystemExit 拒绝，列出每个前次尝试的具体原因。

### 4.2 远端命令（与 v0.83.1 相同）

```text
ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -
```

- **stdin**：`PAYLOAD_B64 = '<payload JSON 的 base64>'\n`，后接 `remote_c2_v4_1.py` 全文。
- **本地超时**：5 h。

**按当前绑定文件算出的 stdin SHA**（载荷与 v0.83.1 相同，只是远端脚本不同）

| 模式 | stdin SHA-256 | 字节 |
|---|---|---:|
| deploy | `8c8a0d224ecaaab9f101605d51d2fba891c8c6345640903d313d9119f131395f` | 774,977 |
| preflight | `ba9850fbeb3f6206ad98ad5e27dd8802c437a66ccc7eb860dff76aec299d80ee` | 95,197 |
| launch | `753f8e27b324feda44f97cb600477b6522b27d3a58f0d3943435696f461c7ae8` | 95,193 |

**launch 全部成立时，远端执行的启动命令**（不变）：

```text
<cfg python> -B -I P/code/task_CL83_h5_serial_v4_1/serial_driver.py launch C/serial_config_c2_v4_1.json b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f train-s02-batch-0002 train-s02-batch-0001
```

**轮询**：`python -B -I -S -`，stdin 为 `poll_c2.py` 的 `POLL` 脚本。v0.83.2 只改了本地读取启动记录的位置：从唯一的 launch 尝试目录读取。

**退出码**：远端与 v0.83.1 相同。deploy：3 = 部署前拒绝，4 = 写入失败（现场保留），0 = 部署且全部成立，5 = 部署但判据不全。preflight：0 / 3。launch：3 = 未启动，0 = 已启动，5 = 启动命令失败。

---

## 5. 测试结果（夹具测试 / 快照演练）

### 5.1 进程扫描 `tests\test_proc_scan.py`：42/42 PASS

**fixture 改动**（相对 v0.83.1）：基准中的 user manager 1722553 改为真实形态。
- exe `/usr/lib/systemd/systemd`（v0.83.1 是占位值 `/usr/bin/systemd`）；
- PPID 1；
- cgroup `user@1000090.service/init.scope`；
- 伪 `/proc` 增加 `cgroup()`。

**v0.83.1 的 20 例**：19 例期望不变，全部通过。期望改变只有 1 例：

| v0.83.1 用例 | v0.83.1 期望 | v0.83.2 | 依据 |
|---|---|---|---|
| `sd_pam_of_this_account_unreadable_stops` | 停止 | 改名 `sd_pam_companion_of_real_user_manager_exempt`：**通过并记录**（不可读项 cwd / exe / fd 已记录，父 exe 记录为 `/usr/lib/systemd/systemd`，历史对照 pid 相等、start_ticks 不等） | 附言第 1 项批准的例外 |

**新增 22 例**

| 用例 | 结果 | 失败的条件（`failed`） |
|---|---|---|
| 10/24 身份（pid、start_ticks、ppid 全同） | 通过；对照全部相等 | — |
| 其他身份 | 通过；对照全部不等 | — |
| cmdline 为 `(sd-pam) x` / `sd-pam` | 停止（不是候选，直接按规则 4） | — |
| 父进程非本账号 | 停止 | `parent_same_account` |
| 父进程不可读 | 停止 | `parent_fully_readable` |
| 父 exe 为 python（只有名字像） | 停止 | `parent_exe_is_system_systemd` |
| 父 exe 为 `/tmp/systemd` | 停止 | `parent_exe_is_system_systemd` |
| 父 cmdline 无 `--user` | 停止 | `parent_cmdline_has_--user` |
| 父 PPID ≠ 1 | 停止 | `parent_ppid_is_1` |
| 父 cgroup 为 session scope | 停止 | `parent_cgroup_in_user_manager_service` |
| cgroup 属其他 UID 的 user@ | 停止 | 同上 |
| 子 cgroup ≠ 父 | 停止 | `child_cgroup_equals_parent` |
| cgroup 不可读 | 停止 | 同上，并记 `cgroup_errors` |
| cgroup v1 的 `name=systemd` 行 | 通过 | — |
| 父 start_ticks 在扫描中变化 | 停止 | `parent_start_ticks_unchanged` |
| 子 start_ticks 在收尾复核时变化 | 停止 | `child_start_ticks_unchanged` |
| 父子关系改变 | 停止 | `parent_child_relation_unchanged` |
| 父进程不存在 | 停止 | `parent_alive` 等 |
| 两个同形态进程 | 两个都停止，加 `more_than_one_sd_pam` | — |
| `(sd-pam)` 可读的 cwd 指向 dev 残留 | 停止：引用 + 项目进程，不豁免 | — |
| `(sd-pam)` 已豁免，但另有一个本账号不可读的 SSH 会话 | 仍停止，只因该会话 | — |

**两点说明**
- 每个停止例的 `failed` 恰好只含所改的那一条（见证据 `details`）。
- 子进程的 start_ticks 若在它**自己的条目读取期间**就变了，按 v0.83.1 规则归为 PID 复用 / 已退出，单独记录；只有在收尾复核时才变，才因此停止。这两种情形都测过。

### 5.2 判据与启动边界 `tests\test_decide_c2_v4_1.py`：6/6 组 PASS

- 基准观测：35 项判据全部成立。
- 58 个变体，每个恰好只让指定集合失败；35 项判据每项都至少失败一次。
- 期望改变 1 处：v0.83.1 的 `sd_pam_unreadable`（期望两项进程判据失败）改为 `sd_pam_companion_of_real_user_manager`（期望全部成立）。依据同 5.1。
- 新增 2 个变体：父进程不是真实 user manager；`(sd-pam)` 带可读的目标引用。两者都恰好让 `processes_no_other_job_reference_or_unreadable` 与 `dev_residual_no_process_reference` 失败。
- 启动边界 10 例：结果与 v0.83.1 完全相同（deploy / preflight 调用启动器 0 次，launch 任一判据失败 0 次，全部成立 1 次）；真实 `launch()` 的 argv 末段仍恰为 `0002 0001`。
- 复用逐字比较：15 个 v4 函数仍逐字相同。

### 5.3 编排重试 `tests\test_runner_retry.py`：17/17 PASS

| 用例 | 结果 |
|---|---|
| 首次 deploy | 运行；6 个证据文件齐全，记录授权行与次数 1、版本 v0.83.2 |
| 部署前被拒（退出码 3、输出完整）后，用"第 2 次" / "第 3 次" | **允许**，旧证据哈希不变 |
| 次数不带 / 为 3 / 为 1（第 2 次尝试时） | 拒绝，不 SSH |
| 前次退出码 0 / 4 / 5 | 拒绝（"remote exit code N, not 3"） |
| 前次退出码 255 且无输出 | 拒绝；其 `SSH_EXIT.json` 写明不当作"从未连接" |
| 前次本地超时 | 拒绝（exit None、note `local timeout`） |
| 前次输出缺 `done` | 拒绝 |
| 前次含写入事件 | 拒绝 |
| 前次输出有不可解析行 | 拒绝 |
| 前次 stdin 不同（其他工具或载荷） | 拒绝 |
| 只有空尝试目录 | 拒绝 |
| 混合历史：第 1 次正常被拒、第 2 次超时 | 第 3 次永远拒绝，原因只点名 attempt_02 |
| launch 首次之后，无论结果如何（被拒 / 255 / 超时） | 再次 launch 一律拒绝，不 SSH，旧证据不变 |
| preflight | 可重复 3 次；带次数的授权行被拒 |
| v0.83.1 授权行 | 被拒 |

### 5.4 WSL `tests\rehearse_c2_tools_wsl.py`：11/11 PASS

环境：Ubuntu-22.04，真实 `/proc`，真实 v4.1 驱动，树为 `/var/tmp/cl832_c2`。

| 例 | 结果 |
|---|---|
| W0–W8 | 与 v0.83.1 的同名例逐项相同，全部通过：W0 写入前拒绝；W1 部署，只有夹具无法成立的 3 项失败；W2–W5 预检及三类拦截；W6 launch 原样判据拒绝；W7 豁免 3 项后启动器恰调用 1 次，argv 恰为 `0002 0001`，驱动停在预占前；W8 再次 deploy 被拒 |
| **W9**：`(sd-pam)`（cmdline 恰为 `(sd-pam)`、不可转储、同 UID），父进程只是名字像 user manager（argv[0] 为 `/lib/systemd/systemd`，带 `--user`） | 停止，额外失败的判据与 W3–W5 相同。`failed` 恰为 `parent_exe_is_system_systemd`（实际 exe `/usr/bin/python3.10`）、`parent_ppid_is_1`（PPID 444）、`parent_cgroup_in_user_manager_service`（cgroup `/`）；`parent_cmdline_has_--user` 成立，说明名字和参数都在、仍被拒。子进程 cwd / exe / fd / root 不可读，已记录。**不可转储子进程的 `/proc/<pid>/cgroup` 在真实 `/proc` 上可读**（值为 `/`，WSL 内核） |
| **W10**：编排的重试判定直接用于 W0、W1 的真实远端输出 | W0（部署前拒绝）→ 问题列表为空，即**可重试**；W1（已部署）→ 拒绝，原因为退出码 5、没有部署前拒绝、终态不是 `deployed=false`、含写入事件 `code_deployed`、`config_written`、`deploy_verified`、`preflight_verdict` |

### 5.5 回归：v0.83.1 的全部测试，原样在新工具上重跑

运行的是 `tests_v0831\` 中与 `OLD\tests\` 逐字节相同的副本。

| v0.83.1 测试 | 结果 | 说明 |
|---|---|---|
| `test_proc_scan.py` | 20/20 PASS | 输出 `d23ee203…` 与 v0.83.1 原证据**逐字节相同**。其中 `sd_pam_of_this_account_unreadable_stops` 在新工具上仍是停止：它的伪父进程不满足真实 user manager 的证据（exe `/usr/bin/systemd`，没有 cgroup），所以例外不适用，结果正确 |
| `test_decide_c2_v4_1.py` | 6/6 PASS | 包括 56 个变体与 10 个启动边界例 |
| `rehearse_c2_tools_wsl.py` | W0–W8 全部 PASS | 树为 `/var/tmp/cl831_c2`，已删除 |
| `run_regression.py` | 与 v0.83.1 相同 | 输出 `aa40deee…` = v0.83.1 原输出。CL81 `test_c2_local` 原样 PASS，在 v4.1 上仍是同一 KeyError；v4 `test_decide_c` 两种方式都 PASS |
| `check_untouched.py`（v0.83.1 版） | 本任务用扩展版代替，§7 | — |

**期望改变的范围**：只限本次批准的 `(sd-pam)` 例外与 deploy 重试行为。
- `(sd-pam)`：只有新测试中的 1 个扫描用例与 1 个判据变体改变了期望。v0.83.1 原测试原样运行时没有任何期望需要改变，原因见上表。
- deploy 重试：v0.83.1 没有编排层的测试。行为改变有两处，都是本次批准的内容：
  - 退出码 255 且无输出不再视为"从未连接"；
  - deploy 不再"连上过一次即永久拒绝"，改为按 §2.2 的条件判定。

### 5.6 逐函数比较 `tests\test_unchanged_vs_v0831.py`：PASS

| 文件 | 改 | 新增 | 删 | 相同 |
|---|---|---|---|---:|
| `remote_c2_v4_1.py` | `ProcFS`、`deploy`、`observe`、`scan_processes` | `cgroup_path`、`companion_first_look`、`read_items`、`user_manager_companion` | 无 | 28 |
| `run_c2_v4_1.py` | `main` | `approval_line`、`attempt_dirs`、`deploy_attempt_problems`、`gate`、`run_mode`、`strict_jsonl` | 无 | 9 |
| `poll_c2.py` | `launch_record` | 无 | 无 | 1 |

另外，取自 v4 阶段 C / B 的 15 个函数仍逐字相同。

---

## 6. 局限与阻点（未放宽）

**L1. 服务器上 `(sd-pam)` 的父进程从未被记录。**
- 10/24 的 `PROC_PREFLIGHT_RAW.json` 只读了 `(sd-pam)` 本身（cmdline 可读，cwd / fd 为 EACCES），没有读 1722553。
- 所以 exe、cmdline、PPID、cgroup 是否满足 §2.1 的条件，本地无法得知。
- 不满足时，工具按设计停止，扫描输出的 `user_manager_companion[*].failed` 会写明是哪一条。

**L2. 豁免路径只在伪 `/proc` 上验证过。**
- 要在真实 `/proc` 上走通，需要一个真实的 `systemd --user` 父进程（exe 为系统 systemd 二进制、PPID 1、cgroup 在 `user@<uid>.service`）。WSL 没有 systemd 作为 PID 1，本地无法构造。
- 真实 `/proc` 上验证过的部分：
  - 只凭名字的父进程被拒绝（W9）；
  - 不可转储进程的 cgroup 可读（WSL 内核）。
- 服务器内核上的可读性未验证。

**L3. 关于 cgroup 的推断，未在服务器验证。**
- 推断：在 systemd 247 及以上（Ubuntu 22.04 为 249），`systemd --user` 与 `(sd-pam)` 同在 `user@<uid>.service/init.scope`。
- 若服务器上二者不在同一 cgroup，`child_cgroup_equals_parent` 不成立，结果是停止。

**L4. 其他 SSH 登录、tmux、空闲 shell 仍会阻断**（附言第 3 项）。
- 工具不处理它们，须在阶段 B / C 前由使用者退出。
- 有必须保留的作业时，扫描输出给出 PID、cmdline、命中项，按附言暂停部署并报告。

---

## 7. 未改动核对（`evidence\untouched_check.json`）

| 目录 | 基准 | 结果 |
|---|---|---|
| `T5\cl75_driver_v4\` | CL v0.83 开工快照 | 共 138 个文件，其中含勘误 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`（`ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016`）；逐字节相同；无 `__pycache__` |
| `T5\cl83_driver_v4_1\` | `STAGE_A_REPORT_v4_1.md` §4 加报告、提示、附言 | 全部相同；无其他文件；无 `__pycache__` |
| `T5\cl81_c2_resume\` | `CL81_REPORT.md` §2 P2 | 全部相同；无其他文件；无 `__pycache__` |
| `T5\cl83_1_c2_tools\` | 本任务开工时的全量快照（29 个文件），加其 `REPORT.md` §3（17 行） | 29 个文件逐字节相同；`REPORT.md` 仍为 `29e6b165…`；§3 所列 17 个 SHA 全部相同；无 `__pycache__` |

`T5` 下没有本任务生成的 `__pycache__`。新工作只写 `OUT\` 与 WSL 临时目录，后者已删除。

---

## 8. 未决项（待裁定）

| # | 事项 |
|---|---|
| D-g | "系统 systemd 二进制"取 `/usr/lib/systemd/systemd` 与 `/lib/systemd/systemd` 两条路径（exe readlink 的实际值）。服务器若在其他路径，例外不适用，结果是停止 |
| D-h | cgroup 条件取"父进程在 `user@<uid>.service` 之下，且子进程与父进程 cgroup 相同"，不硬性要求 `init.scope` 后缀。v1 层级取 `name=systemd` 行 |
| D-i | 重试要求前次与本次 stdin SHA 相同，即同一工具、同一载荷。若在两次之间改了任何绑定文件或工具，前次尝试就"不对应本次"，deploy 将被拒绝；此时须另批新的工具版本与新证据目录 |
| D-j | launch 一次性的口径：任何已有的 launch 尝试（含 255、超时）都永久拒绝再次 launch。这是按审查方附注的理解实现的；若用户本意不同，以用户说明为准 |

v0.83.1 的 D-b 已由本次附言第 1 项裁定，D-a、D-c、D-d、D-e、D-f 已由第 3、4 项裁定（§2.4）。

---

## 9. 停止点

本报告交付后停止。下列事项各自另批：
- 阶段 B：deploy，一次 SSH；可按 §2.2 在部署前被拒后凭新批准重试；
- 阶段 C：launch 一次，加 `poll_c2.py` 只读轮询。

执行前，本账号的其他 SSH 登录、tmux 与空闲 shell 须由使用者自行退出。

---

## 附录 A：三个工具相对 v0.83.1 的 diff 全文（`DIFF_tools_v0831_to_v0832.diff`）

```diff
--- cl83_1_c2_tools/remote_c2_v4_1.py (v0.83.1)
+++ cl83_2_c2_tools/remote_c2_v4_1.py (v0.83.2)
@@ -1,4 +1,4 @@
-"""CL v0.83.1 C-2 server side for driver v4.1 (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One mode per
+"""CL v0.83.2 C-2 server side for driver v4.1 (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One mode per
 call (PAYLOAD['mode']), one SSH per call.  -B keeps bytecode out of the code dir, -I keeps the user site / environment
 out; no -S: the deployed v4_rules (imported by the driver's load_config / start_problems) needs numpy.
   deploy     pre-deploy criteria (target code dir absent, config file absent, control dir = expected state, payload =
@@ -13,7 +13,11 @@
 sha_stat, listing, status_rpc, isolation_ledger, bindings, loginctl, four_gates, stat_fields, launch; from
 remote_stage_b.py 2f36083a sha_bytes, put.  New: the process scan (CL v0.83.1 supplementary note 1), the v4.1
 observation and criteria, the mode dispatch.  Writes nothing except in deploy; sends no signal; the ledger only via
-RPC `status`."""
+RPC `status`.
+v0.83.2 (approval note 19:50): one structural exception in the scan -- the user manager's companion `(sd-pam)` of this
+account (user_manager_companion): its unreadable items are recorded instead of stopping, everything readable is still
+read and checked against the target roots; at most one such process; no PID binding (the 10/24 identity is a
+comparison only).  ProcFS gains cgroup(); the identity rows carry the tool version."""
 import base64
 import hashlib
 import json
@@ -30,6 +34,10 @@
 FIXED_START, FIXED_THROUGH = 'train-s02-batch-0002', 'train-s02-batch-0001'  # D4: the formal launch arguments
 PLAN = ('train-s02-batch-0002', 'train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001')
 MODES = ('deploy', 'preflight', 'launch')
+TOOL_VERSION = 'cl-v0.83.2'
+USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd')  # the system systemd binary (readlink of exe)
+SD_PAM_HISTORY = {'pid': 1722555, 'start_ticks': 529841779, 'ppid': 1722553,
+                  'source': 'task_D_v0_40 PREFLIGHT_BLOCKER.md 84a7753a / PROC_PREFLIGHT_RAW.json b34a0ad6 (2026-10-24)'}
 
 
 # ---------- unchanged from remote_stage_c.py (4cebace2) ----------
@@ -288,6 +296,9 @@
                 continue  # closed between listdir and readlink
         return out
 
+    def cgroup(self, pid):
+        return open('%s/%d/cgroup' % (self.root, pid)).read()
+
 
 def err_kind(exc):
     if isinstance(exc, (FileNotFoundError, ProcessLookupError)):
@@ -365,19 +376,95 @@
     return chain, 'CONFIRMED (%d processes; %s)' % (len(chain), '; '.join(notes) or 'chain reached pid 1')
 
 
+def read_items(fs, pid):
+    items = {}
+    for name, get in (('cmdline', lambda: fs.cmdline(pid)), ('exe', lambda: fs.link(pid, 'exe')), ('cwd', lambda: fs.link(pid, 'cwd')),
+                      ('root', lambda: fs.link(pid, 'root')), ('fd', lambda: fs.fds(pid))):
+        try:
+            items[name] = get()
+        except Exception as exc:
+            items[name] = {'error': err_kind(exc)}
+    return items
+
+
+def cgroup_path(text):
+    """The unified (`0::`) hierarchy path of /proc/<pid>/cgroup, else the `name=systemd` one."""
+    paths = {}
+    for line in text.splitlines():
+        parts = line.split(':', 2)
+        if len(parts) == 3:
+            paths[parts[1]] = parts[2]
+    return paths[''] if '' in paths else paths.get('name=systemd')
+
+
+def companion_first_look(fs, pid, st):
+    """First reads for a `(sd-pam)` candidate: its parent (stat, uids, every item) and both cgroups."""
+    ppid = st['ppid']
+    pst = fs.stat(ppid)
+    look = {'parent_pid': ppid, 'parent_stat': pst, 'parent_uids': fs.uids(ppid) if pst else None,
+            'parent_items': read_items(fs, ppid) if pst else {}}
+    for who, p in (('child', pid), ('parent', ppid)):
+        try:
+            look[who + '_cgroup'] = cgroup_path(fs.cgroup(p))
+        except Exception as exc:
+            look[who + '_cgroup'] = None
+            look[who + '_cgroup_error'] = err_kind(exc)
+    return look
+
+
+def user_manager_companion(fs, rec, look, own_uid):
+    """CL v0.83.2 §1(a) + approval note 1: an account process with cmdline exactly `(sd-pam)` is the companion of this
+    account's real user manager only if all hold, the stability items re-read at the end of the scan.  The parent is
+    the real user manager not by a name: its exe resolves to the system systemd binary, its cmdline has `--user`, it is
+    a child of pid 1, fully readable, of this account, and its cgroup is this account's user@<uid>.service, the same
+    cgroup as the child's; parent / child start ticks and the parent-child relation unchanged."""
+    pst, pitems = look['parent_stat'], look['parent_items']
+    pexe = pitems.get('exe') if isinstance(pitems.get('exe'), str) else None
+    pcmd = pitems.get('cmdline') if isinstance(pitems.get('cmdline'), list) else None
+    service = '/user.slice/user-%d.slice/user@%d.service' % (own_uid, own_uid)
+    pcg = look.get('parent_cgroup')
+    child2, parent2 = fs.stat(rec['pid']), fs.stat(look['parent_pid'])
+    checks = {
+        'cmdline_exactly_(sd-pam)': rec.get('cmdline') == ['(sd-pam)'],
+        'parent_alive': pst is not None,
+        'parent_same_account': bool(look['parent_uids']) and look['parent_uids'][1] == own_uid,
+        'parent_fully_readable': pst is not None and not any(isinstance(v, dict) and 'error' in v for v in pitems.values()),
+        'parent_exe_is_system_systemd': pexe in USER_MANAGER_EXES,
+        'parent_cmdline_has_--user': bool(pcmd) and '--user' in pcmd,
+        'parent_ppid_is_1': pst is not None and pst['ppid'] == 1,
+        'parent_started_before_child': pst is not None and pst['start_ticks'] <= rec['start_ticks'],
+        'parent_cgroup_in_user_manager_service': isinstance(pcg, str) and (pcg == service or pcg.startswith(service + '/')),
+        'child_cgroup_equals_parent': isinstance(look.get('child_cgroup'), str) and look.get('child_cgroup') == pcg,
+        'child_start_ticks_unchanged': child2 is not None and child2['start_ticks'] == rec['start_ticks'],
+        'parent_start_ticks_unchanged': parent2 is not None and pst is not None and parent2['start_ticks'] == pst['start_ticks'],
+        'parent_child_relation_unchanged': child2 is not None and child2['ppid'] == look['parent_pid'],
+    }
+    history = {k: {'now': v, 'recorded_2026_10_24': SD_PAM_HISTORY[k], 'equal': v == SD_PAM_HISTORY[k]}
+               for k, v in (('pid', rec['pid']), ('start_ticks', rec['start_ticks']), ('ppid', rec['ppid']))}
+    return {'ok': all(checks.values()), 'checks': checks, 'failed': sorted(k for k, v in checks.items() if not v),
+            'parent': {'pid': look['parent_pid'], 'exe': pexe, 'cmdline': pcmd, 'ppid': pst and pst['ppid'],
+                       'start_ticks': pst and pst['start_ticks'], 'uids': look['parent_uids'], 'cgroup': pcg,
+                       'unreadable': sorted(k for k, v in pitems.items() if isinstance(v, dict) and 'error' in v)},
+            'child_cgroup': look.get('child_cgroup'), 'cgroup_errors': {k: look[k] for k in ('child_cgroup_error', 'parent_cgroup_error') if k in look},
+            'history_comparison': {'source': SD_PAM_HISTORY['source'], 'note': 'comparison only, not a condition', **history}}
+
+
 def scan_processes(fs, me, own_uid, project_root, target_roots, daemon_argv, watch_names):
     """Rules: (1) another driver / writer job of this project, or any process holding a reference to a target dir or
     product, stops; (2) this script and the control processes confirmed by parent chain + start ticks as this
     session's are not another job (their unreadable fds are recorded only, never a name-based exemption); (3) other
     users' unreadable processes are recorded as blind spots; (4) any other live process of this account whose
     cmdline / exe / cwd / root / fds cannot all be read stops -- an absent project path on its command line does not
-    make it unrelated; processes that exit during the scan are recorded apart; (5) no further exception."""
+    make it unrelated; processes that exit during the scan are recorded apart; (5) no further exception.
+    v0.83.2: an account process with cmdline exactly `(sd-pam)` that passes user_manager_companion, and is the only
+    such process, has its unreadable items recorded instead of stopping; its readable items still stop on a hit."""
     chain, confirmation = own_chain(fs, me, own_uid)
     exempt = {c['pid']: c for c in chain}
     out = {'own_uid': own_uid, 'self_pid': me, 'own_session': [], 'own_session_confirmation': confirmation,
            'project_processes': [], 'references': [], 'unreadable_same_account': [], 'blind_spots_other_users': [],
            'real_uid_own_but_privileged': [], 'exited_during_scan': [], 'ledger_daemons': [],
-           'unrelated_same_account': [], 'unrelated_other_users_count': 0}
+           'unrelated_same_account': [], 'unrelated_other_users_count': 0, 'user_manager_companion': []}
+    sd_pam = []  # v0.83.2: every account process whose cmdline is exactly `(sd-pam)`, judged after the loop
     for pid in fs.pids():
         st = fs.stat(pid)
         uids = fs.uids(pid) if st else None
@@ -405,6 +492,9 @@
         rec['cmdline'] = cmd
         target = hits_of(items, target_roots)
         if uids[1] == own_uid:
+            if cmd == ['(sd-pam)']:
+                sd_pam.append({'rec': rec, 'items': items, 'look': companion_first_look(fs, pid, st)})
+                continue
             if unreadable:
                 out['unreadable_same_account'].append(rec)
                 continue
@@ -430,7 +520,22 @@
             out['blind_spots_other_users'].append({'pid': pid, 'comm': st['comm'], 'uids': uids, 'unreadable': rec['unreadable']})
         else:
             out['unrelated_other_users_count'] += 1
+    for c in sd_pam:  # v0.83.2: the exception covers only unreadable items; what is readable is still checked
+        rec = c['rec']
+        res = user_manager_companion(fs, rec, c['look'], own_uid)
+        target, project = hits_of(c['items'], target_roots), hits_of(c['items'], [project_root])
+        exempt = res['ok'] and len(sd_pam) == 1 and not target and not project
+        out['user_manager_companion'].append({**rec, 'exempt': exempt, 'only_one': len(sd_pam) == 1, **res,
+                                              'readable_target_hits': target, 'readable_project_hits': project})
+        if target:
+            out['references'].append({**rec, 'role': 'sd_pam', 'hits': target})
+        if project:
+            out['project_processes'].append({**rec, 'hits': project, 'watch_names': []})
+        if not exempt and rec['unreadable']:
+            out['unreadable_same_account'].append({**rec, 'sd_pam_failed': res['failed'], 'only_one': len(sd_pam) == 1})
     out['stop_reasons'] = [k for k in ('project_processes', 'references', 'unreadable_same_account') if out[k]]
+    if len(sd_pam) > 1:
+        out['stop_reasons'].append('more_than_one_sd_pam')
     if not any(c['pid'] == me for c in out['own_session']):
         out['stop_reasons'].append('own_script_not_identified')
     out['ok'] = not out['stop_reasons']
@@ -474,7 +579,7 @@
     emit('nvidia_smi', **obs['nvidia_smi'])
     user = (run(['id', '-un']).get('stdout') or '').strip() or None
     emit('identity', user=user, uid=os.getuid(), euid=os.geteuid(), python=sys.executable, python_version=sys.version,
-         host=run(['hostname']).get('stdout', '').strip())
+         host=run(['hostname']).get('stdout', '').strip(), tool_version=TOOL_VERSION)
     emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
     obs['user'] = user
     obs['loginctl'] = loginctl(user)
@@ -739,7 +844,7 @@
     pre = {'nvidia_smi': run(['nvidia-smi'])}
     emit('nvidia_smi', **pre['nvidia_smi'])
     emit('identity', user=(run(['id', '-un']).get('stdout') or '').strip() or None, uid=os.getuid(), euid=os.geteuid(),
-         python=sys.executable, host=run(['hostname']).get('stdout', '').strip())
+         python=sys.executable, host=run(['hostname']).get('stdout', '').strip(), tool_version=TOOL_VERSION)
     emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
     pre.update(code_dir_exists=os.path.lexists(code), config_path=cfg_path, config_exists=os.path.lexists(cfg_path),
                control_listing=listing(control) if os.path.isdir(control) else None)
--- cl83_1_c2_tools/run_c2_v4_1.py (v0.83.1)
+++ cl83_2_c2_tools/run_c2_v4_1.py (v0.83.2)
@@ -1,7 +1,15 @@
-"""CL v0.83.1 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
-argv: <deploy|preflight|launch> "<approval line>"   (the line must equal APPROVALS[mode]; it is written to the evidence)
-deploy and launch refuse if evidence/<mode>/SSH_EXIT.json exists (an attempt that reached the server; an attempt that
-never connected -- exit 255, no stdout -- is recorded as attempt_NN.json only).  preflight may be repeated.
+"""CL v0.83.2 C-2 local runner for driver v4.1: ONE ssh per call, one mode per call.
+argv: <deploy|preflight|launch> "<approval line>"   (the line must equal approval_line(mode, n); it is written to the
+evidence together with the attempt number n)
+Attempt gates (v0.83.2, approval note 19:50 item 2; every earlier attempt dir is kept, nothing is overwritten):
+  deploy     attempt n >= 2 only if EVERY earlier deploy attempt shows, from its own complete evidence, that it never
+             entered the write branch: recorded exit code exactly 3 (no timeout), the same stdin SHA as now (same tool and
+             payload), stdout complete (every line JSON, first `nvidia_smi`, last `done`), `pre_deploy_verdict` with
+             all_pass false, `done` deployed=false, and none of the write-branch events.  The line for n >= 2 carries
+             the count: "... deploy 第 n 次".  Anything else -- exit 0 / 4 / 5 / 255 / timeout, missing or truncated
+             output, an unclear result -- refuses (exit 255 with no output is NOT taken as "never connected").
+  launch     one-shot: any earlier launch attempt dir, whatever its outcome, refuses.
+  preflight  may be repeated.
 Server side: remote_c2_v4_1.py (stdin; python -B -I -, site-packages needed for numpy).  The payload is built only from
 bound local files, each SHA-checked here (see build_payload); deploy adds the file contents.  SSH parameters as in
 v4 stage B / C: -i, BatchMode=yes, StrictHostKeyChecking=yes."""
@@ -21,8 +29,11 @@
 R2 = T5 / 'cl61_h5_contract/stage1r2/code'
 P = '/mnt/disk1/thsxw/unitraj_av2_v1'
 REMOTE_SCRIPT = HERE / 'remote_c2_v4_1.py'
-APPROVALS = {'deploy': '批准 CL v0.83.1 阶段 B：deploy', 'preflight': '批准 CL v0.83.1 只读预检：preflight',
-             'launch': '批准 CL v0.83.1 阶段 C：launch'}
+TOOL_VERSION = 'cl-v0.83.2'
+APPROVALS = {'deploy': '批准 CL v0.83.2 阶段 B：deploy', 'preflight': '批准 CL v0.83.2 只读预检：preflight',
+             'launch': '批准 CL v0.83.2 阶段 C：launch'}
+WRITE_BRANCH = ('code_deployed', 'config_written', 'deploy_failed', 'deploy_verified', 'preflight_verdict',
+                'launch_command', 'driver_started')
 SSH = ['ssh', '-i', r'C:\Users\12254\.ssh\id_ed25519', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
        '-o', r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts', '-o', 'HostKeyAlgorithms=ssh-ed25519',
        '-o', 'ConnectTimeout=15', 'thsxw@10.4.42.243']
@@ -201,37 +212,111 @@
     return out
 
 
-def main(argv):
-    if len(argv) != 3 or argv[1] not in APPROVALS or argv[2] != APPROVALS[argv[1]]:
-        raise SystemExit('usage: run_c2_v4_1.py <mode> "<approval line>"; lines: %s' % json.dumps(APPROVALS, ensure_ascii=False))
+def approval_line(mode, n):
+    """The line attempt n of this mode needs: deploy n >= 2 carries the count; launch exists only for n == 1."""
+    if mode == 'deploy' and n >= 2:
+        return '%s 第 %d 次' % (APPROVALS['deploy'], n)
+    return APPROVALS[mode]
+
+
+def attempt_dirs(ev):
+    return sorted(p for p in ev.glob('attempt_*') if p.is_dir())
+
+
+def strict_jsonl(raw):
+    """Every non-empty line must be a JSON object with a kind; None if the output is not completely parseable."""
+    rows = []
+    for line in raw.decode('utf-8', 'replace').splitlines():
+        if not line.strip():
+            continue
+        try:
+            row = json.loads(line)
+        except ValueError:
+            return None
+        if not isinstance(row, dict) or 'kind' not in row:
+            return None
+        rows.append(row)
+    return rows
+
+
+def deploy_attempt_problems(adir, stdin_sha):
+    """Why an earlier deploy attempt does NOT prove that it stopped before the write branch ([] = proven)."""
+    problems = []
+    need = ('attempt.json', 'stdin.sha256', 'PAYLOAD.json', 'stdout.jsonl')
+    missing = [n for n in need if not (adir / n).is_file()]
+    if missing:
+        return ['evidence files missing: %s' % missing]
+    att = json.loads((adir / 'attempt.json').read_text(encoding='utf-8'))
+    if att.get('exit_code') != 3:
+        problems.append('remote exit code %r, not 3' % att.get('exit_code'))
+    if att.get('note'):
+        problems.append('attempt note %r' % att.get('note'))
+    if (adir / 'stdin.sha256').read_text(encoding='utf-8').strip() != stdin_sha:
+        problems.append('stdin SHA differs from this run (other tool or payload)')
+    rows = strict_jsonl((adir / 'stdout.jsonl').read_bytes())
+    if rows is None:
+        return problems + ['stdout not completely parseable']
+    kinds = [r['kind'] for r in rows]
+    if not rows or kinds[0] != 'nvidia_smi' or kinds[-1] != 'done':
+        problems.append('stdout incomplete: first %r, last %r' % (kinds[:1], kinds[-1:]))
+    pre = next((r for r in rows if r['kind'] == 'pre_deploy_verdict'), None)
+    if not pre or pre.get('all_pass') is not False:
+        problems.append('no pre_deploy_verdict with all_pass false')
+    done = rows[-1] if rows and kinds[-1] == 'done' else {}
+    if done.get('deployed') is not False:
+        problems.append('done does not say deployed=false')
+    entered = sorted(set(kinds) & set(WRITE_BRANCH))
+    if entered:
+        problems.append('write-branch events present: %s' % entered)
+    return problems
+
+
+def gate(mode, ev, stdin_sha):
+    """(attempt number, problems): problems non-empty -> this call must not run."""
+    dirs = attempt_dirs(ev)
+    n = len(dirs) + 1
+    if mode == 'launch' and dirs:
+        return n, ['launch is one-shot: earlier attempt(s) %s exist (whatever their outcome)' % [d.name for d in dirs]]
+    problems = []
+    if mode == 'deploy':
+        for d in dirs:
+            problems += ['%s: %s' % (d.name, p) for p in deploy_attempt_problems(d, stdin_sha)]
+    return n, problems
+
+
+def run_mode(argv, ssh=None, ev_root=None):
+    """One call: gate, then one SSH (injectable for tests), then every evidence file of the attempt."""
+    if len(argv) != 3 or argv[1] not in APPROVALS:
+        raise SystemExit('usage: run_c2_v4_1.py <mode> "<approval line>"; modes: %s' % sorted(APPROVALS))
     mode, approval = argv[1], argv[2]
-    ev = HERE / 'evidence' / mode
+    ev = (ev_root or HERE / 'evidence') / mode
     ev.mkdir(parents=True, exist_ok=True)
-    if mode in ('deploy', 'launch') and (ev / 'SSH_EXIT.json').exists():
-        raise SystemExit('%s SSH already reached the server once; no retry' % mode)
     payload = build_payload(mode)
     script = script_for(payload)
-    n = len(list(ev.glob('attempt_*'))) + 1
+    n, problems = gate(mode, ev, sha(script))
+    if problems:
+        raise SystemExit('%s refused: %s' % (mode, json.dumps(problems, ensure_ascii=False)))
+    if approval != approval_line(mode, n):
+        raise SystemExit('%s attempt %d needs the approval line %r' % (mode, n, approval_line(mode, n)))
     adir = ev / ('attempt_%02d' % n)
     adir.mkdir()
     (adir / 'stdin.sha256').write_text(sha(script) + '\n', encoding='utf-8')
     (adir / 'PAYLOAD.json').write_text(json.dumps({**summary_payload(payload), 'remote_script_sha256': sha(REMOTE_SCRIPT.read_bytes()),
-                                                   'runner_sha256': sha(Path(__file__).read_bytes()), 'approval_line': approval},
+                                                   'runner_sha256': sha(Path(__file__).read_bytes()), 'tool_version': TOOL_VERSION,
+                                                   'approval_line': approval, 'attempt': n},
                                                   indent=1, sort_keys=True, ensure_ascii=False), encoding='utf-8')
     start = datetime.datetime.now(datetime.timezone.utc)
     try:
-        cp = subprocess.run(SSH + [REMOTE], input=script, capture_output=True, timeout=TIMEOUT[mode])
+        cp = (ssh or subprocess.run)(SSH + [REMOTE], input=script, capture_output=True, timeout=TIMEOUT[mode])
         rc, out, err, note = cp.returncode, cp.stdout, cp.stderr, None
     except subprocess.TimeoutExpired as exc:
         rc, out, err, note = None, exc.stdout or b'', exc.stderr or b'', 'local timeout'
     end = datetime.datetime.now(datetime.timezone.utc)
-    result = {'mode': mode, 'attempt': n, 'approval_line': approval, 'local_clock_utc_start': start.isoformat(),
-              'local_clock_utc_end': end.isoformat(), 'exit_code': rc, 'note': note, 'stdout_bytes': len(out),
-              'stderr_bytes': len(err), 'stderr_tail': err.decode('utf-8', 'replace')[-2000:], 'stdin_sha256': sha(script)}
+    result = {'mode': mode, 'attempt': n, 'approval_line': approval, 'tool_version': TOOL_VERSION,
+              'local_clock_utc_start': start.isoformat(), 'local_clock_utc_end': end.isoformat(), 'exit_code': rc, 'note': note,
+              'stdout_bytes': len(out), 'stderr_bytes': len(err), 'stderr_tail': err.decode('utf-8', 'replace')[-2000:],
+              'stdin_sha256': sha(script)}
     (adir / 'attempt.json').write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding='utf-8')
-    if rc == 255 and not out:
-        print(json.dumps(result, indent=1, ensure_ascii=False))
-        raise SystemExit('ssh did not connect; nothing ran on the server')
     (adir / 'stdout.jsonl').write_bytes(out)
     (adir / 'stderr.raw').write_bytes(err)
     rows = jsonl(out)
@@ -242,11 +327,16 @@
     started = next((r for r in rows if r['kind'] == 'driver_started'), None)
     result['driver'] = started and {k: started[k] for k in ('pid', 'stat', 'ppid_is_1', 'own_session', 'alive', 'logs')}
     result['done'] = next((r for r in rows if r['kind'] == 'done'), None)
+    if rc == 255 and not out:
+        result['note_255'] = 'exit 255 with no output: whether the remote ran is unknown; not taken as "never connected"'
     text = json.dumps(result, indent=1, ensure_ascii=False, default=str)
     (adir / 'SSH_EXIT.json').write_text(text, encoding='utf-8')
-    if mode in ('deploy', 'launch'):
-        (ev / 'SSH_EXIT.json').write_text(text, encoding='utf-8')
     print(text)
+    return result
+
+
+def main(argv):
+    run_mode(argv)
 
 
 if __name__ == '__main__':
--- cl83_1_c2_tools/poll_c2.py (v0.83.1)
+++ cl83_2_c2_tools/poll_c2.py (v0.83.2)
@@ -1,4 +1,4 @@
-"""CL v0.83.1 C-2 local read-only observer (derived from cl75_driver_v4/stage_c/poll_c.py 45132082; same rules).
+"""CL v0.83.2 C-2 local read-only observer (derived from cl75_driver_v4/stage_c/poll_c.py 45132082; same rules).
 Every INTERVAL s (>= 1800) one short read-only SSH reads the v4.1 driver's /proc state (pid and start_ticks from the
 launch record evidence/launch/attempt_NN/stdout.jsonl), progress.jsonl, for every batch_end line the BATCH_RECEIPT's
 measured block, the driver log tail and stderr size, the ledger by RPC `status` only (non-terminal rows and this run's
@@ -7,6 +7,7 @@
 LIMIT_H hours have passed.  Sends no signal, writes nothing on the server, retries nothing.
 Changed against poll_c.py: the launch record path, the config name, the product filter (batches 2-5, 1 and the dev-v1
 residual instead of every *-autobot-full except 6-8).
+v0.83.2: the launch record is the stdout of the one launch attempt (launch is one-shot; exactly one attempt dir).
 argv: [interval_s] [limit_hours] [baseline_lines] [now]"""
 import datetime
 import json
@@ -86,10 +87,10 @@
 
 
 def launch_record():
-    """driver_started row of the launch attempt that reached the server (evidence/launch/SSH_EXIT.json names it)."""
-    exit_ = json.loads((EV / 'launch' / 'SSH_EXIT.json').read_text(encoding='utf-8'))
-    rows = [json.loads(l) for l in (EV / 'launch' / ('attempt_%02d' % exit_['attempt']) / 'stdout.jsonl').read_text(encoding='utf-8').splitlines()
-            if l.startswith('{')]
+    """driver_started row of the one launch attempt (launch is one-shot, so exactly one attempt dir)."""
+    dirs = sorted(p for p in (EV / 'launch').glob('attempt_*') if p.is_dir())
+    assert len(dirs) == 1, 'expected exactly one launch attempt, found %s' % [d.name for d in dirs]
+    rows = [json.loads(l) for l in (dirs[0] / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
     return next(r for r in rows if r['kind'] == 'driver_started')
 
 
```

## 附录 B：改动过的测试相对 v0.83.1 的 diff 全文（`DIFF_tests_v0831_to_v0832.diff`）

```diff
--- cl83_1_c2_tools/tests/test_proc_scan.py
+++ cl83_2_c2_tools/tests/test_proc_scan.py
@@ -1,9 +1,16 @@
-"""CL v0.83.1: unit tests of scan_processes (remote_c2_v4_1.py) against a fake /proc -- the rules of supplementary
-note 1.  The baseline table mirrors the server shapes known locally: the ledger daemon argv seen by CL82
-(6b01999c), the `sh -c <python> -B -` parent seen by CL82, a non-dumpable `sshd: thsxw@notty` session process
-between it and the root `sshd: thsxw [priv]`, root and other users' processes.  Each variant changes one thing."""
+"""CL v0.83.2: unit tests of scan_processes (remote_c2_v4_1.py v0.83.2) against a fake /proc.
+
+Derived from the v0.83.1 file (tests_v0831/test_proc_scan.py, unchanged copy kept): the same 20 cases, with two
+fixture changes and one changed expectation, plus the (sd-pam) cases of prompt §2 / approval note item 1.
+  * baseline user manager 1722553 now has the shape of a real one: exe /usr/lib/systemd/systemd (v0.83.1 fixture: the
+    placeholder /usr/bin/systemd), cmdline /lib/systemd/systemd --user, PPID 1, cgroup
+    /user.slice/user-<uid>.slice/user@<uid>.service/init.scope; FakeFS answers cgroup();
+  * changed expectation (the only one): `sd_pam_of_this_account_unreadable_stops` (v0.83.1: stop) becomes
+    `sd_pam_companion_of_real_user_manager_exempt` (pass, recorded) -- the approved exception.
+Every new stop case changes one condition of the real-user-manager fixture."""
 import base64
 import copy
+import hashlib
 import json
 import sys
 import traceback
@@ -30,12 +37,15 @@
 PY = P + '/env/miniforge3/envs/unitraj_cu128/bin/python'
 SELF = 2003
 DENIED, GONE = PermissionError(13, 'Permission denied'), FileNotFoundError(2, 'No such file')
+UM = 1722553
+UM_CG = '0::/user.slice/user-%d.slice/user@%d.service/init.scope\n' % (U, U)
+SESSION_CG = '0::/user.slice/user-%d.slice/session-7.scope\n' % U
 
 
-def proc(comm, ppid, start, uid, cmdline, exe=None, cwd='/', root='/', fd=None, state='S', real=None):
+def proc(comm, ppid, start, uid, cmdline, exe=None, cwd='/', root='/', fd=None, state='S', real=None, cgroup=SESSION_CG):
     return {'comm': comm, 'ppid': ppid, 'start': start, 'uids': [uid if real is None else real, uid, uid, uid], 'state': state,
             'cmdline': cmdline, 'exe': exe if exe is not None else ('/usr/bin/' + comm), 'cwd': cwd, 'root': root,
-            'fd': fd if fd is not None else {'0': '/dev/null', '1': 'pipe:[1]', '2': 'pipe:[2]'}}
+            'fd': fd if fd is not None else {'0': '/dev/null', '1': 'pipe:[1]', '2': 'pipe:[2]'}, 'cgroup': cgroup}
 
 
 def unreadable(p, items=('exe', 'cwd', 'root', 'fd')):
@@ -44,15 +54,27 @@
     return p
 
 
+def user_manager(**kw):
+    p = proc('systemd', 1, 700, U, ['/lib/systemd/systemd', '--user'], exe='/usr/lib/systemd/systemd', cwd='/', cgroup=UM_CG)
+    p.update(kw)
+    return p
+
+
+def sdpam(pid=1722555, ppid=UM, start=701, **kw):
+    p = unreadable(proc('(sd-pam)', ppid, start, U, ['(sd-pam)'], cgroup=UM_CG), ('exe', 'cwd', 'fd'))
+    p.update(kw)
+    return {pid: p}
+
+
 def baseline():
     return {
-        1: unreadable(proc('systemd', 0, 1, 0, ['/sbin/init'])),
+        1: unreadable(proc('systemd', 0, 1, 0, ['/sbin/init'], cgroup='0::/init.scope\n')),
         2: unreadable(proc('kthreadd', 0, 1, 0, []), ('exe',)),
         500: unreadable(proc('sshd', 1, 50, 0, ['sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups'])),
         893054: proc('python3', 1, 600, U, DAEMON, exe='/usr/bin/python3.10', cwd='/home/thsxw',
                      fd={'0': '/dev/null', '3': P + '/runtime/cross_stage_scheduler_v1/ledger.sqlite3',
                          '4': P + '/runtime/cross_stage_scheduler_v1/ledger.sqlite3-wal', '5': 'socket:[77]'}),
-        1722553: proc('systemd', 1, 700, U, ['/lib/systemd/systemd', '--user'], cwd='/'),
+        UM: user_manager(),
         2000: unreadable(proc('sshd', 500, 100, 0, ['sshd: thsxw [priv]'])),
         2001: unreadable(proc('sshd', 2000, 101, U, ['sshd: thsxw@notty'])),          # non-dumpable session process
         2002: proc('sh', 2001, 102, U, ['sh', '-c', PY + ' -B -I -'], exe='/usr/bin/dash', cwd='/home/thsxw'),
@@ -63,8 +85,12 @@
 
 
 class FakeFS:
-    def __init__(self, table, vanish=(), restart=()):
+    """restart: start ticks change from the 2nd stat on (PID reuse within the item reads); restart_after {pid: n}:
+    from the (n+1)-th stat on (after the item reads, i.e. at the end-of-scan re-check); reparent_after {pid: (n, ppid)}."""
+
+    def __init__(self, table, vanish=(), restart=(), restart_after=None, reparent_after=None):
         self.t, self.vanish, self.restart, self.reads = table, set(vanish), set(restart), {}
+        self.restart_after, self.reparent_after = dict(restart_after or {}), dict(reparent_after or {})
 
     def pids(self):
         return sorted(self.t)
@@ -73,11 +99,15 @@
         if pid not in self.t:
             return None
         self.reads[pid] = self.reads.get(pid, 0) + 1
-        if pid in self.vanish and self.reads[pid] > 1:
+        n = self.reads[pid]
+        if pid in self.vanish and n > 1:
             return None
         p = self.t[pid]
-        ticks = p['start'] + (1000 if pid in self.restart and self.reads[pid] > 1 else 0)
-        return {'comm': p['comm'], 'state': p['state'], 'ppid': p['ppid'], 'pgid': pid, 'sid': pid, 'start_ticks': ticks}
+        moved = (pid in self.restart and n > 1) or (pid in self.restart_after and n > self.restart_after[pid])
+        ppid = p['ppid']
+        if pid in self.reparent_after and n > self.reparent_after[pid][0]:
+            ppid = self.reparent_after[pid][1]
+        return {'comm': p['comm'], 'state': p['state'], 'ppid': ppid, 'pgid': pid, 'sid': pid, 'start_ticks': p['start'] + (1000 if moved else 0)}
 
     def uids(self, pid):
         return list(self.t[pid]['uids']) if pid in self.t else None
@@ -97,6 +127,9 @@
     def fds(self, pid):
         return self._get(pid, 'fd')
 
+    def cgroup(self, pid):
+        return self._get(pid, 'cgroup')
+
 
 def run(table, **kw):
     return scan_processes(FakeFS(table, **kw), SELF, U, P, TARGETS, DAEMON, WATCH)
@@ -108,18 +141,20 @@
 def case(name, table, want_ok, check=None, **kw):
     try:
         r = run(table, **kw)
-        assert r['ok'] is want_ok, (r['ok'], r['stop_reasons'])
+        assert r['ok'] is want_ok, (r['ok'], r['stop_reasons'], [(c['pid'], c['failed']) for c in r['user_manager_companion']])
         if check:
             assert check(r) is not False, {k: r[k] for k in ('stop_reasons', 'project_processes', 'references', 'unreadable_same_account',
-                                                             'exited_during_scan', 'real_uid_own_but_privileged', 'own_session_confirmation')}
+                                                             'exited_during_scan', 'user_manager_companion', 'own_session_confirmation')}
         RESULTS[name] = 'PASS'
         DETAILS[name] = {'ok': r['ok'], 'stop_reasons': r['stop_reasons'], 'confirmation': r['own_session_confirmation'],
                          'own_session': [p['pid'] for p in r['own_session']],
                          'flagged': {k: [p['pid'] for p in r[k]] for k in ('project_processes', 'references', 'unreadable_same_account',
                                                                             'exited_during_scan', 'blind_spots_other_users',
-                                                                            'real_uid_own_but_privileged', 'ledger_daemons')}}
+                                                                            'real_uid_own_but_privileged', 'ledger_daemons')},
+                         'sd_pam': [{k: c.get(k) for k in ('pid', 'exempt', 'only_one', 'failed', 'unreadable', 'history_comparison',
+                                                           'parent', 'child_cgroup', 'cgroup_errors')} for c in r['user_manager_companion']]}
     except Exception as exc:
-        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-700:])
+        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])
 
 
 def with_(extra=None, drop=(), edit=None):
@@ -136,20 +171,28 @@
     return [p['pid'] for p in r[key]]
 
 
+def companion(r):
+    return r['user_manager_companion']
+
+
+def failed_one(r, cond, pid=1722555):
+    c = next(c for c in companion(r) if c['pid'] == pid)
+    return c['exempt'] is False and cond in c['failed'] and pid in pids(r, 'unreadable_same_account')
+
+
 def main():
+    # ---------- the 20 cases of v0.83.1 (one with a changed expectation, marked) ----------
     def base_check(r):
         assert pids(r, 'own_session') == [2001, 2002, SELF], pids(r, 'own_session')
         assert r['own_session_confirmation'].startswith('CONFIRMED')
         assert next(p for p in r['own_session'] if p['pid'] == 2001)['unreadable'] == {'cwd': 'denied', 'exe': 'denied', 'fd': 'denied', 'root': 'denied'}
-        assert pids(r, 'ledger_daemons') == [893054] and not r['references']
+        assert pids(r, 'ledger_daemons') == [893054] and not r['references'] and not companion(r)
         assert sorted(p['pid'] for p in r['blind_spots_other_users']) == [1, 2, 500, 2000, 3000, 3001]
-        assert pids(r, 'unrelated_same_account') == [1722553]
+        assert pids(r, 'unrelated_same_account') == [UM]
     case('baseline_clean_own_session_exempt_blind_spots_recorded', baseline(), True, base_check)
-
-    # rule 1: another driver / writer job of this project; references to target dirs or products
     case('another_v4_1_driver_running_no_reservation_yet', with_({4000: proc('python', 1, 900, U,
          [PY, '-B', '-I', P + '/code/task_CL83_h5_serial_v4_1/serial_driver.py', 'run', 'x', 'y', 'train-s02-batch-0002'], exe=PY)}), False,
-         lambda r: pids(r, 'project_processes') == [4000] or (_ for _ in ()).throw(AssertionError(r)))
+         lambda r: pids(r, 'project_processes') == [4000])
     case('writer_job_by_script_name_outside_project_path', with_({4001: proc('python', 1, 900, U, ['python3', '/tmp/copy/supervisor.py', 'plan.json'],
          cwd='/tmp/copy')}), False, lambda r: r['project_processes'][0]['watch_names'] == ['supervisor.py'])
     case('cmdline_without_project_path_but_cwd_in_dev_residual', with_({4002: proc('python3', 1, 900, U, ['python3', 'analyze.py'], cwd=DEV)}), False,
@@ -165,7 +208,6 @@
          cmdline=DAEMON[:4] + [P + '/configs/other/production.json', 'serve'])), False, lambda r: pids(r, 'project_processes') == [893054])
     case('supplement_tool_running', with_({4005: proc('python', 1, 900, U, [PY, '-B', '-I', P + '/code/task_CL76_supplement_v1/supplement_committed.py', 'run'])}),
          False, lambda r: pids(r, 'references') == [4005])
-    # rule 2: only parent chain + start ticks exempt; never a name
     case('other_ssh_session_of_this_account_unreadable', with_({2100: unreadable(proc('sshd', 500, 200, 0, ['sshd: thsxw [priv]'])),
          2101: unreadable(proc('sshd', 2100, 201, U, ['sshd: thsxw@pts/3']))}), False,
          lambda r: pids(r, 'unreadable_same_account') == [2101])
@@ -175,12 +217,13 @@
          lambda r: 'own_script_not_identified' in r['stop_reasons'])
     case('own_child_process_readable_is_ordinary', with_({SELF + 1: proc('nvidia-smi', SELF, 104, U, ['nvidia-smi'])}), True,
          lambda r: SELF + 1 in pids(r, 'unrelated_same_account'))
-    # rule 3: other users unreadable -> blind spot only
     case('setuid_helper_real_uid_ours_effective_root', with_({4006: unreadable(proc('fusermount3', 1, 900, 0, ['fusermount3', '-o', 'x'], real=U))}), True,
          lambda r: pids(r, 'real_uid_own_but_privileged') == [4006] and 4006 in [p['pid'] for p in r['blind_spots_other_users']])
-    # rule 4: this account, alive, necessary information unreadable -> stop; exited during the scan -> recorded apart
-    case('sd_pam_of_this_account_unreadable_stops', with_({1722555: unreadable(proc('(sd-pam)', 1722553, 701, U, ['(sd-pam)']), ('exe', 'cwd', 'fd'))}), False,
-         lambda r: pids(r, 'unreadable_same_account') == [1722555])
+    # CHANGED (the approved exception): v0.83.1 `sd_pam_of_this_account_unreadable_stops` -> pass, recorded
+    case('sd_pam_companion_of_real_user_manager_exempt', with_(sdpam()), True,
+         lambda r: companion(r)[0]['exempt'] is True and companion(r)[0]['unreadable'] == {'cwd': 'denied', 'exe': 'denied', 'fd': 'denied'}
+         and not r['unreadable_same_account'] and companion(r)[0]['parent']['exe'] == '/usr/lib/systemd/systemd'
+         and companion(r)[0]['history_comparison']['pid']['equal'] is True and companion(r)[0]['history_comparison']['start_ticks']['equal'] is False)
     case('same_account_only_root_link_unreadable_stops', with_({4007: unreadable(proc('bash', 1, 900, U, ['bash']), ('root',))}), False,
          lambda r: pids(r, 'unreadable_same_account') == [4007])
     case('exited_during_scan_recorded_apart', with_({4008: unreadable(proc('python3', 1, 900, U, ['python3', 'x.py']), ('cmdline', 'fd'))}), True,
@@ -191,7 +234,57 @@
          lambda r: r['exited_during_scan'][0]['when'] == 'zombie')
     case('same_account_unrelated_readable_process', with_({4011: proc('bash', 1, 900, U, ['-bash'], cwd='/home/thsxw')}), True,
          lambda r: 4011 in pids(r, 'unrelated_same_account'))
-    out = {'cases': RESULTS, 'details': DETAILS,
+
+    # ---------- new: (sd-pam) (prompt §2, approval note item 1) ----------
+    def hist(equal):
+        return lambda r: (companion(r)[0]['exempt'] is True
+                          and all(companion(r)[0]['history_comparison'][k]['equal'] is equal for k in ('pid', 'start_ticks', 'ppid')))
+    case('sd_pam_with_the_10_24_identity_exempt_comparison_equal', with_(sdpam(start=529841779), edit=lambda t: t[UM].update(start=529841700)), True, hist(True))
+    case('sd_pam_other_identity_exempt_comparison_differs', with_({1900000: user_manager(start=9000), **sdpam(pid=1900001, ppid=1900000, start=9001)},
+         drop=(UM,)), True, hist(False))
+    case('sd_pam_cmdline_different_stops', with_(sdpam(cmdline=['(sd-pam) x'])), False,
+         lambda r: not companion(r) and pids(r, 'unreadable_same_account') == [1722555])
+    case('sd_pam_cmdline_without_parentheses_stops', with_(sdpam(cmdline=['sd-pam'])), False,
+         lambda r: not companion(r) and pids(r, 'unreadable_same_account') == [1722555])
+    case('sd_pam_parent_not_this_account_stops', with_(sdpam(), edit=lambda t: t[UM].update(uids=[0, 0, 0, 0])), False,
+         lambda r: failed_one(r, 'parent_same_account'))
+    case('sd_pam_parent_unreadable_stops', with_(sdpam(), edit=lambda t: t[UM].update(fd=DENIED)), False,
+         lambda r: failed_one(r, 'parent_fully_readable'))
+    case('sd_pam_parent_exe_not_systemd_name_only_stops', with_(sdpam(), edit=lambda t: t[UM].update(exe='/usr/bin/python3.10')), False,
+         lambda r: failed_one(r, 'parent_exe_is_system_systemd'))
+    case('sd_pam_parent_exe_systemd_elsewhere_stops', with_(sdpam(), edit=lambda t: t[UM].update(exe='/tmp/systemd')), False,
+         lambda r: failed_one(r, 'parent_exe_is_system_systemd'))
+    case('sd_pam_parent_cmdline_without_user_stops', with_(sdpam(), edit=lambda t: t[UM].update(cmdline=['/lib/systemd/systemd', '--system'])), False,
+         lambda r: failed_one(r, 'parent_cmdline_has_--user'))
+    case('sd_pam_parent_not_child_of_pid1_stops', with_(sdpam(), edit=lambda t: t[UM].update(ppid=2002)), False,
+         lambda r: failed_one(r, 'parent_ppid_is_1'))
+    case('sd_pam_parent_cgroup_not_user_manager_service_stops', with_(sdpam(cgroup=SESSION_CG), edit=lambda t: t[UM].update(cgroup=SESSION_CG)), False,
+         lambda r: failed_one(r, 'parent_cgroup_in_user_manager_service'))
+    case('sd_pam_cgroup_of_other_uid_service_stops', with_(sdpam(cgroup='0::/user.slice/user-1.slice/user@1.service/init.scope\n'),
+         edit=lambda t: t[UM].update(cgroup='0::/user.slice/user-1.slice/user@1.service/init.scope\n')), False,
+         lambda r: failed_one(r, 'parent_cgroup_in_user_manager_service'))
+    case('sd_pam_child_cgroup_differs_from_parent_stops', with_(sdpam(cgroup=SESSION_CG)), False,
+         lambda r: failed_one(r, 'child_cgroup_equals_parent'))
+    case('sd_pam_cgroup_unreadable_stops', with_(sdpam(cgroup=DENIED)), False,
+         lambda r: failed_one(r, 'child_cgroup_equals_parent') and companion(r)[0]['cgroup_errors'] == {'child_cgroup_error': 'denied'})
+    case('sd_pam_cgroup_v1_name_systemd_line_accepted', with_(sdpam(cgroup='12:pids:/x\n1:name=systemd:/user.slice/user-%d.slice/user@%d.service/init.scope\n' % (U, U)),
+         edit=lambda t: t[UM].update(cgroup='12:pids:/y\n1:name=systemd:/user.slice/user-%d.slice/user@%d.service/init.scope\n' % (U, U))), True,
+         lambda r: companion(r)[0]['exempt'] is True)
+    case('sd_pam_parent_start_ticks_change_during_scan_stops', with_(sdpam()), False,
+         lambda r: failed_one(r, 'parent_start_ticks_unchanged'), restart_after={UM: 3})
+    case('sd_pam_child_start_ticks_change_at_end_check_stops', with_(sdpam()), False,
+         lambda r: failed_one(r, 'child_start_ticks_unchanged'), restart_after={1722555: 2})
+    case('sd_pam_parent_child_relation_changed_stops', with_(sdpam()), False,
+         lambda r: failed_one(r, 'parent_child_relation_unchanged'), reparent_after={1722555: (2, 1)})
+    case('sd_pam_parent_vanished_stops', with_(sdpam(ppid=1722999)), False, lambda r: failed_one(r, 'parent_alive'))
+    case('second_sd_pam_like_process_stops_both', with_({**sdpam(), **sdpam(pid=1722556, start=702)}), False,
+         lambda r: 'more_than_one_sd_pam' in r['stop_reasons'] and sorted(pids(r, 'unreadable_same_account')) == [1722555, 1722556]
+         and not any(c['exempt'] for c in companion(r)))
+    case('sd_pam_readable_target_reference_still_stops', with_(sdpam(cwd=DEV)), False,
+         lambda r: companion(r)[0]['exempt'] is False and pids(r, 'references') == [1722555] and bool(companion(r)[0]['readable_target_hits']))
+    case('sd_pam_exempt_but_other_ssh_session_still_stops', with_({**sdpam(), 2101: unreadable(proc('sshd', 500, 201, U, ['sshd: thsxw@pts/3']))}), False,
+         lambda r: companion(r)[0]['exempt'] is True and pids(r, 'unreadable_same_account') == [2101])
+    out = {'cases': RESULTS, 'details': DETAILS, 'remote_sha256': hashlib.sha256((TOOLS / 'remote_c2_v4_1.py').read_bytes()).hexdigest(),
            'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
     print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
     return 0 if out['status'].startswith('PASS') else 1
--- cl83_1_c2_tools/tests/test_decide_c2_v4_1.py
+++ cl83_2_c2_tools/tests/test_decide_c2_v4_1.py
@@ -1,4 +1,7 @@
-"""CL v0.83.1: local tests of the C-2 criteria (remote_c2_v4_1.decide_c2_v4_1 / decide_pre_deploy), the launch
+"""CL v0.83.2 (derived from tests_v0831/test_decide_c2_v4_1.py, kept unchanged): the `(sd-pam)` variant of v0.83.1
+now uses a companion of a real user manager and passes (the approved exception; the only changed expectation); two
+variants added: (sd-pam) under a parent that is not a real user manager, and (sd-pam) with a readable target reference.
+CL v0.83.1: local tests of the C-2 criteria (remote_c2_v4_1.decide_c2_v4_1 / decide_pre_deploy), the launch
 boundary of main(), and the reuse claim.  Payload = run_c2_v4_1.build_payload (the real bound local evidence).
 Observation fixture: every value the server would have to show for the criteria to hold, taken from the payload /
 config, the 09:07:41 ledger snapshot (poll_020) plus the batch 6/7 rows of the CL v0.76.2 stage B preflight, free and
@@ -127,7 +130,7 @@
     """name -> (mutation(obs, cfg, payload), the exact set of criteria that must fail)."""
     dev_out = PAY['dev']['output_root']
     driver = {4000: TPS.proc('python', 1, 900, TPS.U, [TPS.PY, '-B', '-I', PAY['code_dir'] + '/serial_driver.py', 'run'])}
-    sdpam = {1722555: TPS.unreadable(TPS.proc('(sd-pam)', 1722553, 701, TPS.U, ['(sd-pam)']), ('exe', 'cwd', 'fd'))}
+    sdpam = TPS.sdpam()  # v0.83.2: companion of the baseline's real user manager 1722553
     other_ssh = {2101: TPS.unreadable(TPS.proc('sshd', 500, 201, TPS.U, ['sshd: thsxw@pts/3']))}
     holder = {4003: TPS.proc('python3', 1, 900, TPS.U, ['python3', 'holder.py'], cwd='/tmp', fd={'3': dev_out + '/0.h5'})}
     sup = {4005: TPS.proc('python', 1, 900, TPS.U, [TPS.PY, '-B', PAY['supplement_code_dir'] + '/supplement_committed.py', 'run'])}
@@ -207,8 +210,13 @@
                                         {'batch1_full_root_differs_from_old_held_root'}),
         'another_driver_without_active_reservation': (lambda o, c, p: o['scans'].update(early=scan_with(driver)),
                                                       {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
-        'sd_pam_unreadable': (lambda o, c, p: o['scans'].update(final=scan_with(sdpam)),
-                              {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
+        # CHANGED (approved exception): v0.83.1 `sd_pam_unreadable` expected the two process criteria to fail
+        'sd_pam_companion_of_real_user_manager': (lambda o, c, p: o['scans'].update(final=scan_with(sdpam)), set()),
+        'sd_pam_parent_not_real_user_manager': (lambda o, c, p: o['scans'].update(
+            final=TPS.run(TPS.with_(sdpam, edit=lambda t: t[TPS.UM].update(exe='/usr/bin/python3.10')))),
+            {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
+        'sd_pam_with_readable_target_reference': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.with_(TPS.sdpam(cwd=dev_out)))),
+                                                  {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
         'other_ssh_session_of_this_account': (lambda o, c, p: (o['scans'].update(isolation=scan_with(other_ssh)),
                                                                o['isolation_files'].update(scan_ok=False),
                                                                o.update(isolation=[{'path': 'a', 'open': 'NOT_OPENED_ACTIVE_REFERENCE_OR_SCAN_NOT_CLEAN'}])),
--- cl83_1_c2_tools/tests/rehearse_c2_tools_wsl.py
+++ cl83_2_c2_tools/tests/rehearse_c2_tools_wsl.py
@@ -1,4 +1,11 @@
-"""CL v0.83.1: WSL rehearsal of remote_c2_v4_1.py with the REAL v4.1 driver on a fixture server tree -- no server.
+"""CL v0.83.2 (derived from tests_v0831/rehearse_c2_tools_wsl.py, kept unchanged; tree /var/tmp/cl832_c2): W0-W8 as
+in v0.83.1, plus W9 -- a non-dumpable process whose cmdline is exactly `(sd-pam)` under a process that only CLAIMS to
+be the user manager (argv[0] /lib/systemd/systemd, `--user`, but exe python3, not a child of pid 1, not in a
+user@<uid>.service cgroup) must stop, and records whether /proc/<pid>/cgroup is readable for a non-dumpable process on
+a real /proc -- and W10 -- the runner's deploy-retry gate applied to the real W0 output (pre-deploy refusal: retry
+allowed) and the real W1 output (deployed: refused).  The (sd-pam) PASS path needs a real systemd --user parent (exe
+the system systemd binary) and is covered by the fake-/proc unit tests only.
+CL v0.83.1: WSL rehearsal of remote_c2_v4_1.py with the REAL v4.1 driver on a fixture server tree -- no server.
 
 Ubuntu-22.04, python3.10, uid 1000, real /proc.  Tree /var/tmp/cl831_c2/P (removed afterwards):
   * v4 code dir: the 11 v4 files + inputs/ (4), 0444 (the real files); c_dir: the real cross_stage_ledger.py 81af7620
@@ -35,9 +42,26 @@
 import rehearse_stage_b3_wsl as RB3  # noqa: E402
 from build_c2_config import key_diff  # noqa: E402
 
-T = '/var/tmp/cl831_c2'
+T = '/var/tmp/cl832_c2'
 P = T + '/P'
-KILL = '[/]var/tmp/cl831_c2/'      # pkill -f pattern that does not match the shell running pkill itself
+KILL = '[/]var/tmp/cl832_c2/'      # pkill -f pattern that does not match the shell running pkill itself
+LAST = {}                          # raw stdout and stdin SHA of the last run_case (W10)
+FAKE_UM = r'''
+import os, subprocess, sys, time
+# argv[0] is set to /lib/systemd/systemd by `exec -a`, argv has --user: a user manager by name only (exe is python3)
+here = os.path.dirname(os.path.abspath(__file__))
+child = subprocess.Popen(['(sd-pam)'], executable='/usr/bin/python3', stdin=open(os.path.join(here, 'sdpam_child.py')))
+open(os.path.join(here, 'sdpam.pid'), 'w').write(str(child.pid))
+time.sleep(600)
+'''
+SDPAM_CHILD = r'''
+import ctypes, signal, time
+libc = ctypes.CDLL(None)
+libc.prctl(1, signal.SIGTERM, 0, 0, 0)   # PR_SET_PDEATHSIG: goes when the fake user manager goes
+libc.prctl(15, b'(sd-pam)', 0, 0, 0)     # PR_SET_NAME
+libc.prctl(4, 0, 0, 0, 0)                # PR_SET_DUMPABLE 0
+time.sleep(600)
+'''
 SERVER_P = R.P
 FIXTURE_INHERENT = {'bound_files_present_and_equal', 'four_gates_A_driver', 'four_gates_B_including_next'}
 SRC048 = T5 / 'task_D_v0_48_streaming_feasibility/sources/unitraj/datasets'
@@ -225,7 +249,8 @@
         wsl_ok('cat > %s/bin/%s && chmod +x %s/bin/%s' % (T, name, T, name), stdin=text.encode())
     for name, text in (('production_entry.py', FAKE_DAEMON),):
         wsl_ok('cat > %s/%s' % (cfg['c_dir'], name), stdin=text.encode())
-    for name, text in (('sshd_like.py', SSHD_LIKE), ('jobs/sleeper.py', SLEEPER), ('iso.py', ISO), ('gen.py', GEN), ('listing.py', LISTING)):
+    for name, text in (('sshd_like.py', SSHD_LIKE), ('jobs/sleeper.py', SLEEPER), ('iso.py', ISO), ('gen.py', GEN), ('listing.py', LISTING),
+                       ('jobs/um.py', FAKE_UM), ('jobs/sdpam_child.py', SDPAM_CHILD)):
         wsl_ok('cat > %s/%s' % (T, name), stdin=text.encode())
     wsl_ok('cat > %s/jobs/serial_driver.py' % T, stdin=SLEEPER.encode())  # a sleeper named like the driver
     wsl_ok('python3 %s/iso.py %s/isolation' % (T, P))
@@ -336,16 +361,33 @@
     sh = ('#!/bin/bash\ncd /\nexport PATH=%s/bin:$PATH\nrm -f %s/ledger_ops.jsonl\n'
           '/usr/bin/python3 -B %s/production_entry.py --config %s/configs/task_C_cross_stage_ledger_v1_0/production.json serve &\nL=$!\n%s'
           'sleep 1.5\nbash -c \'exec -a "sshd: thsxw@notty" python3 %s/sshd_like.py "%s -B -I -"\' < %s/script.py > %s/out.jsonl 2> %s/err.txt\nrc=$?\n'
-          '%ssleep 1\nkill $L\npkill -u $(id -u) -f "%sjobs/" || true\nexit $rc\n'
-          % (T, T, cfg['c_dir'], P, starts, T, cfg['python'], T, T, T, wait, KILL))
+          '%ssleep 1\nkill $L\n[ -f %s/jobs/sdpam.pid ] && kill $(cat %s/jobs/sdpam.pid) 2>/dev/null; rm -f %s/jobs/sdpam.pid\n'
+          'pkill -u $(id -u) -f "%sjobs/" || true\nexit $rc\n'
+          % (T, T, cfg['c_dir'], P, starts, T, cfg['python'], T, T, T, wait, T, T, T, KILL))
     wsl_ok('cat > %s/case.sh' % T, stdin=sh.encode())
     cp = RB3.wsl('bash %s/case.sh' % T, timeout=1800)
-    rows = [json.loads(l) for l in RB3.wsl('cat %s/out.jsonl' % T).stdout.decode().splitlines() if l.startswith('{')]
+    raw = RB3.wsl('cat %s/out.jsonl' % T).stdout
+    rows = [json.loads(l) for l in raw.decode().splitlines() if l.startswith('{')]
     err = RB3.wsl('tail -c 3000 %s/err.txt' % T).stdout.decode()
     ops = [json.loads(l) for l in RB3.wsl('cat %s/ledger_ops.jsonl 2>/dev/null' % T).stdout.decode().splitlines() if l.strip()]
+    LAST.update(raw=raw, stdin_sha256=sha(script.encode('utf-8')), returncode=cp.returncode)
     return cp.returncode, rows, err, ops
 
 
+def retry_gate_on(case_raw, rc, stdin_sha):
+    """The runner's own check (deploy_attempt_problems) on a real remote output, as an earlier attempt dir."""
+    import tempfile
+    d = Path(tempfile.mkdtemp(prefix='cl832_gate_'))
+    try:
+        (d / 'attempt.json').write_text(json.dumps({'exit_code': rc, 'note': None}), encoding='utf-8')
+        (d / 'stdin.sha256').write_text(stdin_sha + '\n', encoding='utf-8')
+        (d / 'PAYLOAD.json').write_text('{}', encoding='utf-8')
+        (d / 'stdout.jsonl').write_bytes(case_raw)
+        return R.deploy_attempt_problems(d, stdin_sha)
+    finally:
+        __import__('shutil').rmtree(d, ignore_errors=True)
+
+
 def row(rows, kind):
     return next((r for r in rows if r['kind'] == kind), {})
 
@@ -399,6 +441,7 @@
          'nothing_written': RB3.wsl('test -e %s && echo y || echo n' % code).stdout.decode().strip() == 'n'
          and 'code_deployed' not in [r['kind'] for r in rows], 'no_ledger_contact': ops == [], 'chain_confirmed': chain_ok(rows)}
     out['W0_deploy_refused_concurrent_job'] = {'ok': all(c.values()), 'checks': c, 'scans': scans_summary(rows), 'stderr': err if not all(c.values()) else ''}
+    w0 = dict(LAST)
 
     # W1: deploy -> written, verified, full read-only criteria (only the fixture-inherent three fail), never launches
     before_other = tree(P + '/data')
@@ -414,6 +457,14 @@
          'chain_confirmed': chain_ok(rows)}
     out['W1_deploy'] = {'ok': all(c.values()), 'checks': c, 'stop_reasons': v.get('stop_reasons'), 'scans': scans_summary(rows),
                         'start_problems': row(rows, 'start_problems').get('problems'), 'stderr': err if not all(c.values()) else ''}
+    w1 = dict(LAST)
+
+    # W10: the runner's retry gate on these two real outputs (same stdin: both came from the deploy payload)
+    g0 = retry_gate_on(w0['raw'], w0['returncode'], w0['stdin_sha256'])
+    g1 = retry_gate_on(w1['raw'], w1['returncode'], w1['stdin_sha256'])
+    c = {'same_stdin_both': w0['stdin_sha256'] == w1['stdin_sha256'], 'w0_pre_deploy_refusal_allows_retry': g0 == [],
+         'w1_deployed_refuses_retry': any('remote exit code 5' in p for p in g1) and any('write-branch events' in p for p in g1)}
+    out['W10_retry_gate_on_real_outputs'] = {'ok': all(c.values()), 'checks': c, 'w0_problems': g0, 'w1_problems': g1}
 
     def preflight_case(name, extras, extra_stops, mode='preflight'):
         before = tree(P)
@@ -432,6 +483,24 @@
     preflight_case('W3_preflight_other_project_job', [job_driver], proc)
     preflight_case('W4_preflight_other_session_unreadable_same_uid', [job_nondump], proc)
     preflight_case('W5_preflight_fd_on_dev_residual_cmdline_without_path', [job_holder], proc)
+
+    # W9: `(sd-pam)` (exact cmdline, non-dumpable, same uid) under a user manager by name only -> stops
+    job_um = 'bash -c \'exec -a /lib/systemd/systemd python3 %s/jobs/um.py --user\'' % T
+    preflight_case('W9_preflight_sd_pam_under_name_only_user_manager', [job_um], proc)
+    rows9 = [json.loads(l) for l in RB3.wsl('cat %s/out.jsonl' % T).stdout.decode().splitlines() if l.startswith('{')]
+    final = next(r for r in rows9 if r['kind'] == 'process_scan' and r['label'] == 'final')
+    comp = final['user_manager_companion']
+    um_fail = {'parent_exe_is_system_systemd', 'parent_ppid_is_1', 'parent_cgroup_in_user_manager_service'}
+    c = {'one_candidate_not_exempt': len(comp) == 1 and comp[0]['exempt'] is False,
+         'failed_on_real_user_manager_evidence': bool(comp) and um_fail <= set(comp[0]['failed']),
+         'name_and_user_flag_were_present': bool(comp) and comp[0]['parent']['cmdline'][:1] == ['/lib/systemd/systemd']
+         and '--user' in comp[0]['parent']['cmdline'] and 'parent_cmdline_has_--user' not in comp[0]['failed'],
+         'stopped_as_unreadable_same_account': bool(comp) and comp[0]['pid'] in [p['pid'] for p in final['unreadable_same_account']],
+         'child_unreadable_recorded': bool(comp) and {'cwd', 'exe', 'fd'} <= set(comp[0]['unreadable'])}
+    out['W9_preflight_sd_pam_under_name_only_user_manager'].update(
+        sd_pam_checks=c, sd_pam_ok=all(c.values()), sd_pam=comp and {k: comp[0][k] for k in ('pid', 'exempt', 'failed', 'parent', 'child_cgroup',
+                                                                                              'cgroup_errors', 'unreadable', 'history_comparison')})
+    out['W9_preflight_sd_pam_under_name_only_user_manager']['ok'] &= all(c.values())
     preflight_case('W6_launch_real_criteria_refuses', [], set(), mode='launch')
 
     # W7: launch under the rehearsal waiver of the three fixture-inherent criteria -> the launcher runs once
--- cl83_1_c2_tools/tests/check_untouched.py
+++ cl83_2_c2_tools/tests/check_untouched.py
@@ -52,9 +52,24 @@
                  'APPROVAL_NOTE_CL_v0_83.md': '6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8'})
     out['cl83_driver_v4_1'] = compare(d41, want)
     out['cl81_c2_resume'] = compare(T5 / 'cl81_c2_resume', table((T5 / 'cl81_local_prep/CL81_REPORT.md').read_text(encoding='utf-8'), '### P2', '### P3'))
+    # v0.83.2: cl83_1_c2_tools against the full snapshot taken at the start of CL v0.83.2 (argv[2]), and its REPORT §3
+    old1 = {}
+    for line in Path(argv[2]).read_text().splitlines():
+        h, p = line.split(' *', 1)
+        old1[p.strip()[len('cl83_1_c2_tools/'):]] = h
+    d1 = T5 / 'cl83_1_c2_tools'
+    now1 = snap(d1)
+    rep1 = table((d1 / 'REPORT.md').read_text(encoding='utf-8'), '## 3. ', '## 4. ')
+    rep1 = {k.split('（')[0]: v for k, v in rep1.items()}
+    out['cl83_1_c2_tools'] = {'files_now': len(now1), 'files_in_v0832_start_snapshot': len(old1), 'identical_to_snapshot': now1 == old1,
+                              'report_sha256': now1.get('REPORT.md'), 'report_is_29e6b165': now1.get('REPORT.md') == '29e6b165bbf28a46a2fc765dc659ccf235476c541bfcfccbe2f85279ea472f2f',
+                              'report_section3_rows': len(rep1), 'report_section3_mismatch': sorted(k for k in rep1 if now1.get(k) != rep1[k]),
+                              'pycache': [k for k in now1 if '__pycache__' in k]}
     out['ok'] = (out['cl75_driver_v4']['identical'] and out['cl75_driver_v4']['erratum_is_known']
                  and all(not out[k]['mismatch'] and not out[k]['unlisted_other_than_empty_stderr'] and not out[k]['pycache']
-                         for k in ('cl83_driver_v4_1', 'cl81_c2_resume')))
+                         for k in ('cl83_driver_v4_1', 'cl81_c2_resume'))
+                 and out['cl83_1_c2_tools']['identical_to_snapshot'] and out['cl83_1_c2_tools']['report_is_29e6b165']
+                 and not out['cl83_1_c2_tools']['report_section3_mismatch'] and not out['cl83_1_c2_tools']['pycache'])
     print(json.dumps(out, indent=1))
     return 0 if out['ok'] else 1
 
```
