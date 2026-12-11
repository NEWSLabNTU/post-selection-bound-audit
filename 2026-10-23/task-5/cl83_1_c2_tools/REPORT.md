# CL v0.83.1 报告：C-2 部署 / 预检 / 启动工具按 v4.1 本地改写与测试

状态：**DRAFT_NOT_FROZEN**。全部在本机完成：
- 没有 SSH、没有部署、没有启动；
- 没有改 `cl75_driver_v4\`、`cl83_driver_v4_1\`、`cl81_c2_resume\` 中任何已有文件（§9）；
- WSL 演练只写 `/var/tmp/cl831_c2`，用后已删除（`absent`）。

本报告交付后停止。阶段 B（`deploy`，一次 SSH）与阶段 C（`launch` 加只读轮询）各自另批。

缩写：`T5` = `D:\Codex\2026-10-23\task-5`，`OUT` = `T5\cl83_1_c2_tools`，`V41` = `T5\cl83_driver_v4_1`，`V4` = `T5\cl75_driver_v4`，`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`，`C` = `P/runtime/task_CL75_h5_serial`。

所有"通过"都只是**夹具测试 / 快照演练**意义上的通过；实时项一律待服务器执行。

---

## 0. 核对

**三份绑定文件**（不符即停；均相符）

| 文件 | 实算 SHA-256 | 字节 |
|---|---|---:|
| `OUT\PROMPT_CL_v0_83_1_c2_tools_local.md` | `70e838128f257b9d3923a38425050da5db1e48aa25f1e0eaf48a2cc132716d8e` | 7,744 |
| `OUT\APPROVAL_NOTE_CL_v0_83_1.md` | `1693fc8c53a4992c447770ef778506857b117bf669998a62e1ec1e971f700b38` | 4,795 |
| `OUT\APPROVAL_NOTE_CL_v0_83_1_SUPP1.md` | `4daae3a5f78a882b8bbfe134db3e469f28377b3e44712a6576c7f0f652fc0ae4` | 3,192 |

**优先级**：补充附言（进程扫描部分）> 批准附言 > 提示。三份文件均未改动。

**提示所列依据**（实算全 SHA，均与提示一致）

| 文件 | SHA-256 |
|---|---|
| `V41\STAGE_A_REPORT_v4_1.md` | `d23c8e2fcf2817efce3e986137557d8ae597d9bd0b212ef5bd243441628abd70` |
| `V41\serial_driver.py` | `4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70` |
| `V41\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` | `b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f` |
| `V41\PAYLOAD_MANIFEST_v4_1_DRAFT.json` | `4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79` |
| `V41\ruling\RESUME_EXCEPTION_RULING_dev-v1.json` | `790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87` |
| `T5\cl81_c2_resume\remote_decide_c2_draft.py` | `6362fff98d95baa3741484971b643b9ff866c518b1f004760b9a149a7cbe3d01` |
| `T5\cl81_c2_resume\C2_LAUNCH_NOTES_DRAFT.md` | `4e2357fefca95078a1912b1daab8658ba526b05b03e7deb688d55a2347c4d9b5` |
| `T5\cl81_c2_resume\tests\test_c2_local.py`（执行方记录） | `5b9fd76fbca1e44412f2cf5683e1e93aca6e489113f07f4b3aee14caf4ab8c4f` |
| `V4\stage_b\run_stage_b.py`（执行方记录） | `33beb71dccd1c27ce4e8023d072d6db13da6588bc83ea02ee70f51a1a382378e` |
| `V4\stage_b\remote_stage_b.py`（执行方记录） | `2f36083aaabebfcd23b843b90d8fd517c20d72377bc8ad0eabf8b29f1253f8a5` |
| `V4\stage_c\remote_stage_c.py` | `4cebace281e84b35182b70fb6e559d810be1b4f312476de8811624ae625e12bf` |
| `V4\stage_c\run_stage_c.py` | `c3a3254cbf566703646e817b1ea274da9e13b85af2eae7bf343da73dfc6e62cf` |
| `V4\stage_c\poll_c.py` | `45132082dc875031fb59abda7ddf01aa7b4547d4e4a63adcecf73c32cf9be3e6` |
| `V4\stage_c\LAUNCH_NOTES.md` | `ca916da7e8b039a862b7cc9550a986bab0059ee1c7876649b612a3c94236e6d8` |

v4.1 驱动、配置、裁定记录、PAYLOAD 清单都按 SHA 原样使用，没有改动。D1 裁定之下，提示 §1(e) 本轮不执行。

---

## 1. 结论摘要

**工具**
- `remote_c2_v4_1.py` 是一个服务器端脚本，提供 `deploy` / `preflight` / `launch` 三种模式，每次调用只做一种。
- 观测与启动代码中有 15 个函数，与 v4 阶段 C / 阶段 B 的源码逐字相同，经 AST 比较确认。
- 新增两部分：
  - 补充附言规定的进程扫描；
  - v4.1 判据：部署前 6 项，部署后 35 项。

**测试**（夹具测试 / 快照演练）

| 测试 | 结果 |
|---|---|
| 进程扫描单元 | 20/20 PASS |
| 判据与启动边界 | 6/6 组 PASS：35 项判据各有失败变体（56 个变体，每个恰好只让指定判据失败）；启动器调用数在 deploy / preflight 恒为 0、任一判据失败为 0、全部成立为 1，且参数恰为 `0002 → 0001` |
| WSL 真实驱动 | 9/9 PASS（W0–W8） |
| 回归（原样） | 见 §7.4，结果如实列出，有一项在 v4.1 上不适用 |

**最重要的阻点（§8 B1）**：按补充附言第 4 条，服务器上 `(sd-pam)` 几乎必然导致 deploy / preflight / launch 停止。
- 依据：本地已有服务器证据。Task D v0.40，2026-10-24：`(sd-pam)` PID 1722555，与本账号同 UID 1000090，cwd / fd 都返回 EACCES。
- 这是本账号的存活进程，必要信息读不到，又不属于本次会话。
- 它是 user manager（`systemd --user`）的配套进程，而 `user_manager_running` 又是必须成立的判据。
- 执行方没有自行添加例外，待裁定。

---

## 2. 绑定关系：提示 / 附言 → 代码 / 判据 / 测试

行号指 `OUT\remote_c2_v4_1.py`（`0946bd5c…`）。

| 条件（来源） | 落实位置 | 测试 | 状态 |
|---|---|---|---|
| (a)1 `config_sha` / `load_config` 用 v4.1 配置加部署的 v4.1 驱动 | `decide_c2_v4_1` 判据 `config_sha`；`load_config` 还要求导入的驱动文件 SHA = `4ef75682…` | 变体 `config_sha_other`、`load_config_refused`、`deployed_driver_is_v4` | 已落实 |
| (a)2 代码目录分部署前 / 部署后两组；另核 v4 目录 | `decide_pre_deploy`：`code_dir_absent_before_deploy`；`decide_c2_v4_1`：`code_dir_v4_1_exact`、`v4_code_dir_exact` | 预部署变体 `code_dir_already_exists`；部署后变体：多余文件、SHA 不符、mode 0644、`__pycache__`、缺 ruling 文件、未部署；WSL W1、W8 | 已落实 |
| (a)3 `unitraj_root` 三个绑定文件作判据；另三个只登记 | 判据 `unitraj_root_bound_three`；`observe` 的 `unitraj_root` 行同时给出实测 SHA 与本地上游 LF 值 | 变体：common_utils / base_dataset 不符、autobot 缺失；`unitraj_register_only_differs_no_criterion`：不触发任何判据 | 已落实 |
| (a)4 dev-v1 五项：失败回执 SHA；残留树只做 stat 实测，与回执记录值分列；无进程引用（作判据）；无 `ACCEPTANCE_9e73…`；RPC dev 行 | 判据 `dev_failure_receipt_sha`、`dev_residual_tree_state_measured`（细节中 `measured_tree_state_sha256` 与 `recorded_in_failure_receipt` 分列，`basis` 注明"stat walk only; not a content check"）、`dev_residual_no_process_reference`、`dev_no_acceptance_record`、`dev_v1_closed_residual_as_billed`（含 task_id） | 各有变体；WSL W5 | 已落实 |
| (a)5 `start_problems` 用部署的 v4.1 驱动、live status，evidence 原样存档 | `observe` 调用 `S.start_problems(..., evidence=evidence)`，`start_problems` 行原样输出 evidence | 变体 `start_problems_not_empty`；WSL W1/W2 evidence 为空问题 | 已落实 |
| (a)6 `execution_list` 恰为 2→3→4→5→1；启动参数固定 0002 0001，其他 through 判失败（D4） | 判据 `plan_execution_list_is_c2`、`launch_args_fixed_0002_0001`；`main` 在调用启动器前再核一次 | 变体 `launch_through_not_batch1`、`launch_start_not_batch2`；边界例 `launch_through_0005_even_if_verdict_stubbed_pass` → 0 次调用 | 已落实 |
| (a)7 控制目录 = 阶段 C 结束状态 + 已知存在的 `C/supplement/` + v4.1 配置；`task_CL76_supplement_v1/` 已知存在，列文件与 SHA，无进程引用 | 判据 `control_dir_expected_state`（期望值见 §5.4）、`supplement_code_dir_known_unreferenced` | 变体：多余文件、progress 改变、目录 mtime 改变、缺 supplement 文件、配置 mode 0644；补证工具运行中 | 已落实 |
| (a)8 沿用的判据 | §5.2 中的"沿用"各行；第 6、7 批并入 `batches_6_7_9_20_committed_as_billed`；新增显式 `no_committed_receipt_for_plan`；新读外部在途高于配置即失败，不改配置 | 各有变体 | 已落实 |
| (b) 三种模式，每次只做一种；deploy 只写新代码目录与控制目录配置，逐文件核 SHA / mode，之后跑全部只读判据，绝不启动；任一不符即停，不覆盖、不删除、不重试 | `main`、`deploy`、`put`（v4 原样，`'xb'`） | 边界测试；WSL W0、W1、W8 | 已落实 |
| (b) 脚本与载荷经 stdin，记录 stdin SHA；解释器 `-B -I -` | `run_c2_v4_1.py`：`script_for`、`stdin.sha256` | §4 | 已落实 |
| (c) 本地编排与轮询；SSH 只用 `-i`、`BatchMode=yes`、`StrictHostKeyChecking=yes`；授权行作为参数传入并写入证据 | `run_c2_v4_1.py`、`poll_c2.py` | — | 已落实；授权行文本见 D-a |
| (d) 判据测试、WSL、回归 | §7 | — | 已落实；回归一项不适用，§7.4 |
| (e) 仅当用户提供 11:14 原文才执行 | D1 裁定"不补第三份来源"，本轮不执行 | — | 未执行（按裁定） |
| 附言实施解释 1：按阶段选判据；"不存在"只在创建前查；控制目录配置独占创建；部分部署失败保留现场 | `decide_pre_deploy` 与 `decide_c2_v4_1` 分开；`config_file_absent_before_deploy`；`put` 使用 `'xb'`；`deploy` 失败只输出 `written` 列表，退出码 4，不删除 | WSL W8：再次 deploy 被拒，树不变 | 已落实 |
| 附言实施解释 2：保留"无本项目运行中的驱动 / 写入作业、无 ACTIVE 预占"；不能漏掉尚未建立 ACTIVE 的驱动进程；每次 launch 重新观测 | 新判据 `processes_no_other_job_reference_or_unreadable`（三次扫描：early / isolation / final）；`non_terminal_only_old_held`；每次调用都完整 `observe()` | 变体 `another_driver_without_active_reservation`；WSL W3 | 已落实（审查方附注：原 v4 / CL81 判据中均无此项，现为新增） |
| 附言实施解释 3：deploy、preflight 永不调用启动器；launch 任一判据失败调用 0 次，全部成立恰 1 次，参数恰为 0002 → 0001；旧测试如实列 | `main(launcher=...)` | `test_launch_boundary`（10 例 + 真实 `launch()` 的 argv）；WSL W6、W7；§7.4 | 已落实 |
| 补充附言 1–5（进程扫描） | `ProcFS`、`own_chain`、`scan_processes`（§6） | `test_proc_scan.py` 20 例；WSL W0、W3–W5 | 已落实；第 4 条在服务器上的后果见 §8 B1 |
| D2 失败回执中的 close_held 步骤可作结算证据 | 失败回执 SHA 判据；内容由 v4.1 `start_problems` 分别核验 | — | 已落实 |
| D3 启动时在实际 `unitraj_root` 下核验 | 判据 `unitraj_root_bound_three`（预检时），以及 v4.1 `check_code`（驱动启动时）。不声称逐 worker 或运行全程复核 | — | 已落实 |
| D7 旧回归分别登记 | §7.4 | — | 已落实 |
| D8 只用 stat 口径核 dev 残留树，不写成逐字节完整性证明 | 判据细节 `basis` 字段 | — | 已落实 |

---

## 3. 新文件与 SHA（`OUT\` 下）

| 文件 | SHA-256 | 说明 |
|---|---|---|
| `remote_c2_v4_1.py`（806 行） | `0946bd5c7c534b27ad19ce072d46fd1d582c64e1d5f93225d0c835ef41792c44` | **服务器端脚本**，三种模式 |
| `run_c2_v4_1.py`（253 行） | `d32b5a68cf70290b6e0d609fdc60f09476f4972282e6be62c0726200d63d1e0b` | **本地编排**，一次调用一次 SSH |
| `poll_c2.py`（137 行） | `08bd66276f4fda1ad1845dda73e834e8c4a2aa19dbedf6168e0029f7e2c95224` | **只读轮询**，由 `poll_c.py` 派生 |
| `tests\test_proc_scan.py` | `d97474ecc528294b8bf95a7fb99474d729e4f1a35c18b1722c4d58d309392ad1` | 进程扫描单元测试 |
| `tests\test_decide_c2_v4_1.py` | `e320d0f4af02aebd112f01b56daf490fc2c3beb5864e50e53cb2c3206d837347` | 判据、启动边界、复用逐字 |
| `tests\rehearse_c2_tools_wsl.py` | `ed79eddc52cc7467b6047d55c0fd1c2a7f71a6052718fc811d2b31c40e18d3cc` | WSL 演练 |
| `tests\run_regression.py` | `f7e1a968d116e69cb22f7f425c5e75372e5f2d7f8272fdc5356d2fc3e8d6f183` | 原样回归 |
| `tests\check_untouched.py` | `5d70796cc74bd2e8cb2a2e1bf0cd2fd1f83db58fb5012ad5f7cd4d740092c012` | 未改动核对 |
| `evidence\local\test_proc_scan.out.json` | `d23ee203cf49c0ca56ea7ffd314d81b9ba18995e6e75a51b2f71513e39675226` | 20/20 |
| `evidence\local\test_decide_c2_v4_1.out.json` | `7a31aa9ec07a47b37365aa4e137e791ba14837488b82b842d4f2f691f688d414` | 6/6 |
| `evidence\wsl\rehearse_c2_tools_wsl.out.json` | `b5a3d60100a4185074a3b1c71c9ce19a6fe40a8181057bf12f5ed19cd00862b2` | W0–W8 |
| `evidence\regression_summary.out.json` | `aa40deeecb5cd1d6e20f38d2ce16c72f62296520050e3c0929a63b58e1c7aa40` | 回归汇总 |
| `evidence\regression\cl81_test_c2_local_as_is.out.json` | `169f73f68ae260b7d4b44a54235b6191e3cb721f7a10111555d8598f98ca196a` | 与 CL81 原证据逐字节相同 |
| `evidence\regression\cl81_test_c2_local_v4_1.stderr.txt` | `7b805405ea50b7d72f09ff5c79c720b806eecb1bde4ba861f75fe8d4335f3f36` | KeyError 回溯（§7.4） |
| `evidence\regression\v4_stage_c_test_decide_c_as_is.out.json` | `7e99a5230a873dabdb5436e2147c022f5e1b524d037fc1db7a7b8915ca55f56a` | 与 CL81 / CL83 回归输出相同 |
| `evidence\regression\v4_stage_c_test_decide_c_v4_1.out.json` | `7e99a5230a873dabdb5436e2147c022f5e1b524d037fc1db7a7b8915ca55f56a` | 同上 |
| `evidence\untouched_check.json` | `ef3f4c5e6ce92cd35aa7bac2f0c23720ac64a97d8396e691cbfe0de8f006e908` | §9 |

另有：
- 其余 `*.stderr.txt` 均为空（`e3b0c442…`）；
- `cl81_test_c2_local_v4_1.out.json` 也为空，因为该次运行崩溃，没有输出。

所有证据中记录的工具 SHA 与上表相同：
- 远端脚本 `0946bd5c`：判据测试与 WSL 两处；
- 编排 `d32b5a68`；
- 驱动 `4ef75682`。

---

## 4. 三种模式：本地命令与远端命令全文

### 4.1 本地命令（在 `T5` 下）

授权行必须与 `APPROVALS` 常量逐字相同，并写入证据。授权行文本见 D-a。

```bash
python -B cl83_1_c2_tools/run_c2_v4_1.py deploy "批准 CL v0.83.1 阶段 B：deploy"
```

```bash
python -B cl83_1_c2_tools/run_c2_v4_1.py preflight "批准 CL v0.83.1 只读预检：preflight"
```

```bash
python -B cl83_1_c2_tools/run_c2_v4_1.py launch "批准 CL v0.83.1 阶段 C：launch"
```

```bash
python -B cl83_1_c2_tools/poll_c2.py 1800 6 13
```

**说明**
- 证据写到 `OUT\evidence\<mode>\attempt_NN\`：`PAYLOAD.json`（不含文件内容，含授权行、脚本与编排 SHA）、`stdin.sha256`、`attempt.json`、`stdout.jsonl`、`stderr.raw`、`SSH_EXIT.json`。
- `deploy` 与 `launch` 一旦有一次连上服务器（`evidence\<mode>\SSH_EXIT.json` 存在），就拒绝再跑。从未连上的尝试（退出码 255、无输出）只记 `attempt.json`。`preflight` 可重复。
- 轮询的第三个参数 13：`progress.jsonl` 已有阶段 C 的 13 行，C-2 的新行从第 14 行起。

### 4.2 远端命令（每种模式一次 SSH）

```text
ssh -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts -o HostKeyAlgorithms=ssh-ed25519 -o ConnectTimeout=15 thsxw@10.4.42.243 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -
```

- **stdin**：`PAYLOAD_B64 = '<payload JSON 的 base64>'\n`，后接 `remote_c2_v4_1.py` 全文。
- **本地超时**：5 h。
- **按当前绑定文件算出的 stdin SHA**（payload 由本地绑定文件确定性生成；执行时再记一次）：

| 模式 | stdin SHA-256 | 字节 |
|---|---|---:|
| deploy（含 14 个文件 + 配置的内容） | `57f8d51516559b4dcb714fb2a7c7bce257edd994325c6ac377dd25829c8a9ea3` | 767,862 |
| preflight | `925a91ccb1a586f605f013a963e9a761994effdf821663c14a04d618dd589a84` | 88,082 |
| launch | `b88f6a898e996ceba9b3c19258dbb45e6b0405ea32539014f1c8453342aa610b` | 88,078 |

**launch 全部成立时，远端由 `launch()`（v4 原样）执行的启动命令**：

```text
<cfg python> -B -I P/code/task_CL83_h5_serial_v4_1/serial_driver.py launch P/runtime/task_CL75_h5_serial/serial_config_c2_v4_1.json b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f train-s02-batch-0002 train-s02-batch-0001
```

**轮询**：同一 SSH 参数，解释器为 `python -B -I -S -`，stdin 为 `poll_c2.py` 的 `POLL` 脚本。只读，不发信号。

### 4.3 退出码

| 模式 | 码 | 含义 |
|---|---|---|
| deploy | 3 | 部署前判据不成立，什么都没写 |
| deploy | 4 | 写入或写后复核失败，现场保留，不删除 |
| deploy | 0 | 已部署且全部判据成立，未启动 |
| deploy | 5 | 已部署，但部署后判据不全成立，未启动 |
| preflight | 0 / 3 | 全部成立 / 不全成立；从不启动 |
| launch | 3 | 判据不全成立，未启动 |
| launch | 0 | 已启动 |
| launch | 5 | 启动命令失败（v4 原样） |

---

## 5. 判据清单与期望值来源

### 5.1 deploy：部署前（6 项，任一不成立 → 不写任何东西）

| 判据 | 内容 |
|---|---|
| `nvidia_smi_rc0` | 第一步执行 nvidia-smi，rc 0 |
| `code_dir_absent_before_deploy` | `P/code/task_CL83_h5_serial_v4_1` 不存在 |
| `config_file_absent_before_deploy` | `C/serial_config_c2_v4_1.json` 不存在 |
| `control_dir_expected_state_before_deploy` | 控制目录 = §5.4 的期望状态（不含新配置） |
| `payload_equals_manifest` | 每个载荷文件的 base64 解码后 SHA = 清单 = 本地文件；配置 = `b8515647…` |
| `processes_no_other_job_reference_or_unreadable` | 部署前扫描通过（§6） |

写入完成后另有一个步骤性复核 `deploy_verified`：重新列出目录，要求恰为 14 个文件和 `ruling/` 目录，SHA 与 mode 0444 都相符，配置 SHA 与 mode 也相符。不符时退出码 4。它不进判据清单。

### 5.2 部署后 / preflight / launch（35 项，全部成立才启动）

对照列：
- "v4" = 阶段 C `decide()`（22 项）；
- "CL81" = `remote_decide_c2_draft.py`（24 项）。

| # | 判据 | v4 | CL81 | 本次 |
|---:|---|---|---|---|
| 1 | `nvidia_smi_rc0` | 有 | 有 | 沿用 |
| 2 | `config_sha` | 0fb017ff | 3dd2951a | 沿用，值为 `b8515647` |
| 3 | `load_config` | 有 | 有 | **改**：另要求导入的驱动 SHA = v4.1 `4ef75682` |
| 4 | `config_code_sha256_as_payload` | `…_is_v4` | 有 | **改**：= v4.1 清单 11 个文件 + `unitraj/datasets/common_utils.py` |
| 5 | `config_resume_start_is_batch2` | `…_batch9` | 有 | 沿用 CL81 |
| 6 | `plan_execution_list_is_c2` | — | `plan_is_c2_without_dev`（取 `ORDER` 切片） | **改**：改为核配置 `execution_list` |
| 7 | `launch_args_fixed_0002_0001` | — | — | **新增**（D4） |
| 8 | `code_dir_v4_1_exact` | `code_dir_exact`（v4 目录 15 个文件） | `code_dir_exact` | **改**：新目录 11 个文件 + `ruling/` 3 个，0444，`ruling/` 为 0755，无 `__pycache__`，无多余 |
| 9 | `v4_code_dir_exact` | — | — | **新增**：v4 目录 11 个文件 + `inputs/` 4 个 = 2afe0f9f（输入件由此读取） |
| 10 | `unitraj_root_bound_three` | — | — | **新增**：(a)3 |
| 11 | `control_dir_expected_state` | `control_dir_is_b3_state` | `control_dir_is_stage_c_end_state` | **改**：逐项精确比对（见下方注 1） |
| 12 | `acceptance_record_sha` | 有 | 删 | **恢复**（v4 原判据，第 8 批 e85e1ae1） |
| 13 | `supplement_code_dir_known_unreferenced` | — | — | **新增**：(a)7 |
| 14 | `ledger_status_rpc` | 有 | 有 | 沿用 |
| 15 | `non_terminal_only_old_held` | 有 | 有 | 沿用（无 ACTIVE 预占） |
| 16 | `dev_v1_closed_residual_as_billed` | — | 有 | **改**：另核 task_id |
| 17 | `batch8_closed_residual` | 有 | 有 | 沿用 |
| 18 | `batches_6_7_9_20_committed_as_billed` | — | `batches_9_20_…` | **改**：加入第 6、7 批（(a)8） |
| 19 | `dev_failure_receipt_sha` | — | — | **新增** |
| 20 | `dev_residual_tree_state_measured` | — | — | **新增**：stat 实测，与回执记录值分列 |
| 21 | `dev_residual_no_process_reference` | — | — | **新增**：要求三次扫描都通过，且没有任何对残留目录的可见引用 |
| 22 | `dev_no_acceptance_record` | — | — | **新增** |
| 23 | `resume_start_problems_empty` | 有 | 有 | 沿用（v4.1 驱动，evidence 存档） |
| 24 | `commit_tokens_all_ok` | 18 批 | 5 批 | 沿用（5 批） |
| 25 | `product_dirs_absent` | 18 批 | 5 批 | 沿用（5 批） |
| 26 | `no_committed_receipt_for_plan` | —（含在 `start_problems` 中） | — | **新增**：显式 |
| 27 | `batch1_full_root_differs_from_old_held_root` | — | 有 | 沿用 |
| 28 | `processes_no_other_job_reference_or_unreadable` | — | — | **新增**：附言实施解释 2 + 补充附言 |
| 29 | `isolation_no_reference_all_opened_unchanged` | 有 | 有 | **改**：引用来自新扫描；隔离时点的扫描不干净则不打开账本，判失败 |
| 30 | `isolation_fresh_not_above_configured` | 有 | 有 | 沿用：新读值高于配置值即失败，不改配置 |
| 31 | `bound_files_present_and_equal` | 152 个 | 有 | 沿用：v4.1 配置共 169 个绑定 |
| 32 | `interpreter_present` | 有 | 有 | 沿用 |
| 33 | `user_manager_running` | 有 | 有 | 沿用 |
| 34 | `four_gates_A_driver` | 有 | 有 | 沿用：同一 `shared_budget.evaluate` 与 `four_gates()`（v4 原样） |
| 35 | `four_gates_B_including_next` | 有 | 有 | 沿用 |
| — | `dev_scenes_present_and_equal` | 有 | 删 | 不用（dev 不运行，CL81 已删） |

**增减汇总**
- 相对 v4（22 项 = 删 1 + 改 8 + 沿用 13）：
  - 删 1 项：`dev_scenes_present_and_equal`；
  - 改 8 项：3、4、5、8、11、24、25（批数 18 → 5）、29（扫描口径）；
  - 沿用 13 项：1、2、12、14、15、17、23、30–35；
  - 新增 14 项：6、7、9、10、13、16、18–22、26–28。
- 相对 CL81（24 项 = 改 8 + 沿用 16）：
  - 改 8 项：3、4、6、8、11、16、18、29；
  - 沿用 16 项：1、2、5、14、15、17、23、24、25、27、30–35；
  - 恢复 1 项：12；
  - 新增 10 项：7、9、10、13、19、20、21、22、26、28。
- 合计 35 项：v4 来源 21 项（13 + 8）+ 新增 14 项；也等于 CL81 来源 24 项 + 恢复 1 项 + 新增 10 项。

**注 1：CL81 草案的 `control_dir_is_stage_c_end_state` 有一个缺陷。** 它把递归 `listing()` 的相对路径集合与顶层名称列表比较。这只在其测试夹具（顶层名称）上成立，对真实观测会必然失败。新判据改为逐项比对：kind，以及记录中有的 size / mode / mtime_ns / sha256；不允许多余项。

### 5.3 期望值来源

| 期望值 | 来源（文件 · SHA） |
|---|---|
| 配置 `b8515647…`、`execution_list`、dev 条目、`code_sha256`（含 common_utils `f26f3866…`）、`unitraj_source_sha256`（base_dataset `c190bd89…`、autobot `620f04d3…`） | `V41\config\SERIAL_CONFIG_C2_v4_1_DRAFT.json` · b8515647 |
| 新代码目录 11 个文件 + `ruling/` 3 个 | `V41\PAYLOAD_MANIFEST_v4_1_DRAFT.json` · 4e340c5c；构建载荷时与本地源文件逐个核 SHA |
| v4 代码目录 11 个文件 + `inputs/` 4 个 | `V4\stage_b\evidence\PAYLOAD_MANIFEST.json` · 2afe0f9f |
| 控制目录期望状态，共 155 项（41 项带 SHA） | 见下方注 2 |
| 第 6、7 批计费（token、`actual_written_bytes` 28,520,534,016 / 26,093,850,624） | 同一 stage B 输出 `preflight.info.batches[*].ledger_row` |
| 第 9–20 批计费 | `V4\HANDOFF.json` · 9c20b9ec `batches[*].committed_bytes`；token 与配置 `prior_committed` 一致（断言） |
| 第 8 批 ACCEPTANCE `e85e1ae1…` | `V4\stage_c\run_stage_c.py` 常量，并与 stage B 列表中的 SHA 相同 |
| 旧 HELD `973eb53b…` 及其根 `P/data/h5/train-s02-batch-0001-autobot-sample-gate` | `C2_LAUNCH_NOTES_DRAFT.md` §4 · 4e2357fe |
| 账本守护进程 argv：`/usr/bin/python3 -B P/code/task_C_cross_stage_ledger_v1_2/production_entry.py --config P/configs/task_C_cross_stage_ledger_v1_0/production.json serve` | CL82 `evidence\PREFLIGHT\attempt_02\stdout.jsonl` · 6b01999c（`role: ledger_daemon_serve`）；断言脚本路径 = 配置 `c_dir` |
| 只登记的三个 UniTraj 文件（本地上游 LF）：`types.py` `ba69838…`；`utils/__init__.py` `e3b0c442…`（空）；`utils/visualization.py` `55b79348…` | 由 vendored UniTraj（CRLF）归一为 LF 后实算 |
| 绑定文件数 169 | 对 v4.1 配置跑 `bindings()`（v4 原样） |
| `P/code/task_CL76_supplement_v1/` 已知存在 | `cl81_b0_supplement\STAGE_B_REPORT.md` · 199acab6；只要求存在、列出、无引用；B-0 清单 81bc83a0 只作记录 |

**注 2：控制目录期望状态的来源。**
- 135 项：CL v0.76.2 阶段 B 的预检列表（服务器在 B-0 运行前列出），出自 `cl81_b0_supplement\stage_b\evidence\stdout.jsonl` · b191153b，`preflight.info.control_listing`。
- 20 项：同一输出的 `control_files`（14 个文件，带 SHA）与 `write_scope.new_control_entries`（6 个目录，只核 kind）。
- 补充 SHA（字节数均先核相等）：
  - `progress.jsonl` = 本地服务器副本 074964ee；
  - dev 失败回执 = 49df3b1b；
  - 第 9–20 批回执 = 配置中的绑定值。

---

## 6. 进程扫描（补充附言 1–5 的实现）

`scan_processes(fs, me, own_uid, project_root, target_roots, daemon_argv, watch_names)`。

**读取方式**：每个进程读 `stat`、`status`（Uid 行），再尝试读 cmdline、exe、cwd、root、fd 目标；`/proc` 访问都经 `ProcFS`。

**目标根**：`P/data/h5`、`C`、新代码目录、v4 代码目录、补证代码目录、`P/isolation`。

| 规则 | 实现 |
|---|---|
| 1 本项目另一驱动或写入作业 → 停 | 本账号的非豁免进程，只要可见内容（cmdline、exe、cwd、root、fd）触及项目根，或 cmdline 含被监视的脚本名（`serial_driver.py`、`supervisor.py` 等 11 个），即判为 `project_processes`。另外，任何进程（含其他用户）的可见内容触及目标根 → `references`。账本守护进程只按 CL82 记录的完整 argv 精确识别；它的 fd / cwd 触及目标根也算引用。argv 不同则当作项目进程 |
| 2 当前脚本与本次会话的控制进程不算 | `own_chain`：从本进程沿 PPID 上溯，经过的进程有效 UID 都须是本账号。每一步父进程的启动时刻须不晚于子进程（`start_ticks`），且收尾时重读一次不变。链在第一个非本账号进程处结束。链上进程的 fd 等读不到时只记录。名字不参与判断。链不能确认时写 `UNCONFIRMED: …`，这些进程退回按规则 4 处理 |
| 3 其他用户不可读 → 只记盲区 | `blind_spots_other_users`。实际 UID 是本账号、有效 UID 是 root 的 setuid 程序（如 `fusermount3`）另列 `real_uid_own_but_privileged`，只记录（见 D-c） |
| 4 本账号存活进程读不到必要信息 → 停；扫描时已退出的单独记录 | 以有效 UID 为本账号判断；cmdline / exe / cwd / root / fd 任一读不到即 `unreadable_same_account` → 停。读完后重读 `stat`：进程消失或 `start_ticks` 改变（PID 复用），或状态为 Z / X，记入 `exited_during_scan`，不按权限问题处理 |
| 5 不改 v4 / v4.1，不新增 SSH，不自加例外 | 只在新工具中实现。§8 B1 照实报告，没有为 `(sd-pam)` 加例外 |

**汇总字段**
- `ok` 为真的条件：`project_processes`、`references`、`unreadable_same_account` 都为空，且本脚本已被识别。
- 结果中保留 `own_session_confirmation` 原文。

---

## 7. 测试结果（全部本地；夹具测试 / 快照演练）

### 7.1 `test_proc_scan.py`：20/20 PASS

**基准表**取本地已知的服务器形态：
- CL82 记录的账本守护进程 argv 与 `sh -c <python> -B -` 父进程；
- 夹在其上的、不可转储的 `sshd: thsxw@notty`；
- root 的 `sshd [priv]`、其他用户的进程、内核线程。

**基准结果**：通过。
- 本次会话 = [sshd@notty, sh, 本脚本]，`CONFIRMED`；sshd@notty 的 cwd / exe / fd / root 读不到，只记录。
- 守护进程 1 个；盲区 6 个。

| 变体 | 期望 | 结果 |
|---|---|---|
| 另一个 v4.1 驱动（尚无预占） | 停 | 停：`project_processes` |
| 脚本名为 `supervisor.py`，在项目路径之外 | 停 | 停：被监视的脚本名 |
| 命令行无项目路径，但 cwd 在 dev 残留 | 停 | 停：项目进程 + 引用 |
| 持有 dev 残留的 fd | 停 | 停：引用 `fd:3` |
| 其他用户可见 cmdline 引用产物 | 停 | 停：引用 `other_user` |
| 守护进程 fd 进入产物 | 停 | 停：引用 `ledger_daemon` |
| 守护进程 config 不同 | 停 | 停：判为项目进程 |
| 补证工具在运行 | 停 | 停 |
| 本账号另一 SSH 会话（不可读的 sshd） | 停 | 停：名字不豁免 |
| 链上 `start_ticks` 不一致 | 停 | 停：`UNCONFIRMED`，sshd@notty 改按规则 4 判 |
| 本脚本不在列表 | 停 | 停：`own_script_not_identified` |
| 本脚本的子进程（可读，无关） | 通过 | 通过 |
| setuid 程序（实际 UID 本账号，有效 UID root） | 通过，记录 | 通过，记录 |
| **`(sd-pam)` 本账号不可读** | 停 | 停（即 §8 B1） |
| 本账号进程只有 root 链接读不到 | 停 | 停 |
| 扫描中退出 | 通过，单列 | 通过，单列 |
| PID 复用 | 通过，单列 | 通过，单列 |
| 僵尸进程 | 通过，单列 | 通过，单列 |
| 本账号无关可读进程 | 通过 | 通过 |

### 7.2 `test_decide_c2_v4_1.py`：6/6 组 PASS

**载荷与观测夹具**
- 载荷：`build_payload` 用真实的本地绑定证据生成。
- 观测夹具：
  - 09:07:41 账本快照（`poll_020`），加阶段 B 预检的第 6、7 批行；
  - dev-v1 批开始时的 free 和另两个阶段（已过时，仅作夹具，同 CL81）；
  - 扫描取 7.1 的基准。
- 四闸计算：真实 v4.1 模块，加阶段 0 的 `d_parent` / `shared_budget`。

| 组 | 结果 |
|---|---|
| `test_base_all_pass` | 35 项全部成立；future = 第 3、4、5、1 批；外部在途取配置值 42,422,243,329 |
| `test_each_criterion_variant` | 56 个变体，每个只让指定集合失败；35 项判据每项都至少失败一次 |
| `test_pre_deploy` | 基准 6 项成立；目录已存在、配置已存在、控制目录多一项、控制目录缺失、载荷被改、nvidia-smi 失败、并发驱动，各恰停一项 |
| `test_launch_boundary` | 10 例，见下表；另外真实 `launch()` 交给 `run()` 的 argv 末段恰为 `launch C/serial_config_c2_v4_1.json b8515647… train-s02-batch-0002 train-s02-batch-0001` |
| `test_reused_functions_byte_identical` | `remote_stage_c.py` 的 13 个函数与 `remote_stage_b.py` 的 2 个函数，源码段逐字相同。未复用的：`decide`、`main`、`observe`、`proc_refs`（被新扫描替代） |
| `test_payload_from_bound_evidence` | 控制目录期望 155 项 / 41 项带 SHA；绑定数 169；第 6、7、9–20 批 14 项 |

**快照演练四闸读数**（与 CL81、CL83 逐项相同）

| 量 | A | B |
|---|---:|---:|
| 实时 | 7,624,841,445,375 | 7,624,841,445,375 |
| 完成 | 7,551,503,900,671 | 7,519,071,383,551 |
| 阶段 + future | 550,621,749,248 | 583,054,266,368 |
| 阶段 + next | 477,284,204,544 | 477,284,204,544 |

**判据变体中与提示 (d) 对应的项**

| 提示要求 | 变体 → 失败的判据 |
|---|---|
| 部署前目录已存在 | `code_dir_already_exists` → `code_dir_absent_before_deploy` |
| 部署后多余文件 / SHA 不符 / mode 不符 | → `code_dir_v4_1_exact` |
| common_utils 不符 | → `unitraj_root_bound_three`（实测值）；`config_code_sha256_as_payload`（配置值） |
| 残留树不符 | → `dev_residual_tree_state_measured` |
| 残留被进程引用 | → `dev_residual_no_process_reference` + `processes_no_other_job_reference_or_unreadable` |
| 出现 `ACCEPTANCE_9e73…` | → `dev_no_acceptance_record` + `control_dir_expected_state`（该文件同时是多余项） |
| 新读外部在途高于配置 | → `isolation_fresh_not_above_configured` |
| `start_problems` 非空 | → `resume_start_problems_empty` |
| 终点不是第 1 批 | → `launch_args_fixed_0002_0001` |
| 四闸只有 B 不过 | → `four_gates_B_including_next` |
| 四闸 A、B 都不过 | → 两项 |

**启动边界**（返回码、启动器调用次数、observe 调用次数）

| 例 | 返回码 | 启动器 | observe |
|---|---:|---:|---:|
| deploy 全部成立 | 0 | 0 | 1 |
| deploy 部署前被拒 | 3 | 0 | 0 |
| deploy 写入失败 | 4 | 0 | 0 |
| deploy 部署后判据失败 | 5 | 0 | 1 |
| preflight 全部成立 | 0 | 0 | 1 |
| preflight 失败 | 3 | 0 | 1 |
| launch 一项失败 | 3 | **0** | 1 |
| launch 全部成立 | 0 | **1** | 1 |
| launch through = 0005，且判据被桩为全过 | 3 | **0** | 1 |
| 未知模式 | 2 | 0 | 0 |

### 7.3 WSL 演练（`rehearse_c2_tools_wsl.py`）：9/9 PASS

**环境**
- Ubuntu-22.04，python3.10，uid 1000，真实 `/proc`。
- 真实 v4.1 驱动；真实 `cross_stage_ledger.py`。
- 夹具账本守护进程按载荷 argv 启动，只答 `status` 并记录每个请求。
- 远端脚本运行在一个**不可转储的同 UID 祖先**之下，它名为 `sshd: thsxw@notty`，由 `prctl` 实现，之后是 `sh -c <python> -B -I -`，与服务器的链形状相同。

**夹具与真实值的差异**（键级对照写入输出）
- 夹具配置相对真实配置（前缀已替换）只改了 3 处：
  - `resume.prior_committed`：14 个回执 SHA；
  - `resume.stopped_pending_ruling`：树、残留字节、回执 SHA、裁定记录 SHA；
  - `sequence`：第 2–5 批 commit token 源文件的 SHA。本地没有真实的 `dispatch.result.json`，所以用夹具生成。
- 夹具载荷另改了：`config_sha256`、`ruling_files`、`control_expected`（夹具自己的列表）、`dev`、`committed_billed`、`acceptance_sha256`，deploy 模式还有 `file_items` 与 `config_item`。

**夹具本身无法成立的 3 项**：`bound_files_present_and_equal`（约 150 个真实数据文件不在本地）、`four_gates_A_driver`、`four_gates_B_including_next`（本机盘 free 976,039,141,376 B，远小于 4 TB）。真实运行中，它们应当是**唯一**的失败项。只有 W7 在演练外壳中把这 3 项标为豁免，并记录它们的真实值；其余各例都是原样脚本。

| 例 | 结果 |
|---|---|
| W0 deploy，另有一个项目作业在运行 | 退出码 3；唯一失败为进程扫描；新代码目录未创建；没有账本请求 |
| W1 deploy | 部署前 6 项成立；14 个文件写入并复核（0444）；部署后只有夹具无法成立的 3 项失败；退出码 5；未启动；账本只收 `status`；产物树不变 |
| W2 preflight | 同样只有那 3 项失败；退出码 3；树不变；`start_problems` 为空 |
| W3 preflight，项目作业在运行（`serial_driver.py`） | 另外失败 3 项：进程扫描、dev 无引用、隔离判据（扫描不干净时不打开隔离账本，属设计）；扫描结果 `project_processes` + 引用（cmdline 指向控制目录） |
| W4 preflight，另有不可转储的同 UID `sshd: thsxw@pts/1` | 同上 3 项；`unreadable_same_account` = [该 PID]，名字不豁免 |
| W5 preflight，进程持有 dev 残留 fd，命令行不含路径（路径从文件读入） | 同上 3 项；引用来源 `fd:3` |
| W6 launch（原样判据） | 只有那 3 项失败；退出码 3；没有 `launch_command`；没有驱动日志 |
| W7 launch（只豁免那 3 项） | 启动器恰调用 1 次；argv 末段恰为 `launch …/serial_config_c2_v4_1.json <SHA> train-s02-batch-0002 train-s02-batch-0001`；驱动自成会话；驱动通过自身的 `load_config`、`check_code`、`start_problems`（有 `resume_exception_checked`，无 `start_refused`）；进入第 2 批；在驱动自身的四闸处 `BudgetRejected`，结果 `STOPPED_BEFORE_RESERVE`；账本只收 `status` |
| W8 再次 deploy | 退出码 3；`code_dir_absent_before_deploy`、`config_file_absent_before_deploy`、`control_dir_expected_state_before_deploy` 不成立；树不变；无账本请求 |

**真实 `/proc` 上的规则 2**：每次扫描的确认结果都是 `CONFIRMED (4 processes; chain ends at pid … (Relay(…)), effective uid 0)`。链为 python ← sh ← sshd（cwd / exe / fd / root 均读不到，只记录）← bash。守护进程识别为 1 个；root 进程 4 个记为盲区。

### 7.4 回归：原测试原样运行（文件 SHA 前后相同，`python -B`）

按 D7 分别登记，**不合并称为"旧回归全部通过"**。

| 原测试 | 方式 | 结果 |
|---|---|---|
| CL81 `tests\test_c2_local.py`（5b9fd76f） | 原样，即它自己导入的 v4 驱动与 CL81 草案 | **PASS**（A、B、C 三部分）；输出 `169f73f6…` 与 CL81 原证据逐字节相同 |
| 同上 | 预载 v4.1 为 `serial_driver` | **崩溃（不适用）**，见下文 |
| v4 `stage_c\test_decide_c.py`（ef3d900e） | 原样 | **PASS** |
| 同上 | 预载 v4.1 | **PASS**（只用到 `S.ORDER`）；输出与原样逐字节相同 |

**崩溃说明**
- 现象：part A 绕过 `load_config`，直接用 CL81 的 v4 schema 草案调用 `start_problems`。该草案的例外条目没有 `failure_receipt`，v4.1 的 `resume_exception_problems` 抛出 `KeyError: 'failure_receipt'`。
- 正常路径不受影响：
  - 驱动的 `run()` 总是先过 `load_config`，后者拒绝 v4 schema；
  - 新工具中，`start_problems` 抛出的任何异常都被捕获，记为问题，判据失败，因此不会放行。
- 未为此改动 v4.1。

---

## 8. 阻点（未放宽）

**B1. 补充附言第 4 条与服务器上的 `(sd-pam)`：工具在服务器上几乎必然停止。**
- 已有的服务器证据：`task_D_v0_40_c110_real_acceptance\PREFLIGHT_BLOCKER.md` 与 `PROC_PREFLIGHT_RAW.json`，2026-10-24 22:58 CST。
  - `(sd-pam)` PID 1722555，start_ticks 529841779，PPID 1722553（即 `systemd --user`）；
  - real / effective / saved / fs UID 都是 1000090，与本账号相同；
  - cmdline 可读，cwd 与 fd 均为 `PermissionError`（EACCES）。
  - Task D v0.46 也把它登记为"已知无关身份"。
- 推断（未在服务器上重新验证）：`(sd-pam)` 是 systemd 为 user manager 派生、并在降权后不再 exec 的进程，因此不可转储。只要 `systemd --user` 在运行，它通常就存在。而 `user_manager_running` 又是必须成立的判据（v4 原判据）。
- 后果：
  - 按第 4 条，这个本账号进程存活、必要信息读不到、又不是本次连接，所以 deploy 在写入前停止，preflight / launch 在判据中停止；
  - 测试已覆盖：7.1 `sd_pam_of_this_account_unreadable_stops`，7.2 变体 `sd_pam_unreadable`。
- 执行方**没有**为它添加例外（补充附言第 5 条）。可供裁定的方向，均未实现：
  - 按 (PID, start_ticks) 绑定一个已知身份（类似 D v0.46）；
  - 按结构认定：PPID 是本账号可读的 `systemd --user`，cmdline 恰为 `(sd-pam)`。
- 同理：阶段 C 时 loginctl 显示本账号有 1,813 个会话（`V4\stage_c\LAUNCH_NOTES.md` §3）。其中仍存活的 `sshd: thsxw@…` 进程也会按第 4 条触发停止。审查方附注已要求阶段 B、C 执行前断开本账号的其他 SSH 登录。

**B2. 三项判据在任何本地夹具上都无法成立（测试局限，不是工具阻点）。**
- `bound_files_present_and_equal`（真实数据文件不在本地）与两项四闸（本机 free 远小于 4 TB）。
- 它们的成立 / 不成立逻辑在 7.2 用真实形状的观测测过。WSL 中它们在真实运行里恰为唯一失败项。
- launch 启动器路径只在 W7 豁免这 3 项后才走到，豁免只在演练外壳中，生产脚本里没有。

**B3. CL81 `test_c2_local.py` 在 v4.1 上不适用**：见 7.4。

---

## 9. 未改动核对（`evidence\untouched_check.json`）

| 目录 | 基准 | 结果 |
|---|---|---|
| `V4\` | CL v0.83 会话开始时的全量 SHA 快照（138 个文件，**其中**含已知新增的 `ERRATUM_SERIAL_RUN_REPORT_v4_r1.md`） | 138 个文件逐字节相同；勘误 = `ad8b49f5b0c039a95a23017fe297125ef48592d8e772530f08dfc24a240c1016`；无 `__pycache__` |
| `V41\` | `STAGE_A_REPORT_v4_1.md` §4 所列 22 个文件 + 报告 d23c8e2f + 提示 + 附言 | 全部相同；没有其他文件（空的 `*.stderr.txt` 除外）；无 `__pycache__` |
| `T5\cl81_c2_resume\` | `CL81_REPORT.md` §2 P2 表 | 全部相同；没有其他文件（空 stderr 除外）；无 `__pycache__` |

关于"138"的说明：提示写"138 个文件加已知新增 ERRATUM"。实际是 138 个文件，勘误是其中之一，不是第 139 个。

其他：
- `T5` 下没有本任务生成的 `__pycache__`：测试一律用 `python -B`，并设 `sys.dont_write_bytecode`。
- 新工作只写 `OUT\` 与 WSL `/var/tmp/cl831_c2`（已删除）。

---

## 10. 未决项（待裁定）

| # | 事项 |
|---|---|
| D-a | 授权行文本（`run_c2_v4_1.py` 中的 `APPROVALS`）：`批准 CL v0.83.1 阶段 B：deploy` / `批准 CL v0.83.1 只读预检：preflight` / `批准 CL v0.83.1 阶段 C：launch`。阶段 B / C 批准时是否用这三行，还是改为其他文本（改动会改编排 SHA） |
| D-b | §8 B1：`(sd-pam)` 以及本账号其他 SSH 会话的处理方式 |
| D-c | 进程扫描的口径。均为执行方的取舍，未扩大豁免：<br>(1) "本账号"按**有效 UID** 判；实际 UID 是本账号而有效 UID 是 root 的 setuid 程序只记录（D v0.40 当时也这样排除 `fusermount3`）<br>(2) "项目进程"指可见内容触及项目根，或 cmdline 含被监视的脚本名。偏保守：例如一个 cwd 在 `P` 下的交互 shell 也会被拦<br>(3) 账本守护进程按 CL82 记录的完整 argv 精确识别；若服务已按其他参数重启，会被判为项目进程而停止 |
| D-d | 控制目录期望状态要求 155 项的 mtime / size / mode 与 CL v0.76.2 阶段 B 预检完全相同（41 项还核 SHA）。B-0 之后有任何对既有控制文件的写入都会使判据失败。这是有意为之的严格口径 |
| D-e | 耗时估计（推断）：`start_problems` 要对 14 个已提交产物做清单哈希，并哈希第 8 批 `0.h5`，约 417 GB。按阶段 C 实测（427.6 s 约 78 GB）推算，每次约 35–40 min。工具运行一次，launch 后驱动自身再运行一次（在 SSH 结束之后、第 2 批之前）。本地超时设为 5 h |
| D-f | `dev_residual_no_process_reference` 要求三次扫描全部干净（不干净时无法排除引用），所以任何进程扫描失败都会连带它失败；隔离判据同理。这是有意的连带关系 |

CL v0.83 阶段 A 的 D1–D10 已由批准附言裁定，本任务按裁定执行（§2）。

---

## 11. 停止点

本报告交付后停止。下列事项各自另批，本任务不含：
- 阶段 B：`deploy`，一次 SSH。执行前须先处理 §8 B1，并断开本账号的其他 SSH 登录；
- 阶段 C：`launch`，加 `poll_c2.py` 只读轮询；
- dev-v1 残留的任何处置。
