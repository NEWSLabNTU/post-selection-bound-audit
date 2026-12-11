# DESIGN_PLANTED_SIGNAL_20261128_r4：策略管线的植入信号灵敏度对照与“真实运行对零档”读数（AutoBot，nuPlan 开发集；取代 r3）

级别 3 - 写错的代价是登记补充说明 05 按错的设计冻结，约 70 次对已存开发集真实收益的运行（合成运行速度下约 59 小时，按首轮真实运行的放慢约 164 小时）读出写不成论文句子的数；恢复途径是冻结前的 GPT 一侧再审与负责人对确切字节的签字，签字之前没有任何运行。
Action: none
写于 2026-11-28 18:39，审查方（写出 r3 的会话），skills 发布 `T5\cl635_skills_release_active`。相对 r3 的每处改动及理由见把关记录 [D01]。输入：负责人裁定 [D02][D03][D04]、把关记录 [D05][D06][D07]、读取记录 [D08]。下游：与补充说明 v0.2 一起送 Codex 再审，负责人对确切字节签字。封存的概率不在本页，r3 时写下的不改。

## 1 服务的句子

论文里“登记的第一轮策略在开发集上没有兑现收益”（G_direct 三系统平均 U = −1.577 mm，名义带 −4.061 至 0.907，Δ = 3.185 mm [D09]）旁边，回答读者的疑问：这条管线在真实收益那样的噪声里认得出多大的、由决策时特征决定的信号。负责人的要求是灵敏度不能只靠收益空间与带的半宽 [D10]。

干净结果能支持的最强说法（英文，论文用）：*"Planted into the stored real gains with their within-window correspondence to actions scrambled, decision-time signals of the tested forms were recovered by the same registered pipeline at every tested level from L\*·Δ to 16Δ on the first arrangement, and the boundary at L\*·Δ was reproduced on two further arrangements. The first-round shortfall is therefore not an insensitivity of this pipeline to signals of these forms at or above that size; it does not show that the headroom is unlearnable."* 后半句是登记的不主张 [D11]。

“真实运行对零档”的句子（负责人 15:46 要求预先写定 [D03]）：*"With the correspondence between actions and gains scrambled within each window, the pipeline's output ranks k of B + 1 against the real arrangement."* 零档不是“无信号”：置换保住每个窗口的收益集合，窗口一级的特征仍能预测哪些窗口收益高，去掉的是动作身份与时间上的延续 [D12]。

## 2 设计（已同意的部分照 [D05][D06][D07] 与两份裁定；标“审查方补充”的待签字时确认）

