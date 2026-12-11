# CL417 两对结果汇总与终局分析：接续说明

Tier 1 - 错配支持或权重会使开发集比较和终局解释错误；恢复方式是保留原评分及封存原件，按冻结方法修正后处理并重算。
Action: run T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\production_entry.py
输入为两对既有评分切片、身份和关闭回执、首对追加决定及冻结分析来源；写入本项目新的终局后处理目录；下游为负责人审阅完整科学结果及论文表述。花费为既有环境下的 CPU 后处理，不申请训练或模型前向。[C04][C05][C08][N01]

使用本机 research-core、research-analysis；沿 CL635 纪律 v4 与提交检查 v5。本件贯彻负责人当前要求：推进两对汇总和终局分析，禁止增加无关测试、检查器或防护。既有验收证据直接沿用，不另交一轮验收计划，不把普通工程衔接提交负责人裁定。[N01]

## 1 本轮完整任务

从首对已封存的追加决定和第二对 r2 交付接续，完成既定两对后处理、逐指标终局判读、合法终局后的数值披露及既定操作收尾，一次交回可审阅的结果报告和可复算数据。不开新实验，不重训、不重跑 F3 或评分、不重新选择候选或重判首对触发、不进入留出集。[C01][C02][C03][C04][C05][N01]

科学问题是：在冻结的联合删表方案、训练配方和开发支持上，首对的等块比较在另一预定训练种子下如何变化，两对合并后是否满足原定精度与方向条件。台账已将第二对价值限定为跨训练随机路径的重复性证据；不会增加独立车辆或日期。台账还明确本线开发部分与终局是留出集解封的前提之一，本次交付需交代这部分实际完成情况。[C01][C02][C17]

## 2 使用的确切来源和接续位置

规范优先关系：冻结设计 v1.0 → 修订 01 r5 → 负责人确认及解释附记。保留 PC FAIL 裁定 r5 的让步和披露；旧稿中的“待签”按确认附记理解，不重新请求 S3 或版本选择。[C01][C02][C03][C18][N01]

| 来源 | 本机路径（相对 T5） | 用途 |
|---|---|---|
| 冻结设计 | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | §4、§5.5–5.7、§7 的支持、估计、报告及终局 |
| 修订与确认 | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md；cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | M1–M3、S3、解释边界 |
| 首对索引 | cl770_cl417_eval_implementation/cl770_production_binding_fix_01/FORMAL_BINDINGS_RECOVERY_DRAFT.json | first_pair_delivery、first_pair_blind_decision、historical_B3 及既有源索引 |
| 第二对交付 | cl417_exposure_retraining/second_pair_20261008/CL417_SECOND_PAIR_R2_DELIVERY.json | r2 四项关闭回执、切片、同臂对账、封存产物 |
| 第二对签认与 P6 | 同目录 CL417_SECOND_PAIR_SIGNING_INPUTS_241_r2.json、P6_after_second_r2.json | r2 实际输入、运行身份、生产绑定与收尾 |
| 台账与日志摘录 | 同目录 terminal_analysis_handoff/LEDGER_SOURCE_EXCERPTS.json | 本轮实际读取的文档版本、段落及后续解释 |

以上源摘要见文末 C01–C07、C17；以索引记录的逐件路径和摘要定位真实产物。[C01][C02][C03][C04][C05][C06][C07][C17]

241 项目根及关键接续位置：
```text
/home/thsxw/cl131/cl770_first_pair_20261007/
  formal_output/first/
  formal_output/first_pair_index.json
  formal_output/trigger_control/decision.json
  formal_output/trigger_control/seal.json
  compute_input/decision_inputs/analysis_inputs.json
  results/second_20261008_relocated_r2/output_view/second/
  package/production_entry.py
  package/PRODUCTION_SOURCE_LOCK_r3.json
```
首对用原正式输出；第二对用迁移后 r2 输出目录，不能误接迁移前停止尝试的旧第二对位置。两对按交付索引选取同臂对账产出的窗口指标切片及其证据。旧原件、旧失败、旧绑定原样保留。[C04][C05][C07][N01]

