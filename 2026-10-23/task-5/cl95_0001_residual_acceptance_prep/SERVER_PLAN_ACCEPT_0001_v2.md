# CL v0.95 第 0001 批残留验收：服务器步骤计划 v2

取代 `SERVER_PLAN_ACCEPT_0001.md`（ab83cfb0…，保留原样）。依据 `APPROVAL_NOTE_CL_v0_95_erratum_plan_rev.md`（2c0ebf8d…）。

**状态：只是计划，且 G3 现在不能提交批准（§1.5）。** 本文件不批准任何服务器操作，不是可运行的脚本。部署、预检、验收和本地登记各自另批。

路径简写：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`CTRL` = `P/runtime/task_CL75_h5_serial`；`CODE` = `P/code/task_CL83_h5_serial_v4_1`；`OUT` = `P/data/h5/train-s02-batch-0001-autobot-full`；`TOKEN` = `675f6a5dba724b13a7c382cb01884083`；`R` = 14,026,940,416 B。行号缩写同 `ERRATUM_CL95_1.md`；`ES` = `expected_set.py`，`CTR` = 契约 `H5_CONTRACT_REVISION_v0_74_APPROVED.md`（b1022060…）。

## 1. 写入预算（先于其他一切）

### 1.1 结论

**有缺口，计划在此停。** 验收路径的写入没有任何已批准额度承担，现有代码也没有控制目录总量的运行中约束。本文件不改驱动、外壳或判据，也不设计替代手段。

### 1.2 各项写入由哪项已批准额度承担

「已批准额度」一列的搜索范围：契约 §4、§5、§8.9；`PROMPT_CL_v0_75_stage_B2_B3.md`（9b20ebb5…）；cl95 两份批准附言；cl7x、cl8x、cl9x 目录下 Markdown 对「写入预算」等词的搜索。未全盘搜索。

| 写入 | 位置（均在 `CTRL/acceptance/TOKEN/` 下，除非另注） | 写入者 | 已批准额度 | 运行中的约束 | 先例第 0008 批观测 |
|---|---|---|---|---|---|
| 目录 | `run-launcher-<ns>/`、`run-<ns>/`；`acceptance/` 已存在 | runner；SD 1485–1487 | **无** | 无 | — |
| 驱动日志 | `run-launcher-<ns>/driver.stdout.log`、`.stderr.log` | 驱动（fd 由 runner 打开） | **无** | **无** | 5,273 B；0 B |
| plan | `run-<ns>/plan_accept_{expect,verify}.json` | 驱动 SD 402 | **无** | **无** | 3,801 B；2,201 B |
| 外壳 stderr | `run-<ns>/shell_accept_{expect,verify}.stderr` | fd 由 DP 96 打开；`systemd-run`、`unshare`、supervisor 写 | **无** | supervisor 在 SV 254 之后写的部分受 RLIMIT_FSIZE；此前的进程不受 | 62 B；62 B |
| EXPECT 外壳 | `run-<ns>/expected_set.json`（ES 347） | worker | **无** | RLIMIT_FSIZE = R | 10,784,923 B |
| VERIFY 外壳 | `run-<ns>/verification.json`（VF 265–268） | worker | **无** | RLIMIT_FSIZE = R | 33,309 B |
| 回执 | `run-<ns>/supervisor_receipt_accept_{expect,verify}.json`（SV 319） | supervisor | **无** | RLIMIT_FSIZE = R | 4,565 B；5,328 B |
| 最终报告 | `run-<ns>/ACCEPT_RESIDUAL_REPORT.json` | 驱动 SD 1574 | **无** | **无**；内容随 `judge_expected` 的差异条目增长 | 10,890 B |
| ACCEPTANCE | `CTRL/acceptance/ACCEPTANCE_TOKEN.json` | 驱动 SD 1596 | **无** | **无** | 2,653 B |
| 失败残留 | 上述任何文件的已写部分；不清理、不覆盖（`write_new` 用 `xb`） | 同上 | **无** | 同上。worker 单文件超限时写入失败，已写部分留在控制目录 | 无失败先例 |
| 配置（G1） | `CTRL/serial_config_c2r_v4_1_accept_0001.json` | 部署工具 | **无** | 无内核约束；部署工具尚未编写，内容固定 109,657 B | 不同文件 |

