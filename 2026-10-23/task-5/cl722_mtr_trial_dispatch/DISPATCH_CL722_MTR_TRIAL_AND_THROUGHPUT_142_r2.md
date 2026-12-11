# CL722 派发：MTR 试训与两项单样本前向吞吐（nuPlan 第 0001 批，142 的 GPU 0），分甲乙两段，中间停一次（r2；同目录不带 r2 的一份被提交检查拒绝，作废）

级别 2 - 写错的代价有两层：试训与 Wayformer 第三颗正式种子同在 142，最坏是使它中断，照已裁的规则同种子从第 0 步重来并披露 [T26]，约四天（估计：150 轮、每轮 5,515 步、每步约 0.42 秒 [T10][T23]）；其次是读数取错，地图方案与评估装批按错的数去定。恢复途径：甲段只做只读、传输与准备，乙段的脚本由审查方读过才放行；试训本身可以重做。
Action: run [T31][T32]
写于 2026-11-28 16:29，审查方（接手交接文件 [T01] 的新审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：交付了 `REPORT_CL711_MTR_MAP_SEGMENT_COUNTS_20261128.md` [T05] 的执行会话。输入：243 上 A 段的产物（位置与摘要见阶段报告 [T07][T08]）；142 上已部署的 UniTraj 源码树与环境；Wayformer 第 0001 批的训练输入（只读，取几百条作吞吐测量）。写入目标：142 的 `/tmp3` 下你新建的任务目录；本机你的任务目录下新建的子目录。下游：负责人裁定地图方案（甲或乙）与评估装批（单样本前向或批量前向）；设计页 r10；MTR 全量构建与正式训练的排卡。可能的花费：142 的 GPU 0 若干段短时占用；243 到 142 约 31 GB 的传输；`/tmp3` 约 31 GB。

## 0 发出条件、分段、服务的句子、通用规定

- **负责人发出本派发，即批准甲段**（第 2 节）：142 与 243 上的只读读数、把 A 段产物传到 142、在你自己的任务目录里准备环境、写验收计划与乙段脚本、一次极小的冒烟。它同时取代裁定 [T12] 里“不批准往 142 传任何数据”一句中关于这一批产物的部分；那份裁定的其余各句不变，142 上仍不建任何输入。
- **乙段（第 3 节，占显卡的各段运行）不由本派发批准。** 甲段交“开跑前交付”后停下；审查方读完你的脚本，另出一份放行文件，由负责人发给你。乙段只运行放行文件点名、摘要相符的脚本。
- 分两段的原因：142 上有一颗被评分的正式种子在训。能使它中断的途径（共享内存、磁盘、内存、信号、被监视程序按名字误认）都在脚本里，审查方要在它们运行之前读到。
- 服务的论文句子：方法部分对 MTR 的描述（31 个对象预算下、地图取到多远的 MTR）；以及“取决于装批方式的数值偏差”这条竞争解释是靠单样本前向从构造上消掉，还是靠换批检查来界定。两件事各等一个裁定，裁定各等本派发取回的读数 [T18][T19]。
- 负责人的原话：“试训派发交新审查会话：同意，你来写交接。”[T02] “Wayformer 的单样本前向吞吐与 MTR 的一并测”是他 11-28 08:52 确认的三条之一 [T03]。第 3 节里标“审查方补充”的各行不是他的话，他发出本派发即一并同意。
- 试训不是被评分的运行。它不登记运行身份，产物不是正式检查点，不进入任何打分；正式训练的确定性偏离与三项条件 [T25] 不适用于它，也不因它而满足。运行目录与文件名里写明 trial，不要用正式运行的命名样式。
- 子代理与工作流可以用；代理的结论由存成文件的脚本重新得出才进交付；交付附代理工具调用的范围记录。
- 核对纪律：现行 v4 [T30]，自 `---` 一行起到文末原样适用。第 0 步照纪律 C 做：对第 1 节我写的每条，指出与之矛盾的文件或读数。
- 包装器按词表拒绝时不改写命令去躲，停下报告。看不懂或拿不准某一条是否触及停下的类别：停下问，不要猜。

## 1 我核过的与没核的

已核实（我打开了原文件或原始输出；行号是本机克隆的，服务器上导入的是换行统一后的部署版，你用部署版核对并写出它的行号）：