终局入口的逻辑布局与 r2 实际存储位置需要接合。执行方可在新的后处理目录建立明确的输入视图和绑定，复用既有入口与统计函数；各代运行使用其真实来源摘要，不能改写历史回执使其假装由同一版源码产生。路径映射、格式转换和结果导出属于本轮工程衔接，自行完成并记录实际差异，不另开派发。[C04][C05][C07][N01]

既有终局调用读取三个核心分析绑定，以及已知城市、剔窗命中和三正式系统三个辅助绑定；本轮应从既有冻结来源接入真实内容，不能拿种子名称列表、空表或合成值替代。首对决定索引已有的核心来源继续使用；辅助来源沿冻结设计及历史切片索引追溯。[C19][C20][C01][C04][N01]

运行沿用已交付环境和实现；开头用既有摘要、关闭和文件定位证据确认本次输入，遇到材料相矛盾再处理具体矛盾，不重做无关预检。原环境版本和执行命令随结果记录。[C05][C07][C08][N01]

## 3 主结果的计算口径

以下都是冻结方法的复述，不是新增分析要求。[C01][C02][N01]

1. 对 J、H、Hdel 分别计算。J 为原生 Top-1 ADE；H、Hdel 沿原合法策略空间、相对各模型自身基准的窗口量，不改变动作、掩码、指标或符号定义。[C01]
2. 窗口内取原向配对差 Q(M_X) − Q(M_Y)，录制内窗口等权，车日内录制等权；X 块保留原向，Y 块取负，块内有效日等权，两个目标块各占一半。报告 e_X、e_Y、e、δ、c、c−δ；单位统一 mm。不能按窗口总数或 X/Y 日数重新加权。[C01][N01]
3. 并列首对原支持，以及四模型共同支持上的首对、第二对和合并。共同支持按冻结窗口、录制和车日身份配对；支持变化按实际记录。合并先对同日的两种子差取等权均值，再执行原 D5；不平均两条区间端点，不把两种子算成双倍独立天数。[C01][C02][N01]
4. 首对原结果和触发记录保留；共同支持上的重算另列。对每个 Q，并列两对各自 e 的点与可用带、首对减第二对的差点值，以及合并的六列点值与可用带。[C01][C02]
5. D5 原参数不变：PCG64，种子 20261120，9,999 次；有效日按 UTF-8 身份序；每条带重置随机流，按 X、Y、其余块顺序，对非空块抽样，包括该对比系数为零的非空块；保持同步配对。沿学生化、ddof=1、Hyndman–Fan 7 线性分位数及原退化重抽处理。非零系数块至少 5 日才有带；1–4 日给点与覆盖，空块依赖量 NA，观察 SE 为零或不可算则无带，退化重抽超过原次数的 1% 则无带。不得追加抽样来改变可用性。[C01][N01]
6. M2 车号刀切 SE：每个 Q 的首对原支持、共同支持首对、共同支持第二对、共同支持合并四处计算。去掉该支持内一个实际贡献 X/Y 日的车号的全部日子，保持配对、块权重；合并时两种子同步去掉同车号。使用冻结公式和 NA 条件，记录车号数与剩余块日数。它是描述性 SE，不参与判读、不另造区间，也不扩展到敏感性行。[C02][N01]

## 4 逐 Q 终局与科学解释

本轮沿既有有效追加决定接入第二对，按修订 r5 的逐 Q 有序表判读。阈值用冻结全精度 Δ = 3.1852250056378315 mm，端点、半宽和符号比较用未舍入值。[C01][C02][C04][N01]

- 第二对可用，但该 Q 合并带科学上不可算或半宽超过 Δ：主句为“在登记的设计日、两对种子下未达精度目标”，列真实原因或带与覆盖。[C02]
- 合并带半宽不超过 Δ：还须严格排除零，并且两对在相同四模型共同支持上的 e 点值严格与合并带同号，才按指标定义写“名义上更高／更低”。J 指误差，H/Hdel 指事后可改善空间。其余情形写“方向未定”及对应原因；端点为零算含零。[C02]
- 每个 Q 给一句主句，辅以数字。e_X、e_Y、δ、c、c−δ 和敏感性、安慰剂行作数值描述，不能升级成块别或机制方向结论。[C02][C03][N01]

