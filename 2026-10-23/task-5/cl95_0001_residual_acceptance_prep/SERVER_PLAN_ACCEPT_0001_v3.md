# CL v0.95 第 0001 批残留验收：服务器步骤计划 v3

取代 `SERVER_PLAN_ACCEPT_0001_v2.md`（f5aca7a6…，保留原样）。依据：`RULINGS_2026-10-31_1047_budget_withdrawn.md`（cafd7bcb0db85ba5fb739bc9570d185993a684511d01c490ea694511919c08c6，本次首次登记）第一节；未改动部分继续遵守 `APPROVAL_NOTE_CL_v0_95_erratum_plan_rev.md`（2c0ebf8d…）、`APPROVAL_NOTE_CL_v0_95.md`（0495dc0f…）与提示（cd82f751…）。

**状态：只是计划。G1、G2、G3 均未批准。** 本文件不批准任何服务器操作，不是可运行的脚本。本次未制作远端工具。

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`CTRL` = `P/runtime/task_CL75_h5_serial`；`CODE` = `P/code/task_CL83_h5_serial_v4_1`；`OUT` = `P/data/h5/train-s02-batch-0001-autobot-full`；`TOKEN` = `675f6a5dba724b13a7c382cb01884083`；`R` = 14,026,940,416 B。行号：`SD` = `serial_driver.py`（4ef75682…）；`DP` = `d_parent.py`；`SV` = `supervisor.py`；`ES` = `expected_set.py`；`VF` = `verify_full_h5.py`；`CK` = `corrected_target_gate.py`；`W` = `run_dynamic_autobot_sample.py`（74afc0e0…）；`RF` = `run_full_autobot_h5.py`；`SB` = `shared_budget.py`（69d650f2…）；`CTR` = 契约 v0.74（b1022060…）。

## 1. 写入的已知限制（须随每次执行申请披露）

控制目录沿用 v0.74 的明确豁免：不在预占和计费内，KB–MB 只是观测值、不是上界（CTR 第 21、59、87 行）。本次**不新增账本额度，不改驱动、外壳或系统设置，不把静态总上界证明列为前置条件**。

**执行申请必须写明：**
1. **控制目录没有运行中聚合硬上限。**
2. **RLIMIT_FSIZE 只覆盖相应外壳内进程，且只限单个文件**（SV 254，经 SV 261、ES 300 传给 worker 与检查器）。驱动和 runner 写的文件不受它约束。
3. **按既定规则检查启动前的空间与已占用／预占（§3.3），不能宣称运行期间始终保有 4 TB。** 检查结果只是启动前快照（CTR §5.3(1)）。
4. **共享盘其他写入不受这次预检约束。**
5. **不增加监控中止、kill 或清理权限。**
6. **B-3 只作执行先例，不作写入上界证明。**

**写入与运行中约束（事实登记，不是额度分配）：**

| 写入 | 位置（均在 `CTRL/acceptance/TOKEN/` 下，除非另注） | 写入者 | 运行中约束 | B-3 观测（不是上界） |
|---|---|---|---|---|
| 目录 | `run-launcher-<ns>/`、`run-<ns>/` | runner；SD 1485–1487 | 无 | — |
| 驱动日志 | `run-launcher-<ns>/driver.stdout.log`、`.stderr.log` | 驱动 | 无 | 5,273 B；0 B |
| plan | `run-<ns>/plan_accept_{expect,verify}.json` | 驱动 SD 402 | 无 | 3,801 B；2,201 B |
| 外壳 stderr | `run-<ns>/shell_accept_{expect,verify}.stderr` | fd 由 DP 96 打开；`systemd-run`、`unshare`、supervisor 写 | 只有 supervisor 在 SV 254 之后的写入受 RLIMIT_FSIZE | 62 B；62 B |
| EXPECT 外壳 | `run-<ns>/expected_set.json`（ES 347） | worker | RLIMIT_FSIZE = R | 10,784,923 B |
| VERIFY 外壳 | `run-<ns>/verification.json`（VF 265–268） | worker | RLIMIT_FSIZE = R | 33,309 B |
| 回执 | `run-<ns>/supervisor_receipt_accept_{expect,verify}.json`（SV 319） | supervisor | RLIMIT_FSIZE = R | 4,565 B；5,328 B |
| 最终报告 | `run-<ns>/ACCEPT_RESIDUAL_REPORT.json` | 驱动 SD 1574 | 无；内容随差异条目增长 | 10,890 B |
| ACCEPTANCE | `CTRL/acceptance/ACCEPTANCE_TOKEN.json` | 驱动 SD 1596 | 无 | 2,653 B |
| 失败残留 | 上述文件的已写部分，不清理、不覆盖（`write_new` 用 `xb`） | 同上 | 同上 | 无失败先例 |
| 配置（G1） | `CTRL/serial_config_c2r_v4_1_accept_0001.json` | 部署工具（尚未编写） | 无内核约束；内容固定 109,657 B | 不同文件 |

