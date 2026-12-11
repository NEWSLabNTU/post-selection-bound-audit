# CL v0.94 rev1 报告：本地补充修订

状态：**可审查、可测试的本地实现候选。** 没有连接服务器，没有部署，没有碰生产账本，没有处理旧 HELD，也没有给历史记录补造身份。D0、T-pack 和正式训练都没有批准。交付后停。

**一句话结论：** 三项和两份补充都已合并，最终代码上 Windows 418 个测试通过（其中 3 个跳过，已在 WSL 跑过），WSL 106 个通过，137 个注入故障全部抓到。但**新的环境停止规则预计会在服务器首跑时就触发**，而且现在覆盖全部真实运行分支；这件事要在 T-pack 申请前裁定，见 §1。

## 依据与收到顺序

| 依据 | SHA-256 | 收到时点 |
|---|---|---|
| `APPROVAL_NOTE_CL_v0_94_rev1_supp2.md` | 2abd2a320b83f6964bf74e9c3773924542a9568332715d774cb9b247039cb42b | **开工后** |
| `APPROVAL_NOTE_CL_v0_94_rev1_supp1.md` | 8592e232782e1d23f79a3563f7979ea2e33dc14d41ac2f4d48f58ea5bb6be99f | **开工后** |
| `APPROVAL_NOTE_CL_v0_94_rev1.md` | e96e6304b5335a3d065cf2eac3bec745bc47816f3c16922503bf389cdbce8fe5 | 开工时 |
| `PROMPT_CL_v0_94_rev1_local.md` | a25802a8a848aabe2f54023293f57d905d95e3eec7a9bb97675b91bbcd7a738c | 开工时 |

四份都按完整 SHA 核过。两份补充到达时，补充前的变异检查还在跑，我停掉了，没有引用它的结果；这份报告和全部结果都按最终代码重新生成。补充 2 优先于补充 1 中「沿用绑定后端的身份判据」一句：后端把读不出当作已退出，结算入口不照搬。

## 1. 需要你先看：首次运行可能触发的机器停止

入口现在对 `train`、`resume`、`segment` 及 `--stop-after trainer / data / imports` 都执行同一检查，命中即退出码 9，不预占、不建根、不训练。计划写的是 `conflicts`、`missing` 非空就停，没有预期名单。按 CL92 读数（`cl92_server_env_read\evidence\server_env_read\metadata\attempt_01\stdout.jsonl`，6614a79e…，`L<n>` 为行号），我预计：

| 条件 | 触发项 | 依据 | 把握 |
|---|---|---|---|
| `missing` | `lightning_fabric`：加载了模块，但元数据查不到 | L14 `lightning-fabric` 无候选条目；L45–L47 该目录文件存在；由 `pytorch_lightning` 导入是我的推断 | 高；CL92 只做了文件名匹配，`absent` 不等于未安装，实际导入时的查询结果未读 |
| `conflicts` | `metadrive`：从 purelib 外加载 | L7 editable finder；L26 元数据 0.4.3；同 SHA `base_dataset.py` 第 9 行导入 | 高；finder 指向哪里未读 |
| `conflicts` | `scenarionet`：从 purelib 外加载 | L8 editable finder；L27 元数据 0.0.1；同 SHA `base_dataset.py` 第 10 行导入 | 高；同上 |
| `missing` | `metadrive`、`scenarionet`、`hydra` 若无 `__version__` | 版本属性没有读数；`hydra` 见同 SHA `base_dataset.py` 第 1037 行 | 不知道 |
| `missing` / `conflicts` | `numpy`、`scipy` | L16、L20 工具读到多个 `Name`、一个 `Version`；标准库查询结果未读 | 不知道 |
| 提前导入 | `heavy_modules_at_first_line` 非空 | L7–L10 四个 `.pth` 在首行前执行，`_cuda_bindings_redirector` 等模块内容未读 | 不知道 |

**影响：** 只要前三条成立，所有真实运行都会停，T1 过不去，T2 也起不来。这正是这条规则该做的事，而不是实现错误；但照现在的写法，T-pack 跑不通。

**我的建议（未实现）：** 在 T0 读完之后，由测试申请逐字列出预期项（模块、类型、原文），入口只放行完全一致的条目，其余仍停。editable 包本来就在 purelib 外，这不算新研究。这是对既有规则的改动，你没有批准，所以没有做，也没有替你判定这些项可以接受。

## 2. 三项与补充的落实

