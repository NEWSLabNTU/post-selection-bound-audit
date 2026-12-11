# Fable 三项建议审阅：独立核实与处置

级别 1 — 错误采纳会改变科学解释或浪费一次性评价；本件是可修订的审查判断，不是设计签字或运行放行。
Action: none
写于 2026-12-01 17:30。使用 research-core 当前副本 [C01]、CL635 纪律 v4、提交检查 v5，以及审查和派发技能 [C02][C03]。输入为完整回答、实际请求、当前条文与先前独立把关；写入本新件；下游为负责人科学决定和既有放行走查；本件无新增 API 花费。[N01]

论文问题：在指定联合删表、固定模型和共同设计日上，描述原生误差与合法改善空间的变化，明确其不能单独识别的机制。不得把咨询中的假设换成实验事实。[C04][N01]

## 1 调用与读取范围

用户批准后向 claude-fable-5-2 完成一次请求，返回模型一致；输入 66,611 UTF-8 字节、27,713 tokens，输出 30,553 tokens（其中服务报告 thinking 26,901），上限 64,000，结束原因 end_turn，耗时 342.9 秒。完整请求与审阅包正文一致，保存文本与原始响应的 text 块一致；完整性检查 16 项通过。没有第二次请求、重试或回退。本地元数据把省略参数注释为默认 adaptive/high，这不是服务默认值的证据，本审查不采用这项注释。[C05][C06][C07][C08]

前提已读：回答全文、实际调用/核验脚本及输出、修订 r5、裁定 r5、原建议附记；冻结设计和正对照设计按本会话先前全文阅读记录继承，重新逐行核对所用段落。当前重读 D5 全文，核对学生化带与点值。背景抽查沿既有记录；本轮最小摘要的背景文件 CALL_PLAN 全读，自有附带闭合核验脚本全读，均未发现新的科学前提。未读且未调用：服务器状态、受保护标签/路径及新模型结果；不据此声称资源、真实覆盖率或放行已成立。[C04][C05][C09][C10][C11][C12][C13][N01]

## 2 逐项四栏处置

表中来源路径见末尾 claims；“回答”指 C06。各行同时判断事实、必要性、对论文结论的影响和归属。不是按同意票数决定。[N01]

