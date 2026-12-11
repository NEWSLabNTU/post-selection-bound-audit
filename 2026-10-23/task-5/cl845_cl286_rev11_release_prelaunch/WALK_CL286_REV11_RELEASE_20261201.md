# WALK_CL286_REV11_RELEASE_20261201：CL286 修订 11 从发行批准到第 15 次访问之后的真实流程走查（增量）
Tier 3 - 如果这份走查漏了一步，代价是发行冻结之后、正式访问之中才发现，可能花掉 15 次授权访问里的若干次而结果不能用；恢复途径是跨家族终审逐行查找漏掉的步骤，发行批准、冻结与启动都还要负责人另行决定。本文件不批准任何事。
Action: none
写于 2026-12-01 14:52，审查会话“CL286读真值审查”，skills 发布 `T5\cl635_skills_release_active` [C01]。

本文件补充三份旧走查，原文件不改：真值阶段走查 v2（修订 08 候选）[C02]、N 演练走查 [C03] 与其 r2c 增补 [C04]。三份里与本文件冲突的行，以本文件为准。

来源标记：【读】我本轮在设备上打印过所列行；【执】执行方报告或读数，我没有核；【推】推断。`cl286_truth.py` 的行号我都打印过，但文件名含受保护词，提交检查不允许绑定，统一用 [N01] 标注。

## 0 结论

**这份走查不构成放行。** 按真实顺序走完之后，有一项须在发行批准之前由负责人决定，因为它决定冻结的字节：

- **F1（状态机）：** 修订 11 下，某个角色开访之前因为 241 `/home` 低于 1 TB 被拒，或某个角色读完之后续跑文件因同一条线写不成，整个运行都以 failed 结束，而 failed 不能接续；此前已花的访问照算，剩下的访问在这份冻结下没有办法再跑 [N01]。这正是 pre-launch-gate 第 1 节第 8 条记的那类错误（环境拒绝被当成终局）。我的决定和备选见第 3 节。

阻断安装的一项：**R5 远端安装程序没有写**（发行草稿只写了核对）[C05]。阻断启动的几项列在第 9 节。其余各行不阻断。

## 1 我这次读了什么