先例新增合计 10,853,067 B（不含配置），只是观测，不用于预测本批，也不是上界（CTR §5.3(2) 第 59 行、§8.9 第 87 行原文：「其规模 KB–MB 为已观测值，不是上界」）。

**为什么「无」：**
- 契约写明，控制目录（回执、plan、日志）是「真正不在任何预占与计费内」的部分（CTR §5.3(2)、§8.9）。
- `accept_residual` 不预占：账本只有 `StatusOnly`（SD 1453–1460、1481）；四闸与 `reserve` 只在批次函数（SD 847–850、958–961）。这条路径不跑四闸，也不计入 `autobot_h5`。
- 账本的 `actual` 只量产物目录（CTR §5.3(4)），这些写入不进 actual。
- `autobot_h5` 的 cap 与 `fixed_overhead_bytes` 4,294,967,296：已查材料没有写明它们承担控制目录写入，这里不作此解释。
- 4 TB 底线是保留空间，不是写入额度；契约也写明它不保证覆盖超额（CTR §5.3(1)）。
- 旧计划的 256 MiB 只是我提的数字，从未获批。
- 约束方向可参考 10-30 23:14 裁定（`cl89_training_entrypoint\RULINGS_2026-10-30_2314_ledger_direction_review.md` d610008a…）的「日志等附属文件也受写入预算约束」，但它是训练入口的方向裁定，不是本路径的额度。

### 1.3 哪些约束在运行中强制，哪些不是

| 类别 | 机制 | 源码 | 限什么 | 不限什么 |
|---|---|---|---|---|
| **运行中强制** | RLIMIT_FSIZE = R | SV 254，经 `Popen` 传给 worker（SV 261）与检查器（ES 300） | 外壳内进程写的**单个文件** | 文件个数、目录总量；驱动与 runner 写的文件 |
| 运行中强制（位置） | Landlock | SV 253；SD 345–348 | 外壳内进程只能写 `/tmp`、`/dev/shm`、`run-<ns>/`，产物只读 | 字节数；不约束驱动与 runner |
| 运行中强制（内存盘） | tmpfs 2 GiB、shm 64 MiB | SV 240–241 | 私有挂载，随外壳消失 | 不是控制目录的约束 |
| 运行中强制（非字节） | 墙钟 21,600 s；RLIMIT_AS；MemoryMax | SV 266、282–285；SV 255；DP 57 | 时间与内存 | **不是写入约束，不能算作预算保护** |
| **只检查、只统计** | `max_files` 16 | SV 47–51 只查类型；SV 312–313 只计数；DP 257 只在正常路径（SD 905），验收不调用 | 不限制任何写入 | — |
| 只影响记录 | `hash_limit_bytes` | SV 150 | 超限文件的回执不给 SHA | 不限制写入 |
| **只事后** | 写入范围比对、目录总量比对 | 未来 runner | 运行结束才知道 | 不能阻止超额 |
| 不适用 | writer 的 `Quota` | `expected_set.py`、`verify_full_h5.py` 中无此逻辑；CTR §5.3(2) 只对 writer 而言 | — | ACCEPT 外壳没有它 |

按现有代码路径，worker 写两个文件，即 `expected_set.json` 与 `verification.json`，两者的单文件上限之和是 2R = 28,053,880,832 B。这只是算术，不是总量约束：Landlock 域内的文件数不受限，驱动写的文件也不在内。

### 1.4 必须覆盖的分支

预算按**两个外壳都运行**的分支计：正常返回但不通过时会走到（§4.2）。重跑另计：每次新建 `run-<ns>/`，旧残留不清理，且须另批（CTR §4.3）。

### 1.5 缺口与停止

1. **额度缺口：** 上表没有一项已批准额度承担。
2. **约束缺口：** 控制目录总量、驱动写的文件，都没有运行中约束。现有驱动、外壳、验证器都不提供；不改它们就落实不了。
3. **不能代替的：** 「16 个文件」不是限制；「结束后查一下」只是事后验收线。

**因此 G3 现在不能提交批准。** 缺口不推翻本地代码可行性（`ACCEPTANCE_FEASIBILITY_0001.md` §10），但阻塞验收执行批准。