在合法终局后一次披露两对、合并和首对实际触发分支，交回完整结果供负责人审阅。解释围绕实际大小、重复性和精度：两对相容带来多少支持，差异来自支持变化还是相同支持上的种子差异。保留训练正对照 FAIL、现行让步、共卡 disturbed=true 的既有披露；近零不证明没有暴露效应，非零也不单独识别暴露机制。选择、车辆相关与训练波动的解释沿确认附记，不新增定量校正或新门槛。[C02][C03][C07][C17][C18][N01]

## 5 冻结报告中原有的描述行

沿用原件，不把下列登记项目误删，也不在其上增加新检验：[C01][C02]

- 首对原配对支持的已知城市日、Y 三个未认证日、其余日中已知城市对照；按原表分别报告可用带或点值及覆盖。
- 首对原支持逐个去掉编号、逐个去掉日期的 e_X、e_Y、e 点值和剩余支持；共享日期同步去掉，不附新带。
- 原登记 tight/wide 训练命中剔窗敏感性：使用既有命中表和掩码，报告规定的点值及覆盖，不重做训练或评分。[C01][N01]
- 三颗原正式系统的描述性安慰剂：20261006/20261007/20261008，沿三系统共同支持、原权重和 D5，给 a_s 及固定 i<j 的有符号 e_ij、δ_ij、c_ij。这里的正式系统不是本轮两对删表模型，不能混用；不把它当零分布或效应判据。[C01][N01]

用既有切片和登记元数据完成这些后处理。若某辅助来源实际未保存，先交出已可计算的两对核心终局及确切缺项，不能捏造、默认为零，或宣称整个登记报告已经齐全；说明该缺项影响哪一行，以及利用现有证据能否补齐。不要为此重新开真值或新增实验。[C01][N01]

## 6 执行地点、读写范围和收尾

执行地点为 241；CPU 后处理复用第二对交付绑定的 Python 环境。下列路径为本轮任务范围，实际文件从两份交付索引解析；不是对整个目录任意数据的访问许可。[C04][C05][C07][N01]

- 读取：本项目既有正式结果、封存统计和回执、冻结分析元数据、现行源码及依赖；为登记安慰剂读取历史正式切片。无需打开场景 pickle、原始 H5 真值字段或任何留出数据。
- 写入：241 的 results/two_pair_terminal_20261007_20261008/ 下保存本轮输入视图、操作绑定、后处理输出和既有流程回执；本机本件目录下保存读回结果。若现有入口需要项目内 operation/control 暂存，由执行方在该新目录解决。
- 生产入口沿 terminal 阶段及现有统计/报告函数。需要的适配限于接入真实产物与导出，不改变冻结公式、支持、触发或判读；保留实际调用和源码差异。
- 完成既定操作关闭与 P6 收尾；使用同一既有清单、既有只读包装器和授权的 PC、243、私有备份库证据，不创建新检查器，不因导出报告重做 F3、评分、训练或 GPU 验收。[C06][C07][N01]

交付：
1. 一份结果报告：每个 Q 的终局主句、首对原支持/共同支持两对/合并的数值表、描述性 SE、支持数、原登记辅助行和科学解释。
2. 对应机器可读表及用于复算的有效日表、实际输入绑定和执行命令；复用已有分析代码，适配有改动才附差异。
3. 产物路径与 SHA-256、原运行和关闭/P6 回执；明确完成项及实际缺项。保留全精度供复核，展示值统一注明舍入。
4. 简述冻结设计 §7 的本线开发部分与终局是否完整。留出登记、7b 授权仍属后续，不在本轮执行。[C01][N01]

到这些结果可审阅即交回负责人。本轮不要求另写派发、测试套件、检查器或防护，不新增通过条件。普通工程问题在上述范围自行解决；涉及修改科学方法、真实输入错绑或新增真值用途才报告实质问题。[N01]

## 7 本轮审阅范围

已查阅冻结设计、修订与确认链、PC FAIL 裁定、两对交付索引及第二对 P6，核对既有终局入口、统计、报告和 D5 相关实现；并直接读取台账与日志的相关后续记录，摘录保留文档版本与原文位置。没有从记忆补写方法或版本选择。本轮未连接服务器、未打开封存数值或真实标签，因此不冒称已验算本次最终数值；这份说明安排执行方在既有合法终局流程内完成并交回。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C16][C17][C18][N01]

