# 策略阶段登记 v1.0 补充说明 07（草稿 v0.7，取代 v0.6）：第二族不可行之后——以覆盖界回应“去掉延续”的对立解释，协方差排位作次要

级别 3 - 写错的代价是冻结一项口径不清的读数或一句说过头的论文句子；恢复途径是负责人对草稿的完整核对、GPT 一侧终核、对确切字节签字，冻结与推送早于任何真实收益读取。
Action: none
写于 2026-11-28 23:56，审查方，skills 发布 `T5\cl635_skills_release_active`。依据：负责人 21:58、22:09、22:17、22:24 与 22:40 的裁定 [C01][C02][C03][C04][C05]；可行性签字页 [C06]；执行方走查 [C07]；补充说明 05、06 冻结版 [C08][C09]；推导 v1.2 [C10]。v0.1 [C11] 按 22:40 第 3 条改结构，作废；v0.2 [C17] 第 2 节第 4 项与第 4 节主句把等效样本的方向写反（审查方的错，负责人 22:56 指出 [C18]），作废。v0.6 [C27] 按 GPT 一侧终核 [C28] 与审查方的逐条判断 [C29] 改：主句写全定理的三个条件、G_direct 按收益成分写界、期望 κ、加跨角色覆盖、两项方差诊断只作描述、排位只作描述并写明总体；v0.5 [C24] 第 3 节第 7 项按负责人 23:32 改定义、主句加入等效样本降幅的来源 [C25]；v0.4 [C22] 的主句按负责人 23:19 [C23] 带上“各条目方差相同”的条件，第 3 节加第 6、7 项检验这一条件；v0.3 [C19] 的定义不变，v0.4 把执行方算出的覆盖与等效样本 [C20]（审查方核了上界、内部一致与公式 [C21]）填进主句。

- **状态**：草稿，未签。改的地方全在第 5 节所列；其余条文不变。

## 0 写定时已知的信息（披露）

- 没有读任何真实收益。阶段 0 已在真实无标签输入上运行，判两项策略的第二族都不可行（κ 槽位 0.250、候选 0.085）[C06]；本稿是看过这些无标签的数之后写的，覆盖界的数由执行方另算（补充 04）。
- 负责人 22:40 已定：第二族不跑；不写成局限；覆盖界为主读数 [C05]。

## 1 要回答的问题

对立解释（设计页与推导 v1.2 第 1 节）：第一族的窗内置换去掉了同一对象在不同窗口间的延续，管线因此显得更灵敏。本补充说明用两个量回应它：(i) 主读数：这种延续最多能作用于多少数据（无标签）；(ii) 次要读数：在这部分数据上，真实表的延续能不能测出来（用真实收益）。

## 2 主读数：覆盖界（无标签）

1. **总体与级别**：可替换窗口（有派生表）；槽位条目、候选条目、动作对条目；角色与相邻的口径照推导 v1.2 第 2 节第 1、2 项 [C10]。
2. **相邻版**：在相邻窗口里以同一角色出现同一对象（动作对为同一对槽位对象与候选对象）的条目数与份额；另报上界 2 × 成对数 ÷ 条目数。
3. **任意两窗版**：在同一段录制的另一个可替换窗口里以同一角色出现同一对象的条目数与份额（最宽的上界）。
4. **等效样本**：假定同一身份在其出现的各窗口里收益完全相关、不同身份之间独立，等效样本 n_corr = (Σ w)² ÷ Σ_k (身份 k 的权重和)²；条目之间都独立时 n_ind = (Σ w)² ÷ Σ w²；报两者与 n_corr ÷ n_ind，以及每个身份占几个条目的分布。身份为（录制, 对象, 角色），动作对为（录制, 槽位对象, 候选对象）；相邻版只把相邻窗口里的同一身份连起来，任意两窗版用全部同录制窗口。含义（定理，对加权均值）：在各条目方差相同、身份内相关不为负、身份间独立的条件下，同一身份的延续最多把等效样本从 n_ind 降到 n_corr。
   G_direct 的收益近乎可加（槽位一部分加候选一部分，推导 v1.2 第 3 节）：槽位成分随槽位对象延续，即使候选全部更换；它的身份与权重和槽位级相同（训练表里一个槽位的 L_w 行权重之和 = 窗口份额 ÷ 14），所以 G_direct 的槽位成分适用槽位级的比值，候选成分适用候选级，只有交互部分适用动作对级。比值只说固定加权均值的方差，不说拟合出的策略。
