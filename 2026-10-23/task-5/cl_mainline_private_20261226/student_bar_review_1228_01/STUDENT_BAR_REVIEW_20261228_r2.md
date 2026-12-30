# 学生恢复标准的科学复核与代转记录

Tier 1 - 本机合成正控。开发试算与正式验收分开，避免让同一组结果同时决定题目和验收。只保留负责人已同意的范围。〔[C01][C06][C44][N01]〕
Action: none

负责人确认四条及澄清。已向统筹转达一次，范围限原四格本机合成，不开放真实读取。执行方另行固定正式样本和实现，本文不签发试验。〔[C06][C44][N01]〕

## 一　唯一判据及它保证的事〔[C02][C44][N02]〕

以一个二值先验特征控制硬门，开关按颗、折、速度权重组等权配对，其他输入相同，底不动。开窗目标与 S 动作同为固定轨迹 d，关窗均为零，无噪声。依两份速度权重主口径，用前三十帧平均平面距离，三颗在场景内等权，再在可替换窗上平均，含关窗。B、V、U 分别表示底、底加本窗、底加学生的折外误差。用未舍入合并点值甲 = B−V、戊 = B−U，须甲 > 0 且 10戊 ≥ 9甲。甲非正不判。〔[C01][C02] 39–61、65–76，[C05][C06][C07][C44][N01]〕

**九成能约束学到的开关效应。** 对每对开关，设重新配权后的学生分别输出 x₊ 与 x₋。用 L 表示平均平面长度。逐对有 L((x₊−x₋)−d) ≤ L(x₊−d)+L(x₋)。把左边加总后除以同权的目标长度之和，它至多为 U/B。通过即有 U/B ≤ 0.1+0.9V/B。因而本题若 V 为零，开关引起的动作差与目标动作的平均偏离不超过目标长度的一成。忽略开关时两输出相同，左边的相对值恒为一，不可能通过。这是合成题的推论，不增加验收项。〔[C02][C07][N02]〕

这个保证只约束配权后的输出。学生原动作若是 S 的十分之一，重配权后可以全恢复，沿 S 权重换入学生仍可丢九成。两个难例只列恢复比、丁 = U−V 和同权重替换代价 F−V，均不改变判定。未过或不判时，乙、丁、戊、辛、**含合用的庚**、F−V、ρ 及其他学生依赖项都不读。甲、丙、己可照原约定读。〔[C01] 20，[C02] 45、60、69–76，[C03][C07][N02]〕

## 二　学生与开发试算

保留 1,200 个纯余弦随机特征，不另拼原始输入。用原先验及模仿目标。预测外折 a 时，在其余四折中三折拟合、一折验证，再以四折重拟。为其训练折 f 生成学生预测时，先排除 a 与 f，剩三折中两折拟合、一折验证，再以三折重拟。验证看模仿位移平方误差，不能看外折政策收益。选参阶段只用内拟合部分确定标准化和距离中位数，重拟再重估。教师选参保留原允许的非 a 折范围。正式正控须先写定未试过的样本和抽种、特征与截距约定、验证折规则。〔[C01][C02] 49–61、107–110，[C06][C44][N01]〕

旧试算中，原始输入若含 z = ±1，开门系数恰为 (1+z)/2。拼入原输入和截距就有直接表达式。四格百分数对应拼接版。纯余弦旧试算按代码独立重写六批、三种宽度，各宽度都在同一组生成条件下比较。24、400、1,200 列的平均恢复率分别为 42.96%、95.80%、97.35%。1,200 列六批范围 97.17%–97.44%。400 列也已超过九成，不能据此称 1,200 为最小规模。〔[C01][C16][C17][C18][C26][C27][C39][C40][N02]〕

旧试算先在全体合成窗抽距离定带宽，再分折学权重，仅作复现。旧同轴小例的 24 列与拟合内选参也不代表新实现。旧变步长题用有符号线性组合。独立复算二值开关六批共 9,738 个开窗，4,915 个倍率为负。故新难例只变长度时应使用正倍率。另一难例只把开关换为连续特征过阈值，动作固定。〔[C16] 24–36，[C22][C23] 131–162，[C26] 9–18，[C41][C42][C44][N02]〕

## 三　为什么不把学生漏掉的比例当作真实扣除额

有噪声的三种试算中，丁判正批数据旧件为 16、16、12，按其他批次估出的漏失比例扣除后为 0、1、1。只核旧表和算法，未重跑该组。扣除项等于其他批次丁之和除以甲之和，再乘本批甲。手例取二十批，令每批、每窗丁均为甲的四成且甲为正。扣后所有重抽都给零，即便本来就有稳定的查询收益。它消掉的是共同的相对差，不能区分学生漏学与信息差。真实结果不据此扣分。〔[C02][C20][C29] 7–10，[C41][C42][N02]〕

## 四　范围与核验

