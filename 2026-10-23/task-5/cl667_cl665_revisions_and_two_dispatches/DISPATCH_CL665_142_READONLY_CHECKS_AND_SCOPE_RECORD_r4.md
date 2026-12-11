# CL665 派发：142 上的四项只读核对（甲部），与 CL649 摸底会话的子代理范围记录（乙部）

级别 1 - 写错的代价是按没核实的 MTR 代码副本、没实测的显存或不对的数据位置去安排 MTR 训练，白费若干天；恢复途径是 MTR 训练启动前的放行检查再核一次。
Action: read-only
写于 2026-11-27 21:14，审查方（按交接 [C01] 新开的审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：甲部给最近交付了 `REPORT_CL471_CL591_LAUNCH_01_20261123.md` [C02] 的执行会话；乙部给交付了 `REPORT_CL649.md` [C03] 的 Claude Code 会话。两个会话各做自己的一部，另一部不必读。输入：本文件所列绑定文件。写入目标：各自任务目录下新建的 `records\` 文件与一份报告；142 上不写任何文件。本文件取代 `T5\cl665_third_model_142_checks_and_ndpnet\` 下的 r2 稿：把关记录 [C19] 核对表第 3 项指出 r2 自相矛盾（甲 0 说 `/tmp3/thsxw_wf` 只列一层名字，甲 1 又要报 `du` 的大小），是审查方的错；本稿删去 `du`，另按该记录第 4 项加一句提醒。r2 没有发给任何执行会话。同目录的 r3 稿把计数输出的位置误写成“本目录”，也没有交出，以本稿为准。下游：负责人据此定 MTR 的槽数、是否共卡、MTR 训练数据从哪里来。可能的花费：会话额度；142 上若干条只读命令。

## 0 发出条件、服务的句子、通用规定

- 负责人发出本派发即批准下列只读核对。本派发不批准任何启动、停止、写入、删除、搬运数据。
- 服务的论文句子（三模型摸底派发第 0 节，把关记录转引）：“固定预算下事后挑选对象的收益空间不可靠，以及其背后的机制，在五个模型上成立，其中两个模型的代码不来自 UniTraj。”[C04] 这里要查清的是：MTR 在 142 上训练时装载的代码是不是我们读过的那一份；142 的卡够不够；计数与建数据所需的截断前场景在不在 142。
- 负责人原话：“MTR如果只像Beyond Accuracy那样每个种子只训练40个epoch的话，可以在142那台，用A100训练，显存够的情况下，说不定还能和wayformer的训练共卡。”[C05]“问题A的对象统计数我觉得可以做，去看看槽数 K 决定还有没有对象可换。”[C06]
- 子代理与工作流可以用。代理的结论不直接采用：进入交付的每一点由存成文件的脚本重新得出，并打印观察值与对照值；交付附代理工具调用的范围记录（次数、工具、点名路径之外的调用）；代理同样受下面的检索范围与服务器安全约束。
- 核对纪律：现行 v4 [C07]，自 `---` 一行起到文末原样适用。
- 第 0 步照纪律 C 做：先核本文件旁的 CLAIMS 回执，再对本文件里审查方的每条理由指出与之矛盾的文件或观察到的状态。
- 看不懂或拿不准某一条是否触及停下的类别：停下问，不要猜。

## 甲部（142，只读）

### 甲 0 科学约束（不可改）

1. 不读、不列、不打开任何受保护的评估标签、分数、封存文件；不读任何数据文件的内容（场景、H5、检查点），本部只读代码文件、目录名与 `nvidia-smi` 的输出。
2. 不向任何进程发信号，不启动、不停止任何进程，不改任何在跑训练的环境、文件或优先级；142 上不写文件，输出由本机 SSH 记录保存。
3. 检索范围（纪律 D）：142 上点名的路径是下面甲 1 的源码树、训练用解释器环境里 `scenarionet` 包自己的目录、以及 `/tmp3/thsxw_wf` 这一层的名字（不递归）。别的路径不列、不搜。

### 甲 1 第 1 步的前提（服务器事实，只读核实后一并回报）[C08]

本机记录给出的位置都是 11-21 至 11-23 的记录，现状以你读到的为准；与记录不符就照实报，不算停下的理由，除非它使下面某项做不了。

- 142 上 Wayformer 正式入口所用的 UniTraj 源码树，本机记录写的是 `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch` [C09]。请确认：它存在；训练用解释器解析 `unitraj` 得到的正是这棵树（给出原始输出；用不导入包的方式解析，例如查找模块规格，免得在共用的卡上初始化别的东西，具体怎么做由你定）；同机是否另有别的 UniTraj 树（只报你本线已知的，不为此去搜）。
- 训练用解释器环境里有没有 `scenarionet` 包；有则报它的目录、版本或提交。没有就报没有，不安装。
- `/tmp3/thsxw_wf` 这一层的目录名。本机记录：142 上有 Wayformer 的 20 根训练 H5（已按 31 个周围对象截断）[C10]；本机记录里，nuPlan 开发集的截断前场景清单用的是 241 上的路径 [C11]，WOMD 训练转换场景的写入域在 241 的 `/mnt/evo/thsxw/womd_train/` 下 [C12]；nuPlan 训练集的截断前场景库在哪台，审查方这次没有查到出处。请报 142 上有没有截断前的场景库（ScenarioNet 转换结果，nuPlan 训练、nuPlan 开发、WOMD 训练三类分别报有、没有或判断不了，并给目录名）：凭这一层的目录名与你本线已知的用途判断，不进入这些目录、不打开其中的文件、不做 `du`；另报 `/tmp3` 的 `df` 一行。

### 甲 2 四项核对：性质、它保护什么、什么情况下检查必须失败

| # | 性质 | 保护的约束 | 检查必须失败的情形 |
|---|---|---|---|
| A1 | 清单 [C13] 所列 39 个相对路径，在甲 1 那棵树下各有一个文件，逐个算 SHA-256，与清单同名行逐行比对，逐行报相同或不同。 | 我们对 MTR 名单、掩码、算子的全部读码结论都取自上游提交 dea7c744 的文件；142 上装载的若不是同一字节，这些结论不能直接用于 142 上训练出的模型。 | 把清单里任一文件拷到你自己的本机草稿目录、改一个字节后拿去比，该行须报不同。 |
| A2 | 同一棵树下 `unitraj/datasets/base_dataset.py` 的 SHA-256，与 241 上 AutoBot 线装载的那一份（本机记录里 142 的入口导入测试当时读到的也是它 [C14]）是否相同。 | 名单选取（先剔除历史全无效的对象，再按历史最后一帧到中心的距离取前若干个）就在这个文件里；对象数计数用的 N 的定义要与 142 上实际训练会用的名单代码一致。 | 同 A1 的改一字节反例。 |
| A3 | 读 `scenarionet` 的 nuPlan 转换器代码，回答：转换结果里每条车道是否带左、右边界；若带，边界是以折线给出，还是以“在中心线上的起止下标”给出；各引文件、行与原文。 | NDPNet 的地图节点要用车道边界；这决定 NDPNet 以后接 nuPlan 的工作量估计是否可靠。只读代码，不需要数据。 | 你引的行由脚本从文件取出并与你写的原文逐字比对；手抄一处改动须被脚本报出。 |
| A4 | `nvidia-smi` 读一次：每张卡的型号、总显存、当时已用显存、时间戳；本账户在各卡上的进程数。 | 负责人说的共卡要凭实测的 MTR 峰值显存加余量来定，不凭估计；这次只取卡的一侧读数，不做任何决定。 | 解析脚本在一份你手工删掉一张卡的已存输出上须报卡数不符。 |

说明两点，免得白停一轮：

- 清单 [C13] 是上游文件的摘要。其中 `unitraj/datasets/base_dataset.py` 一行在我们打过补丁的树上会不同（差一处取进程数的写法，把关记录第 5 节 [C15]）；`unitraj/configs/config.yaml` 也可能因本线改过配置而不同。这两行报“不同”是要你照实报的结果，不是纪律 A 第 8 类；别的行若不同，同样只报不处理。A2 另与 241 的那一份比，那一份的摘要由你的脚本从本机文件 [C14] 读出，不手抄。
- 对象数计数这次不在 142 上做。nuPlan 开发集 2,915 个窗口的逐窗 N 已有登记的 7a 工具输出，审查方已用它算出 K 取 14、31、63 的结果（`T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt` [C16]）。WOMD 评估窗口的计数另有一份给 241 的只读派发，不归你；训练集的计数不做。

### 甲 3 你写验收计划

每条性质一行：检查脚本（路径、SHA-256）、对照值及其来源、一个必须通过的用例、一个只改一个字段且必须失败的用例；第一次运行前记下计划的摘要。可另加至多三行“未列的性质”，各写明它防止什么损失。计划随交付一起回来，不单开一轮。

要防的失误：(1) 算的是另一棵树（例如 `src_patched`）而不是训练解释器实际解析到的那棵；(2) 取文件时改了换行或编码再算摘要；(3) 凭文件大小或修改时间报“相同”；(4) 为找文件做了点名范围之外的递归检索；(5) 把甲 1 里本机记录的旧位置当成现状写进报告而没有当场读；(6) 检查不过时改检查脚本、对照值或范围去迁就。

### 甲 4 交付与授权

- 交付：你任务目录下一份报告（文件名自定，带日期），含甲 1 的回报、A1 至 A4 的逐行结果与原始输出路径、验收计划、前提文件节、破坏性命令扫描。交付后停下，已获批的观察与监视照旧。
- 授权：环境与工程问题在甲 0 的约束内自己解决，事后记录；142 上首条命令是 `nvidia-smi`；不用 sudo；不碰别人的进程与文件。

## 乙部（本机，CL649 摸底会话）

把关记录第 7 节第 4 处 [C17] 的决定是：那次打到 `repos\` 整个目录的子代理检索不算越出纪律 D，不补救、不重做；另请补一份只读的范围记录。扫描输出自报子代理记录不在覆盖内 [C18]。

- 性质 B1：四个子代理各自的会话记录，各跑一次共用扫描脚本（`T5\cl637_reviewer_tools_v4\scan_session.py`），交回每个代理的工具调用次数、所用工具、打开与检索过的路径。保护的约束：纪律 D 的检索范围；有没有调用落到本任务目录之外，目前只有转述。必须失败的情形：对一份空记录运行，脚本须以非零退出。
- 性质 B2：把四份输出里出现的路径逐条归为“本任务目录内”或“之外”，由存成文件的脚本归类并打印两类的条数；“之外”的逐条列出命令、范围与输出里出现了什么。必须失败的情形：往一份输出的拷贝里加一条任务目录之外的路径，归类脚本须把它列进“之外”。
- 子代理的记录若已不在（会话结束后被清理）：给出列目录的命令与输出，报“应有却不存在”，不要从别处重建。
- 约束：只读自己会话与子代理的记录、本任务目录；不连服务器；不动 `repos\` 的工作树。
- 交付：`T5\cl649_three_model_tech_survey\` 下一份新文件名的范围记录，附验收计划与前提文件节。交付后停下。

```claims
C01 | sha | T5\cl662_third_model_two_items_handoff\HANDOFF_CL662_TWO_ITEMS_r2.md | 09d2d63ae59749c5f069aea633e17eb87317acdb82087b555b829634182d9381
C02 | sha | T5\cl471_wayformer_training\REPORT_CL471_CL591_LAUNCH_01_20261123.md | 75e42061394f6e3dd3f867d77394d1a1df71c85a6ebe97acdc2eed24905ca2c9
C03 | sha | T5\cl649_three_model_tech_survey\REPORT_CL649.md | 76c373ca68e8d2e26807ccc04ef9d8d835f245b08d6b60316e2364504361624d
C04 | line | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 9 | contains "在五个模型上成立，其中两个模型的代码不来自 UniTraj"
C05 | line | T5\cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md | 16 | contains "可以在142那台，用A100训练，显存够的情况下，说不定还能和wayformer的训练共卡"
C06 | line | T5\cl656_third_model_line_handoff\HANDOFF_THIRD_MODEL_LINE_20261127.md | 18 | contains "问题A的对象统计数我觉得可以做，去看看槽数 K 决定还有没有对象可换"
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | server | 142 上源码树、scenarionet 包、/tmp3/thsxw_wf 一层目录名与截断前场景库的有无 | executor verifies in step 1
C09 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 5 | contains "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch"
C10 | line | T5\cl471_wayformer_training\ENTRY_DIFFERENCES.md | 52 | contains "/tmp3/thsxw_wf/repack/lzf/"
C11 | line | T5\cl135_seed2_formal_labelfree\results\sevena\cl78_config.json | 12 | contains "/home/thsxw/cl131/formal_s20261007/sevena/dev_scene_manifest_241paths.json"
C12 | line | T5\cl208_womd_train_full_data\REPORT_CL208.md | 186 | contains "/mnt/evo/thsxw/womd_train/cache_v1/"
C13 | sha | T5\cl654_cl649_report_gate\UPSTREAM_dea7c744_MTR_FILE_DIGESTS.sha256 | 461cbe00862568ea24d9458cf8a5f073dced50c2c86d55e9601bc952e601967d
C14 | line | T5\cl471_wayformer_training\raw\t1_imports.txt | 7 | contains "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
C15 | output | T5\cl654_cl649_report_gate\SERVER_VS_UPSTREAM_base_dataset_run1.diff.txt | regex load_data_workers | exactly 2
C16 | sha | T5\cl665_third_model_142_checks_and_ndpnet\DEV_WINDOW_COUNTS_BY_K_run2.txt | 1f4cb639cdc6a4e2cc948fdde6f6e23ad1c775bbae02324312e1e16d3bd8f3e2
C17 | line | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 187 | contains "另请执行方补一份只读的范围记录"
C18 | line | T5\cl649_three_model_tech_survey\records\scan_session_final.txt | 6 | contains "subagent sidechain: 0"
C19 | sha | T5\cl666_cl665_delivery_gate\GATE_CL665_DELIVERY_r2.md | ac3cf2e936ef647eb5a04927312f21e98a6317046bef002c9f6e3bb4f96a74b0
```
