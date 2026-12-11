# CL844 代码审查

级别 3 — 将合成演练入口或旧触发代码用于一次性 dev 读取，会损害盲态、追加决定及终局报告；读标签前须补齐并验证正式入口。
Action: read-only

**结论为必须改实现，并补正数字来源记录。** 修订 r4 明列实现另走放行走查，此安排成立。当前绑定代码尚不能执行 M1–M4 的完整流程。本轮找到的主要缺口是三指标触发、M2 四种支持、终局判读、有效回执验证与第二对授权衔接。训练正对照披露的现有数字有支持；2.09 mm 的生产者须补入本聊天既有核对脚本。以下“已核”为全文静态阅读或已存输出核对，“推断”为可触发的后果或要求的实现性质。[C02][C03][C29][C33]

已核，用户给定派工摘要与旁置 PASS 回执一致，27 条 sha 绑定全部匹配。b_eval 顶层 12 个 Python 文件和 4 个 Markdown 文件均已通读；另通读派工 C21–C28 的 8 个脚本。派工明确允许读取的 sealed_eval.py 共 105 行，其 SHA-256 按八位分组为 `badee49e e22b8ecc fd588d57 183b38de e5b3dbf8 8306c636 5d6cfead c40f53de`，连接各组即完整摘要。原始完整摘要及各文件行数保存在 records/code_inputs.txt。代码中出现的受限数据路径作为源码文本读取，未打开其目标。[C29][C36]

## 1　条文与现有代码的冲突

**1.1 必须改实现 — M3 及独立 oracle。** 已核，d5.py 的 decide（107–123 行）只接一个 interval，只按宽度追加；b7_stages.py 的 trigger（97–117 行）虽算三个 Q，111 行只传 J 的 e，并把 F3 与 scoring_ready 写成真。d5_oracle.py 的 decide（89–109 行）也是旧宽度条件。test_d5_oracle.py 的 test_decisions（137–167 行）用含零对称带测试旧阈值，未覆盖新增排零分支。推断，J 窄且 H 排零时现程序会不追加，与 M3 不符。生产判定、独立参考、调用者和验收表 ACCEPTANCE_D5_ORACLE.md 第 10 行须一起更新，以绑定的三项可用带执行六步次序、未舍入阈值和严格端点规则。[C07][C09][C10][C16][C18][C02]

**1.2 必须补实现 — M1 与逐 Q 终局。** 已核，d5_reports.py 的 study_rows（34–43 行）、appended_rows（69–85 行）返回数值；已读目录没有将修订 54–63 行映射为终局句子的执行函数。b7_stages.py 108–117 行计算核心对比后结束，不调用敏感性、安慰剂、追加合并或方向判读。推断，需在正式报告入口落实“首对暂定／单对方向未定／重复不可用／逐 Q 宽或无带／窄带且两点同向”的排他分支，并接入原登记敏感性行。新规则由谁执行和谁输出必须可追溯，不能以数值模块存在推定报告流程完整。r4 第 60 行已消除上轮“暂定”遮住不可用终局的重叠；等待启动的队列状态也应保持暂定，已确定无法执行才转不可用。[C02][C07][C11]

**1.3 必须改实现 — M2 四处 SE。** 已核，omit_one（19–31 行）枚举 roster 内 X/Y 的车号，而非该 Q 实际有效日上的车号；函数给点与剩余日数，不计算 SE。point（11–16 行）对空块返回 None，1–4 日可算点，这部分符合 M2；它没有独立非有限数校验。appended_rows（72–84 行）形成首对、第二对、逐日合并日表，但返回值没有它们的留车号点或 SE。推断，不能直接对现有 omit_one 输出套公式作为通用 M2：无有效贡献的名册车号会增加 n；空块 None 也不能丢弃后缩分母。须在四个指定支持分别定有效车号，保留全部必需留一值，按空块、n 与非有限性规则输出 SE 或整项 NA；合并支持从两种子同时去同号。既有 point 的缺失规则可以复用。[C11][C02]

**1.4 必须补实现 — 触发记录与对外输出。** 已核，封存包装在 sealed_eval.py，判定记录在 b7_stages.py 的 trigger；b7_flow.py 102–108 行只检查子进程 rc 与 receipt.json 存在，然后 publish("trigger","pass")。public_status 在 sealed_eval.py 42–47 行输出 stage/status/counts；完整 decision（branch、append、half_width、comparison）留在受限文件。当前父进程没有对外发布追加位，亦未解析回执验证决定、输入和实现摘要。推断，把 trigger pass 当成“不追加”或“追加”都不成立。应在完整性和封存回执核实后发布决定位，运行状态仍与科学决定区别处理，且两个追加原因不得从公开字段或日志区分。[C05][C07][C29][C02]