| 原判断 | Fable 意见及来源 | 现在的独立判断 | 核实、必要性与处置理由 |
|---|---|---|---|
| S3 可纳入，保留名义覆盖及选择限制 | 回答第 9 行：任意触发都不超过名义错误率 [C14] | **逻辑缺前提，驳回保证；保留条件性集合关系** | 若所有情景上有同一目标的有效潜在合并区间，写错方向事件可包含于区间未覆盖事件。但包含关系界定的是后者的实际概率，不会把“名义 95%”变成真实覆盖；更不保证被选子群或跨 Q 整体错误率。冻结设计已说覆盖未验证。反例脚本给出包含成立、实际错误率仍为 20% 的合成样本空间。这是逻辑反例，不是本实验误差估计。[C15][C16][N01] |
| 两个 SE 不是校准量 | 回答第 11 行：dev 若比例相近，则约 85% [C17] | **算术可重现，实验外推不采用** | 在对称正态区间且 SE 比是实际尺度比的假设下，算得 0.845974；本例是学生化日带，两个 SE 估计对象不同，训练支持不等于 dev，Y 只有两车。Fable 已标示示意，不能再把它列为实验风险的定量事实；不据此改阈值或加实验。[C16][C18][C19][N01] |
| 同日换种子提供有限重复信息 | 回答第 14–19 行：只新增第二种子符号、检验训练路径对齐 [C06] | **限制有价值，信息量和“检验”说法过强** | 线性平均在同一共同支持上成立；但宽度可触发，别的 Q 可触发，首对原支持与四模型共同支持还可不同。首对在共同支持上的点值与合并精度都须重新判读，不是只读一个新增符号；同号也不能识别训练路径机制。保留同日描述，不要求新日重复。合成支持收缩例展示原首对正值变成共同支持负值。[C16][C20][C21][N01] |
| H 对论文问题有直接意义，未声称其方向更重要 | 回答第 21 行批评“H 比 J 更重要”，并称 S3 消除耦合 [C22] | **部分采纳，部分驳回** | “更重要”确实出现在修订 r5 的补充理由中，未在我的原建议中用作定量事实；价值判断不需训练窗 H 排零才能成立。S3 的合理理由是给有论文用途的 H/Hdel 自身排零以重复机会。它减少 J-only 依赖，未取消 J 可用性/宽度优先门；不能写“消除耦合”。[C09][C10][C23][N01] |
| J-only 为唯一备选 | 回答第 23、30–32 行：J-only 更省，备选无条件第二对 [C06] | **保留 J-only，拒绝改为无条件追加** | 固定相同输入与可用性时，S3 触发集合包含 J-only，资源机会增加；实际增量未知。无条件追加改变负责人的条件追加/空闲资源安排，并在无带、无重复需求时也花费，收益未建立，不因“更干净”接受。[C16][C23][C11][N01] |
| 缺带与含零严格分开 | 回答第 32 行：不追加只剩 J 窄且三带含零 [C24] | **明确事实错误，驳回** | J 无带可不追加，即使 H 排零；J 窄含零且 H 缺带、Hdel 含零也可不追加。两类反例均按 M3 验算。不能用该错误前提推测不追加概率或无条件训练的成本优势。[C16][C23][N01] |
| 原 §5 明确触发 Q 风险；未保证其他 Q 无偏 | 回答第 26 行批评 §5“偏差只针对” [C25] | **定位错，但确有一处过窄文字，应作解释更正** | “只针对”在修订 §0 的历史处置表，§5 没有“只”。相关 Q 也可能受选择影响，方向和大小依联合分布，不能一律叫同向偏差。通过附记澄清历史表，不改估计、阈值或再造校正区间。[C26][C27][N01] |
| Δ 沿原 J 目标，终局各 Q 共用 | 回答第 27–28 行：辅助 Δ 未校准，标触发者 [C06] | **已有边界，非新增验收门** | 共用 mm 精度标尺不等于 H/Hdel 覆盖校准，原设计也未这样声称。终局披露分支已有要求；是否每句复述触发者是写作安排，读数前不得对外暴露原因。不要把可选注记变成新增测试或记录义务。[C15][C23][N01] |
| r4 漏排队状态，r5 补齐 | 回答第 36 行：M4 已解决启动，缺的是归类 [C28] | **采纳准确定位** | 我原建议就是排队状态与“未启动不可用”的衔接问题；不是 M4 没有启动路径。已有精确差异把关，不另做一轮。此处属于条文，已由 r5 修复。[C09][C10][C12][N01] |
| r5 可签，等待管理须在放行前落实 | 回答第 38–46 行：无限等待无出口，必须 r6/附记 [C29] | **有用的资源问题；“r5 科学无效、必须 r6”不成立** | 暂定本来就不发终局句；缺固定截止不导致错误方向。r5 已有确定不可用及完整性停报出口，但未明确“资源长期不足而主动不再等待”。如要允许这一类正常收口，可在首次 dev 前一并签极短补充，避免读后新增选择；不虚构数字时限、不为版本号重做条文。将其作为建议的可用性安排，不改判据，不称本实验无法合法继续。[C10][C29][N01] |
| 需防结果选择 | 回答第 42–44 行：只看追加位且只损失方向，所以无结果依赖 [C06] | **盲态措施有用，免偏保证驳回** | 追加位已由结果决定；看不到数值降低风险，不等于统计独立。“不能新造某例方向”不保证选择后的比例或解读无偏。既定资源依据、裁定不可撤回、保留所有不可用结果有实际价值；无需新增校准实验。建议文字将这三点写清，不声称消除所有选择。[C16][C23][N01] |
| M1 与 S3 都须明确确认 | 回答第 51 行：签栏缺 M1 [C06] | **采纳小改，非新的科学议题** | 原建议正文已说签字含 M1，填栏只列版本；明确填栏可防误签。不是再要求负责人重新讨论已知理由。[C09][C11][N01] |
| FAIL 与两处让步照记 | 回答第 59 行称“照记并披露是合规路径” [C30] | **收窄** | 等负责人裁定是登记路径；写论文和在未过对照时继续是裁定明确承认的偏离/让步。不能用“合规”抹掉这两项，也不能把通过身份审计当成灵敏度成立。[C11][N01] |
| 模型×块交互不能排除；保留限定描述 | 回答第 61–68 行要求非零限制及反例 [C31] | **有价值，采纳简洁对称说明；不抹去描述性量** | 由原分解 e=(τX+τY)/2+(hX−hY)/2 可见，交互能产生非零。脚本用已披露的两块点值重现无暴露分量的同一 e，但这只是不可识别性反例，不证明真机制如此。原登记 §8 和英文末句已经限制机制归因，故不是新发现整项实验无效。加一句明确非零边界即可；固定联合删表拟合间的配对描述仍成立。[C04][C16][C32][C11][N01] |
| 原正效应例子说明 FAIL 不等于无效应 | 回答第 68 行：配反例或删除正例 [C06] | **保留原条件性例子，增加反面可能即可** | 正例与反例分别证明不能推出“无效应”和不能推出“有暴露机制”；不是二择一。无需新测 m，也不把反例的假设数当测量。采用下节英文补句，不扩写整段。[C31][C32][N01] |
| 原裁定与确切附记可联合签 | 回答第 78–82 行：附记足够，补 SHA/替换位置及最低披露 [C06] | **接受定位改进，拒绝无边界的编辑授权** | 原附记已用 claims 绑定双方 SHA，但逐处列替换位置更清楚。三个 r5 须分清，正对照设计 r5 不替换。附记给确切新句即可；不授予以后随意改已签科学解释的权限，也不为排版强制合并版。[C09][C11][N01] |
| 资源/实际实现留放行走查，数值已闭合 | 回答第 90–102 行列缺失事实 [C06] | **分类处理，拒绝重复工作** | 辅助方向的论文用途与最坏追加成本是价值决定；资源现状和正式合成/真实入口仍属放行。差异与数字来源已在前序把关闭合，不因 Fable 看不到本机文件而重开。既有均值若非判断所需，不新增读取。当前无需再做对照或另问一次模型。[C09][C12][N01] |
| 不将排版偏好当科研门 | 回答第 70–76 行可选措辞 [C06] | **成稿时处理，不阻塞签字** | 向外舍入、带条件与 Y 失败条件已有来源；内部词、重复审计句、时态属于编辑。签署日期必须真实，未发生事件不得写已发生；其余不升级成实验或验收要求。[C11][C12][N01] |

