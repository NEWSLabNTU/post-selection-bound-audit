# CL1303 · AutoBot 正文主表与配对收益证据 · 三秒 Top-1 ADE · r2 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 00:03 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]

## 建议正文 [C001][C005]

对固定预测器，替换动作的事后空间在供体安慰剂下仍有相当部分可复现[C001][C005][C006][C007][C008][C009][C010]。决策时，AutoBot 的方向修正在两域均降低了相对校准的平均误差[C001][C005][C006][C007][C008][C009][C010]。以校准为起点，WOMD 的方向修正占选择策略平均收益的 92.73%，nuPlan 留出占 40.00%[C001][C005][C006][C007][C008][C009][C010]。在留出上，选择策略相对方向修正另降 3.794 mm，两条带均排除零、均含操作性参照 Δ[C001][C005][C006][C007][C008][C009][C010]。WOMD 的相应差为 1.209 mm，95% 带含零且上端低于本域 Δ[C001][C005][C006][C007][C008][C009][C010]。结果限于所评估的三个系统与该指标[C001][C005][C006][C007][C008][C009][C010]。

这限定了备忘 716–741、883–908 和台账 ¶9036–9040、9059–9060 的工作主句[C001][C005][C011][C008][C007]。相对原生，不换对象的总收益在两域均超过一半[C001][C005][C011][C008][C007]。留出的大头来自既有校准[C001][C005][C011][C008][C007]。两域的比例是同支持策略均值的算术分解，不能把策略包之差解释为纯粹更换对象的因果效应[C001][C005][C011][C008][C007]。保留反例，暂不外推其他架构、指标或人群[C001][C005][C011][C008][C007]。

## 正文表 1　两种起点下的净收益，单位 mm [C008][C009]

| 模型与评估域 | 校准−原生 c | N6−校准 y | S−N6 x | N6−原生 | S−原生 | S−校准 z | 不换对象占原生总收益 | 方向占校准后收益 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AutoBot WOMD | 6.536 | 15.406 | 1.209 | 21.942 | 23.151 | 16.615 | 94.78% | 92.73% [C012][C008] |
| AutoBot nuPlan 留出 | 14.264 | 2.530 | 3.794 | 16.794 | 20.588 | 6.324 | 81.57% | 40.00% [C013][C014][C008] |

每格 A−B 取 J(B)−J(A)[C015][C008][C016][C014][C001]。正值表示误差下降[C015][C008][C016][C014][C001]。z=y+x[C015][C008][C016][C014][C001]。最后两列为 (c+y)/(c+z)、y/z[C015][C008][C016][C014][C001]。全精度重算后才排版[C015][C008][C016][C014][C001]。以 c+z 为分母的校准、方向、选择三份在 WOMD 为 28.23%、66.55%、5.22%，留出为 69.28%、12.29%、18.43%[C015][C008][C016][C014][C001]。只看校准后增量，选择占 7.27% 与 60.00%[C015][C008][C016][C014][C001]。不取各颗比值的平均[C015][C008][C016][C014][C001]。分母非正跳过，接近零、跨零或不稳时只读原差[C015][C008][C016][C014][C001]。未注册的和、比例与 O11 均无新增带，带端点不可相加[C015][C008][C016][C014][C001]。BOTH 保留五模型两域，另八格空缺[C015][C008][C016][C014][C001]。