已核，receipt（b7_stages.py 113–117 行）包含 NumPy、RNG、方差约定、精确零判断、两份指标文件摘要及两个实现摘要，但未显式记录时间戳、float64、两臂实际门回执身份与通过标志；旧 decision 也没有三指标可用性。sealed_eval.py 的 write_once（34–39 行）使用独占创建、文件 flush/fsync，start（75–94 行）保存子进程状态和日志摘要。推断，文件存在只能证明路径存在，不能独自证明冻结稿 177 行所需的有效触发记录。正式入口须绑定完整证据链并落实中断后记录不明即停报，不可凭一个布尔参数声称已封存。[C07][C29][C04]

**1.5 必须补正式入口 — M4 与放行次序。** 已核，b7_flow.py 12–16、50–117 行、b7_prepare.py 183–208 行及 freeze_b7.py 7、20–24、39–45 行固定为首对合成演练。sealed_eval.py 13–14 行的固定阶段表没有第二对或最终报告阶段。release_provenance.py 是元数据比较函数，未被 B7 调用；UNLOCK_AND_ACCESS_PLAN.md 第 3–16 行及 REAL_RELEASE_BINDINGS.md 第 5、9 行仍把真实激活列为未来工作。推断，现代码无法凭 M4 触发回执启用提前训练候选，也没有未提前训练时的训练衔接。实际入口须验证每臂运行与末轮件、有效首对触发回执、各臂用途授权，再进 F3、评分、T6、同臂对账与终局；首对决定不依赖第二对是否可用。训练排队和资源前提由启动走查落实，当前脚本没有这项能力。[C05][C06][C12][C14][C19][C20][C29][C02]

## 2　之前未闭合的代码说法

下表以现有阅读记录声明的范围判断。无法从一份记录推定其他会话从未读过代码。[C35][C36]

| 先前说法或依赖 | 本次已核的代码与结论 |
|---|---|
| “触发脚本只公开一位” | 必须补实现。条文要求成立；当前 B7 公开的是阶段状态、完整性计数，尚无追加位发布。位置见 1.4。此前文稿确认没有闭合这段正式行为。[C05][C07][C29] |
| “无回执或门未齐不能决定” | 必须补入口校验。d5.decide 使用 all(f3_pass)，空序列也会视为全真，并默认 integrity_ok/sealed 为真；b7_stages 直接传 True。B7 父进程按两臂 gate 限制调用，正常合成路径有保障，独立调用 trigger 没有同等保障。正式入口必须验证两份指定臂的真实回执；oracle 的 tuple 比较更严格，但不能替代真实回执检查。[C09][C10][C07][C05] |
| “逐个去掉可供 M2 使用” | 在当前训练完整七车支持上有用；对新规则的有效车号、共同支持及整项 NA 尚不充分，位置见 1.3。[C11][C21] |
| CL826 把关 46 行称未读部分“它们不进入读数” | 必须收窄该解释。cl826_bound.py 75–101 行确定 roster、块与 cache；评分 main 264–296 行确定模式、导入包、输入路径，production 231–261 行分片并调用 report_arms。这些部分控制输入和产生路径。已核其 train、车日数、checkpoint、包摘要约束与既有正对照相符，但独立重聚合不能替代这些身份校验。[C24][C21][C35] |
| 训练采集使用原 H5Truth，同句柄先 T1 后标签 | 无问题（已读代码范围）。capture 94–144 行先固定路由句柄和摘要、逐窗组号及历史字段，写 history.pass 后才调用 get；scoring.py 55–71 行从该对象路由按窗取两标签字段。外链源在 T1 和取值前以文件身份复核；这是路由句柄及源身份保证，不能表述为整批外链源始终占用同一个底层句柄。[C22][C25] |
| 块归属、配对、台账审计未发现缺陷 | 有代码支持，实际远端运行不在本次复核。check_membership_241.py 35–54、70–124 行按四字段样本键核两份冻结名单，选择窗应恰被目标臂删掉、另一臂保留，并有单块翻转反例。采集/交接另核 window/group，CL826 validate_arm 35–55 行绑定检查点与台账。各项作用不能互相代替。[C26][C22][C21] |
| 正对照 P6 支持 FAIL 判定 | 无问题（代码）。supp01 52–81 行构造有方差替身，103–130、164–175 行检查四个原分支与两个故障分支。实际 r5_verdict 在 run_01/verify_cl826_p6.py 139–149 行，严格要求可用带下端为正及两块点皆正。补充脚本通过路径显式载入它；生产脚本通过模块名导入、并 pin 包内该文件。当前 PC run_02 同名文件不存在，因此远端打包副本的部署链仍由旧执行证据承担，不能从本机路径猜测它已缺失于远端。[C23][C34][C21] |

