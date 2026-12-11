# DESIGN_PLANTED_SIGNAL_20261128_r6：策略管线的植入信号灵敏度对照与“真实运行对零档”读数（AutoBot，nuPlan 开发集；取代 r5）

级别 3 - 写错的代价是登记补充说明 05 按错的设计冻结，约 70 次对已存开发集真实收益的运行（合成运行速度下约 59 小时，按首轮真实运行的放慢约 164 小时）读出写不成论文句子的数；恢复途径是冻结前的 GPT 一侧终核与负责人对确切字节的签字，签字之前没有任何运行。
Action: none
写于 2026-11-28 19:27，审查方，skills 发布 `T5\cl635_skills_release_active`。相对 r5 [D31] 的改动见把关记录 [D01]，r5 相对 r4 [D30] 的见 [D32]；本页写“同 r4”的各处以 r4 原文为准，r4 相对 r3 的见 [D29]。输入：负责人裁定 [D02][D03][D04]、把关记录 [D05][D06][D07]。下游：与补充说明 v0.4 一起，负责人对确切字节签字。封存的概率不在本页，r3 时写下的不改。

## 1 服务的句子

论文里“登记的第一轮策略在开发集上没有兑现收益”（G_direct 三系统平均 U = −1.577 mm，名义带 −4.061 至 0.907，Δ = 3.185 mm [D09]）旁边，回答读者的疑问：这条管线在真实收益那样的噪声里认得出多大的、由决策时特征决定的信号。负责人的要求是灵敏度不能只靠收益空间与带的半宽 [D10]。

干净结果能支持的最强说法（英文，论文用）：*"Planted into the stored real gains with their within-window correspondence to actions scrambled, decision-time signals of the tested forms met the operational recovery criterion at every tested level from L\*·Δ to 16Δ on the first arrangement, and the boundary at L\*·Δ was reproduced on two further arrangements; the planted share of the realised gain was V of U. The first-round shortfall is therefore not an insensitivity of this pipeline to signals of these forms at the tested sizes from L\*·Δ upward; it does not show that the headroom is unlearnable."* 后半句是登记的不主张 [D11]。

“真实运行对零档”的句子（负责人 15:46 要求预先写定 [D03]）：*"With the correspondence between actions and gains scrambled within each window, the pipeline's output ranks k of n + 1 against the real arrangement, n being the number of valid draws for that statistic."* 零档不是“无信号”：置换保住每个窗口的收益集合，窗口一级的特征仍能预测哪些窗口收益高，去掉的是动作身份与时间上的延续 [D12]。

## 2 设计（已同意的部分照 [D05][D06][D07] 与两份裁定；标“审查方补充”的待签字时确认）

