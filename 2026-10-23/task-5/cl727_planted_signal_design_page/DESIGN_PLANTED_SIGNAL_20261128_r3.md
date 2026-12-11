# DESIGN_PLANTED_SIGNAL_20261128_r3：策略管线的植入信号灵敏度对照与“真实运行对零档”读数（AutoBot，nuPlan 开发集；取代 cl700 的 r2）

级别 3 - 写错的代价是登记补充说明 05 按错的设计冻结，约 60 次对已存开发集真实收益的运行（合成运行速度下约 50 小时，按首轮真实运行的放慢约 138 小时）读出写不成论文句子的数；恢复途径是冻结前的 GPT 一侧复审与负责人对确切字节的签字，签字之前没有任何运行。
Action: none
写于 2026-11-28 17:15，审查方（按交接 [D01] 新开的会话），skills 发布 `T5\cl635_skills_release_active`。输入：负责人三份裁定 [D02][D03][D04]、四份把关记录 [D05][D06][D07][D08]、两轮问询包与答复、交接第 3 节列的来源（读取记录 [D09]）。写入目标：本文件；同目录的补充说明 05 草稿依本文件写。下游：两份一起送 Codex 复审，负责人对确切字节签字；运行的派发在签字之后另写。可能的花费：无。封存的概率在另一个文件夹，不在本页；摘要前缀 2cea2a32，全长摘要与路径在复审答复回来之后交出。

## 1 服务的句子

论文里“登记的第一轮策略在开发集上没有兑现收益”（G_direct 三系统平均 U = −1.577 mm，名义带 −4.061 至 0.907，Δ = 3.185 mm [D11]）旁边，回答读者的疑问：这条管线在真实收益那样的噪声里认得出多大的、由决策时特征决定的信号。负责人的要求是灵敏度不能只靠收益空间与带的半宽 [D04]。

干净结果能支持的最强说法（英文，论文用）：*"Planted into the stored real gains with their within-window correspondence to actions scrambled, decision-time signals of the tested forms were recovered by the same registered pipeline from L\*·Δ upward. The first-round shortfall is therefore not an insensitivity of this pipeline to signals of these forms at or above that size; it does not show that the headroom is unlearnable."* 后半句是登记的不主张 [D12]，照写。

“真实运行对零档”读数服务的句子（负责人 15:46 要求预先写定 [D03]）：*"With the correspondence between actions and gains scrambled within each window, the pipeline's output ranks k of 20 against the real arrangement."* 零档不是“无信号”：置换保住每个窗口的收益集合，窗口一级的特征仍能预测哪些窗口收益高，去掉的是动作身份与时间上的延续 [D13]。此前文件里“切断特征与收益的联系”说重了，本页不用。

## 2 设计（已同意的部分照 [D05][D06][D08] 与两份裁定；标“审查方补充”的是本页新写，待签字时确认）

