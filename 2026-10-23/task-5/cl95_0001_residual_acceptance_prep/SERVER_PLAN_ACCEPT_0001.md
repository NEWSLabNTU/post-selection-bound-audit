# CL v0.95 第 0001 批残留验收：服务器步骤计划（供日后分批审批）

**状态：只是计划。** 本文件不批准任何服务器操作，也不是可运行的脚本。配置部署、控制目录写入与预算、验收和本地登记都留给后续审批。远端工具须另行编写、演练并绑定 SHA。

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`CTRL` = `P/runtime/task_CL75_h5_serial`；`CODE` = `P/code/task_CL83_h5_serial_v4_1`；`OUT` = `P/data/h5/train-s02-batch-0001-autobot-full`；`TOKEN` = `675f6a5dba724b13a7c382cb01884083`。

## 1. 审批门

| 门 | 内容 | 服务器写入 | 单独批准 |
|---|---|---|---|
| G0 | 审查本目录，确认最终配置候选（含期望树值的登记方式） | 无 | 是 |
| G1 | 部署配置（一个新文件） | 1 个文件 | 是 |
| G2 | 只读预检（一次 SSH） | 无（SSH 会话记录除外） | 是 |
| G3 | `accept_residual` 一次运行 | §4 | 是 |
| G4 | 本地登记簿追加（仅 PASS） | 无（只写本机） | 是 |

每门通过不自动批准下一门。

## 2. G1：部署

- **文件：** `CTRL/serial_config_c2r_v4_1_accept_0001.json`（建议名），0444，排他创建。
- **内容：** 当前草稿 `SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json`，109,657 B，SHA `629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2`。G0 若改值，须重算并重新绑定。
- **写入预算：** 109,657 B。
- **写前判据：** 目标文件不存在；`serial_config_c2r_v4_1.json` 仍是 0dc9a652…；`CODE` 清单不变；无运行中的驱动或 `h5-*` scope；无 `CTRL/acceptance/TOKEN`。
- **写后判据：** 全 SHA、大小、mode；`CODE`、`OUT` 清单不变。
- **不写：** 代码目录、裁定文件、账本。v4.1 验收路径不读裁定文件，所以不需要部署新裁定记录。

## 3. G2：只读预检

一次 SSH，`nvidia-smi` 在前。stdin 运行，命令行不含 `OUT`。不写文件。

| 项 | 判据 | 不符的处置 |
|---|---|---|
| 身份、时钟、boot | 账号、主机；记录时钟差 | 账号不符即停 |
| `CODE` | 14 文件 + `ruling/`，SHA 等于 INPUT_INVENTORY §E，0444，无 `__pycache__` | 停 |
| `unitraj_root/.../common_utils.py` | f26f3866… | 停 |
| `c_dir/cross_stage_ledger.py` | 81af7620… | 停 |
| 配置文件 | 629c3473…（或 G0 最终值）；用绑定 python 以 `-B -I` 只读跑 `load_config` | 停 |
| `close_receipt` | c8a2e2e0… | 停 |
| 当前 `tree_state` | 用 `C._tree_state` 同一逻辑只读计算，五键都等于回执 residual，`tree_state_sha256` = 25a1e50d… | **停，交用户。不改残留，不改期望值** |
| `OUT` 清单 | 8 个常规文件，无符号链接，无 `supervisor_receipt*`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json` | 停 |
| `checker_plan.json` | 7e71010c… | 停 |
| `identities.json` | 33374d6d… | 停 |
| `0.h5`、`provenance.jsonl` | 只 stat，不哈希（驱动自算） | 大小不符即停 |
| 账本行（RPC `status`） | CLOSED_RESIDUAL；actual 10,810,093,568；task、root 相符 | 停 |
| scene manifest、cbound、A、mapping、ego 排除、批 6 参照 | 配置绑定值 | 停 |
| `CTRL/acceptance` | 无 `TOKEN` 目录，无 `ACCEPTANCE_TOKEN.json`；已有 0008 记录 e85e1ae1… | 停 |
| 进程 | 无驱动、无 `h5-*` scope；无进程引用 `OUT`（命令行、cwd、fd） | 停 |
| 剩余空间 | 大于 §4 预算 | 停 |
| 内存与 OOM 环境 | `meminfo`、swap、PSI、`systemd-oomd` 状态、三级 InvocationID 与 cgroup 计数 | **只登记，不判，不放行也不否决** |
| GPU 其他进程 | 只登记 | 不判 |

预检结论是当次快照，不代替 G3 现场核验。B-3 的预检（「控制目录只能有配置文件、不能有 `acceptance/`」）不能照搬：现在控制目录已有运行记录。预检只判上表各项，不判整个控制目录清单。

## 4. G3：`accept_residual` 一次运行

**命令行（模板，只作审查，不是脚本）：**

```text
<python> -B -I <CODE>/serial_driver.py accept-residual
  <CTRL>/serial_config_c2r_v4_1_accept_0001.json <配置 SHA>
  train-s02-batch-0001 675f6a5dba724b13a7c382cb01884083 <OUT>
  25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0
  cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d