## 3　披露数字的产生路径

**无问题（数字本身）；必须补正“两个审查脚本算出刀切 SE”的来源说明。** 已核，派工 C27 的 recompute 脚本没有留车号 SE；C28 的 estimate 脚本只算观测日级 SE 和半宽情景。可追溯的刀切 SE 计算在本聊天 records/verify_review.py 41–47 行，输出在 records/verification.txt。其输入为已交付 CL826_OMIT_ONE_POINTS.csv，结果 2.091124565 mm；它不是 d5_reports 自动返回的 SE。建议裁定依据或附表直接绑定这个既有来源和输出。[C27][C28][C32][C33][C36]

| r5 第 24 行的数字 [C03] | 已核的生产者及输出 |
|---|---|
| X 19 日、Y 20 日、12,940 窗，7 车其中 Y 两车 | cl826_bound.py 75–90 行固定名册与覆盖；score report_arms 207–212 行保存 coverage。独立 recompute 26–37 行读逐窗与名单，recompute.stdout.txt 的 ROSTER 记录 39 日、12,940 窗及 X 五车、Y 两车；19/20 另由 RAW_DIRECTION 和 estimate 的 TRAIN 记录支持。[C24][C21][C27][C30][C31] |
| e(J) 3.45，[0.23,6.46]；e_X 14.37，[8.42,19.60]；e_Y −7.48，[−10.81,−4.62]；δ 10.93，[7.70,13.96] | score report_arms 208–219 行调用 d5.daily_tables/band 写 READOUT.json 和日表；recompute 50–72 行独立重建日表，再调用同一 band，写 RECOMPUTE J。verification.txt 记录点取两位及端点向外取两位。其区间复算复用了生产 band；独立算法检查另属 d5_oracle 的合成范围。[C21][C09][C27][C30][C33] |
| M_X 较差日数 16/19、18/20 | recompute 74–80 行将 Y 还原为原向日差，按 raw > 0 计数；recompute.stdout.txt 的 RAW_DIRECTION。这里是按三级权重得到的日差计数。[C27][C30] |
| 留一 e(J) 范围 1.56–4.47 mm | score 212 行调用 d5_reports.omit_one；其 24–29 行每次从原支持去一车/日期。已有 CSV 的 e_mm 经 verify_review 汇总最小 1.557253916、最大 4.473632663，输出在 verification.txt。[C21][C11][C32][C33] |
| 车号刀切 SE 2.09 mm | verify_review 41–47 行筛选 J 的 vehicle 行，n = 7，按修订所列公式算 2.091124565。该历史输入完整七车且留一均有两块，故不受新 M2 缺支持问题影响。[C32][C33] |
| 观测日级 SE 1.52 mm | estimate_dev_halfwidth.py 19–28 行对保存 J 日表取两块样本方差，算 sqrt(sX²/nX+sY²/nY)/2，estimate.stdout.txt 的 TRAIN 给 1.518058346737906。d5.band 21–40 行对同一有效日表以系数 1/2、1/2、0 算 se，63、67 行用于 t* 与端点反演。两者数学量相同；estimate 使用字典值序，band 使用日键序，不能从这段代码宣称逐位相同。披露两位小数与该公式一致。[C28][C31][C09] |
| H 带 [−1.21,3.24]、Hdel 带 [−0.62,2.39] | score 207–212 行按指标取日表和带，recompute 66–72 行写两条 RECOMPUTE；verification.txt 给向外舍入。Hdel 逐窗来自 metrics.extract_window 63–76 行的合法删除最大改善及结构零，独立 recompute 39–47 行只把 J/H 对回 windows.csv，未把 Hdel 独立对回 actions.csv。[C21][C13][C27][C30][C33] |
| 名义 95% | d5.band 66 行以 0.025、0.975 分位反演，d5_oracle 82–83 行相同；该名义水平不证明覆盖率。[C09][C10] |