**其他约束的性质：**
- Landlock（SV 253）限外壳内进程的写入位置，不限字节，不约束驱动和 runner。
- tmpfs 2 GiB、shm 64 MiB（SV 240–241）是外壳私有挂载，随外壳消失。
- 墙钟、RLIMIT_AS、MemoryMax 限时间和内存，不是写入约束。
- `max_files`（SV 47–51、312–313）不限制写入；`hash_limit_bytes`（SV 150）只影响回执是否给 SHA。

**不作为证明：** B-3 合计 10,853,067 B 只是观测。「文件枚举 × 单文件限制」也不是完整证明：外部 `systemd-run` stderr、驱动日志等尚无已证上界。本计划不写总量数字，运行后只登记实际字节，不作通过判据。

**分支：** 正常返回但不通过时两个外壳都会运行（§4.2），披露的写入范围要包含这一分支。重跑会新建 `run-<ns>/`，旧残留不清理，且须另批（CTR §4.3）。

## 2. 审批门

| 门 | 内容 | 服务器写入 | 状态 | 提出批准前还缺 |
|---|---|---|---|---|
| G0 | 确认最终配置候选（含期望树值的登记） | 无 | 未批 | — |
| G1 | 部署一个新配置文件 | 109,657 B | **未批** | 部署工具、SHA、写前写后判据实现 |
| G2 | 只读预检，一次 SSH | 无（SSH 会话记录除外） | **未批** | **明确的工具、SHA 和读取范围**；不能仅凭「只读」执行 |
| G3 | `accept_residual` 一次运行 | §1 | **未批** | runner 工具、SHA、G2 结果、§1 披露 |
| G4 | 本地登记簿追加（仅通过时） | 无（只写本机） | 未批 | §4.3 通过认定 |

G2 可以单独提出，不必等静态上界任务，也不必等 G1；G1 未完成时，`load_config` 那一项不执行并如实登记。工具须另行编写、演练并绑定 SHA，本计划不含工具。

## 3. G1 与 G2

### 3.1 G1：部署

- **文件：** `CTRL/serial_config_c2r_v4_1_accept_0001.json`（建议名），0444，排他创建。内容为草稿 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2；G0 若改值须重算绑定。
- **写前：** 目标不存在；`serial_config_c2r_v4_1.json` 仍是 0dc9a652…；`CODE` 清单不变；无运行中的驱动或 `h5-*` scope；无 `CTRL/acceptance/TOKEN`。
- **写后：** 全 SHA、大小、mode；`CODE`、`OUT` 清单不变。
- **不写：** 代码目录、裁定文件、账本。

### 3.2 G2：只读预检

一次 SSH，`nvidia-smi` 在前。stdin 运行，命令行不含 `OUT`。不写文件。结论是当次快照，不代替 G3 的现场核验。

**当前 `0.h5` 的完整 SHA：**
- 读取 `OUT/checker_plan.json`，全 SHA 须为 7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22。
- 计算 `OUT/0.h5`（记载 10,791,865,942 B）的完整 SHA-256，与其中 `batches[0].target_artifact.sha256`（记载 0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486）比较。
- **不一致即停。** 读取失败、中断、读取中文件变化，都算未核，同样停。
- **证据层级：** 绑定值来自 writer 的历史计算（RF 279 → W 60–61），不是已独立验收的内容结论。相等只说明当前文件与 writer 当时算到的字节相同。
- **不代替：** ACCEPT_EXPECT 仍按原代码复核（CK 119），驱动仍在 SD 1500、1568 自算。
- 哈希在外壳之外的 SSH 会话 cgroup 中读 10.8 GB。时长不预测，SSH 超时在 G2 批准时定。结束后不留 `OUT` 内的 fd 或 cwd。

