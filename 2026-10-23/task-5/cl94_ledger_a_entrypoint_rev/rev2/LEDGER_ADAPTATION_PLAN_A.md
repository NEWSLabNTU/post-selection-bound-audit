# 账本方向 A 适配计划（CL v0.94 P1；只是计划与入口侧接口）

状态：**DRAFT，未批准部署。rev1 副本：只按 `APPROVAL_NOTE_CL_v0_94_rev1.md`（e96e6304…）及其补充 1（8592e232…）、补充 2（2abd2a32…）修正 L2 及其牵连处，并写入 worker 身份绑定与进程外结算入口；旧版保留。** 没有改账本，没有写任何部署脚本，没有连接服务器。行号指绑定副本 `task_D_v0_49_memory_tensor_compare\delivery\package\C\cross_stage_ledger.py`（81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f），除非另写文件名。

依据：用户 23:14、23:20、23:24、13:38 裁定；批准附言 CL v0.94 第二条（部署顺序）。

**证据层级。** 下面标「已测」的语义，是把这份绑定代码按只读方式载入，在临时目录里直接运行（`tests\test_ledger_contract.py`，Windows 与 WSL 各跑）。`LedgerConfig.load` 拒绝新阶段，所以测试绕过它直接构造配置对象。这说明代码语义如此，**不说明服务器上运行中的守护进程实际加载的就是这份文件**（CL89 同样未核）。

## 1. 设计

| 项 | 规则 |
|---|---|
| 阶段 | 新阶段 `autobot_training`，不借 `autobot_h5`；不放宽既有阶段上限与 4 TB 底线 |
| 测试阶段上限 | 17,179,869,184 B。这是选定的试跑资源上限，不是体积估算，不承诺足够。正式额度另定 |
| 共同上限 | **阶段累计计费 + 全部未结预占 ≤ 17,179,869,184 B。** 不把 16 GiB 分别授给每次运行 |
| 预占单位 | 一个运行身份 = 一个新输出根 = 一次预占，覆盖 checkpoint、临时文件、日志、曝光表、lineage、核验记录、失败留存 |
| 运行期间 | 保存前与每个日志块前 `authorize_write`；checkpoint 各自带 SHA、epoch、谱系，不逐 epoch 提交 |
| 结束 | 成功：整目录 `commit`。失败：`hold`，退出证明后由进程外 `close_held`。两者都只是计费，不是验收 |
| 不足时 | 停。入口没有 `extend` 调用（静态测试 `test_entry_ledger_has_no_extend_call`），不删除任何文件 |

各次试跑的预占列在同一份测试申请文件里（`test_application`，按 SHA 绑定）。入口启动时核算：阶段已计费 + 未结预占 + 固定开销 + 申请中尚未启动的运行预占 ≤ 上限。所以后面已获批的运行不会被前面的运行挤掉；不足即在预占前停（`test_application_shared_cap`、`test_earlier_billing_counts`）。这项核算是入口侧的；账本第 370–378 行只看已发生的计费与预占。

## 2. 三项必答

**(a) 每个输出在首次写入前已在预占之内。** 次序：只读检查与数据构建（事件暂存内存）→ `reserve` → 建根 → 写入。输出根在 `reserve` 之前不得存在。所有小文件走 `entry_budget.py` `ControlledFiles`：先从子预留取得已授权的空间块，再写；预算日志自身的行也计费。checkpoint 与 `initial_model_state.pt` 走 `BoundedWriter`。被拒绝的运行不留任何字节（`test_refused_run_writes_nothing`、`test_no_byte_before_the_first_authorization`）。

**未纳入预占的写入：** 进程的 stdout / stderr 由启动方捕获，不在输出根内，入口控制不了；真实 Lightning 是否还有别的写入路径未知，因此把 `default_root_dir` 设在根内（若有意外写入至少被测量到），由 T2 核查。

**(b) 中断后如何证明退出并结算残留。**