1. A 段产物：`0.h5` 与 `file_list.pkl` 的摘要在阶段报告与取回的构建收据里一致 [T07][T08][T09]；15,772 条记录。读取配置见 [T06]。把关记录里原先标为执行方读数的两行（配置差异、构建耗时与优先级），我这次打开了原始输出，与报告相同。
2. 产物里各段的先后就是构建时按距离从近到远的次序：计数任务逐样本核过，次序不符的行 0 [T16]；这一批没有候选段不多于 768 的样本 [T17]。所以每个样本取排在前 256 的段，形状上等于折线上限取 256 时的输入。
3. UniTraj 的 MTR 配置：总批大小 256 [T13]，入口按卡数均分 [T14]；意图点指向自带的 6 秒文件 [T15]。设计页写明先建的这一批做显存与时间测量时用自带文件 [T20]。
4. UniTraj 的训练入口原样有四处会违反第 4 节的约束，原样调用它之前要处理（怎么处理由你定）：它无条件构建验证集 [T33]；非调试模式下接外部日志服务 [T34]；按相对路径自动找检查点续训 [T35]；数据集加载在缓存目录不存在时会重建输入，重建前删除缓存目录 [T36]。另外，文件清单里每条记录存的是构建时 243 上的绝对路径 [T37]，在 142 上打不开。
5. Wayformer 训练线的守护程序（本机副本 [T21]，我读了卡空闲判断与主循环全文）：被中断的运行在**它自己那张卡**空闲后从第 0 步重启 [T22]；卡空闲的判断是显存占用不超过 1,024 MiB 且卡上没有任何人的计算进程 [T27]；第三颗已经起过，守护不会再往 GPU 0 的 MIG 实例上起新的运行 [T28]。监视探测按三个名字模式数进程：`train_entry.py`、`formal_daemon*.py`、`repack_daemon.sh` [T29]。
6. 11-28 12:21 的一次探测输出（执行方工具的读数，我读了原始行）：两颗先训的种子状态为 finished，第三颗 running；GPU 0 上是一个 7g.40gb 的 MIG 实例 [T23][T24]。

没有核、列为你第 1 步只读前置的（[S1] 至 [S8]，见 claims）：第三颗种子现在在哪张卡、进程号与最近一条状态；GPU 0 的 MIG 实例现在是否空闲、显存总量；守护是否还在；142 上部署的守护与探测是否就是本机这两份；`/tmp3`、`/dev/shm`、根分区的容量与空闲，可用内存；142 上 UniTraj 部署树各文件的摘要是否仍是阶段报告所记；MTR 的两个自编算子在 142 上是否已编译、能否导入；243 到 142 之间走哪条路传。

没有读的（不进入上面各条）：MTR 模型代码的训练步与评估出口（设计页的读码结论我沿用，没有重读）；Wayformer 正式训练入口；守护程序里生成配置与起进程的函数；计数报告中段的各张数字表；Wayformer 训练线 11-23 之后除一次探测输出以外的各份记录。

## 2 甲段（发出即批准）：做完交“开跑前交付”，停下

1. **第 0 步**（纪律 C）。
2. **第 1 步，只读前置**，一次读回、一并报告：[S1] 至 [S8] 各项，各带观察时间。读 Wayformer 训练线的状态可以用它已部署的只读探测，不改它；只读本账户的进程与 `nvidia-smi` 所列。
3. **传输**：把 [T07][T08] 两个文件从 243 传到 142 的任务目录。性质见第 4 节第 6 条。传后在 142 上算摘要，须等于收据值 [T09]。传输可以在你写脚本与等放行期间进行。
4. **环境准备**，只在你的任务目录里：若两个自编算子在 142 上没有编译，在任务目录的源码副本里编译；副本里每个 Python 与配置文件的摘要须与部署树相同，差别只许是编译产物。
5. **验收计划**：第 3 节每条性质一行，写明检查脚本（路径、摘要）、对照值来源、一个必须通过的用例、一个只改一个字段必须失败的用例；第一次运行前记下计划摘要。可另加至多三行“未列的性质”。
6. **乙段脚本**：占显卡的每一段各由哪个脚本起、参数是什么，列成清单（路径、SHA-256）。脚本自己判断前置条件（卡的 UUID、卡空闲、输入摘要、写入目录），不符即退出。
7. **一次极小冒烟**（可选，为少一轮工程往返）：在 GPU 0 的 MIG 实例上，批大小不超过 2、不开数据子进程、自带 10 分钟墙钟上限，走通“读产物、整理成批、前向、反向一步”。它不产生第 3 节的任何读数。冒烟前先做第 4 节第 1、2 条的检查。
8. **开跑前交付**：第 0 步结果、第 1 步读数与原始输出路径、传输收据（未传完就写明进度）、验收计划、乙段脚本清单、你对第 4 节第 7 条算出的两个数、前提文件节。然后停下等放行文件。