- **背景**：每个可替换窗口的真实收益表 D_w（14 × L_w）整行（在场对象）整列（候选）各做一次均匀随机置换；三个系统同一置换；删除表 G_del,w（14 行）用同一个行置换；各档、各形式共用同一次置换（同一个“抽次”）。整行整列置换有定义的依据（已核实，读代码与登记）：可替换窗口都是 N_w = 14 + L_w、行号 r = row_offset + (o − 1)·L_w + i 的满矩形，读表与变体代码在任何拟合前逐窗检查这一点 [D14]，该检查在 R-add、R-loso 两次真实运行里没有拒绝 [D15]；登记的合法替换总数是 Σ 14·L_w [D16]；S0 不满 14 个对象的 423 个窗口 L_w 都是 0、不可替换 [D17]。Top-1 以外的两个指标用同一映射置换，不加植入，本对照不读。
- **植入**：主形式取历史合成公式的系统部分 [D18]，去掉常数项，在每个窗口内对全部合法替换中心化：f = 30·tanh(z(hd05_dist_last)) − 20·z(rank_ri_div_Nw) + 15·z(ho11_speed_last2)·1[z(hi11_speed_last2) > 0]，z 照原代码按窗口等权标准化 [D19]；删除表用 25·tanh(z(ho05_dist_last)) − 10·z(ho11_speed_last2)，在 14 个槽位内中心化。标签 = 置换后的背景 + a_k·f。
- **大小与档位**：大小 = 知道植入均值的选择器的 U（每窗取植入均值的最大值，三级聚合、全部 2,915 个评估窗口零扩展），以 Δ 为单位 [D06]。f 已中心化，最大值不小于 0，所以大小对 a 成正比，a_k = k·Δ ÷ 大小(a = 1)，与标签无关、三个系统相同。G_direct 取 0、2、4、8、16 个 Δ（6.37、12.74、25.48、50.96 mm [D20]），P_del 取 0、2、4、8。1 个 Δ 不作档位：植入本身对 U 的贡献至多等于大小，过线只能来自背景 [D06]。
- **稀疏形式**：同一函数乘门 g_w，只在门开的窗口有信号，跑 4、8、16 个 Δ（大小照上式在门后重算，a 因此更大；报告门内的幅度）。门由决策时可见的一列决定 [D21]。**审查方补充（我的决定）**：门 = ctx_ego_speed_last2 [D22] 在 2,455 个可替换窗口上（窗口等权）的上十分之一。理由：它是一列现成的窗口情境特征，按速度分层也是第二轮修正与机制分析所用的轴；选它不看任何收益。不并列第二个门：要找“噪声不集中处”的门就得先看真实收益，那违背选门不看收益；改为在结果里描述背景收益在门内与门外的离散程度（第 4 节），它回答“没恢复是不是因为门开在噪声大处”。
- **负对照**：主形式按窗口翻转符号，符号由 window_id 的哈希决定（决策时不可见，任何决策时特征上的条件均值为零），8 个 Δ（取主形式 8 个 Δ 的同一 a）。**审查方补充**：档位取 8 个 Δ，理由是要在背景扰动足够大时看管线会不会“学到”不存在的东西；16 个 Δ 时植入已接近替换收益空间的均值 63.9 mm [D23]，背景的形状被改得太多。
- **置换抽次**：第 1 次抽次跑全部档与形式；第 2 次抽次跑主形式 4 个 Δ；零档共 19 次抽次，G_direct 与 P_del 共用 [D04]。
- **只变置换**：折、拟合种子、预算网格、阈值网格、机器与设备照首轮固定 [D04]。首轮运行在 241、`--device cuda`、4 线程 [D24]。
- **恒等排列运行**：经对照的代码路径、以恒等置换且不植入跑一次，两项策略都跑；规则事先写定：嵌套折外动作与各外折的 (T*, τ*) 与已存结果逐字节相同，则已存结果作真实一侧；不同则照实披露，新值只用于本对照的读数，登记结果不变 [D04][D13]。它是对真实标签的又一次运行，补充说明里点名并写原因 [D04]。
- **重复规则**：第 1 次抽次上最低的恢复档与它下面一档，在第 2、3 次抽次上也跑，三次一致才写“恢复” [D04]。**审查方补充（待确认）**：裁定原文不限策略，CL725 的机时只算了 G_direct；本页对 P_del 同样适用，至多多 4 组（约 1.8 小时）。哪几档要重跑由驱动按事先写定的规则从第 1 次抽次的数自动算出，不经任何人看数。

## 3 竞争解释与把它分开的观察