本轮第零步核对判断件、既定规则、派单和既有回执。之前小例的 1,512 项是同轴合成回读证据，一般二维和新正控没有由它得到验收。此次只复现开发试算并作代数推演，未跑新的正式正控。未接站或读取真实标签。〔[C06][C24][C25][C35][C36][C37][C38][C39][C40][C41][C42][N01]〕

本会话底单覆盖 27824–28083 行，33 次工具输入，原答在 27989 行，代转回执在 28004 行。按词法出现的发送与连接字样不计作实际次数。实际转达一次，仅给统筹。扫描未展开封装的辅助函数，按下列输入和输出逐项补记。截点后仅核进度、看既有依据、整理本件和文证。无服务器命令。本件的代码与结果保存在本目录及 records 子目录。〔[C09][C10][C43][C44][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK JUDGEMENT_STUDENT_BAR_20261228.md 前提·一至三，四条提案及旧试算描述〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提·一至三，补充 02 第九版学生规则与各行定义〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提·一，补充 03 第十六版同权替换与门槛〔[C03]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提·一，随第十六版签定的定义〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 前提·一，原五版误差口径〔[C05]〕

SUPERSEDED-OK DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md 前提·一、四，适用范围与原单第四条〔[C06]〕

SUPERSEDED-OK STUDENT_RECOVERY_REVIEW_20261228.md 背景·一，早期提案与手例〔[C07]〕

SUPERSEDED-OK OWNER_SIGN_SUPP02_R9_1146_20261227.txt 背景·一，补充 02 签定记录〔[C08]〕

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 工具·四，纪律〔[C09]〕

SUPERSEDED-OK gate_all.py 工具·四，文证核验〔[C10]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_STUDENT_BAR_20261228_2.txt 前提·四，判断件对应回执〔[C11]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt 前提·四，设计对应回执〔[C12]〕

SUPERSEDED-OK CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt 前提·四，附页对应回执〔[C13]〕

SUPERSEDED-OK CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt 前提·四，原单对应回执〔[C14]〕

SUPERSEDED-OK CLAIMS_STUDENT_RECOVERY_REVIEW_20261228.txt 背景·四，前次建议回执〔[C15]〕

SUPERSEDED-OK student_bar_check.py 前提·二，试算参数与内折实现〔[C16]〕

SUPERSEDED-OK student_paired.txt 前提·二，旧配对输出〔[C17]〕

SUPERSEDED-OK student_inputs.txt 前提·二，纯余弦比较基准〔[C18]〕

SUPERSEDED-OK student_pick.txt 背景·二，旧调参试算〔[C19]〕

SUPERSEDED-OK student_bar_charge.txt 前提·三，旧批次扣除表〔[C20]〕

SUPERSEDED-OK student_width.txt 背景·二，既有宽度试算片段，未用作正式依据〔[C21]〕

SUPERSEDED-OK PLAN_R16.tsv 背景·二，旧同轴计划〔[C22]〕

SUPERSEDED-OK book16.py 前提·二，旧同轴演练实现〔[C23]〕

SUPERSEDED-OK HANDOFF_R16_READBACK_28B.md 前提·四，回读范围〔[C24]〕

SUPERSEDED-OK AUX_REGISTER_20261228_r3.md 前提·四，核收范围〔[C25]〕

SUPERSEDED-OK student_paired.py 前提·二，旧配对构造〔[C26]〕

SUPERSEDED-OK student_inputs.py 前提·二，旧纯余弦构造〔[C27]〕

SUPERSEDED-OK student_pick.py 背景·二，旧选参比较〔[C28]〕

SUPERSEDED-OK student_bar_charge.py 前提·三，扣除算法〔[C29]〕

SUPERSEDED-OK student_width.py 背景·二，旧宽度比较实现〔[C30]〕

SUPERSEDED-OK cl253_core.py 背景·二，原网格出处〔[C31]〕

SUPERSEDED-OK cl298_core.py 背景·二，原程序上下文〔[C32]〕

SUPERSEDED-OK cl259_core.py 背景·二，原网格出处〔[C33]〕

SUPERSEDED-OK student_bar_keep.py 背景·三，相关模拟文稿，不推定为旧调用的模块〔[C34]〕

SUPERSEDED-OK CLAIMS_HANDOFF_R16_READBACK_28B.txt 前提·四，回读交付对应回执〔[C35]〕

SUPERSEDED-OK CLAIMS_AUX_REGISTER_20261228_r3.txt 前提·四，统筹登记对应回执〔[C36]〕

SUPERSEDED-OK initial.py 工具·四，身份核对〔[C37]〕

SUPERSEDED-OK initial.txt 前提·四，初核原始结果〔[C38]〕

SUPERSEDED-OK pilot.py 工具·二，独立复算，只用旧试算〔[C39]〕

SUPERSEDED-OK pilot.txt 前提·二，十八组原始观察〔[C40]〕

SUPERSEDED-OK pilot_detail.py 工具·二、三，倍率与扣除手例〔[C41]〕

SUPERSEDED-OK pilot_detail.txt 前提·二、三，独立观察及绑定〔[C42]〕

SUPERSEDED-OK scan_review.py 工具·四，会话底单生成〔[C43]〕

SUPERSEDED-OK scan_review.txt 前提·四，底单、两技能摘要、本人原答与转达回执〔[C44]〕

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_STUDENT_BAR_20261228.md | 19dfd9ce2dfa4d0fb017eb94ba75cab16a440e72aa8f5d356eef1fac8ac850b4
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C07 | sha | T5\cl_mainline_private_20261226\student_threshold_1228_01\STUDENT_RECOVERY_REVIEW_20261228.md | a662dc8d0d24bde79b89448f61153ab4cdfc650224a6bc98c5c1084118325b3d
C08 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP02_R9_1146_20261227.txt | fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227
C09 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C10 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C11 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_STUDENT_BAR_20261228_2.txt | 3c202cc844115e3137576026b9e5cf0f2093b84e5c3998d7aa4c6892cbe85065
C12 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt | 67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19
C13 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt | e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt | 6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f
C15 | sha | T5\cl_mainline_private_20261226\student_threshold_1228_01\CLAIMS_STUDENT_RECOVERY_REVIEW_20261228.txt | a3b748bd037b5a1b77f6f30ccfc3d4537d74c4946982bb5c56ca3af2f592b876
C16 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_check.py | 8961ce031bca45ed0764ab22e9f51402b54a745bb6bde3910af5351732c13144
C17 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.txt | 3bd5f56c55a9e065a9a3825c034aa21b4d74c774d6ba75bb185db71ee2aca4ff
C18 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_inputs.txt | 7eb733de625a0240771bf2366f36eb02f0a5e72be9e90c2524eb9807250c688e
C19 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_pick.txt | cd349e37da6772eaaec08c9fd81fd73b6b39775b46fd2400a932877f9ce75c6e
C20 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_charge.txt | 683d4c2d56bf02b692ebd7e1ac40e67d1b40d8c83f383c121c36d650de154c68
C21 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_width.txt | e385dbff8c5af921e75b4d068412d87b14f010161b5b97b44b7ed58676d40aa8
C22 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097
C23 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C24 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C26 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_paired.py | 5d20d66c4bd19912988d33f1c16d73271d79d2d72f736295fe8d4b994063b1ce
C27 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_inputs.py | 8595aed8a0df444c0b3f62d85c4e32aff0c18c6e953208181c7ea9f2ec64ce6b
C28 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_pick.py | 5a18d822093c219591a85aead59a635fe7f316e27e735950708992417ef367ab
C29 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_charge.py | c37b446733cc9d1912020b5c7ef813b1636a7f069c32bbbdad33469f4077937a
C30 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_width.py | 4b635dba7382133a0d44231cfb217739d0134b426e6ff6827313871481d70f2d
C31 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl253_core.py | b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed
C32 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C33 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C34 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\student_bar_keep.py | 9c54bd728577cc2f9c8b5dd4d50a449535d3ec94d60b4e1eb07d4736e4ad9a57
C35 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\CLAIMS_HANDOFF_R16_READBACK_28B.txt | 95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af
C36 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_REGISTER_20261228_r3.txt | e7868b1bd9464116ce487c827ac6ca1779ffe16f875383aa990ca2b1c567928c
C37 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\initial.py | 7577f558c73e60a17be5aecaa5640435bc5a4b75e156e6b97ade9e8563c608ff
C38 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\records\initial.txt | 4e61290c79a2e0f8168c08557b1869309f5d775744c70b3798d34887c99b0ca1
C39 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\pilot.py | 95566f4f7905793cc7bb9dd924d4f7ef622bcf55016cd0e64672b8a0ae69bf3b
C40 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\records\pilot.txt | 5cf981c93c6fb6571f7810e960e55d0dc8728d3aa3da5a8f80d9b70ce7bdfd49
C41 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\pilot_detail.py | 3e51d2f184846f92ec399be2f836f45e6b32f261c09d4ddf7827b21aae0a8b82
C42 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\records\pilot_detail.txt | 1cedc54bf97f5ffe2f9cdf660959f9c3ed5015f14b31202425572e5c61eedad4
C43 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\scan_review.py | a84327af5305c16d363d6606a7e9b44e13bdf83ffee486e4900f16564059b01a
C44 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\records\scan_review.txt | b93517f2ac7f88eaaa2855e7d73bd1fd4490c8875b8eab7e56c32bcc0cbd214d
N01 | nocode | 本轮内部审阅、原话授权范围及个人记录。无放行效力。
N02 | nocode | 推导、手算、解释与科学建议。
```