```access
READ | pc | T5\cl417_exposure_retraining\second_pair_20261008
READ | pc | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01
READ | pc | T5\cl410_rulings_1539_freeze_exposure
READ | pc | T5\cl844_cl417_design_amendment_01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844
READ | pc | T5\cl826_cl417_pc_train_scoring
WRITE | pc | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff
READ | 241 | /home/thsxw/cl131/cl770_first_pair_20261007
READ | 241 | /home/thsxw/cl131/cl183_seed1/slices
READ | 241 | /home/thsxw/cl131/cl173_converter/slices
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
WRITE | 241 | /home/thsxw/cl131/cl770_first_pair_20261007/results/two_pair_terminal_20261007_20261008
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\production_entry.py
```

SUPERSEDED-OK FORMAL_BINDINGS_RECOVERY_DRAFT.json 它是已交付的首对证据索引，本件第二对明确使用 r2 交付及签认件。
SUPERSEDED-OK PRODUCTION_SOURCE_LOCK_r3.json 沿第二对 r2 交付所绑定的实际生产锁；不依据文件名重新选择其他版。
SUPERSEDED-OK reporting.py reporting_helpers.py 是被调用的辅助模块，不是 reporting.py 的新版本；沿已交付生产实现。
SUPERSEDED-OK d5.py d5_oracle.py 和 d5_reports.py 分别是独立实现及报告模块，不替代生产 D5 计算模块。

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C03 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C04 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\FORMAL_BINDINGS_RECOVERY_DRAFT.json | 8ef6b02f38d6e6cfc4f0cb4b78e3df629f8c08fe1ad7b6e684e9de027a94de95
C05 | sha | T5\cl417_exposure_retraining\second_pair_20261008\CL417_SECOND_PAIR_R2_DELIVERY.json | 949f6a32841c801e332b5af87f395b468372e3d3262f01ac76be79148bbeef7e
C06 | sha | T5\cl417_exposure_retraining\second_pair_20261008\P6_after_second_r2.json | 269eb2bc815e78ff308c63d4c3bd6d58cef228ae368e188c979f37d77ffac309
C07 | sha | T5\cl417_exposure_retraining\second_pair_20261008\CL417_SECOND_PAIR_SIGNING_INPUTS_241_r2.json | b84eaa4266aa8f02bc71a93a02b9008567d24da8cf13f2d8bf9b726168b9d6e2
C08 | exec | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\production_entry.py | fee9ef26e9e0bb03a4e33d4718dc15921c8fb0ba6db5832134111dbcdcde34d3
C09 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\formal_phases.py | d14d820479eda66b0771b392e301f271c77fd829229d5046666fa40e3e84ea29
C10 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\statistics.py | b8dbabd83608b2f92eb56622db6b063f2bfcda80d908d60d364f2266fbb74013
C11 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\terminal.py | 77536216ef16302f9ca364aa27c85aaa47ea3e35a7d3e67b790383c6be4c6723
C12 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting.py | 79998131a54b01ba8f60f234014c0777baf4b633da324a0450c283756dca5f25
C13 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\upstream\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C14 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\PRODUCTION_SOURCE_LOCK_r3.json | e6aabd48b54292a0b322e8085335489f13c3f255f9af971976ab27bd007df500
C15 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | sha | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\amendment01\reporting_helpers.py | c164e1ef80303f8b9c4c3ba9790e6d2c3342cdd3af5f5b31da9172d425eff979
C17 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\LEDGER_SOURCE_EXCERPTS.json | a6da6893770e8ac8534de96717b7f272ca8644b39c3d9108e4c3d8c60ded6e14
C18 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C19 | line | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\formal_phases.py | 377 | contains "authority"
C20 | line | T5\cl770_cl417_eval_implementation\cl770_production_binding_fix_01\formal_phases.py | 422 | contains "known_city_days"
N01 | nocode | 本件的授权范围、冻结方法复述、执行要求与阅读范围声明，不冒充尚未运行的实现结果。
```