**建议 — 半宽估计保留情景性质。** 已核，estimate 29–50 行把训练日方差移到 X16/Y10，按假定方差比、独立正态日值与逆卡方抽样模拟 300 次，统计的是 J 宽度超 Δ。输出情景概率约 0.317、0.637、0.82、0.93，未读 dev。它不包含 S3 的排零选择，亦不计实际门失败、配对支持缺失或种子相关；不可直接作为新规则总追加概率或实测 dev 半宽。r5 英文没有写这些概率，无需为此改英文数字。[C28][C31][C03]

## 4　其他会影响正式读数的缺口

**4.1 必须补一致性验证 — 四模型共同窗的身份。** 已核，d5_reports.appended_rows 72–76 行按窗口号交集过滤，分别调用两对 daily_tables，只比较 counts 和日键集合；daily_tables 79–83 行核的是同一对内部的录制与日期。推断，若第二对两个模型把共同窗口一致映射到另一录制，且保持日集合和计数不变，两次内部检查仍可能通过，却改变录制等权日均值。正式入口须验证四个模型的同一 window 对应同一 recording/day 与冻结名册，不能仅凭共同 window ID 和相同计数认定共同支持。生产同臂接入若已强制绑定一份权威 metadata，可在该入口关闭这一前提；已读 B7 尚没有第二对入口。[C11][C09][C14][C02]

**4.2 必须接入核对结果的失败处理。** 已核，metrics.compare_reference 99–112 行返回 equal_count 和 max_abs_diff_mm，数值超差不会在该函数抛错；check_local_b_contracts 42–43 行只测试全相等的正例，也未在 B7 reconcile 中调用 compare_reference。推断，不能把“调用 compare_reference 后返回”作为参考切片核对通过。正式调用者须比较每项计数和容差，并以单字段数值改变确认会阻止进入 T3。[C13][C08][C07]

**4.3 必须保留封存包装 — 评分标准输出有科学值。** 已核，scoring.py 159–179 行写 CSV/汇总，194 行把返回 summary 打印到 stdout；CL826 score 226–228 行也打印点与带，它用于已授权训练窗口。B7 的 sealed_eval.start 80–87 行把子进程 stdout/stderr 留在受限根，父进程才发布 allowlist 状态。推断，正式 dev 不能直接把这些入口日志当普通进度日志公开。现包装防护可复用，但正式入口、错误路径及输出去向仍需绑定和检查。[C25][C21][C29][C05]

**建议 — 单次记录与重启语义。** 已核，SealedRun 的 root.mkdir、write_once 使用新建失败保护，能阻止覆盖现根；它没有重启恢复或既有回执重新确认入口，且仅 fsync 文件，未 fsync 新建目录。推断，意外中断应按冻结条款保全停报，由明确的记录处置决定后续；不能创建新根就重新消费一次性读取。当前不是崩溃恢复完整实现。[C29][C04]

**无问题（已核的既有算术范围）。** d5.daily_tables 77–104 行保持共同有效窗、录制内均值、日内录制等权与 Y 反号；band 17–70 行保留日序、9999 重抽、PCG64、ddof=1、科学无带和退化阈值。metrics 48–75 行校验动作键，H 取合法替换非负最大值，Hdel 在 N_w > 14 取合法删除非负最大值，其余为结构零。d5_reports 77–84 行逐日两种子各半合并，没有把日数翻倍。新修订需要新增判读与支持处理，现有公式不因此失效。[C09][C11][C13]

## 阅读记录与限制

全文关闭的实现文件为 b7_flow、b7_prepare、b7_stages、check_local_b_contracts、d5、d5_oracle、d5_reports、freeze_b7、metrics、release_provenance、sealed_eval、test_d5_oracle，以及派工 C21–C28 全部脚本。四份 b_eval Markdown 全文关闭。新增依赖 run_01/verify_cl826_p6.py 全文关闭；此前把关声明、重算/估计输出、本聊天核对脚本与输出作为前提读取。各文件摘要和行数在 code_inputs.txt，派工绑定逐项 MATCH。[C29]

未重新审计运行时导入的 CL131 common/cache_build/ledger、外部 ego_scorer/reference_predictors、CL149 原真实 F3 CLI 或封存交付收尾工具；它们没有被此次“全部指定脚本已读”的结论覆盖。未读真实标签、远端 actions.csv、实际部署模块、第二对检查点及签字原件，无法凭本次静态阅读验证远端一次性执行身份。PC run_02/verify_cl826_p6.py 缺失已记录，其依赖性质由上文说明。原报告对 Hdel 未独立对回 actions.csv 的限制保留。[C19][C20][C21][C35]