5. **权重**：第 4 项的 w 取训练权重（`core.py` 训练表的权重 [C12]），另报等权一版；第 2、3 项的份额也各报加权版。
6. **时间间隔**：相邻对间隔的分布，分全部相邻对、两窗都有派生表的相邻对、有共同槽位对象的相邻对三个总体。
7. **跨角色**：在同一录制的另一个可替换窗口里以另一角色出现同一对象的条目数与份额，以及任一角色合计（等权与训练加权）；两种角色都出现过的身份数。第 4 项的等效样本仍按同一角色的身份算。
8. **不进判据**；它是关于数据结构的事实，与第一族、第二族的任何读数无关。

## 3 次要读数：相邻窗口收益协方差的排位（用真实收益）

1. **量**：恒等运行里与真实表逐字节相同的派生表（走查 [C07]）；P_del 用删除表 Top-1 的槽位一级，G_direct 用替换表 Top-1 的动作对一级（另报槽位边际——替换表每个槽位对 L_w 个候选的均值——与候选边际——每个候选对 14 个槽位的均值）；第 6、7 项对每个级别用同一张表的同一级别的值；V = 0 时 ρ 写“无定义”；四级嵌套只计至少有一个成对的单位，丢掉的个数照报（负责人 22:28 [C30]）；窗内中心化（每个可替换窗口减去本窗全部条目的均值）；成对照第 2 节第 2 项；积 = 两窗中心化值之积（替身为对象自己）。
2. **两种口径都报**：四级嵌套等权（成对 → 相邻窗口对 → 录制 → 车日）[C04]，与成对等权。三个系统先各算，再取平均，记 T_real。
3. **参照**：第一族 M = 999 个只用于本量的置换（独立随机流，种子随 v1.3 冻结记录写定），同一置换下对三个系统取平均，得 T₁,ₘ；登记的第一族抽次 1–19 的值另报。
4. **排位**：g = 满足 T₁,ₘ ≥ T_real 的个数，h = 满足 T₁,ₘ ≤ T_real 的个数（全精度比较，并列两边都算）；报 g、h、(1 + g)/(M + 1)、T_real、参照的均值与 2.5%、97.5% 分位、成对数、相关系数 ρ = T ÷ V（V 为同一聚合下两窗中心化值平方的平均）。单侧读法：只问真实值是否高于参照。位置只作描述：参照的期望在窗内中心化后为 0，但把它读成推断要假定真实的对应关系在这些置换下可交换，本补充不作此假定。另报进入排位的成对的时间间隔分布（槽位成对的中位约 75 秒，与全部相邻对的 225 秒不同）。
5. 不印比值，不报名义带，不设门槛 [C05]。
6. **等方差条件的检验之一**（负责人 23:19 [C23]）：真实表上，被覆盖条目（任意两窗版）与全部条目的中心化平方的训练加权均值之比，三个级别、各系统与三系统平均。只作描述：它看不到被覆盖的身份内部的波动差异，不能证明等方差或身份间独立。
7. **等方差条件的检验之二**（负责人 23:32 [C25]）：真实表上，每个条目的标准差用它所在窗口的尺度 s_w（本窗全部条目中心化平方的均值开方）代替，算 Σ_i w_i² s_{w(i)}² ÷ Σ_k (Σ_{i∈k} w_i s_{w(i)})²，即身份内完全正相关时的方差比；各窗口尺度相同时它等于第 2 节第 4 项的 n_corr ÷ n_ind。三个级别、各系统与三系统平均。只作描述：每窗一个尺度，看不到窗内条目之间的波动差异，也不涉及身份间独立。不用单个条目的 |x̃|：独立、零均值时 E|x̃_i||x̃_j| = E|x̃_i|·E|x̃_j| ≤ σ_iσ_j（高斯时为 2/π 倍），会低估或等于最坏情形。

## 4 论文能写什么（事先写定）

