# CL784 只读走查（r2；不带 r2 的一份落成旧稿并被提交检查拒绝，作废）：Wayformer 正式账本与证书账本的生成路径、打分路径，以及计划要求的 31 槽版程序清点

Tier 1 - 写错的代价是按不对的代码事实去写 Wayformer 账本的实现规格，错一轮或在账本建出之后才发现装批或槽数不符；恢复途径是规格派发前审查方对本走查逐条核对。
Action: read-only
写于 2026-11-30 01:50，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即最近交付 `cl471_wayformer_training\REPORT_CL665_142_READONLY_STOP_20261127.md` 的会话 [C01]。核对纪律 v4 照附 [C02]。负责人 11-30 01:45 同意由本会话发这份只读走查。

## 0 为什么要走查

负责人 01:29 签了 Wayformer 修订 03 r10 [C03][C04]：正式账本窗内按账本顺序连续满 128 个一组、末组为余数、不跨窗、不加陪同行（第 1 节第 1 条）；另建单样本前向的证书账本；开发集第一次登记打分的同一次访问里，先完成正式打分并落盘，再给证书账本打分；访问里写下逐动作损失与收益、每个损失的误差半径（第 5A 节第 2 条），以及两份账本各自的逐窗最佳动作（第 4 节）。下一步要写给执行方的实现规格，规格里的约束要落在真实代码上，所以先请你把现有代码走一遍。计划 v1.0 第 136 行要求所有沿用的、写死 AutoBot 槽数等常数的冻结程序都绑定 Wayformer 版本 [C05]；Wayformer 线的路线清单记着“31 槽版的账本与分析工具：没查”[C06]。

## 1 科学约束（不许碰的）

1. 不读任何标签。开发集 H5（241 上，内含中心真值）、留出集、确认集、WOMD 评估标签：不打开、不哈希、不列数据集内容。要引用开发集 H5 的身份，只引已有记录里写下的摘要，并注明出处。
2. 不运行任何前向、打分、训练、测速；不改任何代码；不在任何服务器上写文件。只在本机你的任务目录里写报告与原始输出。
3. 不干扰 142 上在跑的种子 20261008 训练：/tmp3 上只读代码、配置与记录类文件（.py .sh .json .yaml .md .txt），不读数据目录（data、repack、train、formal_tmp、xfer 及任何 H5 所在目录）。
4. 读取范围（CL665 那次越界的教训，按位置限定，不靠自觉）：
   - 本机 T5 下：`cl471_wayformer_training`、`cl443_wayformer_plan_v0_3`、`cl447_wayformer_train_h5_build`、`cl491_wayformer_dev_h5_host`、`cl704_wayformer_line_roadmap`、`cl779_wayformer_amendment_03_packing` 中的修订 r10 与签字记录两份，以及计划第 136 行点名的各程序所在的代码目录 [C05]（cl131 工具包，CL137、CL143、CL152、CL155、CL158、CL160、CL162、CL168、CL169、CL172、CL173、CL176、CL240、CL244、CL253、CL259、CL286、CL290 的代码与冻结记录）。
   - 142、241 上：你自己的记录里已经出现过的代码树与工具目录。
   - 递归搜索只在上面这些目录里做；任何路径名含 `DEV_TRUTH`、`truth`、`sealed`、`heldout`、`confirmation`、`judgement` 的文件或目录不打开、不列。
   - 要越出范围才能回答的问题，写进报告的“需要但未读”一栏，不去读。
5. 有不懂、或按本派发会碰到上面约束的，停下来问，不猜。

## 2 要交付的（每条事实带 `file:line` 或原始输出行；凡是你的推断，标“推断”）

1. **三颗种子的状态。** 20261006、20261007：终态记录、完成的轮数、末轮检查点路径与它在记录里的摘要；20261008：最新完整检查点编号与时间（读监视记录，不碰训练进程）。都标“执行方读数”。
2. **正式账本的生成路径。** 从“加载末轮检查点”到“账本落盘”逐步列：每一步的输入（来源、主机、记录里的摘要）、代码（路径、函数、行号）、是否已冻结。必须覆盖：
   - 动作列的构造（原生 1 条、每个占用槽的删除、31L 条替换的次序），与计划第 305 行对照 [C08]；
   - 分批函数：现有代码怎样切批，修订 r10 第 1 节第 1 条 [C03] 的装批能否用现有参数直接得到，若不能，差在哪一行；
   - 账本头里是否绑定批大小，与登记“账本把批大小绑定进头部，批次不跨窗口”的要求 [C07] 对照；
   - 存下的字段与计划第 308 行对照 [C09]（每动作 6×60×5、六模态概率、Top-1 身份；“取首个最高，保留原序”在哪一行实现）；
   - 这条路径上每一处写死的 K=14、15 槽、AutoBot 计数或种子（file:line）。
3. **证书账本。** 同一条路径把批大小设为 1 能否生成证书账本；哪些地方随批大小变（头部、文件名、摘要断言、计数断言）。
4. **打分路径。** 登记的打分代码从“账本 + 标签”到逐动作损失与收益的调用路径：标签从哪个入口读（是否经 check_split）；逐动作损失现在是否落盘、在哪里算；这段计算的数据类型与运算链（只报代码事实：哪些量是 float32、哪些是 float64，求和与相减各在哪一行，不必推导误差界）；逐窗最佳动作、并列与弃权在哪一行判定；现有入口能否在同一次运行里依次给两份账本打分（只报代码结构，不评价可行与否）。
5. **第 136 行清单逐项 [C05]。** 每个程序：路径与 SHA-256；是否写死槽数、槽布局、换入数、L 分层、m、种子或计数（file:line）；是否已有 Wayformer 版本（路径与 SHA-256），没有就写“没有找到”，并写明在哪些目录里找过。
6. **第 327 行的标签前验收 [C10]。** 逐项（H5 身份、相同锚点、无标签 S0 与动作身份、列与折表、压紧与置换测试、K=31 逐窗计数与数据依赖常数、测速名单摘要）写现有工具的路径或“没有找到”。
7. **前提一节。** 照核对纪律 v4 的格式：由共享扫描脚本从会话记录生成的基础清单（打开、运行、写过的文件；服务器命令及其 SSH 记录的位置），每行标前提 / 背景 / 工具；“预期但缺失”子清单；没有前提行支撑的陈述列为孤儿 [C02]。

## 3 交付形式

报告 `REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130.md` 与摘要清单、原始输出，放在 `T5\cl471_wayformer_training\` 下。不需要验收计划之外的测试；不写建议，除非某个代码事实与修订 r10 或计划原文冲突，那时写明冲突的两处原文。

```claims
C01 | sha | T5\cl471_wayformer_training\REPORT_CL665_142_READONLY_STOP_20261127.md | 38f571bb246c17769a9f3912678e7b610a9a6968acb3f0f777866b99dfc88b4c
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C04 | sha | T5\cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md | f2dd26e597e79203137666ad1dbd42e22b918b61ef6ba938b73c63de90e7b39d
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "For Wayformer, bind model-specific versions of every frozen program reused by this plan"
C06 | line | T5\cl704_wayformer_line_roadmap\ROADMAP_WAYFORMER_NUPLAN_LINE_20261128.md | 17 | contains "开发集的 31 槽输入、31 槽版的账本与分析工具"
C07 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 143 | contains "账本把批大小绑定进头部，批次不跨窗口"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 305 | contains "每窗账本 1 条原生、n_occ 条实际删除、31L 条替换"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 308 | contains "取首个最高，保留原序"
C10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "逐种子使用固定末 epoch"
```
