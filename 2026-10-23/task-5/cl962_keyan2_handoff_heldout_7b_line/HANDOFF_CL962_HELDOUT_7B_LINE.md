# 交接：新会话「留出线7b」（nuPlan 留出录制第二轮：从现在到 7b 批准之前的全部准备）

级别 1 - 写错的代价是新会话按不准的现状排工作，或越界碰到留出数据；恢复途径是按本文件所列原件重核。本文件不放行任何运行、访问、派发、封存或 7b 批准。
Action: none
写于 2026-12-05 13:35，统筹会话「科研（2）」。T5 = `D:\Codex\2026-10-23\task-5`。现行 skills 发布与工具见环境说明 [C01]；提交检查自 12-05 起用其中所列的 v6。[N01]

## 0 你是谁，做什么

- 会话名：留出线7b。负责人按这个名字称呼你。[N01]
- 由来：负责人 12-05 13:32 在统筹会话里对“nuPlan 留出线（7b 入口）仍没有负责会话”一条的答复，原话：“这个请你调用research-core写一份派发和交接给一个新会话负责”。本件就是给你的派发与交接；原话取自统筹会话的消息，台账随后补记。[N01]
- 你是这条线的负责会话：读懂管辖文件，查清 7b 批准之前每一项凭据的现状，给执行方写派发，把关它们的交付，把需要负责人裁定的事整理好交给他。统筹「科研（2）」看你的把关结论，并处理跨线的事。[N01]
- 7b 是什么：留出登记规定，7b 获批之前不读取、不列出留出数据或结果 [C02]；7b 的批准须核一张凭据清单，共 13 项 [C03]。7b 批准、标签连接都是一次性动作，由负责人单独决定；请他批准之前先交 skill `pre-launch-gate` 的两份文件。[N01]
- 你不做的事：不连服务器（服务器现状一律写执行方读数）；不改已冻结或已发出的文件；不替别的线把关。[N01]
- 回复负责人用中文；skill 与论文用英文。每个判断标明已核、凭记忆或推断；每次回复列出读了什么、没读什么。[N01]

## 1 第一步之前：一定不能打开的东西

下面的规则从你的第一条命令起就适用，列目录、grep、cat、读取都算“打开”。这一段从统筹的交接 [C04] 逐字抄来。[N01]

```text
A. 名字里含下列任何一词的文件或文件夹，一律不打开、不列内容、不 grep：
   truth  真值  sealed  封存  DEV_TRUTH  confirmation  judgement
   以及 T5 顶层所有以 _s 结尾的文件夹，和编号后紧跟 s 的文件夹（形如 clNNNs_*）。
   即使只是把这样的路径和别的路径放进同一条 ls 命令，整条命令也会被系统拦下
   （12-04 上午旧会话把 cl809_cl286_truth_access_handoff 放进一条 ls，被拦）。

B. 两个访问日志，不打开：
   T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
   T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md

C. T5 顶层命中 A 的文件夹（2026-12-04 按名字列出，不含其内容）：
   cl147_fix_confirmation
   cl240_placebo_truth_and_round2
   cl376_check_cl286_truth_transport
   cl411_gate_heldout_confirmation_cl286_resolution02
   cl623s_sealed  cl625s_sealed  cl628s_sealed  cl633s_sealed  cl634s_sealed  cl638s_sealed
   cl644_third_model_judgement
   cl655_mtr_determinism_sealed
   cl661_mtr_determinism_sealed_packet_writer
   cl666_mtr_determinism_sealed_r4_writer
   cl688_direction_reading_sealed
   cl701_planted_signal_sealed
   cl712_batch_position_own_judgement
   cl719_planted_zero_seeds_own_judgement
   cl728_planted_signal_sealed_probabilities
   cl752_supp07_judgement_s
   cl758_seal_transfer_s
   cl768_cl417_eval_sealed_s
   cl779s_reviewer_judgement
   cl785s_cl739_final_review_judgement
   cl791s_cl739_diff_confirm_judgement
   cl793s_cl739_confirm2_judgement
   cl799s_cl417_pc_s
   cl802s_permutation_control_judgement
   cl805s_amendment04_review_judgement
   cl809_cl286_truth_access_handoff
   cl813s_cl417_pc_criterion_judgement
   cl814s_cl417_pc_r3_confirm_judgement
   cl816s_cl417_pc_r5_confirm_judgement
   cl819s_rev09_review_judgement
   cl825s_cl286_rev10_confirm_judgement
   cl832_s1_line_own_judgement
   cl834s_cl417_pc_fail_s
   cl835s_cl286_rev11_confirm_judgement
   cl846s_cl286_rev11_release_judgement
   cl851s_cl286_fable_rev12_judgement
   cl866s_cl286_process_prior
   cl866s_s11_private

D. 名字没命中 A、但内容是封存判断的文件夹，同样不打开：
   T5\cl840_cl417_coordinator_view
   T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01

E. 服务器侧：你不连服务器；服务器现状一律写“执行方读数”。
   不对正在运行的训练发信号或改动；不用 sudo；不碰别人的进程和 nvidia-cuda-mps-server。
   WOMD 评估分片在 WOMD 访问讨论之前不得离开 241，也不放 lab drive。

F. 搜索方式：
   不在 T5 根目录或 cl8* 之类的通配范围做递归 find / grep / ls -R（会超时，也会碰到上面的目录）。
   只在点名的子文件夹里列，并加 timeout；或用 T5 索引 find_t5.py（快照停在 11-28，之后的文件查不到）。

G. 文件夹权限只申请 D:\Codex\2026-10-23\task-5，不申请更大范围。设备端不能删除文件。
   已交付或已发出的文件不改，改正一律出新文件名。
```