- **主句**（不论次要读数如何；数为写定时的无标签事实 [C20][C31][C32]）：“同一录制的评估窗口相隔较长（两窗都有派生表的相邻窗口对，间隔中位 225 秒）。对象在同一录制的另一个窗口里再次出现的条目，按训练权重至多占槽位条目的 5.88%、候选条目的 2.34%（不论角色；只算同一角色为 4.38%、1.73%；均向外取整）。在三个条件下——各条目收益方差相同、不同身份（录制内的对象与角色；同一对象的两种角色也算不同身份）之间独立、所论的量是按训练权重的均值——即使同一对象的收益在它以同一角色出现的各窗口间完全相关，这个均值的等效样本也只降到条目独立时的 79%（P_del 的槽位，也是 G_direct 收益的槽位成分）、95%（G_direct 的候选成分）与 97%（G_direct 的交互部分），标准误至多放大约 1.125、1.03、1.015 倍；槽位级的降幅约九成来自一段自车近乎静止、独占一个车日的录制，去掉这一段为 97%。这些界说的是加权均值的方差，不是管线拟合出的策略的灵敏度。保住延续的置换族按事先定的规则判为不可行（实测 κ 槽位 0.250、候选 0.085）；任何满足窗内分布的置换族，期望的 κ 至多为 0.347 和 0.135 [C06]——可保的延续本来就少。”
- **次要句**（只有一句，数照填）：“在这部分条目上（成对的时间间隔中位 … 秒），真实表的相邻窗口收益协方差在它与 M 个窗内置换的 M + 1 个值中，不低于它的置换有 g 个（单侧位置 (1 + g)/(M + 1)，ρ = …，成对 … 对）。”不另设门槛、不另选措辞 [C05]。
- **不能写**：“对立解释被排除”；“影响小于一档”或把标准误的放大换算成阶梯档位；把 79%、95%、97% 写成管线灵敏度的界；对 P_del 写“可以忽略”（最坏情形下等效样本降到 79%）；“真实收益没有延续”；按次要句的位置写“有”或“没有”延续；第二族“补回”任何比例。

## 5 改动的已签条文（逐句）

1. **05 第 3 节阶段 0 一条**（经 06 第 2 节改过 [C13]）中“某项策略不可行时，它的第二族运行都不做，写成局限”改为：某项策略不可行时，它的第二族运行都不做，按本补充说明第 4 节写。
2. **05 第 4 节**加第 8 项：本补充说明第 2、3 节的量。
3. **05 第 6 节第 3 条** [C14]“第一族还去掉同一对象在相邻窗口间的延续”改为：第一族还去掉同一对象在不同窗口间的延续；这种延续能作用的数据份额按本补充说明第 2 节写。
4. **05 第 6 节第 4 条**中第二族阶梯核对的那一句 [C15]：两项策略的第二族都不可行，该句不用；如将来某项策略可行，照原句。
5. **推导 v1.2 第 6 节“某项策略不可行”一句** [C16] 改为本补充说明第 4 节的主句。
6. **05 第 3 节阶段 3 一条**“阶段 3 结束前都不读”的文件加上第 3 节的输出文件。

## 6 实施

- 第 2 节由执行方从特征表与对象编号表算（无标签，补充 04），在本补充说明冻结前交审查方复算。
- 第 3 节在恒等运行里算（走查 [C07]），只新增一个输出文件；与其他读数一起在阶段 3 结束后读一次。
- 冻结与推送早于任何真实收益读取 [C01]。