## 3 三项最终建议（均待负责人决定）

1. **S3：建议纳入。** 方法仍为 J 有带、宽度达标后，任一可用 Q 严格排零可追加；保留单对不写方向及逐 Q 终局。理由是 H/Hdel 的方向对改善空间问题有用途，让其获得自身信号触发的有限重复机会。风险是条件选择、共同日/车相关和追加成本，覆盖未校准；若辅助方向不用于论文或成本不值得，改为 J-only。备选仅 J-only，不采用无条件追加。[C09][C10][N01]

2. **修订：保留 r5，不退 r4，也不因这次咨询自动出 r6。** 排队状态已由 r5 解决；实现缺口照原 CL770 派发进入放行走查。建议首次 dev 前在同签附记中增加下述资源停止等待办法，其价值是允许确定收口，不是修复统计有效性。主要风险为读后任意改变可用性；若在放行安排中已绑定等价资源规则，则不再重复。备选是继续按 r5 等待而不新增主动结束等待权，接受不能据时间自行宣布不可用。[C10][C12][C29][N01]

   建议的科学约束文字：资源或期限导致停止等待的适用条件，在本轮首个 dev 访问前书面绑定；负责人按这些条件、在结果侧至多获知追加一位且不接触数值或触发原因的状态下裁定，记录外部资源事实、理由与读钟时间。裁定不可撤回，进入第二对不可用的既有终局，列入完整报告；不得因此更换候选、重训、追加第三对或将完整性事故转成普通不可用。实际预算、优先级和期限依资源计划确定，不在此凭空给数。[N01]

3. **裁定：建议保留裁定 r5，与明确的版本/来源及解释附记一起签。** FAIL、两处让步、不重做正对照、不测 m 的决定不变。原登记和原披露已经排除强机制归因，增加下面对称句有价值，避免读者只读到零结果的限制。主要风险是把描述性联合删表差读成独立暴露机制；若审计有实质反证或真实实现守不住一次性边界，暂停受影响步骤。备选仅停止该附录线，不另花费做不改变下一步的对照。[C04][C11][C12][N01]

   英文建议补在近零限制句之后，保留原条件性正例：

   > Conversely, a non-zero development contrast would not by itself identify an exposure mechanism: a block-dependent arm difference could also produce it. The contrast remains a descriptive comparison of the two fixed joint-deletion fits on the registered support; interpreting it through the additive exposure decomposition requires the stated assumptions, including the absence of an additional model-by-block interaction.

   此句为待签草案，不宣称已经写入裁定。修订历史表“偏差只针对”应在同签附记中明确为“触发 Q 存在所述选择风险；相关 Q 亦可能受影响，不保证其偏差方向或大小”。签栏明确 M1 和 S3。裁定的规范修订版本引用定位为原第 5、14、35 行及 C05；原第 9、18、28 行中的正对照设计 r5 保持原指向。原稿与已交付附记均不覆盖；如负责人采纳这些补充，形成同签确切字节后生效。[C11][C26][C27][N01]