- 修订 11 候选 `amendment04_revision11_candidate\amendment04\` 的生产路径代码：`cl286_truth.py` 第 25–850、965–1148 行（摘要 `eacdf274…`，与清单一致）[N01]；`cl286_controller.py` 第 20–228、277–654 行 [C06]；`cl286_preflight.py` 第 18–90、243–513、567–640 行 [C07]；`cl286_runtime.py` 第 65–193 行 [C08]；`config.json` 第 1–12、88–135、265–268 行 [C09]。
- 发行工具：构建器全文 88 行 [C10]，独立核对器全文 72 行 [C11]，P8 启动留存驱动 24 行与查询 11 行 [C12][C13]。
- 发行草稿修订 11 的第 1–184、555–600 行全文，安装与恢复两段只和修订 09 r1 草稿逐行比较（只有第 280–281 行两处路径不同）[C05][C14]。
- B3 r5 第 1–6 节 [C15]；CL842 快照 [C16]。
- 我在设备上用构建器第 17–24 行的同一取数逻辑重算了候选源集合：16 项，与快照的 `deployed_sources` 相等，快照里的构建器与核对器摘要也与现文件相等 [N02][C65]。
- 外部计分模块 `scoring.py` 的 `H5Truth` 用默认驱动打开 H5（第 61 行），本机副本摘要等于配置绑定值 [C17][C18]。

没有读的：安装与恢复两段的 Python 正文（修订 05–08 已审，修订 11 只改两处路径）；`cl286_roles.py`、`cl286_analysis.py`、两个 vendor 文件（修订 09 r1 到修订 11 没有改动，旧走查已读）[N08]。

## 2 逐步走查（真实顺序）

“演练”一栏：N 指 cl579a r2c 的全规模合成演练（修订 09 r1 候选，真实角色顺序，C1 应答超时后第二代接续）；F1–F3 指修订 10、11 在 241 上的原生合成演练；预检 h 指旧版正式预检第 h 步（全规模 A1、B1、C1，合成真值）。

### 2.1 发行链（都在第一次访问之前；失败只花时间）

| # | 步骤（进程，文件:行） | 输入 | 留给下一步的状态 | 可能在这里失败 | 失败的后果 | 演练 |
|---|---|---|---|---|---|---|
| R0 | 写发行批准 `RELEASE_APPROVAL_REV11.json`（候选根）。字段由构建器强制：approved、快照摘要、构建器与核对器摘要、五个身份字段、带时区的过去时刻 [C10] | 负责人的发行批准 | 批准文件；其摘要写进构建派发 | 字段缺；时刻在未来 | 构建器拒绝，无写入 | 未演练 |
| R1 | 构建：桌面 `python -B` 运行构建器。先核批准、快照与源集合 [C19]；输出目录须新建 [C20]；写 manifest、tar（mtime 0），重开 tar 逐项比字节，写冻结记录（signed_at 取当时 UTC）、v3、`RELEASE_INPUTS.json` [C10] | 候选源 16 项 [N02]；v2（摘要 `a56f5ac1…`，文件名含受保护词，不绑定）[N07] | 输出目录五个文件；stdout 一行摘要表 | 源字节变；输出目录已在；中途中断 | 无消耗；中断的处置见 F3 | 修订 04 夹具【执】；本候选未跑 |
| R2 | 独立核对（第二条命令）：同一组钉住值；用 `assert` 判定 [C22]；`--extract-new` 新建核对树 [C23]；`--tree` 要求两棵子目录的文件集合恰为成员集合 [C24] | R1 输出 | 核对树 | 任一断言；加了 `-O` 时断言全部失效，所以 B3 r5 第 5a 节要求不加 `-O` 且不设 `PYTHONOPTIMIZE` [C15] | 无消耗 | 同上 |
| R3 | 审查方把源码候选逐项与核对树比较（草稿第 4 步）[C05] | 核对树、候选 | 比较输出 | 不符 | 停，无消耗 | 工具待定：用 `candidate_root_parity.py` 的同一比法 |
| R4 | 本机安装：先完成全部守卫再改动；暂存、`ORIGINAL_STATE.json`、`JOURNAL.json`、逐项移出移入；固定的发行根与核对树根由第 280–281 行断言 [C25]；失败走恢复段；成功后跑安装后核对 [C05] | 核对树 | 任务根六个目标换成修订 11；`release_tools` 下的核对器副本 | 守卫不过；移动中断 | 守卫不过无改动；中断须先恢复成功才能跑任何控制端 | 修订 04/05 夹具【执】；真实任务根未跑 |
| R5 | **远端安装到 241**：控制端用的远端包是 `work/amendment04`、冻结记录是 `work/` 下同名文件 [C26]；远端认证读 `amendment04` 的上一级的 tar（runtime 73）[C27]；v3 里两份 T8 依据要在配置所写的远端路径 [C09] | 发行输出 | 远端六项 | **程序没有写**：草稿第 592–600 行只写了上传到新目录后核对 [C05] | 装错时远端认证在任何角色之前就拒绝（runtime 67–98）[C27]，不花访问 | 未演练；**阻断安装** |
| R6 | 正式预检：控制端 `--preflight`。开头钉住日志原字节 [C28]；桌面检查含只读电源查询 [C29]；远端 a–j：a 准备（逐文件核 76,470 个封存预测）、e 用真 h5py 文件走一遍 A1 整文件摘要的同一段代码 [C30][C31]、g 远端各输出目录 1 TB、h 全规模 A1/B1/C1 合成演练并读 WOMD 训练计时文件与进程 588710 [C32][C33]、i 应答时要求日志摘要未变 [C34]；结束时日志摘要须与开头相同 [C35] | 安装好的两端；日志 | `preflight_runs/<ID>/` | 任一步；**预检期间（数小时）别的线追加日志即失败**（F4）；计时文件不在即 h 步失败 [C33] | 只花时间；换新 ID 重跑 | 预检 h 在修订 07/08 跑过【执】；修订 11 未跑 |

### 2.2 启动与 15 次访问

| # | 步骤（进程，文件:行） | 留给下一步的状态 | 可能在这里失败 | 失败的后果 | 演练 |
|---|---|---|---|---|---|
| L0 | 启动前读数（执行方，只读）：第 9 节各项 | 读数文件 | 任一不符 | 不启动 | — |
| L1 | B3：独占创建 `attempt_01\RUNNING.json`，等 120 秒，相隔 60 秒读日志两次写 `LOG_BEFORE.json` [C15] | 信号在场 | 两次读数不同 | 不启动，信号保留，待裁定 | **未演练，脚本未写** |
| L2 | P8 启动留存：先 `nvidia-smi`，再用 241 生产解释器跑带审计钩子的版本查询，结果写 `startup_records/<ID>/`（新建，已存在即停）[C12][C13] | 版本记录 | 查询失败；解释器路径不符 | 不启动 | **未演练**；建议在正式预检前用单独 ID 先跑一次 |
| L3 | 桌面控制端真值模式：解释器须为配置值 [C36]；核冻结与清单；证据目录 `任务根\truth_run_01` 须新建 [C37]（14:43 我列任务根，此名不存在）；桌面检查 80 GB [C38][C39]；对正式日志取原生独占锁并恢复待补事务 [C40]；`nvidia-smi`；launch 只发一次、不重连 [C41]；60 秒内须见到本请求的 launch 记录 [C42] | `access_start.json`、本机证据目录 | 日志被占用超过 20 次 × 0.1 秒 [C43]；D 盘不足；launch 记录超时 | 都在第一次访问之前；launch 记录超时时远端可能已起，用 `--attach` 接回 | 同一段代码在 N 与 F1–F3 跑过，日志是副本 |
| L4 | 远端 launch 操作（truth 539–571）：启动锁、身份、请求记录，`setsid nohup`，三个线程变量为 1，`nice -n 19`，写 `run.log` [N01] | 远端运行目录与分离进程 | 远端运行目录已存在而无启动意图 | 不花访问 | N、F1–F3 |
| L5 | 远端 `main`（1109–1139）：干净环境、认证（runtime 65–99）、`RunSession`：运行锁、`launches/0001.json`、每 60 秒心跳 [N01][C27][C09] | launch 记录、心跳线程 | 认证不符 | 不花访问 | N、F1–F3 |
| L6 | 生产分支（975–980）：运行目录等于配置、split 为 dev、解释器等于配置、分析模块解析到本包 [N01] | — | 不符 | 不花访问 | **N 没走**（角色工厂被替换）；正式预检第 443–446 行有同形式检查 [C44] |
| L7 | `prepare`、`late_checks`、`prepared.json`（997–999）；1 TB 线（1000）；日索引；V 闸 [N01] | `prepared.json` | 任一核对 | 不花访问 | N（全规模） |
| L8 | 角色循环（1049–1062）。每个角色前再判 1 TB（1011）；已有该角色证据就拒绝自动重开（1023）；子进程启动前把 `sys.path` 恢复到基准（1025）[N01] | — | **1 TB 不足：抛错，运行 failed，不能接续**（F1） | 此前各角色已花；剩下的角色在这份冻结下跑不了 | N 没有触发 |
| L9 | 子进程（spawn，779–810 → 711–776）：子进程内重新认证；写 `draft.json`；`Access`：A1 首次打开后对整个 H5 算摘要，不符即停（runtime 154–158、164）[C31]；打分；`finish` 要求恰好一次打开且窗集合相等（runtime 186–187）[C45]；关闭；续跑文件写到 DATA，**写前再判 1 TB（104），不足则这份回执记为 stopped**（F1）；A 角色另写逐次收益 NPZ，写不成只记 `not_written`（688–689、701–708）；原子写 `actual.json`；经管道交回 [N01] | `actual.json`、续跑文件、NPZ | 真 H5 首次打开；整文件摘要不符；续跑文件写不成 | 都在开访之后：该次访问已花 | N（合成）；A1 整文件摘要这段代码由预检第 e 步在真 h5py 文件上走过 [C30] |
| L10 | 父进程：收回执；EOF 时按草稿与打开标记补写；退出码非零时按修订 10 的四项核对，修订 11 把通过核对的回执连同退出码原子重写进 `actual.json`（1027–1029）；向 `journal/` 发回执，最多等 24 小时应答（465–493）；A 角色之后在父进程里算汇总（1051）[N01] | `acknowledged.json` | 应答超时（可接续）；汇总出错（failed） | 超时可接续；其他异常不能接续（F1 的同一类） | N、F2、F3 |
| L11 | 桌面每 30 秒轮询 [C46]：远端退出时先对账；`acknowledge_snapshot` 对每一份已有回执都再调用一次幂等追加 [C47]，**已有的条目逐段按原字节复核**，段落包括它之后、下一个编号条目之前的所有字节 [C48][C49]；新回执先写不可变待补事务、再追加、fsync [C50] | 正式日志第 47 条起 | 日志被占用；**任一 CL286 条目之后出现别的字节**（F2） | F2：此后每次轮询、每次 attach 都在同一处报错，远端等满 24 小时后应答超时 | 外来字节的拒绝在 N 的反例里跑过【读 C03 第 B12 行】；真实日志未跑 |
| L12 | B、C 角色与 6 次 CL168 事务（1052–1062）；CL168 在父进程里，用 `sys.path` 基准 [N01] | DATA 下的打分与描述表 | C 角色写前小格检查（≤4 即停）；CL168 许可计数与对账 | 均在花了之后（旧走查第 9、10 行）[C02] | N（全规模） |
| L13 | 汇总（1063–1097）：15 次之后再核一遍全部绑定文件（1064–1065），读六份表，出报告 [N01] | 远端 `REPORT_CL286.md` | 绑定文件被人改动；汇总函数出错 | 15 次都已花，结果在盘上，运行 failed 不能接续；重出报告要另写不读标签的工具（第 9 节第 12 项） | N |
| L14 | 控制端：取回报告，要求 15 份 completed [C51]；追加进本任务 `REPORT_CL286.md`，写 `publication.json` [C52] | 本机报告与发布记录 | 追加失败 | 结果都在 | N |
| L15 | B3：三件成立后原子发布 `ENDED.json`（completed）[C15] | 信号解除 | — | — | 未演练 |

## 3 新发现

**F1 环境拒绝在已花之后会终结整个运行。** 运行中任何未被单独归类的异常都让终态记为 failed，而接续只接受 interrupted、paused_training、ack_timeout 三种终态 [N09]。所以：
- 第 k 个角色之前 `/home` 低于 1 TB（1011），前 k−1 次已花，第 k 次没花，但整个运行不能接续 [N01]；
- 第 k 个角色读完之后，续跑文件写前判 1 TB（104），不足则该回执 stopped，运行 failed [N01]；
- 心跳写盘失败同样记为 failed（436–438）[N01]。

修订 09 r1 起就是这样，这次是我第一次把它当状态机走；旧走查只写了“1 TB 线在读后又判一次” [C02]。
- **我的决定（交负责人在发行批准前定）：** 出修订 12，只写性质，不写改法。性质 1：在某个角色打开之前，因为容量线被拒，运行停在一个现有接续路径接受的终态，且被拒的角色没有任何开访证据。性质 2：一个角色读完之后，续跑文件（几 KB）不因容量线被拒；容量线改在打开之前判。代价约一天：代码、在 241 上一次原生合成演练、快照与发行草稿各更新一次、跨家族确认一轮。
- **理由：** 15 次是一次性的预算，按 11-20 12:42 的裁定不确定的访问也计入 [N03]；`/home` 由别的用户共用，阈值加余量不算保护（pre-launch-gate 第 1 节第 5 条）。
- **风险与会改变判断的证据：** 若启动时读数远高于 1 TB、且过去一周 `/home` 每日最大降幅都远小于余量，发生的概率很小；负责人若认为一天的代价不值，可以接受。
- **备选：** 不改代码，启动条件加一条：`/home` 可用不低于 1 TB 加上“运行时长内可能的最大降幅”。这个余量是阈值，我不确定，按负责人的要求先问 Codex 与 Fable [N11]。我不选它，因为它防的是概率，F1 的后果是剩余访问全部作废。

**F2 别的线向日志追加任何字节，都会让这次运行之后的每一次应答失败。** 控制端每次轮询都对每一份已有回执调用幂等追加 [C47]；已有条目的复核把“该条目起、下一个编号条目之前”的全部字节当作这一段，与原条目逐字节比较，不等即报错 [C48][C49]。CL739 一类的不编号条目落在最后一个 CL286 条目之后，就落进了这一段。外来字节不会消失，所以此后每次轮询、每次 attach 都在同一处报错，剩下的角色拿不到应答。
- **我此前写错了：** B3 r5 的理由写“要防的只有文件句柄相撞” [C53]，讨论材料写“代码能容忍” [C54]。B3 r5 的条文（运行中一律不写，开访前条目等待，读后条目排队）已经同时挡住这两种情形，条文不用改；要改的是我的理由，和下面这条推论。
- **推论：** B3 r5 第 3 节第 6 步写“终止之后若再启动，用新的 attempt_NN” [C55]。终止发布 ENDED 之后，各线会把排队的条目追加进日志；之后 `truth_run_01` 的接续在第一次轮询就会报 F2 的错。所以在修订 11 下，终止实际上就是 `truth_run_01` 的终点，只有在终止与再启动之间没有任何一条外来追加时才例外。这一点要在负责人裁定终止之前讲给他。

**F3 构建中断后的重建路径与安装断言冲突。** 草稿说构建中途失败时保留半截目录、用新的输出目录重建 [C56]；但安装段第 280–281 行把发行根与核对树根写死为 `amendment04_release_reviewed_rev11` 与 `amendment04_release_verify_rev11` [C25]，新目录装不上。**我的决定：** 中断后把半截目录整体改名为 `amendment04_release_reviewed_rev11_interrupted_NN`（核对树同理），原字节不动、不读不删，写明处置，再在原路径重建。这不算复用，因为原路径下是全新输出。这条进发行批准记录，不改草稿。

**F4 正式预检要求日志在整个预检期间不变。** 预检开头钉住日志原字节，第 i 步应答和结束时都要求摘要相同 [C28][C34][C35]；预检要读 133 GB 封存预测，持续数小时。B3 只管正式运行，管不到预检。**我的决定：** 不加新机制。预检失败只花时间；预检派发请各线审查会话在预检时段尽量不追加，失败就换新 ID 重跑并记原因。

**F5 B3 r5 第 5 节写“从 CL286 修订 09 的正式运行开始适用” [C57]。** 现在正式运行用修订 11。各线的书面确认须写明它适用于 CL286 的正式运行（不论修订号），否则执行方在第 9 节第 2 项停下。

## 4 等待点

| 等什么 | 多久 | 到期怎样 | 开始等时已花了什么 |
|---|---|---|---|
| launch 记录（L3） | 60 秒 [C42] | 控制端报错，远端可能已在跑，用 `--attach` 接回 | 无 |
| 每个角色的应答（L10） | 24 小时 [C58] | `ack_timeout`，可接续 [N01] | 该角色 |
| SSH 短连接 | 单次 60 秒 [C59]；连不上每 60 秒重连，不设上限 [C60] | 一直重连；桌面黑屏重启则进程消失，按第 8 节接回 | — |
| 日志原生锁 | 20 次 × 0.1 秒 [C43] | 这次应答失败；下次轮询再试 | 该角色 |
| B3 的 120 秒与 60 秒两次读数（L1） | 3 分钟 | 两次不同即停 | 无 |
| 正式预检（R6） | 数小时【推，旧估准备约 3.2 小时，见 C02 第四节】 | 失败换 ID 重跑 | 无 |

## 5 花了之后才运行的检查

- 每个角色前的 1 TB 线（1011）、读后续跑文件的 1 TB 线（104）、心跳写盘：失败即 failed，不能接续（F1）[N01]。
- 产物摘要复核（1054、1056）、CL168 许可计数与对账、C 角色写前小格检查：旧走查第 9、10 行 [C02]。
- 15 次之后的绑定文件复核（1064–1065）与汇总：失败时结果都在盘上，只缺报告 [N01]。
- 桌面每次 attach 或接续开头的 80 GB 检查 [C38]：失败只是这次控制端起不来；远端还在等应答，24 小时内腾出空间再接回即可。
- A1 的整文件摘要：开访之后才算，不符即停 [C31]；配置里的期望值是登记值，A3 条件另要求放行前后比 H5 大小与 mtime [C61]。

## 6 共享资源

| 资源 | 怎么用 | 运行中别人改它会怎样 | 现在的保护 |
|---|---|---|---|
| 正式访问日志（本机） | 每个角色后追加一条；每 30 秒复核全部已有条目 | F2：此后每次应答都失败 | B3 r5 排队规则；L1 的两次读数；各线书面确认 [C15] |
| 本机 D 盘 | 本机证据目录、待补事务 | 低于 80 GB：attach 或接续那次控制端起不来 | 14:43 读数可用 123,729,338,368 字节（设备桥 `df`）[N04]；CL812 的 SSH 记录曾一天吃掉 36 GB，其改动还没有回复 [N05] |
| 241 `/home`（运行目录、DATA、封存预测） | 准备时读约 133 GB；每角色写几 KB 到约 100 MB | F1 | 只有 1 TB 线 [C66]；**须负责人按 F1 决定** |
| 241 `/mnt/evo`（开发集 H5、解释器） | 15 次只读打开 | H5 被替换：A1 整文件摘要不符即停（A1 已花）；A2 之后不再核 | A3：放行前后比大小与 mtime [C61] |
| 241 CPU 与 I/O | 单线程、nice 19 [N01] | 只拖慢 | 启动后只读记录 I/O 类别与级别 [C62] |
| 桌面电源、VPN | 每 30 秒轮询 | 掉线超过 24 小时：远端在当前角色上应答超时，可接续 | 包外监测脚本**未写**（草稿第 91 行）[C63] |
| WOMD 训练计时文件与进程 588710（只在预检 h 步） | 读尾部 4 MB [C33] | 文件不在：h 步失败 | 执行方现读 |

## 7 夹具与真实配置的差别（都标“未演练”）

- 生产分支 975–980：N 与 F1–F3 用替换的角色工厂，没走；正式预检有同形式检查 [N01][C44]。在第一次访问之前，不花访问。
- 续跑文件与逐次收益的生产根（DATA）：演练都走合成根分支，生产根没写过 [N10]。在开访之后。写不成的后果见 F1（续跑文件）与 EVIDENCE 表 20 号（NPZ）。
- 真 H5 的打开与读取：这正是访问本身，不能演练；外部 `H5Truth` 用默认驱动打开（scoring 第 61 行）[C17]，与预检第 e 步的 h5py 文件打开方式相同 [C30]。
- 正式日志：N 与 F1–F3 写的是副本，副本路径不同，待补事务目录也不同；正式日志的待补目录 `access_log_pending\bab5f9d644f49b8a` 现在不存在，`access_log_pending` 为空【读，14:43】[N06]。
- B3 信号、P8 启动留存、安装与远端安装：都没有在真实环境跑过。

## 8 状态机：哪些停下可以接着走

| 停在哪 | 记下什么 | 能否接着 |
|---|---|---|
| R0–R6 | 发行与预检产物 | 能；构建中断按 F3 |
| L1–L3 | 信号、本机证据目录 | 能；证据目录已建则只能 attach 或接续 [C37] |
| 角色内远端进程被杀 | 打开标记、草稿 | 对账补发不确定回执，计入 15 次 [N03]；该角色不重开 |
| 应答超时、控制端退出、桌面断开 | 回执与应答 | 能：`--attach` 补应答，`--continue` 起第二代 |
| failed（F1 各情形、汇总出错） | 终态 failed | **不能**，要新的修订与负责人裁定 |
| B3 终止之后 | ENDED terminated | 实际上不能（F2 推论） |

## 9 启动前须满足（发行批准之后、第一次访问之前）

1. 负责人对 F1 的决定；若出修订 12，则本走查第 L8–L10 行要按修订 12 重走。
2. 各线审查会话的书面确认（B3 第 3 节第 1 步；F5）。
3. CL812 的上传日志改动或其书面确认 [N05]。
4. R5 远端安装程序写成并经审查。
5. 安装后核对通过（本机与远端）。
6. 正式预检 a–j 通过（F4）。
7. P8 启动留存跑通（建议先在预检前用单独 ID 跑一次）。
8. 执行方读数：D 盘不低于 80 GB [C39]；241 `/home` 可用与按 F1 决定的启动线；远端 `truth_run_01` 不存在；本机 `任务根\truth_run_01` 不存在；H5 大小与 mtime（A3）；日志现读末号与摘要（B2）[C61]。
9. 在 241 只读复跑 CL822 第 B 部分表格检查，逐项等于存档输出 [C64]。
10. 包外监测脚本写成 [C63]。
11. B3 的 RUNNING、LOG_BEFORE、ENDED 三个动作写成脚本，摘要进启动派发。
12. 汇总失败时不读标签的重出报告路径（pre-launch-gate 第 1 节第 11 条）：写一个只读已落盘 15 份结果、调用冻结的汇总函数的工具，先在 N 的合成产物上跑通，摘要进启动派发。
13. 负责人单独决定开始正式访问。

```claims
N01 | nocode | cl286_truth.py（修订 11 候选，摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed）的行号，审查方 14:30-14:45 在设备上逐段打印过；文件名含受保护词，提交检查不允许绑定
N02 | nocode | 审查方 14:40 在设备上用构建器第 17-24 行同一取数逻辑重算候选源集合，16 项，与快照 deployed_sources 相等；快照里构建器与核对器摘要等于现文件
N03 | nocode | 负责人 2026-11-20 12:42 的裁定：不确定的访问计入 15 次授权，发行草稿第 589 行照录
N04 | nocode | 审查方 14:43 经设备桥 df 读到的本机 D 盘可用字节
N05 | nocode | CL812 的上传日志改动，负责人已转达，至 14:45 未见回复
N06 | nocode | 审查方 14:43 在设备上列 access_log_pending 目录的结果
N07 | nocode | 任务根下 v2 绑定文件，审查方 14:44 在设备上重算摘要 a56f5ac16b18e63dc280e6129c90a448761ce69f7a59b1c188aa6e6244347c1f，与草稿构建命令一致；文件名含受保护词，提交检查不允许绑定
N08 | nocode | 本行只说明审查方这次没有读哪些文件，不是对代码的断言
N09 | nocode | cl286_truth.py 第 439 行（RunSession 退出时的终态分类）与第 327-329 行（接续资格只接受三种终态），审查方 14:35 打印过；文件名含受保护词，不能绑定
N10 | nocode | cl286_truth.py 第 89-99 行与第 641-651 行（合成根分支），审查方 14:38 打印过；文件名含受保护词，不能绑定
N11 | nocode | 备选方案的描述，不是对代码的断言
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl531_cl286_full_read\WALK_CL286_20261122_v2.md | 3dc22b5d3271ae818b3c0d1ccafaf60f4a68704229401dcba440ec347f165acb
C03 | sha | T5\cl577_cl286_n_prelaunch\WALK_CL286_N_20261123.md | aae02cec87cf3d8ae41a114ba2bbd4e58bd3db9668a6264ef1b95cc04e9b1839
C04 | sha | T5\cl577_cl286_n_prelaunch\WALK_EVIDENCE_CL286_N_R2C_DELTA_20261123.md | 60831ee12ee1feac583cda9a4164bec8c5e00f3e53a6cd115342430fee10620b
C05 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 7a8902c83176f74eee95d62dd883c6be8f1a4cc6e47e3c81fe91894fb8f4ac1d
C06 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af
C07 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85
C08 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f
C09 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03
C10 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py | 133e343008946fc0c5b92344a931563fdf87446fed8b35b0e7fc18265a4468f4
C11 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4
C12 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_driver.py | 235b396e2d62ad6e8676fc79205e1d656cac52ef7c48bbcb4af863e96353e854
C13 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\p8_startup_versions_query.py | 33e29ac7d28c22c251c0819f3d9653462831ca80633c937cd42a924fc74de49f
C14 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md | 880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0
C15 | sha | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f
C16 | sha | T5\cl286_noise_controls_execution\amendment04_revision11_prelaunch\SOURCE_REVIEW_CANDIDATE_REV11.json | e455c52d8d63e0d87d75445cfa73f1e4177d9a10a14c365606d5cfca15dddff3
C17 | line | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 61 | contains "self.f = h5py.File(guard_path(h5_path), 'r')"
C18 | sha | T5\cl162_policy_pipeline_code\code\inputs\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C19 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py | 41 | contains "if deployed_sources()!=snapshot['deployed_sources']:"
C20 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py | 48 | contains "out.mkdir(parents=True,exist_ok=False)"
C22 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | 16 | contains "assert approval['approved'] is True"
C23 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | 63 | contains "target.mkdir(parents=True,exist_ok=False)"
C24 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\verify_release_revision01.py | 70 | contains "assert {p.relative_to(tree).as_posix()"
C25 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 280 | contains "amendment04_revision11_candidate/amendment04_release_reviewed_rev11"
C26 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 573 | contains "auth = (work + '/' + freeze.name, a.freeze_sha, a.remote_bindings, a.bindings_sha)"
C27 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | 73 | contains "checked(root.parent / 'amendment04_deploy.tar', identity['package_sha256'])"
C28 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 353 | contains "body = Path(path).read_bytes()"
C29 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 78 | contains "for args in (['/getactivescheme'], ['/query']):"
C30 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 255 | contains "access = Access(Toy, receipt, [], expected)"
C31 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | 164 | contains "fd = self.underlying.f.id.get_vfd_handle()"
C32 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 316 | contains "process = process_identity(588710)"
C33 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 334 | contains "with path.open('rb') as stream:"
C34 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 485 | contains "if current['sha256'] != initial_sha or payload.get('id') != identity['run_id']:"
C35 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 367 | contains "raise ValueError('preflight changed authoritative access log')"
C36 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 221 | contains "raise ValueError('sys.executable differs from configured desktop python')"
C37 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 553 | contains "evidence.mkdir(parents=True, exist_ok=False)"
C38 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 74 | contains "info = capacity(paths, evidence, cfg['desktop']['free_bytes'])"
C39 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 118 | contains "80000000000"
C40 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 571 | contains "initial = inspect_journal(log, recover=True)"
C41 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 595 | contains "connection.rpc('launch', request, reconnect=False)"
C42 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 586 | contains "startup_deadline = time.monotonic() + 60"
C43 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 31 | contains "for retry in range(20):"
C44 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_preflight.py | 444 | contains "if cfg['split'] != 'dev' or Path(cfg['launch']['python']).resolve() != Path(sys.executable).resolve():"
C45 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_runtime.py | 186 | contains "if self.record['opens'] != 1 or self.seen != self.expected:"
C46 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 265 | contains "30"
C47 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 495 | contains "ack = append_receipt(log, payload, idempotent=True, existing_ack=old_ack)"
C48 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 69 | contains "end = starts[index + 1].start() if index + 1 < len(starts) else len(previous)"
C49 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 76 | contains "raise ValueError('same receipt key has different authoritative content')"
C50 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 116 | contains "durable_local_record(pending_directory(path) / ('%06d.json' % number), pending)"
C51 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 303 | contains "if len(report['accesses']) != 15"
C52 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 644 | contains "write_json(evidence / 'publication.json'"
C53 | line | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 15 | contains "要防的只有文件句柄相撞"
C54 | line | T5\cl811_cl286_access_discussion\DISCUSSION_CL286_FORMAL_ACCESS_20261130_r2.md | 25 | contains "代码能容忍，规程不能"
C55 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 87 | contains "终止之后若再启动，用新的"
C56 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 97 | contains "再用新的输出目录重建"
C57 | line | T5\cl817_cl286_release_b3_p6\SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md | 76 | contains "从 CL286 修订 09 的正式运行开始适用"
C58 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 267 | contains "24"
C59 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 389 | contains "timeout=60)"
C60 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\cl286_controller.py | 449 | contains "time.sleep(self.transport['reconnect_seconds'])"
C61 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 27 | contains "A3：放行前只读比对 H5 大小与 mtime"
C62 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 99 | contains "每次真值启动后，在 241 只读记录本次真值进程实际的 I/O 调度类别与级别"
C63 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 91 | contains "脚本及渠道在放行前另定，本轮未实现"
C65 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\tests\release_revision01.py | 21 | contains "rel.parts[0] not in ('tests','__pycache__')"
C66 | line | T5\cl286_noise_controls_execution\amendment04_revision11_candidate\amendment04\config.json | 93 | contains "1000000000000"
C64 | line | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 100 | contains "4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57"
```