```claims
C01 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2158_supp07.md | 2161cb09e211a835d8497c70560ddf336b71ec36bb9d8e29955b612682140d3f
C02 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2209_supp07.md | d3cbb8616db791ca5d4c1f0b382aa4b346c3191af0b1ae5f8088cfb14b40c944
C03 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2217_supp07.md | ad0af2fe8484a43334a159654e63a489f7cea26bc0f90e112aafd5cd400ec0e2
C04 | sha | T5\cl746_rulings_2158_supp07_walk\RULINGS_2026-11-28_2224_supp07.md | e919977980d288d2c71eaac18322970efd9e51c95e830614eab594122fda2e6f
C05 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2240_stage0_stop.md | 21a308aff27ece44aad41173b5c2b94e90357ef4cfd360c21f4b144a2a5a11dd
C06 | sha | T5\cl748_stage0_feasibility_stop\FEASIBILITY_PAGE_STAGE0_FAMILY2.md | 0b65f82e435a6e1c51ebb70173581d5525c10d9003a376a4e17a2a5227c6f02d
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\WALK_SUPP07_QUANTITIES.md | 17e1ca9452126b16e03475bc8df010d3a2ef4ee0ec608174c4f0d782abd515fb
C08 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C09 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C10 | sha | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c
C11 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_1.md | 3b32c8ff1ab86065312c12474c846845d0a28e4d2eee96e51cfd850f17f9bc96
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\core.py | 460 | contains "share = dev.win_share[dev.repl_eval[wins]]"
C13 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 34 | contains "某项策略不可行时，它的第二族运行都不做，写成局限"
C14 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 73 | contains "第一族还去掉同一对象在相邻窗口间的延续"
C15 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | 74 | contains "第二族上的阶梯核对写“保住时间延续时"
C16 | line | T5\cl740_family2_construction_amendment\DERIVATION_FAMILY2_FEASIBILITY_v1_2.md | 69 | contains "第一族的读数不排除‘去掉延续使管线显得更灵敏’这一解释"
C17 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_2.md | fe6d7feab2e8d4bdb8bdc8e58900637d1822cd7ddfaf15023cf6409d5d9fe5c2
C18 | sha | T5\cl748_stage0_feasibility_stop\RULINGS_2026-11-28_2256_signature_and_corrections.md | 51bd3b11cb5dbb0793646be9ae2bdd4f2543c0e42c6bf84cd1c9498168f1cc49
C19 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_3.md | c320c889945027549c9eb4de4c8dc2d95754171aabd2a15efdf10801d785205a
C20 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\COVERAGE_STAGE0_REAL.md | edd738932c7332428eaade5a7586a18b3d2e1ae6364937e6142ad44733cec38b
C21 | sha | T5\cl749_gate_cl739_delivery\GATE_CL739_DELIVERY.md | 2cb2388ff2be78e7867bdb11f27803495d6dfe31493be1eba52fe4bf449bcc74
C22 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_4.md | 6b77d035e0bc9383153342d428602910eea90b2c98cc195a924cd0951fcca108
C23 | sha | T5\cl750_neff_recompute\RULINGS_2026-11-28_2319.md | 72607f2b314aec0aa47c127772f6858e77240476947e955d8aaff7b928833123
C24 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_5.md | aacbb96d469d4dcf198bbe21e2314f32c46dfae0031f97ccc6466169b753ff7f
C25 | sha | T5\cl750_neff_recompute\GATE_SUPP05_SUPP06_AND_RULINGS_2332.md | d743863ffed62d5280cc6cf64a1b6ca55e0a8785ba93f30300775b08b84e73a4
C26 | sha | T5\cl750_neff_recompute\recompute_neff_run1.txt | 1e7e953b62d692c822da43f84559ac8166f2b40109e2f1add27b7e118a32a8a6
C27 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_6.md | e539fe97c945d0b278310effb86e4eba21a6f62e423ec21cb3dcc54302186dde
C28 | sha | T5\cl753_supp07_final_review\REVIEW_CL753_CODEX.md | 7afbdfbc175ec38f0f05a85b289c5fc8a0ece56d858f740eb72385b7002e0482
C29 | sha | T5\cl754_gate_cl753_review\GATE_CL753_CODEX_FINAL_REVIEW.md | 6b15dc865944f5eb27a8c9d14b8642b7f2e2bd5149de4e88f5fc2fe8b928f4e8
C30 | sha | T5\cl754_gate_cl753_review\RULINGS_2026-11-28_2228_backfill.md | d99d75436919d91ee98b78de842b88ffa0f83e27a36a0b2e48e81b013fb42191
C31 | sha | T5\cl750_neff_recompute\cross_role_coverage_run1.txt | 29f74ed18c09e9f3e868cca8bcc8a15b2b7ddc807e9e014ba091fc75d0bed0e0
C32 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\NEFF_BY_RECORDING.md | 76858092ed1823e62596e4380751777f5f654849acae26b9bd2d8926daaffd83
```