| 竞争解释 | 分开它的观察 |
|---|---|
| 背景里窗口一级的结构（哪些窗口收益高）让 U 过线，并没有学到植入 | 两条同时成立才算恢复：三系统平均 U 严格大于 Δ，且所选动作的植入均值 V 高于零档那次拟合的动作在同一植入面上的 V_ref [D06] |
| 一次置换的偶然对齐 | 19 次零档给出置换间的离散；重复规则；第 2 次抽次的 4 个 Δ |
| 拟合随机性或平台变化 | 只变置换；恒等排列运行逐字节核对 |
| 主形式太容易（输入里现成列的平滑函数；缩小预算下就兑现约 11.9 mm [D25]） | 稀疏形式；两种形式都是输入列的函数，这一层照实写进局限 |
| 管线把窗口一级的特征“学成”不存在的信号 | 负对照：其 V 不得高于 19 次零档拟合在同一翻转面上的全部 V（审查方补充） |
| 置换去掉了同一对象在相邻窗口间的延续，训练样本比真实更独立，管线显得更灵敏 | 不能完全分开。**审查方补充（待确认）**：保住延续的一族置换若可行（第 6 节），在它的一次抽次上跑主形式的 L*（第 1 次抽次所得）与下一档，两项策略各两组；与主读数一致才写“恢复档不因去掉时间延续而改变”，不一致照实写。不可行则写成局限 |
| 重尾与极端损失被管线回避了 | 背景是真实收益，极端值保留；登记的有害动作份额与分位数照报 |
| 三个系统共用车日，不是三次独立重复 | 逐系统列出，判据用三系统平均；披露 |
| 设计是看过首轮结果之后定的 | 档位只由 Δ 与替换收益空间推出；主形式写定于任何真实标签接入之前 [D18]；门选自决策时特征、不看收益；披露写明时点 |

## 4 对照、读数与分辨率

- **阳性对照**是植入阶梯本身。**阴性**是零档与负对照。
- **有效条件**（审查方补充，由 Fable 结果表第四行 [D26] 写成可判的规则）：若某次零档的三系统平均 U 大于 Δ，或负对照按两条判据算作恢复、或其 V 高于全部 19 次零档的 V，则“自某档起恢复”只对满足下面一条的档写：该档在第 1、2、3 次抽次上的 U 都大于 19 次零档 U 的最大值。
- **阶梯读数**：每档、每形式、每系统与三系统平均报 U、V、V_ref、U − V；“部分恢复”= V > V_ref 而 U 不严格大于 Δ；在 2、4、8、16 上恢复集合不是向上封闭的，记“非单调”，不报 L*；三次不一致记“不一致”，逐抽次列出。比较一律用点值；名义带照登记附上，不用来排除 0 或 Δ [D27]。
- **真实运行对零档**（负责人 16:56 同意的六条 [D04]）：G_direct 与 P_del 各自，逐系统并报三系统平均；三个量：U、窗内分数与收益的秩相关、出手数与出手窗口上的兑现均值；逐次列出，报“20 个里的第几个”、真实减零档均值的毫米差与蒙特卡洛标准误、低于、并列、高于的次数；不给 p 值，不写显著。已存首轮结果里有 G_direct 的窗内秩相关 [D28]；P_del 的没有存，其真实一侧取自恒等排列运行（逐字节相同时它就是同一拟合），这一点在补充说明里写明。
- **不花钱的核对**：随机替换 R_swap 的逐窗值用精确求和的均值 [D29]，与表内次序无关，所以在每张零档表上应与已存值 −1.3268731740276534 mm（三系统平均）逐位相同 [D11]，作置换实现的验收性质。
- **描述项**：背景收益的窗内标准差在门内与门外的窗口等权均值（每次抽次相同，因为置换不改窗内集合）；历史公式的大小（a = 1 时，标签无关）作参照。
- **分辨率**：抽样单位是车日，40 天、五折；G_direct 三系统平均 U 的名义带半宽 2.484 mm、合 Δ 的 0.78 倍 [D30]。档位间隔是 2 倍，L* 的分辨率就是 2 倍。19 次零档把置换间的标准差估到约 ±17% [D26]，位置读数是“20 个里的第几个”。

## 5 结果表（主读数：主形式、G_direct、三系统平均；我的概率已另行封存，见文首）