- **背景**：每个可替换窗口的真实收益表整行整列各做一次均匀随机置换；三个系统同一置换；删除表用同一个行置换；各档、各形式在同一抽次上共用同一次置换。整行整列置换有定义（已核实）：可替换窗口都是行号 r = row_offset + (o − 1)·L_w + i 的满矩形，代码在拟合前逐窗检查 [D13]，该检查在两次真实变体运行里没有拒绝 [D14]。
- **派生标签用在哪里**（审查方补充）：同时用于训练、内层选择与外折打分；补充说明 04 的变体只换训练目标 [D15]，本对照不照搬。
- **植入、大小与档位**：主形式取历史合成公式的系统部分 [D16]，窗内中心化，z 照原代码 [D17]；大小 = 知道植入均值的选择器的 U，A(a·f) = a·A(f)，a_k = k·Δ ÷ A(f)。G_direct 0、2、4、8、16 个 Δ（上端由替换收益空间均值 63.9 mm 定 [D18]），P_del 0、2、4、8 个 Δ（上端由删除收益空间均值 31.1 mm 定 [D19]）。另报历史未中心化公式的大小，与合成测试的 15.40 mm 对照。某条阶梯的 A 不是正的有限数，该条阶梯不跑。
- **稀疏形式**（审查方补充）：门 = ctx_ego_speed_last2 [D20] 严格大于全部可替换窗口上（窗口等权、Hyndman–Fan 第 7 型）的 90% 分位数；4、8、16 个 Δ。披露：提出这一列的会话写过“推测真实收益的极端值集中在高速窗口（没有核过）”[D21]。
- **负对照**：f_n = σ_w·f，σ_w 由 window_id 的哈希定，系数取主形式 8 个 Δ 的 a；它的实现大小与按 α 加权的符号平衡在阶段 0 报出。固定哈希仍可能在这批窗口上偶然对齐。
- **抽次、只变置换、恒等排列运行**：同 r4。恒等运行逐字节相同（嵌套折外动作与各外折的 (T*, τ*)，已存选择文件里的最终拟合不比 [D22]）时，“真实运行对零档”每个量的真实一侧都取首轮已存值；不同时每个量都取恒等运行的值；P_del 的窗内秩相关首轮没有存 [D22]，始终是恒等运行的测量。
- **阶段 0（审查方补充，r5 新加）**：一切无标签的量（各 A 与 a_k、门的计数、符号平衡、历史公式的大小、第二族的替身保持率）在任何真实收益读取之前算出；第二族可行与否由审查方据此推导、负责人签字，早于解锁。
- **重复规则**：抽次 1 上的 L₁ 与它下面一档在抽次 2、3 上重跑 [D04]，对 G_direct 主形式、稀疏形式与 P_del 各自做（审查方补充）。r5 的改动：L₁ 在阶段 2 结束、零档全部跑完之后才按第 3 节的判据算出，所以“零档过线”的限定已经在 L₁ 里，不会出现排定复核的档事后被判不合格。稀疏形式的最低档是 4 个 Δ，它的“下面一档”是零档。驱动的选择记录、标准输出与读数文件，不论在本机还是服务器上，阶段 3 结束前都不读。

## 3 判据（审查方补充，比 15:46 同意的更严，待确认）

- M = 同一策略、同一族的 B 次零档三系统平均 U 的最大值。
- **恢复**（操作定义）：三系统平均 U 严格大于 max(Δ, M)，且三系统平均 V 严格大于 max(0, V_ref)。**部分恢复**：V 严格大于 max(0, V_ref)，且不恢复。两者都随附 V 与 U − V。
- 合并判据的后果（披露）：Δ < U ≤ M 且 V 严格大于 max(0, V_ref) 的档记为部分恢复。负对照的恢复一款仍用 Δ 而不用 max(Δ, M)，让它在零档过线时也照样能报警。
- 这两条挡不住全部背景运气：V 只比 0 大一点、U − V 超过 Δ 时也能过（Codex 的例子）。所以论文里叫“操作定义的恢复”，句子随附 V 在 U 里的份额；不写“植入造成了过线”。不另设 V 的份额线，因为没有可登记的推导。

## 4 竞争解释与把它分开的观察

| 竞争解释 | 分开它的观察 |
|---|---|
| 背景里窗口一级的结构让 U 过线 | V 严格大于 max(0, V_ref)；U 还要高于全部零档；V 与 U − V 随附 |
| 一次置换的偶然对齐 | B 次零档；边界在三次抽次上一致；V_ref 按抽次配对 |
| 拟合随机性或平台变化 | 只变置换；恒等排列运行逐字节核对（只证它那一次执行） |
| 主形式太容易 | 稀疏形式，也做边界复核；两种形式都是输入列的函数，写进局限 |
| 管线把窗口一级的特征“学成”不存在的信号 | 负对照失效即停 |
| 置换去掉了时间延续，管线显得更灵敏 | 第二族抽次 1 上 L₁ 一档的植入捕获（V 严格大于 max(0, V_ref)，不依赖背景上限）与第一族同档比，V 的两族数值并列；完整恢复的一致与否只在第二族 B 次零档都跑过时用它自己的 M 判，否则“未判定”。不能说恢复档不受延续影响 |
| 重尾与极端损失被管线回避了 | 所选动作的有害份额（P7 第 5 项，其登记的分母）与同一张派生表上全部合法替换的份额（R_swap，其登记的分母 [D23]）并列，只作替换类的描述；P_del 不作此解读 |
| 三个系统共用车日 | 逐系统列出；判据用三系统平均；披露 |
| 设计是看过首轮结果之后定的 | 档位只由 Δ 与收益空间推出；主形式写定于真实标签接入之前 [D16]；门的动机照实披露 |