| 其他项 | 判据 | 不符的处置 |
|---|---|---|
| 身份、时钟、boot | 账号、主机；记录时钟差 | 账号不符即停 |
| `CODE` | 14 文件 + `ruling/`，SHA 等于 INPUT_INVENTORY §E，0444，无 `__pycache__` | 停 |
| `unitraj_root/.../common_utils.py` | f26f3866… | 停 |
| `c_dir/cross_stage_ledger.py` | 81af7620… | 停 |
| 配置文件（G1 已完成时） | 全 SHA；用绑定 python 以 `-B -I` 只读跑 `load_config` | 停 |
| `close_receipt` | c8a2e2e0… | 停 |
| 当前 `tree_state` | `C._tree_state` 同一逻辑只读计算，五键等于回执 residual，`tree_state_sha256` = 25a1e50d…；在 `0.h5` 哈希前后各算一次，须相同 | **停，交用户。不改残留，不改期望值** |
| `OUT` 清单 | 8 个常规文件，无符号链接，无 `supervisor_receipt*`、`checker.*`、`gate_report.json`、`expected_set.json`、`verification.json` | 停 |
| `identities.json` | 33374d6d… | 停 |
| `provenance.jsonl` | 只 stat（`checker_plan.json` 没有它的绑定值），大小等于记载 | 停 |
| 账本行（RPC `status`） | CLOSED_RESIDUAL；actual 10,810,093,568；task、root 相符 | 停 |
| manifest、cbound、A、mapping、ego 排除、批 6 参照 | 配置绑定值 | 停 |
| `CTRL/acceptance` | 无 `TOKEN` 目录，无 `ACCEPTANCE_TOKEN.json`；已有 0008 记录 e85e1ae1… | 停 |
| 进程 | 无驱动、无 `h5-*` scope；无进程引用 `OUT` | 停 |
| 空间与已占用／预占 | §3.3 | 不通过即停 |
| 内存与 OOM 环境 | `meminfo`、swap、PSI、`systemd-oomd`、三级 InvocationID 与 cgroup 计数 | 只登记，不判 |
| GPU 其他进程 | 登记 | 不判 |

B-3 的预检（控制目录只能有配置文件）不能照搬：现在控制目录已有运行记录。

### 3.3 启动前空间与已占用／预占（既定规则）

用绑定的 `SB.evaluate`（SB 12–40）和既定输入只读计算，G2 算一次，G3 启动前重读重算。`accept_residual` 本身不跑四闸（SD 1463–1598），所以这一步由 runner 做，不改驱动。

| 输入 | 取值 | 来源 |
|---|---|---|
| `free` | `statvfs(project_root)` 的 `f_bavail × f_frsize` | SD 1312–1314；CTR §5.3(1) |
| `unwritten` | `status.inflight_unwritten_bytes` + 外部在途 | SD 1309 |
| 外部在途 | `max(配置 external_inflight_bytes, 隔离账本当次实测)` | CL88.1 工具口径（`remote_c2r_v4_1.py` 第 1003–1016 行）；配置值 42,422,243,329 |
| 已占用、预占、fixed、cap | `status.stages` 与 ACTIVE / HELD 预占 | SD 841–844 |
| 下限 | 4,000,000,000,000（`status.reserve_free_bytes` 须等于 SB 2 的 FLOOR） | SB 13–14 |
| `next`、`future` | 都是 0，因为本路径不预占（SD 1453–1460） | **本计划的取值，批准时确认** |

判定：`passed` 须为 true，四闸都看。不通过就不启动，只报告，不调整输入。

**这不说明：** 运行期间始终保有 4 TB；验收写入已被预占；共享盘其他写入受到约束。历史读数（如 CL88.1 的 free 7,443,720,273,920）已过时，不沿用。

## 4. G3：`accept_residual` 一次运行

### 4.1 启动：A 方案

**采用 A，不采用 B（`launch-accept`），不加扫描豁免。** 理由：`launch-accept` 的父进程命令行可能短暂含 `OUT`，而 SD 1517 只排除驱动自身，存在误拦截竞争。

**启动前（同一次 SSH）重读：** §3.3、账本行、进程引用、`CTRL/acceptance` 下无 `TOKEN` 目录和记录。任一不符就不启动。G2 结论不沿用。

**子进程 argv（模板，只作审查，不是脚本）：**

```text
<python> -B -I <CODE>/serial_driver.py accept-residual
  <CTRL>/serial_config_c2r_v4_1_accept_0001.json <配置 SHA>
  train-s02-batch-0001 675f6a5dba724b13a7c382cb01884083 <OUT>
  25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0
  cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d
```

