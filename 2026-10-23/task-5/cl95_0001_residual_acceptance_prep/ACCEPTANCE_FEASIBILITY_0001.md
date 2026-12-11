# CL v0.95 第 0001 批残留验收：条件逐条闭合表

对象：`train-s02-batch-0001`，token `675f6a5dba724b13a7c382cb01884083`，账本 CLOSED_RESIDUAL（10-31 09:27 读数）。
行号指 v4.1 驱动 `cl83_driver_v4_1\serial_driver.py`（4ef75682…）。`ES` = `expected_set.py`，`VF` = `verify_full_h5.py`，`VR` = `v4_rules.py`，`DP` = `d_parent.py`，`CK` = `corrected_target_gate.py`。

**本表结论只表示本地审查未发现结构性阻点，待服务器条件与验收结果，不等于产物已合格。** 本任务未连接服务器，未调用验收。

状态词：已满足（历史记录已满足，下次运行仍会现场再判）· 可由新配置满足 · 须服务器读取 · 须运行验收才能得出 · 不满足 · 验收不要求。

## 1. 24 行闭合表（底表：CL90 报告 §5）

| # | 条件 | 源码行 | 要求的值或判据 | 本批现有证据与来源 | 状态 | 触发 §0 停止？ |
|---|---|---|---|---|---|---|
| 1 | WRITE 综合退出证明 `ok` | 正常路径 864–867；`accept_residual` 不读 | 验收不要求 | 已产生，false（CL90 §3.1；`attempts`=2 是检查次数，不是 WRITE 跑了两次）。夹具 R10、R11 | 验收不要求 | 否 |
| 2 | WRITE 回执存在且 plan 相符 | 432–433（`make_proof`，只作用于本次运行的外壳） | 验收不要求 | 回执确认不存在（CL90 §4） | 验收不要求 | 否 |
| 3 | `memory.swap.peak == "0"`（WRITE） | 434，同上 | 验收不要求 | 同上 | 验收不要求 | 否 |
| 4 | rc 0 或 `train_write_accept` | 869–874 | 验收不要求 | rc -9；无 `write_accept` 步 | 验收不要求 | 否 |
| 5 | EXPECT 退出证明且 rc 0 | 1547–1551（ACCEPT_EXPECT 代替） | rc 0 且 `ep['ok']`，否则判 EXPECT_INVALID | 未启动 | 须运行验收才能得出 | 否 |
| 6 | `judge_expected` PASS | 1549、1560；662–788 | `verification_status == 'PASS'` | `expected_set.json` 确认不存在 | 须运行验收才能得出 | 否 |
| 7 | VERIFY 退出证明且 rc 0 | 1552–1553、1564 | rc 0 且 `vp['ok']` | 未启动 | 须运行验收才能得出 | 否 |
| 8 | 文件数、非常规、单文件上限 | 正常路径 `product_acceptance` | 验收不要求（`accept_residual` 不调用） | 8 个常规文件（CL90 §4） | 验收不要求 | 否 |
| 9 | WRITE / VERIFY 回执无 OOM、无 swap | 正常路径 | 验收不要求原 WRITE 回执；ACCEPT_VERIFY 见 #7（`swap_peak_zero` 在 `vp` 内） | WRITE 回执不存在 | 验收不要求（原 WRITE） | 否 |
| 10 | `verification_status` 与 VERIFY | 1564 | `v.status == 'PASS'`、`v.version == 'v2.2'`、rc 0、`vp.ok` | `verification.json` 确认不存在 | 须运行验收才能得出 | 否 |
| 11 | `write_pair` | 491–492 | 验收不要求 | `gate_report.json` 确认不存在 | 验收不要求 | 否 |
| 12 | EXPECT 回执 clean | 1556、1562–1563；325–333 | `receipt_clean`：oom 0、oom_kill 0、swap 全 0。**更正 CL90 表述：** 验收路径不单独判回执 `status == WORKER_EXIT_0`（那是第 498 行正常路径），靠 rc 0 与 `receipt_clean` | 不存在 | 须运行验收才能得出 | 否 |
| 13 | 两次快照、commit | 911–925 | 验收不要求；验收不提交，无账本写接口（`StatusOnly`，1453–1460、1481） | 未到该步 | 验收不要求 | 否 |
| 14 | `acceptance` 含该批且字段相符 | 1474–1479 | §2 五字段；第 1476–1478 行 | 现配置只有 0008。草稿补 0001 后，夹具 A1 不拒绝，A2 确认原配置拒绝 | 可由新配置满足（配置未部署、未批准） | 否 |
| 15 | `close_receipt` SHA | 1492；124–128 | 服务器文件全 SHA = 登记值 | 路径：CL90 第 23 行；SHA c8a2e2e0…：CL90 第 24 行内存解码，夹具 R1 | 可由新配置满足；服务器文件现状须服务器读取 | 否 |
| 16 | 产物目录存在且非符号链接 | 1496–1497 | `is_dir` 且非链接 | CL90 第 33 行：dir，非符号链接（10-31 09:27） | 已满足（历史读数），须服务器读取 | 否 |
| 17 | close 字段相符；residual = 期望 = 当前树 | 1503–1510 | token、CLOSED_RESIDUAL、`files_modified_or_deleted` false；五键全等 | 记录部分：真实回执过第 1503–1508 行，夹具 R3、R5。**当前 `tree_state` 未计算，本任务也不算** | 记录已满足；当前树须服务器读取（`accept_residual` 第 1500 行自算） | 否 |
| 18 | 账本状态与 actual、task、root | 1518–1523 | CLOSED_RESIDUAL；actual = 10,810,093,568；task 与 root 相符 | CL90 第 48 行历史行过第 1518–1523 行，夹具 R8 | 已满足（历史读数），须服务器读取（第 1514 行现场 `status`） | 否 |
| 19 | `worker_exit_proof.mode` | 1524–1525 | 等于 `PID_START_IDENTITY_EXITED` | 真实回执值相等，夹具 R8、R9。**这是 close_held 的证明；WRITE 综合退出证明 false 是另一份，不补，验收也不读** | 已满足 | 否 |
| 20 | 无进程引用产物目录 | 1517、1526–1527 | `C._processes_referencing` 为空（命令行、cwd、fd） | 00:01:29 历史读数 []；当前未取 | 须服务器读取（`accept_residual` 现场自算；预读只用于提前发现） | 否 |
| 21 | 裁定文件（可选） | 1530–1539 | 仅在给 `--ruling` 时校验；第 1469–1471 行 | 不需要新裁定记录即可进入；`--ruling` 只释放 §3.4(iv) 精确匹配的数值差异 | 本次不用；若结果 PENDING_REVIEW，须另裁 | 否 |
| 22 | ACCEPT_EXPECT 读 `checker_plan.json` | ES 171–172、287–288 | `batches[0]` 含 `identities`、`target_artifact` | CL90 第 34 行全文，两键都有；SHA 7e71010c… | 已满足（历史读数），须服务器读取 | 否 |
| 23 | ACCEPT_VERIFY 读 `file_list.pkl`、`provenance.jsonl` | VF 199–200 | 存在且可解析、与 H5 相符 | 只 stat，内容未读 | 存在已核；内容须运行验收才能得出 | 否 |
| 24 | 验收前后产物身份不变 | 1568–1571 | `after == ident` 且树 = 期望 | 未到该步 | 须运行验收才能得出（`accept_residual` 自算） | 否 |

