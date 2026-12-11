# 留出登记 v0.7：冻结时须逐字确认的固定英文（原文摘录）

由审查方用脚本从 `HELDOUT_ROUND2_REGISTRATION_v0_7_DRAFT.md`（SHA-256 `a8addbb9713b172d7b0bf30fbc5879c1f1386a7f67509a05039175424318bf69`）按行号原样摘出，未改一字。每段前的数字是正文行号。范围按 `PENDING_CONFIRMATIONS_v0_7.md`：O9（第 74–93 行）、O12（第 246–268 行）、O15（第 302–310 行），另加第 238、242 行两句。

## 第 74–93 行

【74】**3.3　主终点、关键次要终点的英文主句（待用户逐字确认）**　先查点值。不可用时只列 NA 和原因，不出数值主句或方向句。有限时先报 A，仅对 N6 − C-med 与 S − N6 分别使用各自的一句主句，每个终点只出一次，{D} 是有合格窗口的留出车日数，{R} 是其录制数，每个这样的车日一个录制。两终点共用可见表头“留出总体：{D} 个合格车日，{R} 段录制”，即使主终点 NA 也先列该表头，再独立报告关键次要终点。

【76】> Across the {D} eligible held-out vehicle-days ({R} recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of {g} mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems ({a}, {b}, {c} mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities.

【78】> On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of {g} mm (N6 error minus S error; positive means lower error under S; systems {a}, {b}, {c} mm).

【80】〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:234、237–238〕

【82】**3.4　带的附句及四种情形（待用户逐字确认）**　有限点值且两条带均可用时，才在对应 O9 主句后附下句：

【84】> Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l_day},{u_day}] mm (city-stratified day resampling) and [{l_cluster},{u_cluster}] mm (vehicle-ID/date clustering).

【86】两带均可用时，对 0 和全精度 Δ 各选且只选一句，依 4.4 的四情形顺序。情形①按带符号收益给出参照值在两带下方或上方的位置；情形④只述参照值的位置：

【88】1. {Zero | Δ} lies {below | above} both bands.

【89】2. {Zero | Δ} lies outside the day-resampling band only; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {zero | Δ}.

【90】3. {Zero | Δ} lies inside both bands.

【91】4. {Zero | Δ} lies outside the cluster band only; this does not strengthen the description.

【93】Δ 写作 “Δ = 3.185 mm (1% of development native error; an operational reference, not a practical-effect threshold)”。展示的 mm 数值保留三位小数并带符号，比较用未舍入值（Δ = 3.1852250056378315 mm）。不用 “improved” 或 “achieved”；按未舍入收益决定后缀：正值无后缀，负值在第一主句附 “(error was higher under N6)”、在第二主句附 “(error was higher under S)”，恰为零附 “(no difference)”。仅一带可用时整段带文字改用 11.15 的现存端点、单带标签、缺带原因、固定句及方法限定；两带均缺则只报两条原因，均不出两带句或位置句。 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；F29:454–470；Stage 2:219–223、234、238〕

## 第 238–238 行

【238】> Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0).

## 第 242–242 行

【242】> The calibration baseline did not have lower error than the native prediction on these recordings.

## 第 246–268 行

【246】**11.12　O12 N6 − M1 与 M2 − C-med 的固定读法**　两个描述对照各报配对点值和两条名义 98.75% 带（4.2）。逐日差配对，三系统均值先平均每日贡献再重抽。N6 − M1 的带位只对 0，点值严格 > 0 才称正；点值不可用时记 NA 和原因，不出数值句。M2 − C-med 只列点值、可用的带和固定表注。N6 − M1 的英文与 M2 − C-med 的表注待用户逐字确认。

【248】N6 − M1 的情形①，零在两条带下方：

【250】> With action windows and step magnitudes held at N6's, the principal-axis step had lower error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.

【252】〔裁定：11-20 12:19 记录〕（英文冻结时逐字确认）　情形①、零在两条带上方时，以下 higher error 句的 {g} 填 |g|（mm）；表中及未定句仍填有符号的 g。〔问题单:14–16〕

【254】> With action windows and step magnitudes held at N6's, the principal-axis step had higher error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.

【256】情形②至④使用下句，②、④另加 3.4 对应的零位置披露。缺带按 11.15 呈现，不写方向。

【258】> The direction of N6 − M1 is unresolved ({g} mm)

【260】下列固定说明始终作为 N6 − M1 的表注保留，包括点值 NA 或缺带时。

【262】> Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction.

【264】其中六个 dev 变体是 N1–N6。M1 为 CL290 后加的方向对照，不在六个之内。M2 − C-med 只列点值、可用的带以及固定表注，不另写方向句。

【266】〔裁定：11-20 12:19 记录〕（英文冻结时逐字确认）　M2 的固定表注改用 “can differ”，在点值或带不可用时也保留，待用户逐字确认。〔问题单:14–16〕

【268】> M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.

## 第 302–310 行

【302】**11.15　O15 缺带、退化与不可计算**　缺带规则仅适用于 4.2 明列的双带量。原四参数也按以下缺带分支报告，只有有限点且两带均可用时按 Stage 2 及 4.4 的冻结措辞与情形④限定判读；原单带量沿用各自登记。点值有限就报告；严格超过 0 或 Δ 只是点值陈述，各对照沿用自己的参照范围。点值 NA 时各项 NA 并给原因。有限点值在两带均缺时列点值和两项原因，不出位置句；11.12 的固定表注照列。仅一带可算时列有限点及该带端点，标 “single nominal 98.75% band; paired reading unavailable”，并列缺失方法的名称及失败原因。不判四情形，正文不对 0 或 Δ 作“在带外”的陈述。固定句：

【304】> Only the {day-resampling | cluster} band could be computed ({missing_band} band unavailable because {failure_reason}); no two-band reading is made.

【306】仅余日级带加 “this band assumes independent vehicle-days”；仅余聚类带加 “this band alone does not support a directional statement”。日级带的完整失败条件见 4.2，不并层、不填零。聚类在有效日上数车辆标识与日期，二者较小数 < 2 时不可算，正好 2 时 df = 1。方差边界按 4.3 区分 θ 与新增对比。θ 的 [g,g] 是可用带，打印两个相等的端点、零宽回退标记及单列次数；无论另一条带是否可用均附下列说明（冻结时逐字确认）。 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470；Stage 2:218–223、237、259〕

【308】> The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero variation. Its width does not establish 98.75% coverage.

【310】示例（仅说明输出分支）：若 θ 的贡献恒为零、五个城市层各至少两日且有效编号和日期充足，点值为 0，原日级 SE 为零，聚类带为 [0,0]。列“零宽：三项方差分量都为 0”及 “frozen zero-width fallback”、该例零宽回退计数 1、上述说明及 “single nominal 98.75% band; paired reading unavailable”。O15 固定句填为 “Only the cluster band could be computed (day-resampling band unavailable because the original day-level standard error was zero); no two-band reading is made.”，再列 “this band alone does not support a directional statement”。不作四情形或 0／Δ 带外陈述。同条件下新增对比恒为零时只列点 0 和两项原因（日级：原 SE 为零；聚类：三项最大值为零），不出位置句；适用的 O12 固定表注仍列。〔12:54 记录:20–29〕〔裁定：11-20 15:39 记录〕〔解决核对:66–68〕

