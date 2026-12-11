# nuPlan 第二轮登记 v0.2 · 待用户裁定的事项

O2 的候选池条件已由冻结规格及代码核清，见草稿 6.3、11.2。以下保留原编号；O15、O16 分别涉及仅一条名义带可用时的呈现，以及强制弃权频率的分母。

## O1　训练集拟合的偏差表

是否在 nuPlan 留出录制上登记 C-train，相对 S0 只作描述。双门指仅用 v₀ ≥ 0.5 m/s 的训练记录拟表，再仅在 v₀ ≥ 0.5 m/s 的评估窗应用。

**可选做法及后果**

- 纳入：冻结该表及其应用规则后，可描述无需 dev 标签拟表的校准收益；须由用户另定，不改主基线 C-med。
- 不纳入：留出报告不测该量，沿用已定角色。

**与冻结规则的关系**　两种选择均可保持四参数族和一次读取；不能把 WOMD W3 或台账的“须写进”作为 nuPlan 的批准。CL254 的表以全速训练记录拟合；去掉低速应用格的事后算术不能证明双门收益。

**相关原文**　`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:228`、`SPEC_CL254_v1_1.md:69–75`、`REPORT_CL254.md:11–12`、`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:153–158`、`PACKET_ROUND26.md:156`、`LEDGER_SNAPSHOT_2026-11-19_2147.md:133`。

## O3　N6-1se 的 SE 单位与配对呈现

哪一级单位进入 s/√m？N6-1se − N6 在留出报告中怎样呈现？两项分别裁定。

**可选做法及后果**

以窗口为单位：保留窗级差异，长录制的窗数影响 SE；以录制为单位：先平均同录制窗口，保留录制差异；以车日为单位：按窗、录制聚合到日，反映日间波动，CL298 的 day_units 仅是合成先例。三者会改变 m、SE、入围门槛和出手率。呈现可仅列两臂描述点值，或单列配对差点值，或并列配对差及另定的名义带；最后一项增加波动描述。

**与冻结规则的关系**　三种单位均须保留结构零、固定 α*、κ*、单一入选行的 SE 及同率并列规则；任何选法均不得在 nuPlan dev 上验证。WOMD 的“只报点值与带”与少于两场景的写法是参照；nuPlan 须随单位写定少于两个单位时的处理，不产生无定义的 SE。新增带须明定范围。

**相关原文**　`RULINGS_2026-11-18_2250_three_confirmations.md:18`、`RULINGS_2026-11-18_2250_three_confirmations.md:30`、`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18`、`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195–201`、`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:285`、`SPEC_CL298_v0_2.md:134–135`、`REPORT_CL298.md:268`、`cl298_core.py:73–95`、`cl298_core.py:388–398`。

## O4　两个五分位的切点来源

分别确定系统 P_diff 分数、实际原生 J 的切点及应用时点。B1 原草稿在 dev 的实际 J 上按种子对的平均 J 分五分位；B2 的 J 是系统量。

**可选做法及后果**

P_diff 可在 7b 后以无标签留出分数按事前锁定算法求五分位，格表示本批相对难度；若改用 dev 分数求切点，得到固定跨集尺度，但必须读 P_diff 的 dev 输出。实际 J 可沿用已有 dev 固定切点（需有同口径来源），或预先写定算法、在唯一一次标签连接后按留出 J 求描述性切点；前者格子可能失衡，后者表示本批事后难度。

**与冻结规则的关系**　读取 P_diff 的 dev 分数或精度与 R9 冲突；新做 dev 的 J 汇总也需辨明与 21:52 关闭是否相容，不能默认为许可。实际 J 无法作解封前的无标签变量。留出分位算法须在结果前冻结，不能用于选策略、改门或挑窗。

**相关原文**　`POLICY_ADDENDUM_05_DRAFT_v0_1.md:46–51`、`PACKET_ROUND27.md:35`、`PACKET_ROUND27.md:54`、`response_codex/RESPONSE_ROUND27.md:4`、`response_fable52/RESPONSE_ROUND27.md:16–18`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:19`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:27–30`、`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15`。

