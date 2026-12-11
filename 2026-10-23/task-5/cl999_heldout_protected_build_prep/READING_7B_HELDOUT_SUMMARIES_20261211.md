# 7b 留出集第二轮（AutoBot nuPlan）登记汇总的逐项解读 [C01][C02]

Tier 1 - 判错的代价是论文按错的读法写主结果；恢复途径：汇总已在本机、带摘要，解读可重做，不涉及再读标签。
Action: none
写于 2026-12-11 14:43，会话「留出线7b」。输入是 CL999H 取回的 27 个文件（清单 [C03]）。只读本机汇总，不重跑、不再开标签。登记依据：留出登记 v1.0 冻结件 [C04] 与 v1.1 位移份额补充 [C05]。数值均由脚本从 JSON 读出；点值按登记取三位小数，带端点向外取整，全精度见所引声明。[N01]
本件按统筹 12-11 14:33 的意见原地改过一次 [C51]，又按 14:42 的意见改了第 6 节 (c) 末句 [C59]；第一次改动：补 dev 的 L 对照，在第 6 节 (b) 补构造说明与逐系统带端点，删去第 7 节相应的未核项。前一版摘要 cdf79483…，差异见同目录 DIFF 文件。[N01]

## 0 结论（先看这里）

- 总体：243 个合格车日、243 段录制，每车日一段；合格窗 4817 个，其中可替换窗 4081 个；无合格窗的车日为 0 [C06][C07][C08]。[N01]
- 主终点 N6 − C-med，三系统均值 +2.530 mm [C09]。日级带 [+0.396, +4.664] [C10]，聚类带 [+0.738, +4.322] [C11]。零在两条带下方（情形①），Δ 在两条带内（情形③）。按 4.1：超过 0，未超过 Δ。[N01]
- 关键次要终点 S − N6，三系统均值 +3.794 mm [C12]。日级带 [+1.981, +5.608] [C13]，聚类带 [+1.755, +5.834] [C14]。零在两条带下方，Δ 在两条带内；点值超过 Δ。[N01]
- 描述量 S − C-med，三系统均值 +6.324 mm [C15]，零与 Δ 都在两条带下方。它等于前两项之和，脚本核对差为 0。[N01]
- 逐系统并不一致：N6 − C-med 三个系统分别为 +1.587、+2.866、+3.136 mm [C16][C17][C18]；第一个系统零在两带内，第二个系统零只在聚类带外（情形④）。S − N6 分别为 +5.001、+4.545、+1.837 mm [C19][C20][C21]；第三个系统零在两带内。[N01]
- 与 dev 相比，效应变小。dev 上 N6 相对 C-med 为 +5.118 mm [C22]，留出为 +2.530；dev 上 S − C-med 为 +7.620 [C23]，留出为 +6.324。N6 是 dev 上六选一的最大者，登记 0.2 已披露选择偏差 [C24]，变小与这一点相符（推断）。[N01]

## 1 两条英文主句（按 3.3、3.4 冻结措辞填入）