本轮运行的是保存后的输入指纹核对脚本与提交检查，没有执行评分、采集、合成评分演练或半宽模拟。新写入限本 codex 目录；本聊天调用扫描另存 records/scope_code_review.txt。扫描覆盖其标明的截止行，后续为本地报告提交与读回。[C29][C36]

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md | 53dba5e57f5e90bbbaf5ba1c55f1147857770103060490be65b6f7142d839bb2
C03 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_flow.py | 2dcdbfda68571967633f9f4f84bcd34d96ce4795cee23de7c27381759006fac0
C06 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_prepare.py | 296943977bd8be7cc79ddad063cacbbb128d8177e0841f069a22fbc48618a530
C07 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_stages.py | 73260c41c18020b7cdde20bd2c1725f0f249ef4a523831f683dd49223e429197
C08 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\check_local_b_contracts.py | 8905fc3af11df6942b7ccea1651cc75905eb48d48cbaf5787747367988a38f1d
C09 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_oracle.py | d4699ff559a4c294c5bf7576ef4c3377cde2da3eaeb74aadbf77e582013d7a93
C11 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5_reports.py | d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907
C12 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\freeze_b7.py | 694d57230711bdf083126d0de78ebdffb555d6119c40d59c9092a50e0f8eb93f
C13 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4
C14 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\release_provenance.py | 2cf4da8ecb82a54b5565822ec40fbfbbe970c7f20a9526e338d462367712a130
C16 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\test_d5_oracle.py | f7d9069f2284b9c82aae8b3baf1bf32b92d37924d74e62409b1e44379b4bf02c
C17 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\ACCEPTANCE_CL770_B7.md | f0d3224a4db08da20ebcf20e52424a7e75904a440fce7a83cf19902ba1ba4f9b
C18 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\ACCEPTANCE_D5_ORACLE.md | a0ba27c0e019b477be77ed2599e5c265fff4bb285667ce62d1eb6ff478c1bf6a
C19 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\REAL_RELEASE_BINDINGS.md | c2c9935e39eea559bfcf781d979614c9ea7f99da939f36247418d19fb4abcdca
C20 | sha | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\UNLOCK_AND_ACCESS_PLAN.md | 385875a826914fb9734637c2a0d22310133805f71162cb59b47b895f7df9b104
C21 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_score_train_r2.py | f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5
C22 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_capture_targets_r2.py | 1f96093eb077104213ef4239fa96103febc2ba12ab35d6224abd8d724e3de5d4
C23 | sha | T5\cl826_cl417_pc_train_scoring\run_02\verify_cl826_p6_supp01.py | c4a9131e1faaefcafae1871b8b342a9978857619668136b6b3bcf8148ece8d60
C24 | sha | T5\cl826_cl417_pc_train_scoring\run_02\cl826_bound.py | 6f8a12846128126c8d524462da394fb0a5887c7d010b4019a2cd333bf1305c11
C25 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C26 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 7040b83921e389402ba4d636023adaca8966c418d3f260070e321d390f213504
C27 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute_cl826_d5.py | 031be83525aea24738d8fe7854a85ea7750041790d7ceba6a826c0426992e55c
C28 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate_dev_halfwidth.py | 05cabaffc42e87600b908d49d7e46c17c6e1fbb272370ed3fbd81502d64b68a0
C29 | sha | T5\cl844_cl417_design_amendment_01\codex\records\code_inputs.txt | 15b131fb286517d94aace5baf32d937594948861c2164737303b6e2228a891fe
C30 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C31 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate.stdout.txt | 0ca1008c3316601099383f6c0b6a25af3713453508a963ff9d201c547c49c275
C32 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verify_review.py | b2ecaa9e9b1f467ffea8d1a56fa8b7a6048ac3d6b479679e88bdcf3ce4aa687e
C33 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verification.txt | ea237a4b610121817dde725809678810a1623503ecc21e66f44d39deafb39a05
C34 | sha | T5\cl826_cl417_pc_train_scoring\run_01\verify_cl826_p6.py | dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4
C35 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C36 | sha | T5\cl844_cl417_design_amendment_01\DISPATCH_CL844_CODE_REVIEW.md | 777eff2ada65ffd618c9dcc87b7309bb911cf1014eccefcc8b2f8b1bd0144ae7
```