## 5 有效条件与读数

- **负对照失效**（只对 G_direct）：负对照的三系统平均 U 严格大于 Δ 且 V 严格大于 max(0, V_ref)，或 V_neg 严格大于同一翻转面上 B 次零档拟合 V 的最大值（相等不算）。失效时不写阶梯句子。
- **零档过线**：已并入第 3 节的 max(Δ, M)。Fable 第四行的后半（零档全距约 Δ）不作判据，零档全距照报。
- **真实运行对零档**：同 r4，另：全弃权的抽次 U 与出手数记 0（有效值），出手窗口兑现均值记 NA；每个量报有效抽次数，位置写作“有效抽次数 + 1 个里的第几个”；差值用该量自己的单位。
- **第二族（条件性后续）**：只报真实值落在哪一族的零档范围之内、真实值与两族零档均值各差多少毫米与方向，并写明后续只在第一族给出极端位置时才跑。不写差别“消失”或“来自”哪一层：即使两族抽次相同，第二族的范围可以包含真实值而均值离它更远（Codex 的例子）。
- **第二族的构造**：同 r4；补明同一抽次里同一录制中同一对象在所有窗口、两种角色、三个系统与删除表上用同一对键（r4 的补充说明一句“随机流由族、抽次号与窗口号确定”会把键按窗口重抽，那就退回了第一族，已改）。替身保持率的分母：同一对象在相邻两个窗口里以同一角色出现的对数。

## 6 结果表（主读数：主形式、G_direct、三系统平均；优先次序：负对照失效 > 拟合不完整 > 非单调或边界不一致 > 其余）

| 区间 | 论文可以写的话 | 下一步（提议，需负责人另行裁定） |
|---|---|---|
| 负对照失效 | 不写阶梯句子 | 查原因，不补跑 |
| 有拟合失败 | 照报不完整，不判 | 查原因 |
| 抽次 1 上非单调，或边界三次不一致 | 逐档、逐抽次列数，不写“自某档起” | 后两个模型的同一对照照第 7 节原样 |
| L* 为 2、4 或 8 个 Δ | 第 1 节的最强说法，写出 L*·Δ 的毫米数与 V 的份额；低于 L* 的所测档与档与档之间可能漏掉 | 照此写进论文；后两个模型照第 7 节 |
| L* = 16 个 Δ | “只在所测最高档（约 51 mm）按操作定义恢复”；首轮没兑现对实际大小的信号说明很少 | 在后两个模型的策略结果之前，提议加强它们的策略管线并事先登记 |
| 所测各档都不恢复 | 在所测各档都没有按操作定义恢复，不推及档与档之间；部分恢复的档照写；第一轮结果照登记报告，论文不用它支撑灵敏度的话 | 同上一行 |

稀疏形式（最低档 4 个 Δ，其下是零档）与 P_del（到 8 个 Δ）各按同一张表另写一行。真实运行对零档的三种位置各对应 Fable 结果表的一行 [D12]。

## 7 带到 Wayformer 与 MTR 的条文

同 r4，另加阶段 0 的次序与 r5 的 L₁ 算法。

## 8 代价

脚本按上限组数 [D24]：G_direct 40 组、P_del 30 组，合成速度约 58.9 小时，按首轮真实运行的放慢约 163.6 小时；B = 9 时 43.1 小时（119.6）；条件性后续 B = 19 时 30.1 小时（83.6），其中第二族抽次 1 的零档若已在阶段 3 跑过就不重跑。**审查方补充（资源预算，需负责人签）**：168 小时是经过的墙钟时间。外推 = 第 1 阶段实际经过的小时数 × 全部非条件阶段（上限组数）的名义工作量 ÷ 第 1 阶段的名义工作量；名义工作量按每组合成运行的秒数（G_direct 4,097、P_del 1,608 [D25]）计，阶段 2、3 用与第 1 阶段相同的并排配置；外推超过 168 小时则 B = 9。168 是 163.6 取整到整天。按放慢串行将近 7 天，241 上的并排能力由第 1 阶段测出；这是这条线的时间风险。