```

不带 `--ruling`。`<python>` = 配置 `python`。

**启动方式（G3 审批时定一种）：**
| | A. 先例 B-3 方式（建议） | B. 驱动自带 `launch-accept` |
|---|---|---|
| 子进程 argv | 同 `detach` | `detach` |
| 日志 | `CTRL/acceptance/TOKEN/run-launcher-<ns>/driver.{stdout,stderr}.log` | `CTRL/driver-accept-residual-train-s02-batch-0001-<ns>.{stdout,stderr}.log` |
| 代价 | 目录与日志由远端工具创建，不是驱动创建 | 日志落控制目录根；父进程命令行短暂含 `OUT` |
| 等待 | 阻塞等待自己的子进程 + 心跳 | 须另开 SSH 查看 |

两者都是 `start_new_session`、stdin `/dev/null`、`close_fds`、cwd = `CTRL`。

**命令行约束：** 同账号任何进程的命令行、cwd、fd 都不能指向 `OUT`，驱动自身除外（第 1517 行按 pid 排除）。G3 期间不开其他会话进入该目录，不用带路径的 `tail`、`timeout` 包装。

**资源参数：** 不改。见 `ACCEPTANCE_FEASIBILITY_0001.md` §6。

**未来写入，列齐（附言第 6 点）：**

| 情形 | 写入 | 写入者 |
|---|---|---|
| A 方式启动 | `acceptance/TOKEN/run-launcher-<ns>/driver.{stdout,stderr}.log` | 远端工具 |
| B 方式启动 | `CTRL/driver-accept-residual-…{stdout,stderr}.log` | `detach` |
| 第 1466–1479 行拒绝（配置、代码、参数） | 驱动不写；只有上面的日志 | — |
| 通过参数检查后，**不论后续结果** | `acceptance/`（已存在则不变）、`acceptance/TOKEN/run-<ns>/`（第 1485–1487 行） | 驱动 |
| 第 1492 行回执 SHA 不符 | 上述空目录，抛异常，**无报告** | 驱动 |
| 第一、二层有问题 | `ACCEPT_RESIDUAL_REPORT.json`（result REFUSED），不进第三层 | 驱动 |
| 进入第三层 | `plan_accept_expect.json`、`shell_accept_expect.stderr`、`supervisor_receipt_accept_expect.json`、`expected_set.json`（worker 写完才有）；**ACCEPT_VERIFY 不论 EXPECT 结果都运行**：`plan_accept_verify.json`、`shell_accept_verify.stderr`、`supervisor_receipt_accept_verify.json`、`verification.json`；`ACCEPT_RESIDUAL_REPORT.json` | 驱动 / 外壳 |
| 全部通过 | 另加 `acceptance/ACCEPTANCE_TOKEN.json`（`xb`，不覆盖）。**只有 PASS 才有** | 驱动 |
| 外壳 | 私有 tmpfs 的 `/tmp`、`/dev/shm`（随外壳消失）；`systemd-run --user --scope` 临时单元 | systemd |
| 本地登记簿 | **不是驱动写的**，见 G4 | 本地 runner |

**不写：** `OUT`（外壳写域不含它，Landlock 只读）、账本（`StatusOnly` 只有 `status`）、`CODE`、已有配置。本路径没有 `reserve`，不占 `autobot_h5` 预算，不改残留计费。

**写入预算（草案，G3 批准时定）：**
- 先例实际：控制目录新增合计 10,853,067 B（其中 `expected_set.json` 10,784,923 B）。不用于预测本批。
- 驱动强制的只有 worker 单文件 `rlimit_fsize` 14,026,940,416 B 和 `max_files` 16。驱动不设总量上限，账本也不计这些写入，所以预算只能由事后检查执行。
- 建议判据：`acceptance/TOKEN/` 总量 ≤ 256 MiB；数字待批。取这个量级是因为单文件超过 `hash_limit_bytes`（268,435,456 B）时，回执的 `product_listing` 不再给该文件 SHA（`supervisor.py` 第 148–151 行）。

**停止规则：**
- 只运行一次。没有 kill、signal 或 `--ruling`。没有重试。
- 驱动退出码非 0、REFUSED、异常、SSH 断开、等待上限到达：都停，只报告。子进程在独立会话继续运行，查看须另批，不重连。
- 等待上限由 G3 审批定（先例 18,000 s）。源码单外壳外层上限 22,200 s，等待上限小于两倍时，可能出现上限先到而子进程仍在运行的情况，只记为 `wait_timeout`。
- 判定为 `PENDING_REVIEW`、`MEMBERSHIP_MISMATCH`、`D_BLOCKED`、`S_NE_H`、`EXPECT_INVALID`、VERIFY 失败：停。产物保持 CLOSED_RESIDUAL，不走 hold（契约 §3.2）。不放宽判据。`--ruling` 另走 §3.4(iv)，成员不一致不可裁定。
- ACCEPT 外壳被杀：只登记 rc、回执与读数，不改参数重跑。

**运行后读取（同一次 SSH）：** 控制目录新条目（SHA、大小、mode，先例 ≤ 32 MB 时打包）；写入范围比对；`CODE`、`OUT` 清单比对；RPC `status`；服务器结束时钟。

**证据清单：** stdin SHA、stdout、stderr、`attempt.json`、`SSH_EXIT.json`、`PAYLOAD.json`、预检输出、`ACCEPT_RESIDUAL_REPORT.json`、两份 plan、两份回执、`expected_set.json`、`verification.json`、驱动日志、（PASS 时）ACCEPTANCE 记录、写入范围结果。

## 5. G4：本地登记簿（单列，不是驱动完成的）

- 位置：`D:\Codex\2026-10-23\task-5\cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl`（当前 SHA 56457581…，1 行，只有 0008）。
- 工具：`cl75_driver_v4\local_ledgers.py` `append_acceptance`（`ab` 追加，查字节前缀，拒绝重复 token）。
- 条件：只有 G3 为 PASS，记录已取回且 SHA 与服务器相符，并有 G4 批准。REFUSED 不追加。
- 契约 §4.2 要求本机与服务器两处都有 ACCEPTANCE 记录，所以 G4 完成前登记不完整。

## 6. 与先例 B-3 的对照

| 项 | B-3（第 0008 批） | 本计划（第 0001 批） |
|---|---|---|
| 驱动 | v4 567968a6… | v4.1 4ef75682…；`accept_residual` 函数体相同，入口校验不同 |
| 配置 | `serial_config_v4.json` 0fb017ff… | 新文件 629c3473…（草稿） |
| 控制目录 | B-3 时只有配置文件 | 已有运行记录，预检改为逐项判 |
| 代码目录 | 15 文件（含 `inputs/`） | 14 文件 + `ruling/`；`inputs/` 仍在 v4 目录 |
| 额外绑定 | — | `common_utils` 在 `unitraj_root` 下 |
| 身份绑定 | `conversion_binding` | `start_tokens` |
| §1.1 | `compare=true`，688/688 | `compare=false`，NOT_APPLICABLE |
| 产物文件 | 12 个 | 8 个，没有 `checker.*`、`gate_report.json`、WRITE 回执 |
| close_held 回执 | `task_CL72_h5_serial/...`，85ae617f… | `task_CL75_h5_serial/...`，c8a2e2e0… |
| 进入验收前的 WRITE 结果 | 见 B-3 / v0.73 | rc -9，原因未定 |
| 运行方式 | 一次 SSH，阻塞等待，无 kill | 建议相同，G3 定 |
| 时长 | 整次入口运行 814 s（各段见可行性文档 §6） | 不预测 |

## 7. 本计划不能覆盖的

- 真实 Landlock 下的 `start_tokens` 与无样本分支、1,416 个场景的真实读取、真实检查器结果：只有运行才知道。
- 不做 WSL 第三层演练的话，上述分支在服务器上是首次真实运行。是否先演练由后续审批决定；B-3 的演练也未覆盖第三层。