## O5　新分层的稀疏格

给 P_diff × L 与实际 J × L 分别定最小格子数、缺值及稀疏格呈现方式。B1 少于 30 窗不计、报告排除窗数的既有规则不在此项。

**可选做法及后果**

- 对每个有定义的格均报点值和支持数：保留覆盖，小格波动可大。
- 预先定最小支持数，未达者标稀疏、只报计数或合并事先指定的相邻格：会丢失点值或改变分层粒度。回答方提过 30 窗；它只是候选值。

**与冻结规则的关系**　新格仅可报点值，不可据结果挑线或修改三档 L；如合并会替换已裁定维度，则须另行裁定。B1 的 30 窗条款及旧 P7/B5 的专用规则不能作为新格的自动授权。

**相关原文**　`POLICY_ADDENDUM_05_DRAFT_v0_1.md:48`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:34–37`、`response_codex/RESPONSE_ROUND27.md:4`、`response_fable52/RESPONSE_ROUND27.md:18`、`POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:23`。

## O6　全 dev 拟合与 dev 数值的边界

C-med、N6、S 的最终拟合已获准。须定由嵌套 dev 程序转到全 40 天时的内层车日折、排除集、切点与数值门槛移交、拟合次序及可输出内容。

**可选做法及后果**

一种写法沿用既有车日五折，用折外预测按各臂自身冻结网格选参，再在全 dev 拟表及拟合，用选出的数值门槛封存；训练所需的目标只在内部使用，不读取或公布新增 dev 性能。也可在确定同等的全 dev 冻结入口及其证据后原样绑定。若拟像第一轮 P6 一样另存、读取或公布候选 U、动作率或选择后 U，会出现新的 dev 数字，须把种类、用途及授权单独写清。

**与冻结规则的关系**　前两种保留 CL244/253/259 的拟合定义与身份；P6 的最终 B 线是可参照的程序，不能直接证明新三臂已有可运行入口。读取新 dev 性能尚无裁定，超出既有关闭的呈现需用户裁定；另跑 dev 验证、换网格或挑更优变体与关闭冲突。P_diff 禁读 dev 结果是独立硬边界。

**相关原文**　`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:28`、`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:15–16`、`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:40–43`、`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:156–166`、`SPEC_CL253_v1_1.md:73–79`、`SPEC_CL259_v1_2.md:52–57`、`cl259_run.py:212–232`、`cl259_run.py:277–291`、`cl259_run.py:368–391`、`cl259_run.py:506–524`、`response_fable52/RESPONSE_ROUND26.md:33`、`response_codex/RESPONSE_ROUND26.md:11`。

## O7　B1 回归权重及速度编码

对 B1 的两组秩回归分别明确权重，并指定自车速度如何进入调整模型。

**可选做法及后果**

窗口等权让每一窗贡献相同；层级权重使日、录制构成与主均值更接近，两个残差相关可以不同。速度可用平均秩（控制单调次序）、预先指定的速度档指示量（控制档间差异）或连续速度（线性项按速度量纲调整）。

**与冻结规则的关系**　这些选择均须在解封前写定，不能去掉速度、两种原生误差、L 或截距。调整回归的权重独立于 B1 已定的按格内窗数加权、也独立于 B2 AUC 的层级权重；Fable 提过速度秩，用户只裁定加入速度。

**相关原文**　`POLICY_ADDENDUM_05_DRAFT_v0_1.md:46–49`、`RULINGS_2026-11-19_2115_round27.md:19`、`response_fable52/RESPONSE_ROUND27.md:20`、`response_fable52/RESPONSE_ROUND27.md:92`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:20–24`。

## O8　速度三档的描述分层

是否另列 CL231 的三档速度描述。

**可选做法及后果**

沿用 v < 0.5、0.5 ≤ v < 5、v ≥ 5 m/s：可与 dev 的速度表对读，需另定展示量；不列：保留已裁定的难度 × L 表，速度仍进入 B1 调整。