## 9 最强构造

同 r4。

```claims
D01 | count | T5\cl734_cl733_final_check_gate_and_design_r6\GATE_CL734_CL733_CODEX_FINAL_CHECK.md | 1
D02 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
D03 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 13 | contains "设计页里把“真实运行对零档”列为一项预先写定的读数"
D04 | sha | T5\cl726_rulings_1656_and_design_page_handoff\RULINGS_2026-11-28_1656_zero_level_reading.md | 593387d81788af5887ab140882956c01fd669d90d416159a9371d88c86c8f521
D05 | sha | T5\cl709_planted_signal_answers_gate\GATE_CL709_PLANTED_SIGNAL_ANSWERS.md | 2735638075911aff0dbd4c30a1634c10234d9410157d0766ae468f3fcbbc3d28
D06 | line | T5\cl709_planted_signal_answers_gate\GATE_CL709_CODEX_REPLY.md | 53 | contains "V 为正而 U 不过线记为部分恢复"
D07 | sha | T5\cl725_zero_level_answers_gate\GATE_CL725_ZERO_LEVEL_ANSWERS.md | 82befe76638e6039a4c12c5283b100a868cc96d343fc1625bb4896b2ee4765f2
D09 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 111 | contains "G_direct −1.5765848614085816"
D10 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 11 | contains "灵敏度不能只靠收益空间和带的半宽"
D11 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 216 | contains "不说明 headroom 原则上不可学"
D12 | sha | T5\cl720_planted_zero_seeds_consultation\fable_response.md | a6e1526262cf7fa5dd3b3c014e385d4f2d364ece20477cf5f1db50f791f168de
D13 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\core.py | 775 | contains "is not 14 x L_w"
D14 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 4 | contains "没有抛 `LabelRefused` / `VariantRefused`"
D15 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 18 | contains "训练目标与真实评分标签分别传递"
D16 | line | T5\cl162_policy_pipeline_code\REPORT_CL162.md | 71 | contains "D = 30·tanh(z(hd05_dist_last)) − 20·z(rank_ri_div_Nw)"
D17 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 192 | contains "window-equal standardization weights"
D18 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 215 | contains "63.89898100055541"
D19 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 699 | contains "31.097668855743127"
D20 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | 54 | contains "'ego_speed_last2'"
D21 | line | T5\cl709_planted_signal_answers_gate\GATE_CL709_CODEX_REPLY.md | 38 | contains "我推测真实收益的极端值集中在高速窗口（没有核过）"
D22 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 166 | contains "Esel_scores_s%d.npy"
D23 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 192 | contains "每个可替换窗口里 D < 0、D < −Δ、D > Δ 的动作占比的全部窗口日等权均值"
D24 | sha | T5\cl730_cl729_review_gate_and_design_r4\cost_sets_cl730_run1.txt | d178d2f499a7fc50641937fcd7146793ed8973bf1868bc2cb72f8d171ae4513a
D25 | output | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | regex G_DIRECT_SET_SECONDS=4097 P_DEL_SET_SECONDS=1608 | exactly 1
D29 | sha | T5\cl730_cl729_review_gate_and_design_r4\GATE_CL730_CL729_CODEX_REVIEW.md | af30917ccd0bee8238b7b3cf9e8f15a7aa4468d5bed183d73fe46dbea179e903
D31 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\DESIGN_PLANTED_SIGNAL_20261128_r5.md | 4ecd8f50782363c755c0242d95405d50a7918f9c9c9f9b1577d50329a6763ad4
D32 | sha | T5\cl732_cl731_rereview_gate_and_design_r5\GATE_CL732_CL731_CODEX_REREVIEW.md | 8d3dda10f1a704645e814ca892c7886e2e03d68b9d64b239531d6ce4fdef1d11
D30 | sha | T5\cl730_cl729_review_gate_and_design_r4\DESIGN_PLANTED_SIGNAL_20261128_r4.md | 3dd3dcc98acab01d908d7a5688d6a8892bfa5176f73602084fa2b6b070f7eb0e
```