## 3 乙段要取回的读数（性质；全部在 GPU 0 的 MIG 实例上，各段先后跑，不同时跑）

| # | 性质 | 它保护什么 | 检查必须失败的情形 |
|---|---|---|---|
| R1 | 方案乙（现有产物，折线上限 768）、单卡、批大小取配置里的总批大小 [T13]：短段训练的显存峰值（进程自报的已分配与已保留峰值，另记同一时段 `nvidia-smi` 所见）与每步时间。每步时间分“等数据”与“计算”两部分各报均值与分位数；剔除预热步，段长与剔除几步由你定并写明依据 | 地图方案裁定里剩下的条件“显存与时间排不排得下”[T19]；正式训练的排卡 | 计时在每步耗时已知的人造步上给出已知的数；显存记录在分配量已知的人造张量上给出已知的峰值 |
| R2 | 同 R1，批大小取总批大小的一半（两卡均分时每张卡的批 [T14]）。审查方补充 | 正式训练是一卡一颗还是两卡一颗，现在没有定；两种排法各要一个数 | 同 R1；另：R1 与 R2 的记录里批大小字段不同 |
| R3 | 方案甲的替身：每个样本只取排在前 256 的段（第 1 节第 2 条），其余与 R1 相同。只量显存与每步时间。审查方补充 | 方案乙排不下时要改用方案甲，那时需要方案甲的两个数；现在一并取回，省一轮 | 送进模型的地图张量的折线维是 256，R1 的是 768，记录里各写一行并由脚本比较 |
| R4 | MTR 单样本评估前向每秒多少次：评估态、不求梯度、批大小 1，输入取这一批的训练记录（对象上限 32、折线上限 768）。两个口径分开报：输入已在显存里、只算模型前向；从内存里的单条记录起，含整理成批与搬到显卡。另报批大小 128 时每秒多少个样本（审查方补充，作批量前向的对照）。模型用随机初始化或 R1 结束时的权重均可，写明用的哪一个 | 评估装批在单样本前向与批量前向之间的裁定 [T18]：开发集每颗种子约 256 万次前向，要知道排不排得下 | 计数在次数已知的人造循环上给出已知的每秒次数；显卡上的计时须在同步之后取（不同步时人造的延时步须量不出来） |
| R5 | Wayformer 单样本评估前向每秒多少次：正式训练配置（从正式运行记录下的配置文件只读取得，不手抄字段）、随机初始化、输入取 Wayformer 第 0001 批的训练记录；口径与 R4 相同，另报批大小 128 | 负责人 08:52 确认的一并测 [T03]；Wayformer 的评估装批还没有签 | 同 R4 |
| R6 | GPU 0 的 MIG 实例的显存总量，与 R1 至 R3 的峰值并列 | 峰值离上限多远 | 读回的 UUID 与守护程序里写的那一个 [T28] 不同时，脚本拒绝运行 |

- 批大小 256 在这张卡上放不下（显存不足的报错）时：这是一个读数，不是故障。记下报错原文与当时的显存，不调任何设置去凑，接着做 R2。R2 也放不下，记下后做 R3，然后照常交付。不得为了放得下而改精度、改折线上限、改模型或改每段点数。
- 精度、算子与数据进程数：MTR 的这几项还没有裁定。本次按 UniTraj 入口的默认精度、原核（不换确定实现 [T25]）来量；数据子进程数先按 Wayformer 正式设置的 8 个 [T38]。你另试了别的设置，分开报，不替换上面这一组。
- 不设通过线。六个读数都作描述报告，怎么读由负责人看数后定。

## 4 科学约束（不可改）