**与冻结规则的关系**　两种做法均可保持终点与一次读取；采用须在冻结前明确仅作描述，不替换主分层。Fable 的同一句也提到实际误差，后者单独获确认，速度三档没有。

**相关原文**　`PACKET_ROUND27.md:60`、`response_fable52/RESPONSE_ROUND27.md:16–20`、`RULINGS_2026-11-19_2115_round27.md:37–39`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:19`。

## O9　两条英文论文句子

对主终点、关键次要终点分别选定英文措辞。

**可选做法及后果**

- Fable：“On held-out recordings, frozen N6 changed three-second ADE by X mm beyond frozen calibration” ／ “frozen S differed from N6 by Y mm”。强调冻结策略、三秒 ADE 与差别。
- Codex：“On these recordings, N6's observed gain over development-fitted calibration was x mm” ／ “S's observed gain over N6 was y mm”。强调观测收益和 dev 拟合的校准参照。

**与冻结规则的关系**　两组都须以合格录制为范围、给两个有符号点值，按同一方向和宽带约定描述；均不支持对新车、新日期或新城市的总体结论。措辞选择不改变读数。

**相关原文**　`response_fable52/RESPONSE_ROUND26.md:35`、`response_codex/RESPONSE_ROUND26.md:11`、`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–213`、`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:238`。

## O10　P_diff 的留出排序精度

动作封存后是否在一次标签连接中报告 P_diff 与实际原生 J 的 Spearman。

**可选做法及后果**

- 在预先指定的可替换窗支持上报告合并排序相关：提供难度分数在留出集的排序质量。
- 不报告：仅用分数挑窗、分层及计算已定 B2，与实际 J 的排序质量没有单独读数。

**与冻结规则的关系**　两种方式均不需要额外读取标签；报告须预先定支持，封存动作和参照后才算，不回调 P_diff，不查看 dev 精度。旧草稿与问询建议并未授权新读数。

**相关原文**　`PACKET_ROUND27.md:35`、`response_codex/RESPONSE_ROUND27.md:5`、`POLICY_ADDENDUM_05_DRAFT_v0_1.md:20`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:27–30`、`RULINGS_2026-11-19_2126_matching_unit.md:52–55`。

## O11　三臂各自对原生的总收益

是否将 C-med、N6、S 各自相对原生 S0 的总收益并列为描述量。

**可选做法及后果**

并列：可在原生尺度上区分校准贡献及其后增量；不并列：主表聚焦三个校准／策略间对比，无法直接读出每臂的总收益。两份回答都涉及原生总量；Fable 明列三臂，Codex 正文明确点到 S 的原生总量及与 G_direct 的比较。

**与冻结规则的关系**　无论选择哪种，新增描述量均不能恢复 v0.1 的总收益主终点，也不自动获得 R5 的带。S − C-med 的描述角色已定。

**相关原文**　`response_fable52/RESPONSE_ROUND26.md:36–37`、`response_codex/RESPONSE_ROUND26.md:11`、`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:24–27`、`PACKET_ROUND27.md:25`、`DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:242`。

## O12　N6 − M1、M2 − C-med 的读法与带

两个配对差本身已登记。nuPlan 要不要各配解读句；如给带，采用何种水平、哪条带约束措辞？

**可选做法及后果**

只报描述点值：不按带取方向句；给点值与预定名义带而不配读法：增加波动描述；或逐对另写方向／未定句及带约定：需先定水平、跨零与不可用时的读法。CL290 的 dev 例用 98.75% 日级带；WOMD 第 4 问用固定 95% 并列 98.75%，两例均只作参照。

**与冻结规则的关系**　新读法和水平须专门裁定且限描述。不得搬用 WOMD 的 C-eval、两水平句或把 dev 的机制读法当作已授权；M2 重判门，可能同时改变出手集合。原四参数和 R5 的带范围不变。

**相关原文**　`DESIGN_CL290_v0_1.md:64`、`DESIGN_CL290_v0_1.md:81`、`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:29–31`、`PACKET_ROUND26.md:123`、`WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:282–286`、`RULINGS_2026-11-18_2152_endpoints_after_cl290.md:18`。