- **背景**：每个可替换窗口的真实收益表 D_w（14 × L_w）整行整列各做一次均匀随机置换；三个系统同一置换；删除表用同一个行置换；各档、各形式在同一抽次上共用同一次置换。整行整列置换有定义（已核实）：可替换窗口都是行号 r = row_offset + (o − 1)·L_w + i 的满矩形，代码在拟合前逐窗检查 [D13]，该检查在两次真实变体运行里没有拒绝 [D14]。
- **派生标签用在哪里**（审查方补充，r3 漏写）：派生标签同时用于训练、内层选择与外折打分。补充说明 04 的变体只换训练目标、打分用原始标签 [D15]，本对照不照搬。
- **植入**：主形式取历史合成公式的系统部分 [D16]，去掉常数项，在每个窗口内对全部合法替换中心化，z 照原代码按窗口等权标准化 [D17]；删除表用该公式的删除部分，在 14 个槽位内中心化。标签 = 置换后的背景 + a·f。
- **大小与档位**：大小 A = 知道植入均值的选择器的 U（每窗取植入均值的最大值与 0 的较大者，三级聚合，全部 2,915 个评估窗口零扩展），以 Δ 为单位 [D05]。A(a·f) = a·A(f)，所以 a_k = k·Δ ÷ A(f)，与标签无关、三个系统相同。G_direct 0、2、4、8、16 个 Δ，上端由替换收益空间的均值 63.9 mm 定 [D18]；P_del 0、2、4、8 个 Δ，上端由删除收益空间的均值 31.1 mm 定 [D19]。另报历史未中心化公式（含常数项）的大小，用来与合成测试的 15.40 mm 对照。
- **稀疏形式**：f_g = g_w·f，跑 4、8、16 个 Δ（大小按 f_g 重算）。**审查方补充**：g_w = 1 当窗口的 ctx_ego_speed_last2 [D20] 严格大于全部可替换窗口上（窗口等权、Hyndman–Fan 第 7 型）的 90% 分位数；在任何拟合之前报门开的窗口数、并列数与 A(f_g)。不并列第二个门。披露：选这一列的提议者写过“推测真实收益的极端值集中在高速窗口（没有核过）”[D21]；选门时没有看任何按速度分的收益。
- **负对照**：f_n = σ_w·f，σ_w 由 window_id 的哈希定（决策时不可见），系数取主形式 8 个 Δ 的同一 a。它的大小一般不等于 8 个 Δ（翻转后最大值变成 max(−f)），在任何拟合之前报实现的大小与按 α 加权的符号平衡；符号只在独立公平分配下期望平衡。
- **抽次**：抽次 1 跑全部档与形式；抽次 2 跑主形式 4 个 Δ（只 G_direct）；零档共 B 次抽次（B = 19，第 7 节的触发下为 9），两项策略共用。
- **只变置换**：折、拟合种子、预算网格、阈值网格、机器与设备照首轮 [D04]。
- **恒等排列运行**：经对照的代码路径、恒等置换、不植入，两项策略各一次。嵌套折外动作与各外折的 (T*, τ*) 与已存结果逐字节相同，则已存结果作真实一侧（已存选择文件里还有最终拟合，本对照不跑，只比嵌套部分 [D22]）；不同则照实披露，新值只用于本读数，登记结果不变 [D04]。它只证明它那一次执行。
- **重复规则**：抽次 1 上的最低恢复档 L₁ 与它下面一档，在抽次 2、3 上也跑，三次一致才写“恢复” [D04]。**审查方补充**：对 P_del 用它自己的网格与边界；对稀疏形式同样适用（各至多 4 组）；抽次 1 上没有任何档恢复时不跑重复。要跑哪几档由驱动按事先写定的规则从抽次 1 的输出算出；驱动把档位选择与标准输出存档，读数文件在阶段 3 结束前不取回本机。

## 3 判据（审查方补充：两条都比 15:46 同意的更严，待确认）

- **恢复**：三系统平均 U 严格大于 Δ，且三系统平均 V 严格大于 max(0, V_ref)。V = 所选动作的植入均值按同一口径的聚合（弃权记 0，用该面的实际植入：门后、翻转后、删除）；V_ref = 同一抽次零档拟合的动作在同一植入面上的 V。
- **部分恢复**：V 严格大于 max(0, V_ref)，且 U 不严格大于 Δ。已同意的口径是“V 为正而 U 不过线” [D06]；加上 V_ref 一条，是为了不把零档拟合偶然对上的植入记成“学到了”。
- 分开报 V、V_ref、V − V_ref、U − V。

## 4 竞争解释与把它分开的观察

| 竞争解释 | 分开它的观察 |
|---|---|
| 背景里窗口一级的结构让 U 过线，没有学到植入 | 恢复要求 V 严格大于 max(0, V_ref)；V ≤ 0 时所选动作没有拿到植入收益 |
| 一次置换的偶然对齐 | B 次零档；边界档在三次抽次上一致；V_ref 按抽次配对 |
| 拟合随机性或平台变化 | 只变置换；恒等排列运行逐字节核对 |
| 主形式太容易 | 稀疏形式，也做边界复核；两种形式都是输入列的函数，照实写进局限 |
| 管线把窗口一级的特征“学成”不存在的信号 | 负对照：V_neg 严格大于同一翻转面上 B 次零档拟合 V 的最大值，即为失效 |
| 置换去掉了时间延续，训练样本比真实更独立，管线显得更灵敏 | 第二族置换保住延续（第 6 节）；在它的一次抽次上跑零档、L₁ 与下一档，与主读数一致才写“恢复档不因去掉时间延续而改变” |
| 重尾与极端损失被管线回避了 | 所选动作的有害份额与分位数照报，并与 R_swap 给出的全部合法替换上的份额对照（后者在置换下不变） |
| 三个系统共用车日 | 逐系统列出；判据用三系统平均；披露 |
| 设计是看过首轮结果之后定的 | 档位只由 Δ 与收益空间推出；主形式写定于真实标签接入之前 [D16]；门的动机照实披露 |

## 5 有效条件与读数