1. **不碰 GPU 1 与在训的种子。** 试训只用 GPU 0 的 MIG 实例，按第 1 步读回的 UUID 指定。每段开跑前该实例须空闲（没有任何人的计算进程）；被别人占着就停下报告，不等、不抢。不向任何不是你本任务起的进程发信号；不用 sudo。
2. **在训的种子没有被中断。** 乙段开始前与全部结束后各读一次：它的运行身份、进程号、状态。两次的运行身份与进程号须相同、状态都是 running。不同即停下，立刻报告，不做任何补救动作。
3. **不建输入。** 142 上不运行任何预处理或构建（负责人 11-28 12:02 的裁定 [T12]）。数据加载落进重建分支 [T36] 即违反本条；该分支还会删除目录。
4. **标签。** 产物里的未来轨迹是训练标签，训练步要用它算损失，记为“训练使用”。全程不打印、不落盘任何轨迹数值；损失值可以记录。不读开发集、确认集、留出集与 WOMD 的任何文件；不构建也不读取任何验证集；不算任何预测误差指标，不做任何打分。三颗 Wayformer 正式种子的检查点不打开、不复制。
5. **写入域。** 142 上只写 `/tmp3` 下你新建的任务目录；`/home` 一个字节不写（它已满，且在训的种子正从它导入代码）。已部署的源码树与环境不改、不在其中编译。243 上只读产物。不删任何东西（含你自己的产物与草稿；多余的留着，交付里列出）；本机也不删、不改名。运行的当前目录设在任务目录里 [T35]。
6. **与在训种子共用的盘。** `/tmp3` 是单块机械盘，在训的种子从它读数据。传输限速并降低读写优先级，实际用的速率与优先级写进记录；任务目录所在盘的空闲量在写入前读回。
7. **共用的内存。** 启动任何带数据子进程的运行之前，按张量形状算出试训对 `/dev/shm` 的最大占用（每批字节数、子进程数与预取数相乘），与第 1 步读回的 `/dev/shm` 空闲量一并写进记录。算出的占用超过空闲量的一半，停下问。一半是审查方的保守线，不是登记值，只用来决定停不停。可用内存照同样的办法记一行。
8. **不接外部服务。** 不向任何外部日志或上传服务发数据 [T34]。
9. **进程的名字与寿命。** 你起的任何进程，命令行不得匹配第 1 节第 5 条的三个名字模式 [T29]。每个远端进程自带墙钟上限，到时自行结束；长命令脱离包装器的会话运行、输出写文件、分段留收据，你留在会话里看到它结束。交付前确认本任务在 142 上没有进程、GPU 0 的实例上没有你的占用。你若认为某段必须在你的会话结束后继续跑，停下问。

## 5 要防的失误

(1) 检查不过时改检查脚本或改对照值去迁就；(2) 批大小、上限、UUID、摘要手抄而不是从配置、代码与读数里读出并记进输出；(3) 行号用本机克隆的而不是部署版的；(4) 把“等数据”的时间算进模型的每步时间，或只报合计；(5) 显卡上的计时不先同步；(6) 批大小放不下时自己改设置凑一个能跑的数，却不报放不下；(7) 原样调用训练入口，落进验证集、外部日志、自动续训、重建输入四处之一；(8) 把试训的检查点或日志放进正式运行的目录，或用正式运行的命名；(9) 包装器超时设得比运行时间短（243 上出过两次，输出丢在缓冲区）；(10) 计数或运行挂在后台而会话离开；(11) 为了省时间只量一部分读数而不写明；(12) 第 2 条的前后两次读数只读一次。

## 6 交付与授权

- 乙段做完后的交付：你任务目录下一份带日期的报告，含六个读数各自的表与原始输出路径、每段实际用的设置（批大小、精度、数据子进程数、段长、剔除步数）、第 4 节第 2 条前后两次读数、第 6、7 条记下的数、验收计划、前提文件节、破坏性命令扫描、142 上新留下的文件清单与体积。交付后停下。
- 授权：环境与工程问题（依赖、路径、算子编译、文件清单里的路径改写、数据加载的写法、输出格式、分段方式）在第 4 节约束内自己解决，事后记录。执行方自加的检查是你自己的工具，它出问题不挡交付，照纪律 E 处理并在交付里列出。