## O13　分层格子内的量

决定哪些量进入两类难度 × L 的格子，及对应支持、分母。

**可选做法及后果**

可列 N6、S 的出手率与对 C-med 的增量，呈现策略在哪里出手及获益；也可列 headroom、兑现比或五个参照对照的点值，分别呈现可改善空间、实现比例或选窗／动作差异。若列比值，须区分原生替换 H 与以 C-med 为基准、策略特定的可用最优动作；在各系统同一支持上先取均值之比，分母为零记未定义，三系统按既有约定汇总。可限定为部分量以减少小格中无定义的读数。

**与冻结规则的关系**　只报点值。原生替换 H 不界定 N6 的直接修正或 S 对校准的增量。B2 旧稿以 G_direct 为对象，不能把其条件表视为 N6、S 已裁定清单；任何候选摘要须事前选定，不能以格内收益决定。

**相关原文**　`POLICY_ADDENDUM_05_DRAFT_v0_1.md:51`、`PACKET_ROUND27.md:19`、`PACKET_ROUND27.md:48`、`response_codex/RESPONSE_ROUND27.md:4–6`、`response_fable52/RESPONSE_ROUND27.md:15–21`、`RULINGS_2026-11-19_2139_erratum01_items_adopted.md:34–37`。

## O14　v0.2 与 7b 的关系

v0.2 是否构成 7b 的组成部分，哪些已冻结材料、诊断、账本与预算还须由 7b 单独收口？

**可选做法及后果**

将冻结的 v0.2 作为 7b 的一个组成部分，在 7b 补齐余项；或把 v0.2 独立冻结，由 7b 引用其版本及 SHA，并集中登记余项。前者在一套材料内核对，后者须核对跨文件引用和版本。

**与冻结规则的关系**　两种组织方式均须保留四暴露指标及读法、D2 执行审定、模型方案、账本保留与预算、dev 暴露前置及正式批准。冻结 v0.2 本身不能代替 7b 批准，也不能许可提前读取或列出留出资料。

**相关原文**　`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:424–430`、`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440`、`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:207–209`、`EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md:140–145`、`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:28`、`response_fable52/RESPONSE_ROUND26.md:44–48`。

## O15　仅一条名义带可用时的呈现

日级带因某城市层有效日 ≤ 1 或退化而不可用，但聚类带可算时，是否只列点值？反向缺失时怎样说明？

**可选做法及后果**

列点值并注明各带状态，可算带仅作单列描述，双带四情形无法完整应用；或在任一带缺失时只报点值、附不可用原因，放弃可算带的信息。Fable 只针对城市层日数不足提出只报点值，其余缺带场景未见明定。

**与冻结规则的关系**　两种做法均不得合并城市、以零填带、用新方法补造，或将单一带当成已通过双带读法。V ≤ 0 的已定最大分量回退仍执行；发生该回退本身不等于带缺失。

**相关原文**　`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218–225`、`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:237`、`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259`、`response_fable52/RESPONSE_ROUND26.md:43`、`response_codex/RESPONSE_ROUND26.md:11`、`RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md:25`。

## O16　零投影与空桶频率的分母

须并列报告 N6 的两类强制弃权频率；裁定未指定各自的分母。

**可选做法及后果**

- 以每系统全部可替换窗为共同分母：可读出每类原因在进入 N6 前损失的窗口份额。
- 空桶仍按全部可替换窗计，零投影改以训练桶非空且能计算投影的窗口为分母：可读出轴存在时的零投影频率，但两个比例不能直接相加。

**与冻结规则的关系**　两种写法都保留非零投影且训练桶非空的候选池，都须在解封后与分歧率一并报告，不改变选窗数或设阈值。不能将没有训练主轴的空桶误作一次已测得的零投影。

**相关原文**　`RULINGS_2026-11-19_2126_matching_unit.md:48–51`、`RULINGS_2026-11-19_2143_erratum02_items_adopted.md:18`、`SPEC_CL259_v1_2.md:52–55`。