**需要用户裁定的问题（只列题目，本文件不设计方案）：**
- 这类写入由哪项额度承担、数额多少。
- 控制目录总写入的运行中约束由什么落实。候选落点都超出本任务范围（驱动或外壳改动、文件系统层限制、运行期监控并中止）；其中涉及中止的，还要同时改 §4.3「没有 kill」这条规则。

G1 也写控制目录。它字节数固定，但同样没有额度，批准时须明示。G2 不写文件，不受本缺口阻塞。

---

以下各节在缺口裁定后才有执行意义。若裁定改变写入约束，须相应修订。

## 2. 审批门

| 门 | 内容 | 服务器写入 | 状态 |
|---|---|---|---|
| G0 | 确认最终配置候选（含期望树值的登记） | 无 | 未批 |
| G1 | 部署一个新配置文件 | 109,657 B | 未批；须明示额度 |
| G2 | 只读预检，一次 SSH | 无（SSH 会话记录除外） | 未批 |
| G3 | `accept_residual` 一次运行 | §1.2 | **未批，被 §1.5 阻塞** |
| G4 | 本地登记簿追加（仅 PASS） | 无（只写本机） | 未批 |

## 3. G1 与 G2

### 3.1 G1：部署

- **文件：** `CTRL/serial_config_c2r_v4_1_accept_0001.json`（建议名），0444，排他创建。内容为草稿 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2；G0 若改值须重算绑定。
- **写前：** 目标不存在；`serial_config_c2r_v4_1.json` 仍是 0dc9a652…；`CODE` 清单不变；无运行中的驱动或 `h5-*` scope；无 `CTRL/acceptance/TOKEN`。
- **写后：** 全 SHA、大小、mode；`CODE`、`OUT` 清单不变。
- **不写：** 代码目录、裁定文件、账本。

### 3.2 G2：只读预检

一次 SSH，`nvidia-smi` 在前。stdin 运行，命令行不含 `OUT`。不写文件。结论是当次快照，不代替 G3 的现场核验。

**新增项：当前 `0.h5` 的完整 SHA。**
- 读取 `OUT/checker_plan.json`，全 SHA 须为 7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22。
- 计算 `OUT/0.h5`（记载 10,791,865,942 B）的完整 SHA-256，与其中 `batches[0].target_artifact.sha256`（记载 0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486）比较。
- **不一致即停。** 读取失败、中断、读取中文件变化，都算未核，同样停。
- **证据层级：** 绑定值来自 writer 的历史计算（RF 279 → W 60–61），不是已独立验收的内容结论。相等只说明当前文件与 writer 当时算到的字节相同，不说明内容合格。
- **不代替：** ACCEPT_EXPECT 仍按原代码复核（CK 119），驱动仍在 SD 1500、1568 自算。
- **口径已对照：** 第 0008 批的 `target_artifact.sha256` 与驱动实测 `h5_sha256` 都是 1ed3a764…（本地 B-3 证据），说明两者是同一口径；这只是第 0008 批的比较。
- 哈希时会读 10.8 GB，发生在外壳之外（SSH 会话的 cgroup）。时长不预测，SSH 超时在 G2 批准时定。结束后不留 `OUT` 内的 fd 或 cwd。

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
| 剩余空间 | 只登记 `statvfs`；不是额度，不作预算判据（§1） | 只登记 |
| 内存与 OOM 环境 | `meminfo`、swap、PSI、`systemd-oomd`、三级 InvocationID 与 cgroup 计数 | 只登记，不判 |
| GPU 其他进程 | 登记 | 不判 |

B-3 的预检（控制目录只能有配置文件）不能照搬：现在控制目录已有运行记录。

## 4. G3：`accept_residual` 一次运行

### 4.1 启动：A 方案

**采用 A，不采用 B（`launch-accept`），不加扫描豁免。**

理由：`launch-accept` 的父进程命令行可能短暂含 `OUT`，而 SD 1517 只排除驱动自身，存在误拦截竞争。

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

**没有 ACCEPTANCE 记录就是没有通过。** 通过的认定：驱动 rc 0、报告 `result` PASS、`acceptance_written` 事件的 SHA 等于记录文件，三者同时成立。

#### A. 正常返回但不通过（驱动走到第 1572–1577 行：REFUSED，rc 1）