| 项 | 落实 | 位置 |
|---|---|---|
| 1 L2 迁移 | 前提改为无 ACTIVE、服务与客户端已停、无并发写；HELD 不是障碍。单事务只改两处，提交前逻辑 diff 只能有这两项 | `src\ledger_migration_l2.py` `migrate`；计划 L2 行 |
| 补 1-1 恢复 | 除已登记迁移变更外任何变化都阻断；核对与恢复在同一个独占事务内 | `restore_from_backup` |
| 2 + 补 1-3 环境停止 | 全部真实运行分支；报告完整、`not_continuable`、退出码 9 | `src\train_entry.py` `env_stop_reasons` |
| 3 结算入口 | 一次一个显式绑定的运行；只调 `status`、`hold`、`close_held` | `src\settle_held.py` |
| 补 2 worker 身份 | `open_run` 在 `reserve` 前读 worker 自身 PID、start_ticks、boot_id、PID 命名空间；读不到就停，不预占 | `src\entry_ledger.py` `read_worker_identity` |
| 补 2 结算顺序 | 先核 boot 与命名空间，再四态；始终传绑定 PID 与 start identity，不走 `LEGACY_UNBOUND_PATH_QUIESCENCE`；这是新运行唯一的关闭路径 | `settle_held.py` `require_exited`、`do_close` |

`src\entry_env.py` 等 11 个文件与上一版字节相同；改动的只有 `train_entry.py`、`entry_ledger.py`，新增 `settle_held.py`、`ledger_migration_l2.py`。

## 3. 绑定记录

| 问题 | 回答 |
|---|---|
| 存放在哪里 | `<输出根>\reservation.json`。账本 `reserve` 不接收 worker 身份，账本本轮不改，所以只能放在账本之外。运行记录 `run_record.json` 另有一份 |
| 内容 | `token`、`task_id`、`stage`、`reserved_bytes`、`run_identity`、`run_id`、`worker_pid`、`worker_start_ticks`、`worker_boot_id`、`worker_pid_namespace` |
| 写入路径 | 已批准的受控路径：`ControlledFiles.write_new`，独占创建，fsync，回读比对。它是预占后的第一个文件 |
| 是否计入预占 | **计入。** 走日志子预留（逻辑字节 + 4,096 B），并计入目录实测值，随 `commit` 或 `close_held` 结算 |
| 保存失败 | 退出码 10，预占保持 ACTIVE，不 `hold`、不关闭；绑定内容打到 stdout，由人裁定 |
| 为什么是 worker | 身份在入口进程内 `open_run` 时读取，不取启动器记录。启动器 `execve` 后 PID 相同（WSL 已测）；真实进程测试核了 `worker_pid` 就是子进程本身 |

## 4. 我作的决定和对文字的偏离

1. **PID 与启动身份比对 `reservation.json`，不是「账本记录」。** 提示 §3 写「与账本记录不符」，但账本不存这两项。token、task、root 比对账本。
2. **`hold` 也要求确认退出。** 账本的 `hold` 本身没有这个条件，这是工具更严，账本语义未改。活进程自己会 `hold`，而且字节数不稳定。计划 (b)2 本来就写先确认退出。
3. **恢复不换文件。** 提示写「用备份文件恢复」。整库替换必须先放开锁，会违反补充 1「不能比对完再放开写入」。所以在同一事务内撤销已登记的两处，再与备份逐记录比对后提交。效果是回到备份的逻辑状态；文件字节可能不同。本地实现和测试，不恢复生产库。
4. **`ledger_migration_l2.py` 是库，没有命令行。** 它查不了服务是否已停：`migrate` 只靠独占事务挡住在场的写入者，`restore_from_backup` 要求调用方显式声明。
5. **测试模式不做环境停止（`--stop-after imports` 除外）。** 替身永远过不了这项检查，补充 1 允许纯逻辑测试用替身。测试模式到不了真实账本，也出不了夹具根。
6. **全流程测试用临时副本。** 服务器阶段的走查在临时目录里给 `entry_env`、`entry_ledger` 追加测试替身，生产代码没有绕过开关。环境停止本身用未打补丁的代码、真实子进程测。
7. **`train` 流的环境停止没有经子进程测。** 测试阶段拒绝 `train`，`formal` 也被拒，走不到；所以直接调用 `run_inner` 测。

## 5. 需要挑战或披露的地方