1. 进程还活着且能捕获异常：写失败行（走失败留存子预留），调 `hold`，退出。
2. 进程被杀：`hold` 没有发生，预占仍为 ACTIVE。进程外先确认退出，再调 `hold`，字节数取目录实测值。
3. 令牌与进程身份（rev1 补充 2）：worker 在申请预占**之前**读取自身的 PID、启动身份（`/proc/<pid>/stat` 第 22 字段）、boot_id 与 PID 命名空间，读不到就停，不预占；不用启动器的身份代替。账本 `reserve` 不接收这些，所以预占后的第一个文件 `<根>\reservation.json` 把它们与 token、任务、运行身份绑定。它经 `ControlledFiles` 独占创建、走日志子预留、回读核对，计入本次预占字节，也计入结算时的目录实测值。保存失败时预占保持未结（ACTIVE），入口退出码 10，把绑定内容打到 stdout，不自动 `hold` 或关闭，由人裁定。进程死在预占与写文件之间也是同样结果，结算入口因无记录而拒绝。运行记录另有一份。
4. 进程外入口 `src\settle_held.py`（rev1）一次只处理一个显式绑定的训练运行；令牌、任务、根与账本比对，PID 与启动身份与 `reservation.json` 比对；先核同一 boot 与 PID 命名空间（缺失、不一致、权限拒绝、读取失败都是未知，拒绝），再做四态判断；进程读不出按未知拒绝，绝不当作已退出（账本第 122–128、512–514 行把读不出当作已退出，账本本轮不改，所以这一层拦在调用之前）。关闭始终传绑定的 PID 与启动身份，不走 `LEGACY_UNBOUND_PATH_QUIESCENCE`；这是新运行唯一的关闭路径。`hold` 被拒是工具结果，账本仍是 ACTIVE，不是 HELD；不调 `extend`，不继续下一段。它不接管其他阶段的预占（含旧 HELD），也没有清理、释放、kill、SSH 功能。之后才调用 `close_held(token, expected_task_id, expected_output_root, worker_pid, worker_start_ticks)`：第 506–520 行核 PID 与启动时刻，第 526–536 行两次扫描进程引用并隔 2 秒比较目录树。扫描是第 131–176 行的工程检查，代码注释自己说明不是绝对证明。
   原进程退出不替代账本接口其余检查；第 131–176 行的引用扫描对读不出的进程静默跳过（已知局限，本轮不改）。
5. 结算后：第 537–554 行把实测分配字节记为 `HELD_RESIDUAL_COMMIT` 产物，只释放未用部分，不改动任何文件（已测：`test_failure_lifecycle_hold_then_close_after_exit`）。

启动器在 POSIX 上用 `execve` 替换自身，不留父进程（WSL 实测同 PID：`tests\wsl_launcher_check.py`），否则父进程命令行可能触发第 151–153 行的引用判定。配置文件不得放在输出根内，否则命令行含根路径，同样会触发；这一条由申请写定时遵守，入口未单独检查。

**服务器上的未知项：** CL87 已记录本账号读不到系统日志和 dmesg，所以 `close_held` 的退出证明只能靠进程表，与 C-2 相同。

**(c) 恢复。** 新运行身份、新根、新预占。入口拒绝已存在的根（`check_fresh_root`、`open_run` 两处）、与父根重叠的根、已有预占的身份。父根只读，状态须为 COMMITTED 或 CLOSED_RESIDUAL（ACTIVE、HELD 拒绝：`test_parent_still_active_refuses_resume`、`test_parent_state_settled_only`）。旧文件保留并计费（它们已在产物记录里）。结算状态既不授予也不否定 checkpoint 效力，每个 checkpoint 另行核验（见 `RULING_MECHANISM_TEST.md` 23:20 各行）。这是本次方案选定的规则，不是已证明账本在任何情况下都不支持跨进程续用（用户 23:20 澄清）。

## 3. 运行中的预算检查

两道都要过，预占不是物理独占：

- **任务剩余：** 预占 − 目录实测分配字节 − 尚未花掉的子预留（含已授权未写的部分）≥ 所需。
- **全局：** 实时 `free` − 其他运行的未写预占 − 所需 ≥ 4 TB。保存写入中按字节间隔复查。

之后账本 `authorize_write` 再判一次（第 427–450 行）。账本拒绝一律成为停止。

## 4. 与现有语义逐项核对

不从 H5 用法类推。