## 4 验算、校准及自身错误

独立脚本先存摘要再运行，以合成例与源文本数字核验上述逻辑；192 条状态枚举及 8 项断言通过。它不读取实验标签、不运行生产打分，不把示例频率当真实覆盖率。第一版数值正则把句末点号一起捕获，Decimal 解析失败；另存 v2 修正解析器，输入和判断未改，保留第一版与首轮输出。[C16][C33][C34][N01]

事前预测为支持 S3 0.70、支持明确排队状态 0.75、接受原裁定加附记而不强制合并 0.60；三项宽口径均发生，但 Fable 对后两项附加条件，不能记为“原件无条件可签”命中。预测文件未进入请求；本轮按用户要求把已发表的三项建议作为审查对象发送，不称之为隐藏立场的盲审。[C07][C35][C06][N01]

我在中间更新中称等待出口为“实质补充”，本记录进一步区分：有用的资源收口权，不是已经证明的科学致命缺口；不为这一点强制重出 r6。不会根据 Fable 的意见一概增设工作。外部答复的错误和本地解析错误均保留，未再次调用 API。[C05][C16][N01]

SUPERSEDED-OK check_review_logic.py 保留首轮解析失败的原脚本；判断以 v2 和其输出为准，不运行旧稿。

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl634_replay_case_e2\SKILLS\research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
C03 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C04 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C05 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\META_FABLE_THREE.json | d54b3f30d2d0cef00ec210511a4bec41197b9761f48299d6988893f86a7154bf
C06 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | cafcf2fa52d3004fd0f32837c99615d74edf437167c10a76639288634a2de504
C07 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\PACKET_FABLE_THREE_RECOMMENDATIONS.md | 7ec90e0904149344a99f00fc322ec1ec8a5b5c747a82eec4653c825e6e2b05cb
C08 | output | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\VERIFY_RESPONSE.txt | regex observed=True expected=True | exactly 16
C09 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\DECISIONS_AND_RULING_R5_SOURCE_ADDENDUM.md | 9be7d03e22f09739652b01f25d7f8e5ff88fe624dfe214b8e296137c783b4f48
C10 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C11 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C12 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\GATE_CL844_CODE_REVIEW.md | 1ed661a2e08ddf9f1031e072331206790f81e788978824e8746f3c652947e0e5
C13 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\verify_live_response.py | 573e26ed70046a91726e2018692657e0fd8f8b0918b17277baf3c96394d94adf
C14 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 9 | contains "触发规则不改变名义误写率"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 144 | contains "覆盖率未验证"
C16 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\CHECK_REVIEW_LOGIC_v2.txt | 1324276cc4bd1f46b464bc6d83e967cbb5e7224d9adc571f8b6d324d7c9d5813
C17 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 11 | contains "不能当校准值"
C18 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 67 | contains "lower, upper = point - qhigh * se, point - qlow * se"
C19 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 63 | contains "t = (points[ok] - point) / standard_errors[ok]"
C20 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 200 | contains "不用四模型支持重算或改写当初的决定"
C21 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 63 | contains "同一四模型共同窗"
C22 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 21 | contains "S3 消除了它"
C23 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 52 | contains "只有另知三条带都可用"
C24 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 32 | contains "三带都含 0"
C25 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 26 | contains "偏差只针对"
C26 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 17 | contains "偏差只针对"
C27 | line | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 107 | contains "触发排零的那个 Q"
C28 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 36 | contains "状态归类"
C29 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 40 | contains "停止等待"
C30 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 59 | contains "合规路径"
C31 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\live\RESPONSE_FABLE_THREE.md | 61 | contains "非零也不能凭此归因于暴露"
C32 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "(h_X − h_Y)/2"
C33 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\check_review_logic_v2.py | e1877814689602a0f344c8d9fdde802cc4a5315870f747b228d921652d1dd801
C34 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\fable_three_recommendations\check_review_logic.py | 8f783e7fcf855a594729bf9c6971479f53167a6dcea729be7192a8bc33ccb14f
C35 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\fable_three_prior_expectations.txt | 3a494a58a53429c4ae92a1f866254d35aca411c81486a5723e6122f7217c88ae
N01 | nocode | Independent mathematical reasoning, synthetic counterexamples, advice and proposed wording; no claim that proposed rules are implemented, signed or authorised.
```