- **绑定失败会留下孤立 ACTIVE。** 这是裁定的结果，但有代价：结算入口因无记录而拒绝，而 L2 迁移前提是「无 ACTIVE」，所以这个孤立预占会一直占额度，也会挡住后续迁移，只能人工裁定。进程死在 `reserve` 与写文件之间同样如此。行为也有变化：预占后第一次授权就被拒，现在也是这个结果，不再 `hold`。
- **重启后关不掉。** boot_id 一变，记录就不可比较，工具按裁定归为未知并拒绝，哪怕进程显然已不在。结果是这类 HELD 只能人工裁定。
- **工具与守护进程看的不是同一个视图。** 工具比的是自己的命名空间与记录。账本 `_proc_start_ticks` 在守护进程的视图里读，读不出仍当已退出（第 122–128、512–514 行）。若守护进程在别的命名空间，工具这层仍然有效，但后端那层证明是弱的。账本本轮不改。
- **引用扫描的局限照旧：** 第 131–176 行对读不出的进程静默跳过，不是绝对证明。
- **同账号假设。** `/proc/<pid>` 不存在按已退出。若 `hidepid` 对其他账号隐藏进程，换账号运行工具会把活进程读成已退出，这条查不出来。部署时工具与 worker 须同账号。
- **`reservation.json` 防的是错配，不防篡改。** 同账号可改；root 内文件也无独立校验。
- **僵尸进程按存活处理**，父进程不回收就关不掉。
- **`HOLD_REFUSED` 是工具结果**，账本仍是 ACTIVE，报告字段写明 `converted_to_held: false`；`close_held` 超额报 `CLOSE_HELD_REFUSED`，仍是 HELD。都不调 `extend`。
- **T1 读不到身份问题。** `--stop-after imports` 不走 `open_run`，服务器上 `/proc` 身份读取要到 T2 才首次执行。
- **看到但按要求没修：** `sha_problems` 非空时，`--stop-after imports` 仍走 `Refused`，退出码 2，stdout 不带完整报告。

## 6. 测试结果

输出在 `evidence\`：`local_test_output.txt`、`wsl_output.txt`、`mutation_check.json`。

| 范围 | 结果 |
|---|---|
| Windows，14 个测试模块，替身、夹具、绑定账本 | 418 个：415 通过，3 跳过（需要真实 `/proc` 或符号链接，已在 WSL 跑） |
| WSL，真实 `st_blocks` 与 `/proc`，`test_ledger_contract`、`test_ledger_migration`、`test_settle_held` | 106 个通过 |
| WSL，`wsl_launcher_check.py` | 9 项通过 |
| WSL，`wsl_landlock_sentinel.py`（被测文件未改） | 8 个通过 |
| 变异 `mutation_check.py` | 137 个全部抓到 |

**变异结果的来历。** 最终代码上全量跑 136 个：130 抓到，2 漏网，4 个注入点没对上（文本改过或出现两次）。修测试和注入点后单独重跑，又加 1 项，其中恢复回滚那项首次也漏了，补测试后抓到。这 7 项重跑之后只改了测试和文档，`src\` 未变，所以其余 130 个结果仍然对应最终代码。逐项见 JSON 的 `first_round`。

**本轮反例覆盖：** 带 HELD 迁移逐字段不变、重开后按原阶段计费、16 GiB 共同上限、ACTIVE 拒绝、事务中途失败无半套状态、旧配置拒绝已迁移库、恢复前提不满足被拒、核对后写入被挡；三种环境停止与全空、四种运行分支；身份读不到不预占、绑定失败不结算；token / task / root / PID / start identity 不符、其他 boot、其他命名空间、记录缺身份、活进程、读不出、PID 复用、退出后关闭、超额 `HOLD_REFUSED`、不接管其他阶段。

**未覆盖：** 真实 Lightning、真实 H5、GPU；真实 `.pth` 执行；服务器账号下 `/proc` 的实际可见性；真实账本库与真实旧 HELD 973eb53b…（只有夹具库）；L1、L3 由直接构造的配置对象代替，`LedgerConfig.load` 的改动未实现；SIGKILL 后的真实结算只用 `terminate` 模拟了退出。

## 7. 边界核对

- 旧交付 64 项按 `DELIVERY_MANIFEST.sha256`（f03e9bf2…）复核全部相符，`REPORT.md` 仍是 c98f4c8b…。
- CL89 代码与测试 43 项未变；绑定账本 81af7620… 未变；全部产出都在 `rev1\`，无 `__pycache__`。
- 接受项照旧：`--stop-after`、`logger=none`、第四项子预留用于核验记录；九个 `.py` 如实登记；四份旧依据只核 SHA 的事实保留。
- 交付文件：`src\`、`tests\`、计划副本（`LEDGER_ADAPTATION_PLAN_A.md`、`SERVER_TEST_PLAN_CL94_v2.md`）、`RULING_MECHANISM_TEST.md`、`TEST_MAPPING.md`、`RUN_CONFIG_TEMPLATE_v2.json`（未改）、`DIFF_cl94_to_rev1.diff`、`evidence\`、`DELIVERY_MANIFEST_rev1.sha256`。