| 区间 | 论文可以写的话 | 下一步 |
|---|---|---|
| 有效条件不成立 | 对照在零档离散范围内的档位上不作解释；只写满足第 4 节规则的档 | 查背景对齐的来源（逐系统、逐抽次），不补跑 |
| L* 为 2、4 或 8 个 Δ，三次一致 | 第 1 节的最强说法，写出 L*·Δ 的毫米数；小于它的同形式信号可能漏掉 | 照此写进论文；Wayformer、MTR 照第 8 节的同一规格 |
| L* = 16 个 Δ | 管线在真实收益噪声下只认得出约 51 mm 的信号，接近替换收益空间均值的八成；首轮没兑现对实际大小的信号说明很少 | 在 Wayformer、MTR 的策略结果产生之前，按这里的读数加强它们的策略管线并事先登记（教训：11-17 的弱选择器） |
| 到 16 个 Δ 都不恢复 | 管线在真实收益噪声下认不出收益空间之内的植入信号；首轮没兑现不能作为关于可学性的证据；部分恢复的档照实写（学到了植入、背景损失把 U 压住） | 同上；论文里第一轮策略结果降为描述，不承担灵敏度的话 |
| 非单调或三次不一致 | 逐档、逐抽次列数，不写“自某档起” | 同上一行的前半；不补跑 |

五个区间对应五句不同的话。稀疏形式与 P_del 各按同一张表另写一行，主读数不因它们改变。真实运行对零档的三种位置（在 19 次之内、低于全部、高于全部）各对应 Fable 结果表的一行 [D26]，“高于全部”时照写“阳性对照仍未通过”。

## 6 条件性后续：保住时间延续的一族置换（负责人同意进设计、可行性核过再定 [D04]）

- 可行性（已核实到代码一层）：特征表本身不存对象编号，构建特征时从 cache_v2 的逐窗元数据读槽位与候选的对象编号 [D31]，cache_v2 是登记允许读的无标签输入。所以每段录制内给每个对象一个随机键可以做到；真正可行与否由执行方无标签地数出“相邻窗口里同一对象拿到同一替身的比例”后再定。
- 定义（假设，执行方第 1 步无标签地核）：每段录制给每个对象一个随机键；每个窗口里，按键排序后第 j 位的槽位拿第 j + 1 位（循环）槽位那一行的收益，候选同样处理。
- 触发：G_direct 或 P_del 的三系统平均 U，真实值严格低于或严格高于全部 19 次零档（与某次零档相等算作在其内，不触发）。触发后跑 5 次抽次、两项策略，末尾读一次；真实值在第一族之外而在这一族之内，写“差别来自时间延续”；两族之外，写“来自动作身份”。

## 7 代价

脚本算出 [D20]（每组用合成运行的计时；括号里乘首轮真实运行的放慢 2.777 倍）：G_direct 33 组、P_del 27 组，合计约 49.6 小时（137.8）；减到 9 次零档时 33.8 小时（93.8）；条件性后续 5 次抽次 7.9 小时（22.0）；第 3 节保住延续一族上的阶梯核对 4 组 3.2 小时（8.8）[D32]。并排跑会不会改数没有测过；恒等排列运行与其余各组在同样的并排条件下跑，它的逐字节核对因此也覆盖并排这一项。每组都读已存的真实开发集收益，各记一次访问；不读留出集，不新打分，不调用预测器。**审查方补充（待确认）**：从 19 次减到 9 次的触发线取第 1 阶段实测的每组墙钟乘剩余组数，超过全部阶段 144 小时即减。依据：144 小时是按放慢倍数串行的估计 137.8 小时取整到 6 天，触发只在实际比最悲观的估计还慢时才发生；它只决定写“20 个里”还是“10 个里”。

## 8 带到 Wayformer 与 MTR 的条文（在各自开发集策略结果产生之前写定）

原样带过去：置换的构造与共用规则；大小的定义与档位（各用自己的 Δ）；两种形式与负对照（列名在新特征表里逐列对应，对应不上的列由审查方事先指定替代并写明）；门的规则（同一列、同一分位）；两条判据、部分恢复、非单调、有效条件；19 次零档与恒等排列规则；重复规则；分阶段与触发线。不带的：AutoBot 的毫米数与机时。

## 9 最强构造

被测的是登记的第一轮管线本身，不是最强的选择器；这是有意的，对照要回答的是“论文报告的这个没兑现”的灵敏度。带进来的教训：弱选择器在真实标签上没兑现，不能读成不可兑现（11-17）；合成高斯噪声下通过不代表真实噪声下也行，所以背景用真实收益；Δ 档靠植入本身过不了线（Codex 指正）；零档不是无信号（Fable 指正）；历史公式很容易学，所以有稀疏形式。