**没有状态为「不满足」的行。**

## 2. #14、#15 配置条目各字段的取值来源

| 字段 | 候选值 | 来源与证据层级 |
|---|---|---|
| `batch_id` | `train-s02-batch-0001` | 配置 `sequence`；回执 `batch_id`（夹具 R2） |
| `token` | `675f6a5dba724b13a7c382cb01884083` | 回执 `close_held.result.token`；CL90 第 48 行账本行 |
| `output_root` | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full` | 配置 `sequence[0001].output_root`；账本行 |
| `close_receipt.path` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json` | CL90 stdout 第 23 行 `path` |
| `close_receipt.sha256` | `c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1` | CL90 第 24 行 base64 解码实算（10-31 09:27 取得的字节；本次再次内存解码相等，未落盘） |
| `expected_tree_state_sha256` | `25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0` | 见下 |

**`25a1e50d…` 的证据层级（附言第 2 点）：**
- 已核为 SHA 绑定历史 close_held 回执（c8a2e2e0…）中记录的树值，在此作为**草稿候选**。
- 不是当前树实测值，也不是已批准的生产期望值。
- 为什么结构上可以作期望值：第 1507 行要求回执值等于期望值，第 1509 行要求当前树等于回执值，所以驱动要求的值只能是这个；若当前树已变，第 1510 行拒绝。
- 由谁登记：最终配置由用户在后续审批中登记。当前树核对、最终配置登记与验收执行都待后续批准，本任务不宣布已核。