```claims
T01 | sha | T5\cl718_rulings_1546_and_trial_training_handoff\HANDOFF_CL718_TRIAL_TRAINING_DISPATCH.md | 2cf4d82a43caefbba3c73690c251a177a3e2a0f3db0d161b0993ea678c8aa13b
T02 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 11 | contains "试训派发交新审查会话：同意，你来写交接。"
T03 | ruling | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 15 | contains "Wayformer 的单样本前向吞吐与 MTR 的一并测"
T04 | sha | T5\cl717_cl711_map_counts_gate\GATE_CL717_CL711_MAP_COUNTS_r2.md | 7d39efb0e38db31e40120eff5114869057fb2da9a95dc3ced24e41dba6bd3223
T05 | sha | T5\cl680_cl678_mtr_pilot_build_exec\cl711\REPORT_CL711_MTR_MAP_SEGMENT_COUNTS_20261128.md | 280fdd8256897f0457438ba498f4c1c47d4174b1e4adc14e4b4cd0c6f403d5cf
T06 | sha | T5\cl680_cl678_mtr_pilot_build_exec\code\mtr_read_config.json | c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b
T07 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 81 | contains "0f8c114949ac6245e3ba0dc0c8006e5c4afc2110ae4b3c5f7dd021e663a7b881"
T08 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 82 | contains "9947dcbda1a44e3675345f0a8925d490a241664dace758979e68815c097f6fe7"
T09 | output | T5\cl680_cl678_mtr_pilot_build_exec\fetched_r2\a\out\build_receipt.json | regex "h5_sha256": "0f8c114949ac6245e3ba0dc0c8006e5c4afc2110ae4b3c5f7dd021e663a7b881" | exactly 1
T10 | line | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | 62 | contains "33,090 = 6 × 5,515"
T11 | sha | T5\cl680_cl678_mtr_pilot_build_exec\REPORT_CL680_CL678_STAGE_A_20261128.md | b5c1ec4ed6d8a3b9f58b97dcfe5287460f6a7fa066121954d24b8f23e12cd29d
T12 | line | T5\cl697_ruling_cancel_b_build_on_243\RULING_CL697_CANCEL_B_FULL_BUILD_ON_243.md | 23 | contains "也不批准往 142 传任何数据"
T13 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 51 | contains "train_batch_size: 256"
T14 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\train.py | 27 | contains "// len(cfg.devices)"
T15 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 24 | contains "cluster_64_center_dict_6s.pkl"
T16 | line | T5\cl680_cl678_mtr_pilot_build_exec\cl711\REPORT_CL711_MTR_MAP_SEGMENT_COUNTS_20261128.md | 168 | contains "rows_order_mismatch"
T17 | line | T5\cl680_cl678_mtr_pilot_build_exec\cl711\REPORT_CL711_MTR_MAP_SEGMENT_COUNTS_20261128.md | 36 | contains "本批 0 个样本 ≤768"
T18 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 199 | contains "列为要取回的读数"
T19 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 65 | contains "峰值显存与每轮时间用短段实测"
T20 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 108 | contains "先建的那一批做显存与时间测量时仍用自带文件"
T21 | sha | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053
T22 | line | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 366 | contains "info.get('restart_pending') and info['card'] not in busy and card_idle(info['card'], own)[0]"
T23 | output | T5\cl471_wayformer_training\records\codex_status_once_20261128_01.log | regex mean 0\.4187 s/step | exactly 1
T24 | output | T5\cl471_wayformer_training\records\codex_status_once_20261128_01.log | regex MIG 7g\.40gb | exactly 1
T25 | line | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 11 | contains "正式训练用原核"
T26 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 29 | contains "同种子从第 0 步"
T27 | line | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 96 | contains "<= 1024 and not others"
T28 | line | T5\cl471_wayformer_training\remote\formal_daemon_v3_2.py | 34 | contains "MIG-1f985427-c4d5-5325-8248-9d6294931ce8"
T29 | line | T5\cl471_wayformer_training\remote\watch_probe_v5_3.py | 185 | contains "training = pids('[t]rain_entry[.]py')"
T30 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
T31 | exec | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\train.py | 1e1cdb74b5c1899f4534b113a01a9f8538ef563579797a8db0d550de66fe96a8
T32 | exec | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
T33 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\train.py | 25 | contains "val_set = build_dataset(cfg, val=True)"
T34 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\train.py | 52 | contains "logger=None if cfg.debug else WandbLogger"
T35 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\train.py | 66 | contains "cfg.ckpt_path = find_latest_checkpoint(search_pattern)"
T36 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 63 | contains "shutil.rmtree(self.cache_path)"
T37 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 145 | contains "file_info['h5_path'] = hdf5_path"
T38 | line | T5\cl471_wayformer_training\RULINGS_2026-11-21_2026_wayformer_training_settings.md | 27 | contains "batch 128，workers 8"
S1 | server | 第三颗 Wayformer 种子现在所在的卡、进程号与最近一条状态 | executor verifies in step 1
S2 | server | GPU 0 的 MIG 实例现在是否空闲、UUID 与显存总量 | executor verifies in step 1
S3 | server | Wayformer 训练线的守护进程是否还在，142 上部署的守护与探测的摘要是否等于本机这两份 | executor verifies in step 1
S4 | server | /tmp3、/dev/shm、根分区的容量与空闲，可用内存 | executor verifies in step 1
S5 | server | 142 上 UniTraj 部署树各文件的摘要是否仍是阶段报告所记 | executor verifies in step 1
S6 | server | MTR 的两个自编算子在 142 上是否已编译、能否导入 | executor verifies in step 1
S7 | server | 243 上 A 段产物两个文件的摘要是否仍等于收据值 | executor verifies in step 1
S8 | server | 243 到 142 之间可用的传输通路 | executor verifies in step 1
```