```claims
D01 | sha | T5\cl726_rulings_1656_and_design_page_handoff\HANDOFF_CL726_PLANTED_SIGNAL_DESIGN_PAGE.md | 1d70a061df643d02732370703944e747737bb29eb5ff6c8bd2bdeb2465807257
D02 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
D03 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 13 | contains "设计页里把“真实运行对零档”列为一项预先写定的读数"
D04 | sha | T5\cl726_rulings_1656_and_design_page_handoff\RULINGS_2026-11-28_1656_zero_level_reading.md | 593387d81788af5887ab140882956c01fd669d90d416159a9371d88c86c8f521
D05 | sha | T5\cl709_planted_signal_answers_gate\GATE_CL709_PLANTED_SIGNAL_ANSWERS.md | 2735638075911aff0dbd4c30a1634c10234d9410157d0766ae468f3fcbbc3d28
D06 | sha | T5\cl709_planted_signal_answers_gate\GATE_CL709_CODEX_REPLY.md | e97f04cee191b412242fdd78139bb8582f1689dbd69d51e15480977ac9bc4159
D07 | sha | T5\cl723_cl720_presend_review_gate\GATE_CL723_CL720_PRESEND_REVIEW.md | 103b9056fd29d94d82a6a6e35ef093120199083e1180f8746dccf4609649556f
D08 | sha | T5\cl725_zero_level_answers_gate\GATE_CL725_ZERO_LEVEL_ANSWERS.md | 82befe76638e6039a4c12c5283b100a868cc96d343fc1625bb4896b2ee4765f2
D09 | count | T5\cl727_planted_signal_design_page\READING_RECORD_CL727.md | 1
D11 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 111 | contains "R_swap −1.3268731740276534、H_cv 0.5313456956234818、G_direct −1.5765848614085816"
D12 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 216 | contains "不说明 headroom 原则上不可学"
D13 | line | T5\cl720_planted_zero_seeds_consultation\fable_response.md | 5 | contains "It is therefore not a no-signal level"
D14 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 775 | contains "is not 14 x L_w"
D15 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 4 | contains "没有抛 `LabelRefused` / `VariantRefused`"
D16 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 162 | contains "合法替换总数 Σ K·L_w = 1,647,996"
D17 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 163 | contains "423 个窗口的 S0 不满 14 个对象，这些窗口的 L_w 都是 0"
D18 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 71 | contains "D = 30·tanh(z(hd05_dist_last)) − 20·z(rank_ri_div_Nw)"
D19 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 192 | contains "window-equal standardization weights"
D20 | sha | T5\cl727_planted_signal_design_page\cost_sets_cl727_run1.txt | 38e7b537e84fd07e17fac50b3295cb730e83aae26462f793e9eb2540bf5b1eed
D21 | line | T5\cl702_planted_signal_codex_answer\REPLY_CL709_CODEX.md | 9 | contains "observable at decision time"
D22 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | 54 | contains "'ego_speed_last2'"
D23 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 215 | contains "63.89898100055541"
D24 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 47 | contains "--threads 4 --device cuda --delta 3.1852250056378315"
D25 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 94 | contains "11.85 [9.90, 13.79]"
D26 | sha | T5\cl720_planted_zero_seeds_consultation\fable_response.md | a6e1526262cf7fa5dd3b3c014e385d4f2d364ece20477cf5f1db50f791f168de
D27 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 201 | contains "不用它排除 0 或 Δ"
D28 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 1082 | contains "top1.spearman \| 0.009760650752063808"
D29 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 195 | contains "out['U'][e] = fsum_mean(D.tolist())"
D30 | line | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 52 | contains "three-system mean \| -1.577 \| -4.061 to 0.907 \| 2.484"
D31 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | 352 | contains "slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids']"
D32 | output | T5\cl727_planted_signal_design_page\cost_sets_cl727_run2.txt | regex PERSISTENCE_LADDER_CHECK g=2 p=2 hours_syn=3\.2 hours_slow=8\.8 | exactly 1
```