- **负对照失效**（只对 G_direct 起作用）：负对照按第 3 节算作恢复，或 V_neg 严格大于同一翻转面上 B 次零档拟合 V 的最大值（相等不算）。失效时不写任何阶梯句子，停下查原因。
- **零档过线**：某次零档的三系统平均 U 大于 Δ 时，“恢复”只写在该档的每次已跑抽次上 U 都大于 B 次零档 U 最大值的档上。这取自 Fable 结果表第四行的前半 [D12]；后半（零档全距约 Δ 或更大）不作判据，理由是“约 Δ”没有可登记的线，它要防的背景运气已由 V 的条件与三次一致挡住；零档 U 的全距照报。
- **阶梯读数**：每档、每形式、每抽次、每系统与三系统平均报 U、V、V_ref、V − V_ref、U − V；名义带照登记附给 U，不用来排除 0 或 Δ [D23]。
- **真实运行对零档**（负责人 16:56 同意的六条 [D04]）：G_direct 与 P_del 各自，逐系统并报三系统平均；U、窗内分数与收益的秩相关、出手数与出手窗口上的兑现均值；报真实值在 B + 1 个里的位置、低于、并列、高于的个数（全精度）、真实减零档均值的毫米差与蒙特卡洛标准误；不给 p 值，不写显著。G_direct 的秩相关首轮已存 [D24]；P_del 的分数首轮没有存 [D22]，这一项写作“恒等排列运行的测量”。出手窗口兑现均值的三系统平均只报点值 [D25]。
- **验收性质**：R_swap 的逐窗值用精确求和 [D26]，每张零档表上逐窗与首轮相同；另用一个已知映射的合成例子验映射本身，因为平均值相等查不出共同的错置换。
- **描述项**：背景收益窗内标准差在门内与门外的均值，只作描述，不用来解释稀疏形式为什么没恢复。19 次零档把置换间标准差估到约 ±17%，这是近似正态下的相对标准误 [D12]。

## 6 第二族置换：保住时间延续（负责人同意作条件性后续 [D04]；构造为 r4 新写）

- **构造**（审查方补充）：每段录制给每个对象两个独立的连续随机键 k₁、k₂；每个窗口里，按 k₁ 排第 r 位的对象拿按 k₂ 排第 r 位的对象的收益，槽位与候选各在本角色内做。给定窗口里的对象集合，两个独立的均匀次序合成一个均匀随机双射（推导），所以窗内分配的分布与第一族相同，含自配；对象集合不变的相邻窗口里映射相同，替身保住。两族之差只剩跨窗口的映射是否延续。r3 的“循环取下一位”构造从不自配、两个对象时必互换，与第一族分布不同，作废。
- **可行性**：对象编号可从 cache_v2 读到 [D27]。在任何真实读取之前不看标签地报：相邻窗口里同一对象替身不变的比例，按角色分开，并与第一族比。可行与否的线现在没有推导，不填数；执行方报数后由审查方按推导定，再交负责人。
- **用途一（阶梯核对）**：在这一族的一个抽次上，两项策略各跑零档、主形式的 L₁ 与下一档，V_ref 用这一族同一抽次的零档；某项策略在抽次 1 上没有恢复档时，它不跑这一项。
- **用途二（条件性后续）**：G_direct 或 P_del 的三系统平均 U，真实值严格低于或严格高于全部 B 次零档时触发；跑这一族 B 次零档（与第一族次数相同，避免全距因次数不同而窄）；末尾读一次。真实值在第一族之外、第二族之内，写“保住延续时差别消失”；两族之外，写“保住延续时差别仍在”。不写“来自”哪一层。

## 7 结果表（主读数：主形式、G_direct、三系统平均；优先次序：负对照失效 > 拟合不完整 > 非单调 > 其余）

| 区间 | 论文可以写的话 | 下一步（提议，需负责人另行裁定） |
|---|---|---|
| 负对照失效 | 不写阶梯句子 | 查原因，不补跑 |
| 有拟合失败 | 照报不完整，不判 | 查原因 |
| 抽次 1 上非单调，或边界三次不一致 | 逐档、逐抽次列数，不写“自某档起” | 后两个模型的同一对照照第 8 节原样 |
| L* 为 2、4 或 8 个 Δ（三次一致） | 第 1 节的最强说法，写出 L*·Δ 的毫米数；低于它的同形式信号可能漏掉 | 照此写进论文；后两个模型照第 8 节 |
| L* = 16 个 Δ | “只在所测最高档（约 51 mm）恢复”；首轮没兑现对实际大小的信号说明很少 | 在后两个模型的策略结果之前，提议加强它们的策略管线并事先登记 |
| 所测各档都不恢复 | 在 2 至 16 个 Δ 的所测各档都没有恢复，不推及档与档之间；部分恢复的档照写；第一轮结果照登记报告，论文不用它支撑灵敏度的话 | 同上一行 |