不带 `--ruling`。`start_new_session`，stdin `/dev/null`，`close_fds`，cwd = `CTRL`，stdout / stderr 写 `acceptance/TOKEN/run-launcher-<ns>/driver.*.log`。

**约束：**
- runner 的 argv、cwd、fd 都不引用 `OUT`。参数经 stdin 载荷传入，SSH 远端命令不含产物路径。
- 子进程运行期间，runner 不持有 `OUT` 内的 fd 或 cwd。
- 同账号其他进程同样不得引用 `OUT`。不开其他会话进入该目录，不用带路径的 `tail`、`timeout` 包装。
- 若仍被第 1526–1527 行拦截，按拒绝处理，不加豁免、不改扫描。

**资源参数：** 不改，见 `ACCEPTANCE_FEASIBILITY_0001.md` §6。外壳参数与 WRITE 相同；WRITE 的 -9 原因未定，这一风险照实保留，不给概率。

### 4.2 失败路径

#### A. 正常返回但不通过（驱动走到第 1572–1577 行：REFUSED，rc 1）

| 情形 | 源码 | 外壳运行 | 产生的文件 |
|---|---|---|---|
| 第一、二层有问题（树、账本、证明、引用、裁定） | 1503–1539、1542 | 都不运行 | 目录 + `ACCEPT_RESIDUAL_REPORT.json` |
| ACCEPT_EXPECT rc 非 0（含被 -9 杀死）或退出证明不通过 | 1549–1551 | 两个都运行 | 两份 plan、两份 stderr；回执与 `expected_set.json` 可能缺；`verification.json` 看 VERIFY；最终报告 |
| 判定不是 PASS | 1549、1560 | 两个都运行 | 同上 |
| EXPECT 回执不 clean | 1562–1563 | 两个都运行 | 同上 |
| VERIFY 不通过（rc、证明、status、版本） | 1564–1565 | 两个都运行 | 同上 |
| 验收前后身份变化 | 1568–1571 | 两个都运行 | 同上 |

#### B. 抛异常或中断（不承诺产生 VERIFY 或最终报告）

`accept_residual` 没有 `try`。异常时 Python 把 traceback 写入 `driver.stderr.log`，退出码非 0，已写的文件留在原处。

| 位置 | 例子 | 之后不会有 |
|---|---|---|
| SD 1466–1479 | 配置、代码、参数拒绝（`SystemExit`） | 驱动不写文件；只有 runner 建的日志 |
| SD 1492 | 回执 SHA 不符 | 空 `run-<ns>/` 之外什么都没有 |
| SD 1500、1502、1514、1517 | 树拒绝、账本不可达、扫描出错 | 外壳、最终报告 |
| SD 1547–1549 | 见 `ERRATUM_CL95_1.md` E3 | **VERIFY、最终报告** |
| SD 1552–1553 | VERIFY 启动或退出证明抛错 | 最终报告 |
| SD 1556、1562 | `receipt_clean` 解析回执抛错 | 最终报告 |
| SD 1568 | 验收后身份计算抛错 | 最终报告 |
| SD 1574 | 报告写入失败 | 最终报告 |
| SD 1578–1596 | **报告已写 PASS，但记录尚未写出**（键缺失、记录已存在） | ACCEPTANCE。这种情况**不算通过** |

**中断：**
- 驱动被信号杀死或机器重启：没有收尾代码。若外壳在运行，supervisor 在下一次心跳发现管道关闭（SV 66–71、284），会杀 worker 并写回执（SV 319）；重启则没有。
- SSH 断开或 runner 退出：驱动在独立会话继续运行，日志写文件。结果只能另批读取。
- 中断后状态未知，不能假定外壳已退出，也不能假定产物身份未变。重跑前先做另批的只读核查。

产物目录在外壳中只读（Landlock），驱动代码也不写它；但异常路径不产生 `identity_after`，「验收后未变」须由后续只读核查得出。

### 4.3 通过的认定

**通过 = 驱动 rc 0 + 报告 PASS + 实际 ACCEPTANCE 记录内容与绑定相符，三者同时成立。** 只核「有一个文件及其 SHA」不够；`acceptance_written` 事件与文件 SHA 相等只是其中一项。

先取回记录全文，再逐字段核（字段来自 SD 1580–1594）：