| 需求 | 绑定代码 | 结论 | 依据 |
|---|---|---|---|
| 新阶段进配置 | 第 214–220 行要求全部上限逐值等于三个登记值 | **需账本改动，另批** | 已测 `test_load_refuses_the_new_stage` |
| 已有数据库接受新配置 | 第 316–318 行比较 `config_json`；第 291–295 行只在初始化时插 `budgets` | **需迁移，另批**；外键第 274 行要求 `budgets` 有此行 | 已测 `test_existing_database_refuses_a_changed_config` |
| 阶段累计 + 未结预占 ≤ 上限 | 第 370–378 行：committed + ACTIVE + HELD + fixed + next ≤ cap | 相容 | 已测 `test_shared_cap_is_billing_plus_open_reservations` |
| 固定开销 | 第 211 行要求 `0 ≤ fixed < cap` | 相容；**取值未定**，计划建议 0，部署批准时写定 | 代码 |
| 一次预占 | 第 393–410 行；`task_id` 唯一（第 270 行） | 相容；同一身份不能再用 | 已测 `test_same_identity_new_root_refused` |
| 输出根在项目根下 | 第 398、63–68 行 | 相容；测试写域须在 `project_root` 内，**服务器路径未定** | 代码 |
| 临时写入 | 第 427–450 行只记单调字节，不区分临时与发布 | 相容；两份并存的峰值由入口算进 `next_write_bytes` | 已测 |
| 替换 / 发布 | 无此概念；同目录改名不变分配字节 | 无需改动；入口不覆盖、不替换已发布文件 | 代码 |
| 字节单调 | 第 436、462 行拒绝变小 | 相容但有风险：文件系统回收预分配块时实测值可能变小。入口取历史最大值上报，可能略微多计，不会误停 | 已测 `test_shrinking_count_refused_by_ledger_and_guarded_by_backend` |
| 整目录结算 | 第 452–474 行：一次 commit 一条产物，`path` 全局唯一（第 277 行） | 相容；每次运行新根，根之间不得嵌套（§6 列为部署前核对） | 已测 `test_commit_releases_only_the_unused_part` |
| 计费口径 | 第 84–110 行含目录块，拒绝符号链接 | 入口 `tree_allocated_bytes` 取同一口径 | 已测 `test_commit_measure_equals_ledger_tree_state`；真实块大小只在 WSL 测过 |
| 失败留存 | 第 476–487、489–577 行 | 相容；HELD 期间全额预占仍计费 | 已测 |
| 已结算后再写 | 第 594–595 行拒绝 | 相容，账本侧也堵住了重开 | 已测 `test_no_reopen_after_commit_or_close` |
| 超出预占后的 hold | 第 480 行：实际 > 预占则 hold 被拒；第 539–540 行 `close_held` 同样要求 `extend` | **已知缺口**。入口闸门本应防止走到这里；真走到时预占卡在 ACTIVE / HELD，只能人工裁定（入口报 `HOLD_REFUSED`）。列为「需账本改动」的候选，不自动扩容 | 已测 `test_hold_refuses_count_above_reservation_known_gap` |
| 磁盘门跨阶段 | 第 361–365、380–391 行：所有阶段的未写预占都进 4 TB 门 | 相容，但**与 H5 耦合**：训练预占会减少 H5 可用余量，反之亦然 | 已测 `test_disk_gate_counts_other_stages` |
| 恢复 | 无「继续写」语义 | 按本方案不需要 | 代码 |
| 状态查询 | 第 579–588 行含 `stages`、`reservations` | 相容；入口据此核阶段上限与父根状态 | 已测 |

**其他绑定文件：**