| 情形 | 源码 | 外壳运行 | 产生的文件 |
|---|---|---|---|
| 第一、二层有问题（树、账本、证明、引用、裁定） | 1503–1539、1542 | 都不运行 | 目录 + `ACCEPT_RESIDUAL_REPORT.json` |
| ACCEPT_EXPECT rc 非 0（含被 -9 杀死）或退出证明不通过 | 1549–1551 | 两个都运行 | 两份 plan、两份 stderr；回执与 `expected_set.json` 可能缺；`verification.json` 看 VERIFY；最终报告 |
| 判定不是 PASS | 1549、1560 | 两个都运行 | 同上 |
| EXPECT 回执不 clean | 1562–1563 | 两个都运行 | 同上 |
| VERIFY 不通过（rc、证明、status、版本） | 1564–1565 | 两个都运行 | 同上 |
| 验收前后身份变化 | 1568–1571 | 两个都运行 | 同上 |

这一类有最终报告。**预算按这一类的两外壳分支计。**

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

### 4.3 停止规则

- 只运行一次。没有 kill、signal、`--ruling`，没有重试。
- 驱动退出码非 0、REFUSED、异常、SSH 断开、等待上限到达：都停，只报告。不重连。
- 等待上限由 G3 批准定（先例 18,000 s）。单外壳外层上限 22,200 s，所以上限可能先到而子进程仍在运行，只记 `wait_timeout`。
- 判定为 `PENDING_REVIEW`、`MEMBERSHIP_MISMATCH`、`D_BLOCKED`、`S_NE_H`、`EXPECT_INVALID`、VERIFY 失败：停。产物保持 CLOSED_RESIDUAL，不走 hold（CTR §3.2、§4.3）。不放宽判据。
- 外壳被杀：只登记 rc、回执与读数，不改参数重跑。

### 4.4 写入范围与证据

**不写：** `OUT`、账本、`CODE`、已有配置。

**运行后读取（同一次 SSH，能走到时）：** 新条目 SHA、大小、mode；写入范围比对；目录总量（**事后验收线，不是约束**）；`CODE`、`OUT` 清单比对；RPC `status`；结束时钟。

**证据清单：** stdin SHA、stdout、stderr、`attempt.json`、`SSH_EXIT.json`、`PAYLOAD.json`、预检输出、驱动日志；以及实际存在的下列文件：最终报告、plan、回执、`expected_set.json`、`verification.json`、ACCEPTANCE 记录。缺哪项就登记缺哪项，不补造。

## 5. G4：本地登记簿（不是驱动完成的）

- 位置：`D:\Codex\2026-10-23\task-5\cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl`（当前 56457581…，1 行，只有 0008）。
- 工具：`cl75_driver_v4\local_ledgers.py`（5bbefd80…）`append_acceptance`。
- 条件：§4.2 的通过认定成立，记录已取回且 SHA 相符，并有 G4 批准。

## 6. 与先例 B-3 的对照

| 项 | B-3（第 0008 批） | 本计划（第 0001 批） |
|---|---|---|
| 驱动 | v4 567968a6… | v4.1 4ef75682…；`accept_residual` 函数体相同，入口校验不同 |
| 配置 | 0fb017ff… | 新文件 629c3473…（草稿） |
| 启动 | A 同型，`launch-accept` 未用 | A |
| 控制目录 | 只有配置文件 | 已有运行记录，预检逐项判 |
| `0.h5` 预检 | 只 stat | **完整 SHA，比较绑定值** |
| 写入预算 | 只规定写入位置，未见数额 | **须有额度与运行中约束；现有缺口（§1）** |
| 身份绑定 | `conversion_binding` | `start_tokens`：已审材料中未见实跑记录，按尚未实证的分支处理 |
| §1.1 | `compare=true`，688 / 688 | `compare=false`：只跳过样本逐值对比，全量普查照做（E1）；同样按尚未实证处理 |
| 产物文件 | 12 个 | 8 个 |
| 时长 | 整次入口运行 814 s | 不预测 |

## 7. 本计划不能说明的

- 1,416 个锚点的本地检查只证明绑定输入一致，不证明真实场景内容已核。
- 闭合表 37 行没有「不满足」，不等于 37 项已经通过。当前树、进程引用、账本及 S / H / D、VERIFY 都待服务器步骤。
- `start_tokens` 与 `compare=false` 分支未在已审材料中见到实跑记录；没有全盘搜索，不断言历史上从未执行。