本线另外三条：[N01]

- 留出数据、切分清单、留出结果，在 7b 批准之前不读、不列 [C02]。你写的任何派发都要把这一条写成约束。
- 留出登记所在的文件夹 `cl413_rulings_1635_freeze_heldout` 里有一个名字带受保护词的文件。不要对这个文件夹做 ls；按下面给出的完整文件名直接读冻结件。统筹 12-05 写本件时对它做了一次 ls，列出了那个名字（没有打开），记为统筹的错。[N01]
- T5 顶层名字里带 heldout 的文件夹有几个同时带受保护词（见上面 C 条的清单），同样不开。[N01]

## 2 管辖文件（先整份读完，再做别的）

- 留出登记 v1.0 冻结件 [C05]：`T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`。数据边界与先后在 L27 [C02]；解封前须冻结、须完成的清单是第 9 节，其中 7b 的预算、账本与批准一条在 L185 [C06]；7b 凭据清单在 L286 起 [C03]。第 9 节各条的“已完成、未核、未完成”是 11-20 冻结时的状态，不是现在的状态。[N01]
- 留出登记 v1.1：版本页冻结件 [C07] 与位移份额补充冻结件 [C08]，都在 `T5\cl943_keyan2_heldout_v1_1_freeze`，12-05 冻结并推送。补充要求 7b 之前脚本定稿并记摘要、七项核对全部跑通 [C09]。7b 引用的是 v1.1 版本页及其摘要。[N01]
- 暴露设计的冻结件及其修订：登记把“暴露检验的 dev 部分先完成”列为前置，是凭据清单的一项 [C10]。它的版本与路径我没有核，请从登记的引文与台账里找原件。[N02]
- 现行检查纪律、派发写法：skill `research-core`、`executor-dispatch-writing`、`delivery-gate-procedure`、`pre-launch-gate`，按名字调用。[N01]

## 3 已知的现状（每条注明来源；标“未核”的由你核）

1. 位移份额的五个模块与七项核对：把关方「模态翻转做强」的结论是收，以 `T5\cl949_heldout_v1_1_scripts\exec_r2` 这一套为准 [C11]；四个生产文件的摘要见声明块 [C12][C13][C14][C15]。统筹用独立探针复核过第 7 项与权重核对（已核）。[N01]
2. 这套模块接入 7b 时要带上的事项，两份把关记录合计七条 [C16][C11]：门槛与四种位置的读法不在模块里；聚类带是新写的实现，开发集上没有可对照的数值，接入时先在无标签或合成数据上与入口的实现对一次；封存清单自身的摘要由入口记账；位移的计算函数只在替身数据上跑过；输入出错的失败与三项核对的失败要在封存件里分开记；权重须是双精度下按登记算出的；真实权重是否过新加的权重核对没有核过，接入时先在无标签数据上过一次封存入口。原文在两份把关记录里，以原文为准。[N02]
3. 盲终拟合与无标签套用入口（凭据清单的一项 [C17]）：台账记 11-21 入口代码 v5 冻结，在快照 L459 [C18]；文件夹 `T5\cl449_heldout_blind_fit_entry`。真实拟合是否做过、封存物是否齐，未核。[N02]
4. 暴露检验：负责这条线的会话 12-05 12:52 在研究日志里记了两对种子的主分析终局，并写明 tight/wide 普查及剔窗结果仍待交付、不能记成 dev 部分全部完成；它的复核记录见 [C19]。这是那条线的记载，统筹没有把关，也没有读原件。它是否满足凭据清单对暴露的要求 [C10]，由你对照冻结的暴露设计来判断。[N02]
5. 留出集账本：台账 11-28 的记载是还没有生成，在快照 L2056 [C18]；另有一项没有裁定的事——留出集是否在 7b 里另加一份单行前向账本（台账快照 L2265、L2270、L2926 [C18]）。[N02]
6. 日级带的薄调用层（凭据清单的一项 [C20]）：位移份额三项的调用层在上面第 1 条的模块里；登记原有的十二项目录的调用层是否已有实现与合成数据端到端测试凭据，未核。[N02]
7. 其余凭据（依赖诊断 D2 的执行与审定、难度挑窗参照的封存、第三模型与 Wayformer 次要复现方案的锁定回执、启封前须补办的登记、账本保留项目及预算、整份重建的四项绑定、封存次序记录、未读未列声明、批准记录）：现状全部未核。[N02]