| 字段 | 须等于 |
|---|---|
| `schema` / `result` | `cl75-acceptance-v1` / `PASS` |
| `token` / `batch_id` / `output_root` | `TOKEN` / `train-s02-batch-0001` / `OUT` |
| `task_id` | 配置 `sequence[0001].task_id`：`cl63-train-s02-batch-0001-autobot-full` |
| `close_held`、`artifact_id` | 回执 c8a2e2e0… 的 `close_held.result` 全等；`artifact_id` 同其值 |
| `tree_state_sha256` | 候选期望值 25a1e50d…（或 G0 最终值）；且等于报告 `identity_after` 的树值 |
| `h5_sha256`、`provenance_sha256` | 报告 `layers.a_files.identity_before` 与 `identity_after`；`h5_sha256` 还须等于 `checker_plan.json` 绑定值 |
| `expected_set_sha256` | 取回的 `expected_set.json` 实算 SHA |
| `verification_report_sha256` / `verification_version` | 取回的 `verification.json` 实算 SHA / `v2.2` |
| `report_sha256` | 取回的 `ACCEPT_RESIDUAL_REPORT.json` 实算 SHA；报告 `result` PASS、`problems` 空 |
| `counts` | 报告判定的 S、A、类别计数；`membership_mismatch` 0、`numeric_out_of_rule` 0 |
| `ruling_id` / `numeric_released_by_ruling` | null / 0（本计划不带 `--ruling`） |
| `rule_version` / `approved_contract_sha256` | `cl74-v0.74-rev1200-b1022060` / b1022060… |
| `driver_version` / `config_sha256` | `cl75-serial-v4.1` / 已部署配置 SHA |
| `ledger_row_at_acceptance` | token、CLOSED_RESIDUAL、actual 10,810,093,568、task、root 相符 |

任一不符：**不算通过**，停，不进 G4，不删除、不修改任何文件。

### 4.4 停止规则

- 只运行一次。没有监控中止、kill、signal、清理、`--ruling`，没有重试。
- 驱动退出码非 0、REFUSED、异常、SSH 断开、等待上限到达：都停，只报告。不重连。
- 等待上限由 G3 批准定（先例 18,000 s）。单外壳外层上限 22,200 s，所以上限可能先到而子进程仍在运行，只记 `wait_timeout`。
- 判定为 `PENDING_REVIEW`、`MEMBERSHIP_MISMATCH`、`D_BLOCKED`、`S_NE_H`、`EXPECT_INVALID`、VERIFY 失败：停。产物保持 CLOSED_RESIDUAL，不走 hold（CTR §3.2、§4.3）。不放宽判据。
- 外壳被杀：只登记 rc、回执与读数，不改参数重跑。

### 4.5 写入范围与证据

**不写：** `OUT`、账本、`CODE`、已有配置。

**运行后读取（同一次 SSH，能走到时）：** 新条目 SHA、大小、mode；写入范围比对；实际字节合计（只登记，不作判据）；`CODE`、`OUT` 清单比对；RPC `status`；结束时钟。

**证据清单：** stdin SHA、stdout、stderr、`attempt.json`、`SSH_EXIT.json`、`PAYLOAD.json`、预检输出、§3.3 输入与结果、驱动日志；以及实际存在的下列文件：最终报告、plan、回执、`expected_set.json`、`verification.json`、ACCEPTANCE 记录。缺哪项就登记缺哪项，不补造。

## 5. G4：本地登记簿（不是驱动完成的）

- 位置：`D:\Codex\2026-10-23\task-5\cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl`（当前 56457581…，1 行，只有 0008）。
- 工具：`cl75_driver_v4\local_ledgers.py`（5bbefd80…）`append_acceptance`。
- 条件：§4.3 通过认定成立，记录已取回，并有 G4 批准。

## 6. 与先例 B-3 的对照（只作执行先例，不作写入上界证明）

| 项 | B-3（第 0008 批） | 本计划（第 0001 批） |
|---|---|---|
| 驱动 | v4 567968a6… | v4.1 4ef75682…；`accept_residual` 函数体相同，入口校验不同 |
| 配置 | 0fb017ff… | 新文件 629c3473…（草稿） |
| 启动 | A 同型，`launch-accept` 未用 | A |
| 控制目录 | 只有配置文件 | 已有运行记录，预检逐项判 |
| `0.h5` 预检 | 只 stat | 完整 SHA，比较绑定值 |
| 启动前空间 | 未列 | §3.3 既定规则 |
| 身份绑定 | `conversion_binding` | `start_tokens`：已审材料中未见实跑记录，按尚未实证的分支处理 |
| §1.1 | `compare=true`，688 / 688 | `compare=false`：只跳过样本逐值对比，全量普查照做；同样按尚未实证处理 |
| 产物文件 | 12 个 | 8 个 |
| 时长 | 整次入口运行 814 s | 不预测 |