**`scene_manifest.sha256`（第 1478 行）：** `cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d`，来自 `sequence[0001].scene_manifest`，现配置已有，不需要新增；路径 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json`（v4 目录，v4.1 仍读此处）。本机副本同 SHA。

## 3. #17、#20、#24：只能在服务器现场得出的值

| 值 | 谁计算 | 是否需要预读 |
|---|---|---|
| 当前 `tree_state`（验收前） | `accept_residual` 第 1500 行 → `product_identity` → `C._tree_state` | 驱动自算。计划的只读预检预读一次，只为提前发现不符，不代替驱动的判断 |
| 进程引用（验收前） | 第 1517 行 | 同上 |
| 进程引用（每个外壳后） | `make_proof` 第 431 行 → `D.exit_proof` | 驱动自算 |
| 当前 `0.h5` / `provenance.jsonl` SHA | 第 1500、1568 行 | 驱动自算，预检不必重复 |
| 验收后树与 SHA（#24） | 第 1568–1571 行 | 只能运行后得出 |
| 账本行 | 第 1514 行 | 驱动自算，预检预读一次 |

`_tree_state` 的快照含相对路径、类型、大小、占用、`mtime_ns`（`cross_stage_ledger.py` 第 84–110 行），不含文件内容。内容由 `provenance`/`0.h5` SHA 的前后比较和检查器对 `0.h5` 的绑定值（`target_artifact.sha256` 0f6540fe…，CK 第 119 行）分别覆盖；该绑定值尚未与现存 `0.h5` 比对过。

## 4. 24 行之外还要成立的条件

CL90 表未单列，按附言第 3 点与源码补：

| # | 条件 | 源码行 | 本批现有证据 | 状态 |
|---|---|---|---|---|
| 25 | 11 个 `code_files` SHA | `check_code` 270–273 | 本机副本全部等于清单与配置（INPUT_INVENTORY §E）；CL88.1 预检 `code_dir_v4_1_exact` 10-30 历史实测 | 须服务器读取（驱动现场核） |
| 26 | `common_utils.py` 在 `unitraj_root` 下 | 271–273 | f26f3866…；CL88.1 预检 #47 历史实测 | 须服务器读取 |
| 27 | `cross_stage_ledger.py` 在 `c_dir` 下 | 274–275 | 81af7620…；CL88.1 预检第 8 项历史实测 | 须服务器读取 |
| 28 | 驱动从绑定目录运行 | 268–269 | 代码目录由 CL83.3 部署（退出码 5：14 文件已写入，失败项是配置的相对路径，不是代码） | 须服务器读取 |
| 29 | 配置 SHA、schema、未绑定项、合同与规则版本 | `load_config` 154–174 | 夹具 L1–L5；本地路径下草稿通过 | 本地已核；部署文件须服务器读取 |
| 30 | `start_tokens` 绑定 schema 与批次 | ES 166–170 | cbound SHA 9bdb210e…，schema、batch_id 相符（夹具 I1） | 本地副本已核；服务器文件须读取 |
| 31 | 身份字段一致（否则类 II，`D_BLOCKED`） | ES 250–256；VR 176–182 | manifest、cbound、A 三者键相等；1,416 锚点 `start_token`、时间戳 SHA、锚点 token 不符数都是 0（夹具 I3、I5–I7）。场景内容未读 | 输入层已核；场景 `metadata.scenario_id` 与 A 轨迹须运行得出 |
| 32 | 场景路径 | ES 189–194 | 路径文本推导与 manifest 全等（夹具 I8）；realpath 与场景 SHA 未验 | 须运行验收才能得出 |
| 33 | `identities.json` 与 manifest 键集相等 | CK 35–56 | 文件 SHA 只见记载，文件未读 | 须运行验收才能得出 |
| 34 | §1.1 无样本分支 | 446–448；VF 227–229 | `compare` False（夹具 P1），逻辑夹具 V1、V2 | 真实结果须运行得出 |
| 35 | 批 6 签名参照 H5 | VF 203–207 | 98aca37d…、0efa6ca1…；CL88.1 预检第 42、43 项历史实测 | 须服务器读取 |
| 36 | 账本端点可用 | 1481、1514 | 10-31 09:27 可用 | 须服务器读取 |
| 37 | S、H、D 判定 | 662–788 | 本批 A = 15,772。A ego 排除行 298 条，全部只因 moving distance（夹具 I9，只登记，不预测 D） | 须运行验收才能得出 |

## 5. 配置与部署要求（§2.2）

- **`load_config`（154–194）：** 只认调用方给的路径和 SHA，再查 schema、未绑定项、`sequence`、`code_sha256` 键集、合同与规则版本、`check_resume_config`。不限定文件名和目录。
- **`check_resume_config` 第 245–246 行：** 只拒绝把 dev-v1 例外批列入 `acceptance`；0001 不受影响。
- **0008 为何保留（附言第 1 点）：** 已按用户指示保留，仅新增 0001；源码也不要求删除。第 1474 行 `next(...)` 按 `batch_id` 取第一条。`load_config` 不查 `acceptance` 重复（夹具 A9），所以唯一性由差分核：`acceptance_batch_ids_unique` true。
- **部署方式：** 只需要新增一个配置文件，新文件名，不覆盖 `serial_config_c2r_v4_1.json`。代码目录不动。建议名见服务器计划。
- **新异常或裁定记录：** `accept_residual` 路径不需要。第 1530–1539 行的 `--ruling` 可选；`start_problems` 与 dev-v1 例外记录只在 `run` 路径读（第 1435 行），第 1463–1598 行不调用。
- **`status` 与 `revision` 未改：** 附言要求其他键值不变，所以草稿的 `status` 仍是 `DRAFT_NOT_FROZEN`，`revision` 文本不提 0001 验收。草稿身份只靠 SHA 与本目录文档，不靠配置内文字。第 1463–1598 行与 `load_config` 不读这两个键。
- **这份配置不用于 `run`：** 它的 `execution_list` 仍含已有产物的批次；该配置只供 `accept-residual` 使用。

## 6. 外壳资源参数（只登记，不改）

ACCEPT_EXPECT、ACCEPT_VERIFY 与 WRITE 走同一 `make_launcher` / `D.shell_command`（第 416 行；`DP` 55–60），参数相同，只有 `rlimit_fsize` 随批变化。

| 项 | 本批（源码 + 配置，夹具 P3、P7） | 第 0008 批实际计划 |
|---|---|---|
| `MemoryMax` | 12,884,901,888 | 12,884,901,888 |
| `MemorySwapMax` / `TasksMax` / `CPUQuota` | 0 / 64 / 100% | 同左 |
| `rlimit_fsize_bytes` | 14,026,940,416 | 29,266,132,992 |
| `rlimit_as_bytes` | 17,179,869,184 | 17,179,869,184 |
| tmpfs / shm | 2,147,483,648 / 67,108,864 | 同左 |
| 墙钟上限 / 外层 | 21,600 s / 22,200 s（第 418 行 +600） | 同左 |
| `checker_timeout_seconds` | 7,200 | 配置同值 |
| `max_files` / `hash_limit_bytes` | 16 / 268,435,456 | 同左 |

**第 0008 批实际读数（B-3 报告 §1 时间线、§8；不用于预测本批）：**

| 段 | 服务器时刻 | 时长 |
|---|---|---|
| 启动 → ACCEPT_EXPECT 开始（含首次身份哈希） | 14:10:59.930 → 14:11:29.994 | 30.06 s |
| ACCEPT_EXPECT 外壳 | 14:11:29.994 → 14:23:09.043 | 699.05 s（回执外壳 698.932 s） |
| 间隙 | → 14:23:09.728 | 0.69 s |
| ACCEPT_VERIFY 外壳 | 14:23:09.728 → 14:24:23.509 | 73.78 s（回执外壳 73.599 s） |
| VERIFY 结束 → 驱动退出（含二次身份哈希） | → 14:24:33.436 | 9.93 s |
| **整次入口运行** | | **814 s** |

814 s 是 `accept_residual` 自启动至退出的整次时长，不等同于两个外壳时间之和（772.83 s）。

| 读数 | ACCEPT_EXPECT | ACCEPT_VERIFY |
|---|---|---|
| `memory.peak` | 12,884,901,888 | 1,241,473,024 |
| 采样 `memory.current` 最大 | 12,884,885,504 | 1,238,593,536 |
| `memory.events` | max 3,170，oom 0，oom_kill 0 | max 0，oom 0，oom_kill 0 |
| worker `ru_maxrss` | 868,604 KiB | 900,424 KiB |
| swap（current / peak / 采样最大） | 0 / 0 / 0 | 0 / 0 / 0 |

## 7. 与先例的差异（逐项核）

**代码（AST 切片比对，`evidence\compare_v4_v41.json`）：**
- `accept_residual` 两版函数体源码相同（切片 SHA 8eec7b0c…）。
- 同样相同：`StatusOnly`、`step_of`、`product_identity`、`batch_cfg`、`shell_section`、`expect_plan`、`make_launcher`、`make_proof`、`judge_expected`、`a_rows_for`、`ego_exclusion_map`、`receipt_clean`、`detach`、`launch`、`main` 等。

**入口不同，不能因函数体相同就视同：**
| 项 | v4（B-3） | v4.1（本批） |
|---|---|---|
| `SCHEMA` | v4 | `cl75-serial-config-v4.1`（互相拒绝） |
| `load_config` | `resume.start` 固定第 9 批；`code_sha256` 11 键 | `check_resume_config`；12 键（加 `common_utils`） |
| `check_code` | 只查 `code_dir` | `common_utils` 在 `unitraj_root` 下查 |
| `DRIVER_VERSION` | `cl75-serial-v4` | `cl75-serial-v4.1`，写入报告与 ACCEPTANCE 记录 |
| `code_dir` | `task_CL75_h5_serial_v4` | `task_CL83_h5_serial_v4_1` |
| `code_sha256` | — | 只有 `serial_driver.py`、`common_utils` 两键不同；其他 10 个 SHA 相同 |

配置中验收路径读的其他键，两版相同（`evidence\compare_v4_v41.json` `config_common`）。`sequence` 的 0001、0008 条目相同。

**批次不同，先例没走过的分支：**
| 项 | 第 0008 批（B-3） | 第 0001 批 | 含义 |
|---|---|---|---|
| 身份绑定 | `conversion_binding` | `start_tokens` | 训练批走 `start_tokens` 进 `expected_set` 是首次。schema 相同，字段已本地核（#30、#31） |
| §1.1 | `compare=true` | `compare=false`（NOT_APPLICABLE） | 第 446–448 行与 VF 227–229 未见服务器实跑记录（只查了 cl75、cl81、cl82 的报告，未全盘搜索）；有逻辑夹具 |
| 产物文件 | 12 个，含 `checker.*`、`gate_report.json`、`supervisor_receipt.json` | 8 个，没有这些 | 按源码验收路径不读它们：ES 只读 `checker_plan.json`，VF 只读 `file_list.pkl`、`provenance.jsonl`，CK 只读计划绑定项 |
| 规模 | 3,617 锚点，A 33,589 | 1,416 锚点，A 15,772 | 不据此预测时长或内存 |
| `0.h5` | 22,983,657,144 B | 10,791,865,942 B | 同上 |

先例演练（`B3_PREP.md` §4）也未覆盖真实第三层，第三层只有 B-3 这一次真实运行。

## 8. 风险（照实登记，不给概率）

- **本批 WRITE 以 -9 结束，原因未定。** ACCEPT_EXPECT、ACCEPT_VERIFY 用同样的 12 GiB 外壳参数，本任务不改。
- **时点：** `checker_plan.json` mtime 比 `shell_end` 早 33.8 s，`checker.*` 不存在。按 `run_full_autobot_h5.py` 第 251–291 行，下一步是运行检查器，所以只能写「可能处于写入后段或后续核对附近」，未确认检查器已启动。ACCEPT_EXPECT 也会运行同一检查器。
- **最后心跳的 `memory_current_max`** 是截至该次心跳的最大值（12,884,901,888，数值等于 `MemoryMax`），不代表当时内存正停在上限，与 -9 是否有关现有证据不能说明。B-3 的 ACCEPT_EXPECT 也有 `memory.peak` = `memory.max`，且 oom、oom_kill 为 0、正常退出，这一对照也不说明原因。
- **OOM 计数：** CL90 结论为可比性不足，OOM 原因保持未定。本次三级 InvocationID 可登记为今后比较的基线；未来两次相同也不自动证明内存控制器计数从未重置。
- **环境历史读数：** `user@1000090.service` 配 `ManagedOOMMemoryPressure=kill`、限值 50%（CL87 报告第 356 行，10-30 读）；CL88.1 预检时 swap 几乎用满（`SwapFree` 148 kB / 2,097,148 kB）。这些只是历史读数，当时状态与本批 -9 的关系未证。
- **若 ACCEPT_EXPECT 被杀：** 第 1549–1551 行判 EXPECT_INVALID，**第 1552 行仍会运行 ACCEPT_VERIFY**，最后 REFUSED、退出码 1、无 ACCEPTANCE。产物目录在外壳中只读。
- **驱动本体不在 `MemoryMax` 外壳内：** 第 1500、1568 行的 10.8 GB 哈希在驱动所在 cgroup 运行。
- **`product_references` 看命令行：** 同账号任何进程命令行含产物路径都会造成拒绝（`B3_PREP.md` §4 演练已踩过），服务器计划对此有约束。

## 9. 停止条件核对（提示 §0）

未发现需要修改驱动、验证器、检查器、规则版本，或放宽判据（含 v0.74 成员与容差规则）才能通过的条件。因此未触发停止。

判定结果本身（S、H、D、字段差异、VERIFY）尚不存在。如果实际验收得出 `MEMBERSHIP_MISMATCH`、`D_BLOCKED` 等，那是验收结果，不是本表能排除的。

## 10. 结论

**原样路径可行（待服务器步骤）。** 含义仅是本地审查未发现结构性阻点，待服务器条件与验收结果，不等于产物已合格。