| 文件 | 位置 | 影响 |
|---|---|---|
| `shared_budget.py` 69d650f2… | 第 16–18、25–34 行：`evaluate` 遍历全部 `budgets`，未知阶段的预测报错，`passed` 要求全部阶段通过 | 新阶段进入后，四门结果要把它算进去 |
| `serial_driver.py`（`cl76_supplement_6_7\deploy\task_CL76_supplement_v1\`） | 第 177 行核 `cross_stage_ledger_sha256`；第 747、858 行从 `status['stages']` 取预算 | 账本 SHA 一变，**现有 C-2 配置不再适用**。这是 D0 必须排在 G3 之后的具体原因之一 |

## 5. 账本侧改动清单（另批；本任务不实现）

| # | 位置 | 语义 | 迁移 | 回滚 |
|---|---|---|---|---|
| L1 | `cross_stage_ledger.py` 第 214–220 行 | `expected_caps` 增加 `autobot_training: 17_179_869_184`；既有三项与 4 TB 第 205 行不变 | 产生新 SHA，凡绑定 81af7620 的配置都要重新核 | 换回原文件；须在 L2 回滚之后 |
| L2 | SQLite `budgets`、`metadata.config_json` | **只有两处变化：** 新增 `autobot_training` 预算行；`config_json` 更新为新配置身份，否则第 317 行拒绝启动。旧预算、预占、产物、历史行一律不改；不变性按逻辑记录逐字段判定，不要求 SQLite 文件字节不变 | **前提：** 无 ACTIVE；账本服务和所有写入客户端已停止；无并发写。**已有 HELD 不构成障碍。** 旧 HELD 973eb53b… 的 token、task、root、原阶段、状态、reserved / actual 等字段全部不变，继续按原阶段计费，不为迁移释放、关闭或删除。**留存：** 迁移前绑定（账本代码 SHA、配置 SHA、DB 逻辑快照 SHA）与前后逻辑 diff；diff 出现这两项之外的任何变化即失败。两处改动在同一事务内完成，回读核对后才提交 | 失败不留半套状态：事务失败即回滚；L1、L3 的新文件写新路径，不覆盖旧文件。只有需要从备份恢复时才核对：除已登记的迁移变更外，任何业务记录、计费或身份变化都阻断恢复，不无条件整库还原。核对和恢复全过程保持服务停止、无客户端及并发写，不能比对完再放开写入；本地实现把两者放在同一个独占事务内。此处批准的是本地实现和测试，不是恢复生产库。训练阶段一旦有预占或产物，diff 不再满足，因此不能回滚 |
| L3 | 账本配置 JSON | `budgets` 增加阶段；`fixed_overhead_bytes` 取值由批准写定 | 新配置 SHA | 换回 |
| L4 | 守护进程 | 用新文件与新配置重启 | 须确认无其他客户端在用 | 同 L1 |
| L5（候选，非必须） | 第 480、539–540 行 | 超额残留的结算路径 | 待裁定是否需要；当前按「不应走到，走到就人工裁定」 | — |

**不需要新增的：** `reopen`、逐 checkpoint 记录、自动扩容。

**本文件不含可执行的部署脚本**，L2 的具体语句、备份路径和服务器步骤写在将来的 D0 申请里。`src\ledger_migration_l2.py` 是 L2 的逻辑，只作为库在夹具库上测试（`test_ledger_migration.py`），没有命令行入口；它查不了服务是否已停，那一条由调用方先确认。

## 6. D0 与 0001 的顺序（批准附言第二条）

- **本地实现、测试和部署方案准备可立即推进。** 不部署，不更换在用账本文件、守护进程或配置。
- **D0 默认排在 0001 的 G3 按旧绑定正常完成、证据取回之后。** G3 未正常完成时先裁定后续处置，不能仅凭「进程退出了」就切换账本。
- 若以后要提前部署，须另批兼容或隔离方案，本次不开发这条支线。
- **旧配置面对已迁移的库：** 第 317 行拒绝启动，属安全失败。旧代码、旧配置和回执保留历史效力。未来 dev 验收、B1 等实际使用新账本时另出对应运行绑定，不回写历史，也不要求它们先全部完成才允许 D0（用户 15:07 选 A）。
- **两种依赖分开写：** 测试子集不依赖 0001，是**数据**层面的独立；D0 和其后的测试组仍有**账本基础设施**的顺序依赖。

**部署前要核的（D0 申请内）：** 服务器上实际加载的账本文件 SHA；数据库现状（无 ACTIVE，已有 HELD 原样保留）；账本服务和写入客户端已停止；测试写域位于 `project_root` 内、与既有产物路径不重叠；测试根之间互不嵌套；停服期间无其他客户端。

## 7. 入口侧接口

`entry_ledger.py`：`TrainingLedgerBackend`（`open_run`、`authorize`、`settle_success`、`settle_failure`、`status`）、`SocketRpc`（与绑定 `ledger_client.py` 同线路形式，已用绑定文件的 `_RPCHandler` 在回环上测过）、`check_stage`、`check_application`、`check_application_row`、`parent_state`。

阶段未部署时，入口在预占前退出码 3（`test_undeployed_ledger_refuses_the_run`），不产生任何文件。