## 7. 本计划不能说明的

- 1,416 个锚点的本地检查只证明绑定输入一致，不证明真实场景内容已核。
- 闭合表 37 行没有「不满足」，不等于 37 项已经通过。当前树、进程引用、账本及 S / H / D、VERIFY 都待服务器步骤。
- `start_tokens` 与 `compare=false` 分支未在已审材料中见到实跑记录；没有全盘搜索，不断言历史上从未执行。
- 本地代码可行性的结论仍是「原样路径可行（待服务器步骤）」，不等于产物已合格。

## 附：v2 → v3 变更表

| v2 位置 | v2 内容 | v3 位置 | v3 内容 | 依据 |
|---|---|---|---|---|
| §1.1、§1.5 | 「有缺口，计划在此停」；G3 不能提交批准 | §1、§2 | **删除。** 改为须披露的已知限制；G3 未批，但不再因额度被阻塞 | 10:47 裁定 |
| §1.2 表 | 「已批准额度」列全为「无」及「为什么无」 | §1 表 | 删除该列与论证；只留写入者、运行中约束与观测 | 10:47 裁定；CTR 第 21、59、87 行 |
| §1.3 | 约束分类表 | §1 | 压缩保留：RLIMIT_FSIZE 只覆盖外壳内进程且逐文件；其他约束的性质 | 10:47 裁定 |
| §1.3 | 2R 算术 | §1 | 删除数字；写明「文件枚举 × 单文件限制」不是完整证明 | 10:47 裁定 |
| §1.5 | 待裁定题目（额度、运行中约束） | — | 删除，已裁 | 10:47 裁定 |
| — | 无 | §1 | 新增六项披露，含不宣称始终保有 4 TB、共享盘其他写入、不增加监控中止 / kill / 清理权限、B-3 只作先例 | 10:47 裁定 |
| §3.2「剩余空间：只登记，不作判据」 | 只登记 `statvfs` | §3.2、§3.3 | 改为按既定规则检查启动前空间与已占用／预占，不通过即停 | 10:47 裁定「按既定规则检查」 |
| — | 无 | §3.3 | `next`、`future` 取 0：**本计划的取值，批准时确认** | 执行方判断，SD 1453–1460 |
| §4.1 | 无启动前重读 | §4.1 | 新增启动前重读（§3.3、账本行、引用、无 `TOKEN`） | 「启动前」的落实 |
| §2 | G1 须明示额度；G3 被阻塞 | §2 | 取消额度条件；新增「提出批准前还缺」列 | 10:47 裁定 |
| §1.5 | G2 不受阻塞 | §2 | G2 可单独提出，但须有明确工具、SHA 和读取范围 | 10:47 裁定 |
| §4.2 开头 | 通过 = rc 0 + PASS + 事件 SHA 等于文件 | §4.3 | 改为三者中的第三项是**实际记录内容与绑定相符**，新增逐字段表 | 10:47 裁定；用户本次指示 |
| §4.4「目录总量（事后验收线）」 | 事后线 | §4.5 | 只登记实际字节，不作判据 | 10:47 裁定 |
| §6 | 写入预算对照行 | §6 | 删除；表头注明 B-3 只作执行先例；新增启动前空间行 | 10:47 裁定 |
| §4.3 | 停止规则 | §4.4 | 增列「无监控中止、清理」，其余不变 | 10:47 裁定 |
| §3.1、§4.1 其余、§4.2 失败路径、§5、§7 | — | 同内容 | 不变（节号按上表调整，§5 条件改指 §4.3） | — |

**旧表述的状态：** `REPORT_SUPPLEMENT_1.md` §0–§1 的「新增阻塞」、`ERRATUM_CL95_1.md` E5 和 E7 中关于预算阻塞的部分，已被 10:47 裁定撤回。这些文件保留原样，凡冲突以本文件为准。E5 中「`max_files` 不强制」「RLIMIT_FSIZE 不限总量」这些事实更正仍然成立。