## 4 你的第一步

1. 调用 skill `research-core`，读环境说明 [C01]。[N01]
2. 整份读留出登记 v1.0 冻结件、v1.1 两个冻结件，写阅读记录。[N01]
3. 读台账里与本线有关的条目。台账是 Google 文档，读法见 skill `delivery-gate-procedure` 第 0 节；12-05 10:23 的全文快照在 [C18]，其后的条目要读在线文档。检索词：7b、留出、盲终拟合、暴露。[N01]
4. 做一张 7b 凭据现状表：13 项各一行，写清工件在哪、摘要、日期、现状（齐、缺、未核）与依据的文件和行。能从 PC 上的文件核的当轮核完；要服务器读数的，列成给执行方的只读问题。[N01]
5. 把表交负责人，并附你的决定：缺的各项按什么次序补、各由哪个执行会话做、哪些要他裁定。执行会话的归属从各工件所在文件夹的最近交付报告里找，不凭名字推断；找不到的请负责人指定。[N01]
6. 之后才写执行派发。写任何依赖现有管线的规则之前，先让管线的负责会话或执行方按实际代码走一遍；期望值与应失败情形由执行得到，不手写。[N01]

## 5 约束与提醒

- 负责人的两条目标（原话在 skill `research-core` 第 0 节）：在保证论文结论质量的前提下尽量快；工程问题在科研里等于零进度。7b 之前的准备大多是工程，派发只写要守的科学约束，工程问题授权执行方在约束内自己解决。[N01]
- 负责人 11-20 定过“暴露先于留出”的次序并保留它（台账快照 L246、L262 [C18]）。7b 其余条件齐了而暴露部分未完时怎么办，是他的决定，不是你的。[N02]
- 写冻结类文本、裁定记录、冻结或放行建议时，抬头写 Kind 行，数字与负责人的原话逐个绑声明；这是 12-05 启用的 v6 的要求，见环境说明 [C01]。[N01]
- 留出读取只有一次。凡是读取之后不能重来的环节（封存、标签连接、读取后的核对），都要先在无标签或合成数据上按真实次序走通。[N01]

## 6 统筹写本件时读了什么、没读什么

读了：留出登记 v1.0 冻结件的章节目录、L27、第 9 节各条的标题行、L286 至 L302；v1.1 补充冻结件全文（12-05 凌晨与上午）；两份把关记录（CL952 的前 60 行与第 6 节，CL953 全文）；台账快照里含 7b 的各行的开头；研究日志末尾暴露线 12:52 的条目。[N01]

没读：留出登记 v1.0 的其余正文；暴露设计冻结件及其修订；盲终拟合入口的规格、代码与交付报告；暴露线的终局原件与复核记录正文；12-05 10:23 以后的台账（除统筹自己写的条目）。第 3 节第 3 至 7 条因此只是线索，不是结论。[N01]

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C04 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C05 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "7b 预算、账本和批准"
C07 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C08 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C09 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 102 | contains "7b 之前：脚本定稿并记摘要，七项全部跑通"
C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 294 | contains "冻结暴露设计版本与 SHA-256"
C11 | sha | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 080369f0d5bd1fd698c65f76265559b66e57d049ee79638af67aff6535794342
C12 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C13 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1
C14 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66
C15 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C16 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C17 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 290 | contains "盲终拟合与无标签套用入口的版本及 SHA-256"
C18 | sha | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2854fa90d1f0866c827724ae662ec830b5d8eb472e5da472e5d94bc89eaca5f8
C19 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 297 | contains "日级带薄调用层的版本与 SHA-256"
N01 | nocode | 交接的范围、材料位置、约束与第一步；不是对代码行为的断言
N02 | nocode | 统筹转述的现状线索，来源在句中注明，未核的由新会话重核
```