零档过线是加在以上各行上的限定（第 5 节）。稀疏形式与 P_del（到 8 个 Δ）各按同一张表另写一行。真实运行对零档的三种位置各对应 Fable 结果表的一行 [D12]，“高于全部”时照写“阳性对照仍未通过”。

## 8 带到 Wayformer 与 MTR 的条文（在各自开发集策略结果产生之前写定）

原样带过去：两族置换的构造；派生标签用于训练、内层选择与打分；大小的定义与档位（各用自己的 Δ 与收益空间）；两种形式与负对照（列名逐列对应，对应不上的由审查方事先指定并写明）；门的规则；判据、部分恢复、有效条件与优先次序；B 次零档与恒等排列规则；重复规则；触发线的推导方法。不带的：AutoBot 的毫米数与机时。

## 9 代价

脚本按上限组数算出 [D28]：G_direct 40 组、P_del 30 组，合成速度约 58.9 小时，按首轮真实运行的放慢约 163.6 小时；B = 9 时 43.1 小时（119.6）；条件性后续 B = 19 时 30.1 小时（83.6），不计入。**审查方补充（资源预算，需负责人签）**：B = 19，除非按第 1 阶段实测的各策略每组墙钟、在阶段 2、3 将用的同一并排配置下、按上限组数外推的全部非条件阶段合计超过 168 小时；168 是 163.6 取整到整天。上限组数与 L₁ 无关，减不减不受任何收益数影响。按放慢串行将近 7 天，241 上的并排能力由第 1 阶段测出；这是这条线的时间风险。每组都读已存的真实开发集收益，各记一次访问；不读留出集，不新打分，不调用预测器。

## 10 最强构造

被测的是登记的第一轮管线本身；对照要回答的是“论文报告的这个没兑现”的灵敏度。带进来的教训：弱选择器在真实标签上没兑现不能读成不可兑现（11-17）；合成高斯下通过不代表真实噪声下也行；Δ 档靠植入本身过不了线；零档不是无信号；历史公式容易学，所以有稀疏形式并给它边界复核。

```claims
D01 | count | T5\cl730_cl729_review_gate_and_design_r4\GATE_CL730_CL729_CODEX_REVIEW.md | 1
D02 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
D03 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 13 | contains "设计页里把“真实运行对零档”列为一项预先写定的读数"
D04 | sha | T5\cl726_rulings_1656_and_design_page_handoff\RULINGS_2026-11-28_1656_zero_level_reading.md | 593387d81788af5887ab140882956c01fd669d90d416159a9371d88c86c8f521
D05 | sha | T5\cl709_planted_signal_answers_gate\GATE_CL709_PLANTED_SIGNAL_ANSWERS.md | 2735638075911aff0dbd4c30a1634c10234d9410157d0766ae468f3fcbbc3d28
D06 | line | T5\cl709_planted_signal_answers_gate\GATE_CL709_CODEX_REPLY.md | 53 | contains "V 为正而 U 不过线记为部分恢复"
D07 | sha | T5\cl725_zero_level_answers_gate\GATE_CL725_ZERO_LEVEL_ANSWERS.md | 82befe76638e6039a4c12c5283b100a868cc96d343fc1625bb4896b2ee4765f2
D08 | sha | T5\cl727_planted_signal_design_page\READING_RECORD_CL727.md | 2232836461b51a12bef2a41384e9bfca45b05b12d7e0c82d84c88d171fd579d5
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
D23 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 201 | contains "不用它排除 0 或 Δ"
D24 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 1082 | contains "top1.spearman \| 0.009760650752063808"
D25 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md | 15 | contains "三系统的算术平均只报点值，不附带"
D26 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\report.py | 195 | contains "out['U'][e] = fsum_mean(D.tolist())"
D27 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\features_v1.py | 352 | contains "slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids']"
D28 | sha | T5\cl730_cl729_review_gate_and_design_r4\cost_sets_cl730_run1.txt | d178d2f499a7fc50641937fcd7146793ed8973bf1868bc2cb72f8d171ae4513a
```