> Across the 243 eligible held-out vehicle-days (243 recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of +2.530 mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems (+1.587, +2.866, +3.136 mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities. Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [+0.396,+4.664] mm (city-stratified day resampling) and [+0.738,+4.322] mm (vehicle-ID/date clustering). Zero lies below both bands. Δ lies inside both bands.

> On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of +3.794 mm (N6 error minus S error; positive means lower error under S; systems +5.001, +4.545, +1.837 mm). Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [+1.981,+5.608] mm (city-stratified day resampling) and [+1.755,+5.834] mm (vehicle-ID/date clustering). Zero lies below both bands. Δ lies inside both bands.

Δ 写作 “Δ = 3.185 mm (1% of development native error; an operational reference, not a practical-effect threshold)”。两句的点值都为正，按 3.4 不加后缀。[N01]

## 2 情形判定的核对

- 汇总里的 84 条情形判定，我按 4.4 的规则（端点等号算在带内）从带端点独立重算：84 条一致，0 条不一致。“点值严格大于参照”这一字段也全部一致。[N01]
- 三系统均值等于三个系统点值的算术平均（16 张表都核过）。两项分配差别等于“系统级对照的收益减录制内对照的收益”，与 11.20 的“录制内参照收益减系统级参照收益”是同一个量。[N01]
- 均值行的带不是把系统带端点取平均（例如主终点系统日级带下端为 −1.416、−0.097、+1.190，均值带下端为 +0.396），符合 1.6 末段的规定。[N01]

## 3 其余登记的双带对照（描述，点值为三系统均值；逐系统见 [C01]）

- 难度挑窗参照（看过 dev 收益之后设计）：N6 − W-N6 系统级 +3.600、录制内 +3.867；S − W-S 系统级 +1.989、录制内 +1.608。四项零都在两条带下方。论文可以写“在相同干预次数下胜过难度挑窗”（系统级）和“在匹配的开窗率下”（录制内）。[N01]
- S − A-S +7.076，零在两条带下方：在 S 自己出手的窗里，所选替换动作远好于合法动作的等概率平均。[N01]
- 分配差别（11.20，只对 0 判读）：N6 −0.266、S +0.381，零都在两条带内，方向未定。第三个系统的 N6 分配差别是情形④（零只在聚类带外），只写位置，不据此加强结论。[N01]
- N6 − M1 +0.126，零在两条带内。按 11.12 写 “The direction of N6 − M1 is unresolved (+0.126 mm)”，并附固定表注。[N01]
- M2 − C-med −8.261，只列点值、带与固定表注，不写方向句。三个系统的供体映射都没有空池，速度无效数为 0；不同供体 4062 个，单一供体最多用 2 次 [C25]。[N01]
- θ1–θ4 的三系统均值为 −0.271、−0.236、−0.095、−0.134，零在两条带内，Δ 在两条带上方。旧策略族（P_del、G_direct）在留出集上没有可分辨的收益。[N01]
- 第二个系统 P_del 在留出集上一次都没有出手，所以该系统的 θ1、θ2 恒为 0。日级带不可用（原 SE 为零），聚类带走冻结的零宽回退 [0,0]；回退计数 2 [C26]。这两项按 11.15 只列单带，附零宽说明句，不作两带判读。[N01]

## 4 只报点值的登记量（摘要）

- O11 对原生 S0 的总收益：C-med − S0 +14.264、N6 − S0 +16.794、S − S0 +20.588 [C27]。C-med − S0 为正，所以 11.11 的必附句不出。[N01]
- O3：三个系统的 N6-1se 都有定义（m = 40）。N6-1se − C-med +2.861，N6-1se − N6 +0.331，只报点值，附注 “no band was specified for this contrast” [C28]。[N01]
- 出手率（原始率）：N6 为 0.280、0.617、0.626；S 为 0.644、0.427、0.644 [C29]。不同系统之间差异大。[N01]
- O16：三个系统 4081 个可替换窗全属第④类（桶非空、投影有限非零）；S 最佳分数非有限的窗数为 0 [C30]。汇总把第①–③类的日等权均值记为空，理由是“封存只存总数”；这三类计数都是 0，所以日等权均值必为 0。这是我的推导，不是汇总给出的值。[N01]
- O10：P_diff 与原生 J 的 Spearman 为 0.290、0.305、0.279，系统汇总 0.291 [C31]。[N01]
- B1：调整后的跨种子相关为 0.665、0.642、0.619。同窗未调整值为 0.848、0.823、0.823，dev 历史值为 0.851、0.830、0.823 [C32]。两栏按 11.17 并列，不算差。B2：S 出手对原生 J 的 AUC 为 0.920、0.799、0.915，N6 为 0.510、0.545、0.530 [C33]。B3：Spearman(H,J) 约 0.79–0.80，Spearman(H,L) 约 0.09–0.11 [C34]。[N01]
- Q9 历史命中剔除：紧档剔 40 窗、不可判定 126，主终点 +2.487、S − N6 +3.826；宽档剔 264 窗、余 242 日，+2.428、+3.354 [C35]。剔除后变化很小。[N01]
- 速度三档、两张难度表（实际 J 一表标“按结果分层，仅作描述”）、O18 四个暴露指标与联合表都已齐备，显示门槛内没有被抑制的格 [C36][C37][C38]。O18 里“车辆是否见于训练”的未见侧只有 1 个车辆，差值按 11.18 标“单一车辆／日期侧，不显示” [C38]。四个指标的“未见 − 见过”方向不一致，只作观察性描述。[N01]
- 策略族汇总里未计算 B*、P8 与阳性对照，原因是留出包中没有对应输入 [C39]。B* 与阳性对照按策略登记都定义在 dev 上 [C40][C41]，留出集不适用。[N01]

## 5 v1.1 位移份额（次要描述，只对 0 判读）

- 门槛：S − C-med 三系统均值及三个系统都满足 V′ 的门槛（点值有限、两带可用、零在两带下方）。V″ 的门槛量是 C_x，三系统均值 +3.465、零在两带下方，满足 [C42]；第三个系统 C_x 的日级带含 0，按 v1.1 第 3 节对该系统的 V″ 写“未满足正净贡献读法门槛”。[N01]
- V′ 三系统均值 +1.258 [C43]：零在日级带外、聚类带内（情形②），方向未定，附 3.4 第 2 句的位置披露。逐系统：第一个系统零在两条带下方，按 v1.1 读法写“大位移组的选择净收益贡献高于按其位移份额分配的参照”；第二、三个系统方向未定。[N01]
- V″ 三系统均值 +0.374，零在两条带内，方向未定。第一个系统零在两条带下方 [C44]。[N01]
- 标签后核对：两条约束的违反数为 0；三个公式核对与锚点核对全部通过；200 个假组中日级带不含零的比例为 1%、1.5%、2%（只作描述）[C45]。[N01]

## 6 补充分析（计划 v1 的 a、b、c；描述，非登记终点）

- 发现的缺陷：补充文件里三系统一行（average_points）的 56 个带端点，全部是三个系统带端点的算术平均 [C46]。计划要求三系统的带按逐日合成重抽，比值型另用合并之比 [C47]。所以这些端点不是带，不得引用；三系统只报点值。所需的逐日贡献没有保存，不重开标签就补不出来。按负责人 12-11 12:09 的规则，失败不重读，只报告。[N01]
- (a) 供体安慰剂比值 H̄′/H̄：换对象动作集三系统点值 0.771，原生 6 模态 0.840。逐系统带见 [C48]。按计划只写点值与端点，不判位置。[N01]
- (b) 三种次要误差下 N6 − C-med 的三系统点值：minADE@6 为 −2.071，概率加权 ADE 为 −1.280，Top-1 FDE 为 +3.127。S − N6 的对应点值为 +2.642、−0.894、+10.616 [C49]。三个系统在 minADE@6 下的 N6 − C-med 点值都为负。论文主结果因此只能写 Top-1 ADE，不推广到其他误差（这是范围建议，不是对补充量的判读）。[N01]
- 构造：minADE@6 与概率加权 ADE 下，各臂是把同一平移施加到所在动作的全部六个模态；这是补充计划第 3 节 (b) 的构造选择，不是登记定义 [C52]。逐系统两条带都可用。minADE@6 下 N6 − C-med 的逐系统带端点：第一个系统日级 [−3.827, −0.935]、聚类 [−4.028, −0.734] [C53]；第二个系统日级 [−3.990, −0.513]、聚类 [−3.649, −0.855] [C54]；第三个系统日级 [−2.775, −0.386]、聚类 [−3.096, −0.064] [C55]。按计划第 4 节只列端点，不写相对 0 的位置句。[N01]
- (c) 投影—符号的 L：三系统点值 0.916，逐系统 0.918、0.914、0.915 [C50]。dev 上 CL490 v0.10 主定义的 L 逐系统为 0.922、0.919、0.913，均值 0.918 [C56][C57][C58]。两者的定义同为“有害删除中投影为负的比例”，但 dev 与留出的窗口总体不同，只并列，不算差。[N01]
- 负责人 12-11 14:25 已同意（据统筹转达）：留出集不出 S2 读数，因为所需的登记修订没有做；留出集的 L = 0.916 只作描述性补充值；确认性站点只有 WOMD [C59]。[N01]

## 7 未读、未核

- 补充分析代码里三系统一行的生成位置没有打开（缺陷已由数值核对确定，不影响第 6 节的处置）。[N01]
- 没有打开受保护路径；汇总以外的私有根文件没有取回，也没有读。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\REPORT_CL999H_SUPP02.md | ede46d89f134f29971afad155787bfc407c34c44497423bc08ceb9771b896f14
C03 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | regex json | exactly 27
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 69 | contains "## 4 报什么"
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | regex effective_days.:243 | exactly 1
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | regex .eligible.:4817 | exactly 1
C08 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | regex replaceable.:4081 | exactly 1
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "2.529672410268623"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "0.39621903201697517"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "4.321069496236564"
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "3.794163234083923"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "5.607290450361049"
C14 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "5.833053835399774"
C15 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "6.323835644352546"
C16 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "1.587364582100396"
C17 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "2.8658553220712446"
C18 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "3.1357973266342287"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "5.000520389517248"
C20 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "4.544941819460046"
C21 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | 1 | contains "1.8370274932744755"
C22 | output | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | regex 均值从 .5.118 降到 | exactly 1
C23 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4477 | contains "S(F0) − C-med +7.620"
C24 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 9 | contains "两侧选择对差值的净偏差未知"
C25 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\m2_diagnostics.json | regex distinct_donors.:4062 | exactly 1
C26 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | regex zero_width.:2 | exactly 1
C27 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 1 | contains "14.263862586305313"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o3_pairs.json | 1 | contains "2.8606919299798914"
C29 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C30 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o16.json | regex 4_finite_nonzero.:4081 | exactly 1
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o10.json | 1 | contains "0.2911036986173906"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b1_adjusted.json | 1 | contains "0.8478604917084589"
C33 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b2_auc.json | 1 | contains "0.919605134508687"
C34 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\b3_marginal.json | 4f38cdcc3a1a9cb48aaca8dc9aea9918f52f9a15e40f67b1d7ed7f617df72f1d
C35 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\q9.json | 1 | contains "2.4874303325863663"
C36 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\speed.json | 2b7af28e662b820e9ad306f79267e8b61072d8b9c60a36084a65a86c5aaba10f
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | 1 | contains "按结果分层，仅作描述"
C38 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o18_marginal.json | 1 | contains "单一车辆／日期侧，不显示"
C39 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\policy.json | 1 | contains "no input in the held-out package"
C40 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 44 | contains "阳性对照：dev OOF"
C41 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 196 | contains "development matched"
C42 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 1 | contains "3.465038891804571"
C43 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 1 | contains "1.2578154868447367"
C44 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 1 | contains "1.454151682365758"
C45 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 1 | contains "0.015"
C46 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 2bf92bf14a900f4ecde650d208b8cd67a5ae0aecd44027b5f058e5cbf8bbcff9
C47 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 73 | contains "三系统的比值型"
C48 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\a.json | 6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24
C49 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "min6"
C50 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\c.json | 1 | contains "0.9182476906908568"
C51 | sha | T5\cl999_heldout_protected_build_prep\COORD_RELAY_2026-12-11_1433.txt | d677d3990c418b715e857dc746ab346de699b1cbb157653a03c230e735853a45
C52 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 56 | contains "本计划把同一平移施加到所在动作的全部 6 个模态上"
C53 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "-0.7345566445123506"
C54 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "-0.513643161893931"
C55 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\b.json | 1 | contains "-0.06491530987924121"
C56 | line | T5\cl490_anchor_step2\RESULTS_CL490.json | 4614 | contains "0.9215336602764155"
C57 | line | T5\cl490_anchor_step2\RESULTS_CL490.json | 4770 | contains "0.9185323912488295"
C58 | line | T5\cl490_anchor_step2\RESULTS_CL490.json | 4926 | contains "0.9130928465368154"
C59 | sha | T5\cl999_heldout_protected_build_prep\COORD_RELAY_2026-12-11_1442.txt | 0b782f784b2eef4d3ae0718627e580913c9e7a75d8575ffbc7de4dbdeb189b11
N01 | nocode | reading of the fetched 7b summaries against held-out registration v1.0 and v1.1; numbers read by script from the JSON files
```