- WOMD 用 CL989 联合件 255–261、524–588、1923 行及后处理第 5 行，按 06、07、08 三颗通过的共同 5,858 场景，在场景内合颗、场景间等权[C006][C012][C017][C018][C009]。c 用外折 C-eval，描述 95% 带 [5.254,7.821][C006][C012][C017][C018][C009]。W3 是 C-train−S0，6.821 [5.554,8.111]，另报，不能代入 c[C006][C012][C017][C018][C009]。W4 主、W2 关键次要、W1 次要，对应 95% 带 [13.006,17.788]、[−0.574,3.071]、[14.385,18.889]，甲、丁、甲[C006][C012][C017][C018][C009]。Δ_W=3.789281… [C006][C012][C017][C018][C009]。保留同一 20,000 行场景重抽、固定拟合和场景独立条件[C006][C012][C017][C018][C009]。另列原 AF，不替换主带[C006][C012][C017][C018][C009]。
- nuPlan 用 CL999H 第 6、13 项及第 1、7、9 项[C007][C013][C019][C014][C020][C021][C022][C009][C023]。三系统各 4,817 窗，4,081 可替换[C007][C013][C019][C014][C020][C021][C022][C009][C023]。录制内窗等权、日内录制等权、243 日等权，每日一段，再合三颗[C007][C013][C019][C014][C020][C021][C022][C009][C023]。日级城市分层学生化重抽和车辆／日期双向聚类带均为名义 98.75%，对相应对比未验证[C007][C013][C019][C014][C020][C021][C022][C009][C023]。y 分别 [0.396,4.664]、[0.738,4.322]，x [1.981,5.608]、[1.755,5.834]，z [3.972,8.676]、[3.286,9.361][C007][C013][C019][C014][C020][C021][C022][C009][C023]。y、x 对零成立，对 Δ=3.185225… 均未确立超过[C007][C013][C019][C014][C020][C021][C022][C009][C023]。z 描述量[C007][C013][C019][C014][C020][C021][C022][C009][C023]。等号算带内，缺带不加强方向[C007][C013][C019][C014][C020][C021][C022][C009][C023]。
- 每颗的 y 为 1.587、2.866、3.136，x 为 5.001、4.545、1.837[C007][C009][C024][C025]。06 的 y 与 08 的 x 双带都含零，07 的 y 仅聚类带排零[C007][C009][C024][C025]。08 的方向占校准后收益约 63.06%，与三颗合并的大小次序不同[C007][C009][C024][C025]。不可把模型当作三倍独立样本[C007][C009][C024][C025]。WOMD 逐颗 S−C 见 DISPLACEMENT，未以其出手部分代替全域 x[C007][C009][C024][C025]。
- 两域的 C 来源不同[C018][C023][C026][C007]。WOMD 依补充 04 第 337–353、438 行，评估场景嵌套五折[C018][C023][C026][C007]。留出按 1.0 第 9、58–66 行，40 个开发日上五折选参并全量重拟合，P10 速度分层按坐标取中位数，缺层回退 P3[C018][C023][C026][C007]。N6 在 F0 上用岭回归残差投影定主轴正负，α、κ、τ 自选[C018][C023][C026][C007]。S 用自身 α、λ、τ，依先验给全部合法替换打分，过门才取首个最高，未出手沿用 C[C018][C023][C026][C007]。两者共用决策时输入条件，S 另查每窗全菜单预测，不能把同信息写成同算力[C018][C023][C026][C007]。N6 在开发上六选一，S 特征也经选择[C018][C023][C026][C007]。
- 可复核的是既有正式汇总，不是重做逐窗特征、重抽或评分[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。按 CL990 9–28、CL1009、现行 7b 第 10–15、43–67 行与相邻回执交叉核验[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。40474170 版与当前 f21c2c8a 版的差异见 I24[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。62 项算术差最大 3.56×10⁻¹⁵ mm 以内[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。摘要与版本逐件列后[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。CL999H 补充 a/b/c 平均行的 56 个端点作废，未重开[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。运行环境缺件依另表，不能宣称历史两臂所有批次同环境[C006][C027][C028][C007][C029][C030][C019][C015][C031][C032]。

## 事后空间、实际策略与多换增量 [C001]

供体比值按各站原定义[C005][C006][C012][C007][C033][C010]。WOMD 换对象 0.791、原生模态 0.793，为逐颗比值均值[C005][C006][C012][C007][C033][C010]。留出补充点 0.771、0.840，只列点，不判位置[C005][C006][C012][C007][C033][C010]。它显示依原供体规则也能形成的事后空间，无法把余量解释成纯场景特异性，1−ρ 不能界定可兑现比例[C005][C006][C012][C007][C033][C010]。不得推断机会少或复现部分全属虚假[C005][C006][C012][C007][C033][C010]。投影—符号限定按备忘 811–855 原式和适用条件，勿将收益记号 D 与预测间距离混写，勿跨模态套用[C005][C006][C012][C007][C033][C010]。留出 L=0.916 限描述，不给 S2，确认站仅 WOMD[C005][C006][C012][C007][C033][C010]。补充 minADE@6 的 y 为 −2.071，另有特定六路平移构造，不扩写总体策略优劣[C005][C006][C012][C007][C033][C010]。

已结项 WOMD，k=2、3、5 的 S_k−N6 为 +1.671、+1.984、+1.560，判未定[C001][C034][C035][C036][C011]。对应 S_k−S 为 +0.462、+0.775、+0.351[C001][C034][C035][C036][C011]。后列为「看过 WOMD 与留出单对象结果后提出」，只描述，不触发或否决扩模型[C001][C034][C035][C036][C011]。带见原 CL1183 第 30–34 行[C001][C034][C035][C036][C011]。留出仍按 CL1225 第 14 行及既定双带规则，前列阳性不能推出多换有独立价值[C001][C034][C035][C036][C011]。

## 典型单位、尾部与可证边界 [C037][C016]

1. 配对净收益与单臂误差分开[C020][C038][C026][C022][C025][C023]。MEANS 按自身或 S 出手贡献除以相应登记权重的出手率[C020][C038][C026][C022][C025][C023]。留出 07 的 S−C 为 +7.411，但 2,761 窗未出手，日等权下零质量也超过一半[C020][C038][C026][C022][C025][C023]。06 的 N6−C 同理，3,468 窗未出手[C020][C038][C026][C022][C025][C023]。两者的原始和加权窗口中位数均严格为零[C020][C038][C026][C022][C025][C023]。对 S−N6 只可用共同弃权，Q07 第 123、141–153、194–198 行及 coverage 给至少 736 窗双弃权[C020][C038][C026][C022][C025][C023]。日权重下仅用两边际的保守下界[C020][C038][C026][C022][C025][C023]。不能推出典型录制、车日或逐窗合颗后的中位数[C020][C038][C026][C022][C025][C023]。
2. 05 与 v1.1 都在每颗 S 出手 A 内取严格高于线性 80% 分点的距离[C039][C040][C024][C017]。D′ 是所选输出相对原生的位移，等于 S 对共同校准的距离，D″ 是两臂实际 S 对 N6 的距离，仅留出有[C039][C040][C024][C017]。G 是距离组[C039][C040][C024][C017]。三者都不按实际收益排序[C039][C040][C024][C017]。WOMD 的 4,354、1,516 是 A 与 G 跨颗不同场景并集数[C039][C040][C024][C017]。贡献先按各颗自己的名单计算，不能凭并集数推成同一批赢家的收益[C039][C040][C024][C017]。
3. WOMD 大 D′ 组贡献 11.549 / 16.615，净占约 69.5%[C039][C006][C017][C009][C024]。V′=1.426，描述 95% 带 [0.571,2.287]，按所登记的种子合并方式，大位移组的选择净收益贡献高于按其位移份额分配的参照[C039][C006][C017][C009][C024]。x 的出手贡献 1.141 [−0.608,2.953][C039][C006][C017][C009][C024]。出手场景的超出修正净贡献尚未确立为正[C039][C006][C017][C009][C024]。故 V 仅列数值，不读方向[C039][C006][C017][C009][C024]。
4. 留出 V′=1.258，日带 [0.283,2.233] 在零以上，聚类带 [−0.038,2.554] 含零，方向未定[C007][C021][C040][C041][C042][C043][C009][C024]。C_x=3.465，两带均排零[C007][C021][C040][C041][C042][C043][C009][C024]。V″=0.374，两带均含零，方向未定[C007][C021][C040][C041][C042][C043][C009][C024]。两种读法均只对零[C007][C021][C040][C041][C042][C043][C009][C024]。06 两项高于对应参照，08 的 V″ 未满足正净贡献读法门槛[C007][C021][C040][C041][C042][C043][C009][C024]。WOMD 可比定义 V 只列点值[C007][C021][C040][C041][C042][C043][C009][C024]。开发探索用未修正 S-PI-med，CL900 第 26、29 行和 05 勘误第 17–21 行优先，平均超出 0.946 [0.110,1.781]，第三颗 −0.019[C007][C021][C040][C041][C042][C043][C009][C024]。该探索启发了分组，无法代替校准后的检验[C007][C021][C040][C041][C042][C043][C009][C024]。
5. 对 x，用互斥的 G、A 去 G、非 A 作分解[C015][C024][C017][C039]。WOMD 的三个贡献依次为 +1.75004、−0.60931、+0.06788[C015][C024][C017][C039]。把系统权重并入每个场景与系统配对后，正部均值至少 1.81792，负部绝对均值至少 0.60930 mm[C015][C024][C017][C039]。证明为各组的正部总和至少等于该组净值的正部，负部同理[C015][C024][C017][C039]。该下界作用于系统与场景配对，合颗后逐场景可能先抵消[C015][C024][C017][C039]。不能由此计算恶化比例、总抵消率或少数赢家承载多少正收益[C015][C024][C017][C039]。
6. 留出在同一 D′ 组上，z 贡献 4.764，x 贡献 1.387，故 y 贡献约 3.377[C024][C010][C044][C045][C046][C023][C040]。改用 D″ 组，x 贡献 2.041[C024][C010][C044][C045][C046][C023][C040]。更换基线会改变净贡献，更换距离也会改变入组，尚无法确定按收益排序的集中有何变化[C024][C010][C044][C045][C046][C023][C040]。三档速度及两个完整的十五格见 CONCENTRATION[C024][C010][C044][C045][C046][C023][C040]。按 P_diff 分层的十五个同名格 x 点值均正，按实际 J 分层仅作描述[C024][C010][C044][C045][C046][C023][C040]。Q9 两档只检查历史命中，不能替代高影响车日分析[C024][C010][C044][C045][C046][C023][C040]。
7. 两个假设各占 DISTRIBUTION 一行，均未定[C001][C037][C016]。大位移可能放大改善或恶化[C001][C037][C016]。均值带无法恢复四分位、改善率、两尾形状、逐日影响或正收益集中曲线[C001][C037][C016]。保留登记均值，不删极端值[C001][C037][C016]。limits 只列未来若合法时的最低汇总成本，不加主线条件、工程或登记[C001][C037][C016]。

本项收束于现有证据[C001][C008][C016]。之后只在出现合法正式汇总时补空格，预计每站复核 1–2 人时，按一次映射、独立核对和表注更新估计，零新增 GPU[C001][C008][C016]。无探索性决定待签[C001][C008][C016]。

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

I00 [C001]　H91 [C002]　H92 [C003]　I03 [C004]　I01 [C005]　I13 [C006]　I19 [C007]　S02 [C008]　S03 [C009]　S13 [C010]　I02 [C011]　I17 [C012]　I20 [C013]　I26 [C014]　S01 [C015]　S05 [C016]　I18 [C017]　D06 [C018]　I25 [C019]　I27 [C020]　I28 [C021]　S21 [C022]　A42 [C023]　S11 [C024]　S12 [C025]　Q07 [C026]　I14 [C027]　I15 [C028]　I23 [C029]　I24 [C030]　S08 [C031]　K01 [C032]　S20 [C033]　A48 [C034]　A52 [C035]　G24 [C036]　S04 [C037]　S14 [C038]　I35 [C039]　I30 [C040]　I36 [C041]　S15 [C042]　S16 [C043]　S17 [C044]　S18 [C045]　S19 [C046]

```claims
C001 | sha | T5\cl1303_keyan10_mainlines\OWNER_CL1303.txt | 066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1303_keyan10_mainlines\RULINGS_CL1303.tsv | 97c9a4a982fff6e320b2a78f1d05097a2682a1f3a7217abc21f5f896dac1920b
C005 | sha | T5\cl1303_keyan10_mainlines\work\MEMO.md | 606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631
C006 | sha | T5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md | 6ba417df52dc97cbfcbcb28e039fa274ffcb6fa6b513904770a676bb96856b51
C007 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C008 | sha | T5\cl1303_keyan10_mainlines\paper\BOTH.tsv | 881e022f5ba664bec7ef0ea352c4ad14b5f31449bd9979cb08b0d311fb2235ae
C009 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C010 | sha | T5\cl1303_keyan10_mainlines\paper\CONCENTRATION.tsv | 83c1ffa1595c1fcc6a328aaa48dda5e5b88363f265b87b9f20fe57f95249d898
C011 | sha | T5\cl1303_keyan10_mainlines\work\LEDGER.txt | 24f601f0e50474a4b22fff2086d6788ef0260d139977b8df1b594e5bcfb294b5
C012 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C013 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C014 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\o11_totals.json | 966fce49e5e4f708e49a5c6441ff85062c1d24d4253a3973084b5117cca77e91
C015 | sha | T5\cl1303_keyan10_mainlines\paper\points.py | 7a937b3a9954c423ffb43ecfcdbcde98e208badd01cb06d42a6101d3de98632a
C016 | sha | T5\cl1303_keyan10_mainlines\paper\limits.tsv | 6163fa160887b500ed8d192ec812d3645dba7f5db34a6f833a893dc6b219eebe
C017 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_STDOUT.txt | 14a61ec5a52b27ed37c345ec1227124e457b5e4a8420736d2f3b554fcafba5b6
C018 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C019 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\SHA256SUMS_SUMMARIES_CL999H_02.txt | db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5
C020 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C021 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C022 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\coverage.json | 567f97c7d5684a67641f10dd1e33fef2710260a2bd44f4cd1f9debf60c651b3e
C023 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C024 | sha | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 3e143c5d0531f78a086a33db6bde472a6bb6c5a61458a3ddf4bc802c7fc22a75
C025 | sha | T5\cl1303_keyan10_mainlines\paper\DETAIL.tsv | c4e6b83dce9bfd2b02c1e9c690a6b96fd906502e93f535d3fbe501dd729bed7f
C026 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\actions.py | 32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4
C027 | sha | T5\cl1009_gate_7b_reading_20261211\GATE_CL1009_7B_HELDOUT_READING.md | 1dfe8c15ce9841b88e0962a55af09ea3eff2ae42a05df2f9a7907285b1787a2d
C028 | sha | T5\cl1009_gate_7b_reading_20261211\GATE_CL1009_R2_7B_READING_REBIND.md | 1af496fd36626e8a4f5e06e96f26d790f9098c2f47bfb106cebf2edb3f4527c2
C029 | sha | T5\cl999_heldout_protected_build_prep\CLAIMS_READING_7B_HELDOUT_SUMMARIES_20261211_4.txt | 21495cf31bb365516e28e41b3d3470deeccd5f90b77e2665b198ae2dc0b86d85
C030 | sha | T5\cl999_heldout_protected_build_prep\DIFF_READING_7B_40474170_to_r3.txt | 47c91d1277e38bb8e8da502531979b58423d7911d1ada88e61902e04f0f42c79
C031 | sha | T5\cl1303_keyan10_mainlines\paper\CHECKS.tsv | 8ae675a04852bd3ec103898b637c9ab268032abc126bf3b4a6dc7454623d526d
C032 | sha | T5\cl1303_keyan10_mainlines\auto\SCOPE.tsv | 04ec510aba2446664a6048fce97d574b7bdfa3328eca0e6cfb5297c0f5b60d29
C033 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\supplementary\a.json | 6e254bba1038fe102a0dced7413b5201bba6494e4835784433d96240ebb1df24
C034 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C035 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C036 | sha | T5\cl1302_keyan10_preparation\RULINGS_CL1302.tsv | a4a0b614fdec890c7923e02d1279f2d9b2412a438bd95c07a3453ed83a2c188e
C037 | sha | T5\cl1303_keyan10_mainlines\paper\DISTRIBUTION.tsv | 998ddf193878b3025d1f2d363715ea3295a25a706fc25baacb3b7e27f9dd3a0e
C038 | sha | T5\cl1303_keyan10_mainlines\paper\MEANS.tsv | c8b0df87be1e26516c66f13db3f1da24066e81157e3a9a939e38efd8fa378425
C039 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C040 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C041 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C042 | sha | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 58b619ed131b6f9065bfb51837f5f5dcca6cccf63492c91f3ee317b32100332f
C043 | sha | T5\cl900_excess_over_displacement_bands\exec\CLAIMS_REPORT_CL900.txt | d7529632ccac054205f2bcd9126941de3cf3171e24088896389a5291985dd700
C044 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\q9.json | 3755c2bbfa3ac3b50fa2ecd2d600dd2e77454234453e80012b5f776f600cb653
C045 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\speed.json | 2b7af28e662b820e9ad306f79267e8b61072d8b9c60a36084a65a86c5aaba10f
C046 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\difficulty.json | be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc
```
