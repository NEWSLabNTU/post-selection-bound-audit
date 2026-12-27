# 速度分层改变了哪一句论文结论
## 总表 §4.4 全表更正与补充 02 第五版改错页 02 的科学意见

Tier 1 - 内部审阅。混用事后选臂和折外拟合会错判 S 的增量。原表与设计保留，可由本页和所附复算核回。〔[C01][C02][C06][C19][N01]〕
Action: none

**建议保留改错页 02 的直接配对差和分段描述，收紧两句读法。** 报告单用 S 能否胜过按速度重学权重的直接修正，同时保留“已有学生后再查本窗”的比较。前者回答部署时选哪套，后者回答组合中加入本窗替换输出值多少。两者可以方向相反。第五版与改错页 01 的拟合规则不动，本页不作批准。〔[C06] 20–35、46–62，[C07] 11–20，[C17] 3–7，[C19] 5、16–40，[N02]〕

## 一　补回上次漏报的中段和全体

上次我把六段中两个正差放在显眼位置，中段与全体留在记录里。读者会低估 AutoBot 中段的反例。下表统一用段内全部窗作分母，单位为每窗 3 秒 ADE 的毫米数。正数表示 S 更准。旧两格的三段划法取自读过结果后的讨论，外折切点各自确定。〔[C01] 23–38，[C02] 38–46，[C04] 75、99–149，[C05] 10–23，[C08] 705–716，[C15] 48–64、111–127〕

| 相对谁 | v0–v2 | v3–v6 | v7–v9 | 全体 5,858 窗 |
|---|---:|---:|---:|---:|
| AutoBot，带门整段修正 CG | +8.293 | −6.133 | +7.458 | +2.309 |
| AutoBot，每层看结果选五者最好 | −1.113 | −8.893 | +1.696 | −3.276 |
| NDPNet，CG | +1.102 | +0.040 | −0.014 | +0.291 |
| NDPNet，每层看结果选五者最好 | +1.022 | −0.175 | −0.165 | +0.134 |

**可直接写进总表。** AutoBot 最低三层，CG 与 S 相对折外校准 C 分别多错 9.407、1.113 mm，N6 与 M1 多错 0.075、0.072 mm。S 对 CG 的优势来自少亏。余七层合计接近零，中段亏损抵掉了高段收益。NDPNet 最低三层，S 相对 C 改善 1.112 mm，相对原生改善 2.237 mm，对 C 和 CG 的逐层原带均高于零。两格低速层的绝对速度切点不同。〔[C03] 270–281，[C04] 99–149，[C09] 640–659，[C32] 43–53、90–92、101–111〕

**适合附录的限定。** NDPNet 高段 S 相对 C 仍改善 0.357 mm，但该段校准已损失 1.037 mm。允许逐层同时选原生输出时，最高三层都会选原生，S 的全体差从 +0.134 变为 −0.051 mm。两者都只是事后点值。原生与 C 在不可替换窗上也可能不同，含原生的差不能沿用零延拓换分母。AutoBot 低段与高段的 S−CG 不排名，没有直接段间配对带。〔[C02] 28、36，[C09] 640–649，[C16] 27–30、67–68，[C32] 85–86、107–111，[N02]〕

## 二　把每层选一条与第五版的拟合分开

让每组所有场景和三颗共用一条。五个选项是保留 C、无门整段修正 F、CG、N6、M1。对每一组，按层窗数加权，取五个改善总额的最大值。把各组最大值相加，从 S 的改善总额中扣除，除全体窗数。同样的五列，细分只会让这个事后对手占优或持平。下表没有训练新规则，也没有给选后差配带。〔[C08] 897–905、993–1004，[C09] 243、253、640–659，[C31][C32] 17–31、75–89，[N02]〕

| 事后选择的范围 | AutoBot | NDPNet |
|---|---:|---:|
| 全体只选一次 | +0.689，M1 | +0.291，CG |
| 最低三层、其余七层各选一次 | −0.693，C / F | +0.243，N6 / F |
| 低、中、高各选一次 | −2.389，C / F / M1 | +0.239，N6 / F / CG |
| 十层各选一次 | −3.276 | +0.134 |

**AutoBot 的差距随分组选项改变。** 从全体一条到两段，S 的差额减少 1.382 mm，已经变号。从两段到十层又减少 2.583 mm，占这一路径总变化的 65.1%。只准两段各在 C、CG、N6 中选，得到低段保留 C、其余用 CG，S 为 −0.302 mm。NDPNet 则选 N6、CG，S 为 +0.289 mm。换作各格可替换窗，后一组比较分别为 −0.355、+0.522 mm。〔[C16] 67–68，[C18] 46，[C32] 17–31、75–89〕

**为什么不拿 2.6–2.8 mm 预测第五版。** 来稿的造噪声估算关心训练时能选对哪条。第五版的底 B 按颗、按外折，在训练折上分两段学习 CG 纵横两轴和 N6 的非负权重。实际关门的位移为零。两臂都关闭时，B 无从调用 F 或 M1。两臂出手时，B 又能缩放、混合。十层选五者和两段拟合的解集互不包含。即使 B 可表示退回 C 的规则，训练内可选也不能保证外折不输。〔[C06] 20–35，[C07] 15–20，[C19] 13、61，[N02]〕

## 三　原带支持到哪一步

**NDPNet 低段证据更强。** 除逐层原带，做一次端点敏感性核对。固定层权重，假定用到的全部差同时在各自原带内。对每层，取 S−CG 下端和下式中较小者，作为该层 S 超过五者最好值的保守下限。〔[C04] 75、119–149，[C09] 640–659，[C31][N02]〕

> S 对 C 的下端，减去 0、F 对 C 上端、N6 对 C 上端、M1 对 C 上端中的最大值。〔[C31][N02]〕

NDPNet 三层分别约为 +0.460、+0.025、−0.086 mm，按 474、519、499 窗合成后下端仍约 +0.126 mm。AutoBot 高段同算法下端约 −14.698 mm。这个检查说明两处正差对原带范围内扰动的敏感度有别。所需同时覆盖没有得到保证，不能把 +0.126 当成 95% 下界，也不能由负下端断言有害。正文保留 NDPNet 对 C、CG 的直接观察，查询的独有价值仍待测。〔[C04] 75、103–104，[C32] 39–49、90–92、101，[N02]〕

**窄带削弱了场景间大幅抵消的解释。** 用原带宽乘层窗数平方根再除 3.92，AutoBot 低三层 N6 得约 0.17、0.18、0.31 mm，M1 接近，CG 约 33、33、39 mm。这是正态近似的量级。原 A95 是先在同场景平均三颗的误差差值，再按场景重抽的分位数，无法据此精确恢复标准差。〔[C01] 15–19、104，[C04] 75，[C08] 897–905、1142–1167，[C32] 54–63〕

假如场景均值的均值 μ 和标准差 σ 已知，正、负金额中较小的一侧至多为 (√(μ²+σ²)−|μ|)/2，因绝对值均值不超过均方根。代入上述近似，N6 这侧约在 0.06–0.11 mm 量级。不能扩大到每颗每窗。设两窗的三颗原本均为 −0.075，第一窗分别加 9、减 9、保持，第二窗反过来。每窗均值、每颗总均值和所有基于场景均值的重抽都不变。此例只说明汇总遗漏的信息。论文写“平均误差变化小，场景重抽带窄”即可。〔[C31][C32] 54–56、112–114，[N02]〕

## 四　改错页 02 的建议定稿读法

**同一先验设计，查询预算不同。** 保持 CG 主对照。B 多学两段权重，预测时不查本窗的替换输出。单用 S 查询候选。T 为底加学生，J 为底加学生再加本窗，R 表示在同一支持上算出的误差。原拟保存的七份误差足以逐窗计算下表两项差值，需直接对差作场景配对重抽。〔[C06] 20–42、46–62，[C07] 11–20，[C16] 25、67–68，[C17] 3–7，[C19] 16–34〕

| 差 | 配对带全正 | 含零 | 全负 |
|---|---|---|---|
| H = R_B − R_S | 单用 S 胜过这个底 | 未分出，列点值与两端 | 这个底胜过单用 S |
| I查询 = R_T − R_J | 在这个学生上查本窗还有增量 | 未分出，列两端 | 这套重拟合的合用方案更差 |

例如 R_B、R_S、R_T、R_J 依次为 9、10、8、7，底胜过单用 S，查本窗仍有 1 的增量。换成 10、9、8、8，S 胜过底，查本窗增量为零。因此删去“便宜修正够用”的泛化。固定十臂另据原同时带判读。核对恒等式 H = (R_B−R_T) + I查询 − (R_S−R_J) 成立，若两边都误取 CG 也会成立，手例应独立指定 B 与 CG 不同并核 H 的数值。〔[C03] 106–116，[C19] 20、34、39，[C32] 115–118，[N02]〕

两差按各格可替换窗配对。低、中、高另列窗数、均值、带，只作描述，仍学两份权重。区间条件于既有拟合，不涵盖重训和事后分组。四个已读 WOMD 格里，Wayformer 是已有三格同口径十臂同时带中唯一全部下端为正的一格，H 最能检验其结论能否延伸。DenseTNT 缺同口径同时带。MTR 未纳入此四格。nuPlan 三格不外推。台账 H11 关心按复杂度比较 S 和 N6，仍未由此检验。〔[C03] 106–116、270–289，[C06] 30–35、60–62，[C07] 11–13，[C10] 411，[C11] 3–8，[C16] 25、153，[C19] 23–30，[N02]〕

## 五　更正时序与核对范围

**解除上次对时序的保留。** 这次原行政回执、早期文字及引用其摘要的判断件互相印证。中、高段分界在 MTR WOMD 06 开标签前已有本机记载。原事先页写了分段，漏列数字，首读后补明。旧两格仍属读后选择。没有外部登记时刻的主张。MTR 的 I速度 是 D0−D1，回退 R 另报，均不能替代上表两差。本页不报告 MTR 结果。〔[C01] 45–49、97，[C02] 59，[C05] 12–23，[C20] 9–20，[C21] 71、100，[C22] 16–33，[C23] 20–21，[C24] 9–26，[C29][C30] 4–13，[C35]〕

**核对与前提。** 重复路径只计一件。按 research-core 与 research-analysis 核来件与相邻回执，核原始分层汇总两格共二十行，复算两表和两组反例，未复现来稿的选臂模拟。前提是来件、总表、分层原表与程序、有效设计、时序依据。历史程序和上一轮复算作背景。下列脚本和记录仅作工具与复算证据。未接站、取逐窗数据、重抽、改台账或发令。〔[C01]–[C11][C16][C17][C19]–[C24][C25]–[C32][N01]〕

[输入核对](records/inputs.txt) · [改错页与时序文件](records/premises.txt) · [时序核对](records/chronology.txt) · [复算程序](comparisons.py) · [原始输出](records/comparisons.txt) · [本轮扫描](records/scan.txt)。扫描限本线程 13700–13883 行、27 次调用，所列破坏性命令词无命中。未覆盖嵌套实现与截点后调用，手工补列为本机核行、写本件与文证核验。〔[C12]–[C15][C18][C25]–[C34][N01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体第五版管辖原四项。〔[C16]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 与改错页 01、02 合读。〔[C06][C07][C19]〕
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md 保留并列与含零读法。〔[C07]〕
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 原件与读法补页、分段说明并读。〔[C20][C22][C23]〕
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 原两组读法继续使用。〔[C22]〕

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.md | 9ed6f2a512c0fd9688aa708bca91746009046ba12fcc7fd42359052b37bedfeb
C02 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 556a8e61d11cfe8d42e18d443f229c082593e9ebec75a37bab10e1c1dea65b4e
C03 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C04 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C05 | sha | T5\cl_mainline_private_20261226\ROUTE_AND_SPEED_20261226.md | 9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C07 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md | e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C09 | sha | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b
C10 | sha | T5\cl_mainline_consult_deepen_20261225\LEDGER_SNAPSHOT_20261225.txt | d4e86dcc186b25fbb060bd905dcf70edecf62122ce4c559b24bda430947db979
C11 | sha | T5\cl_mainline_owner_20261224\OWNER_REPLY_WORDING_H11_20261224.txt | efe20dff5ce5a160a75e0bf0d744f6ab73a29716d42ab33153f7d91267ae85b4
C12 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C13 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C14 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\layer_choice.py | f9303e1bcef56a685695406a5761957f3b457b3098d60f220b34d894d78d68ff
C15 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | f1653698b00553fe900aa62ce64d7b800d20dff1862ebe3e3cc405435cb3ef3b
C16 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C17 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C18 | sha | T5\cl_mainline_private_20261226\student_review_20261227\records\speed.txt | 4766332f480b7e14963e529647be7f77103273a07f0b81b964b829ba457936f3
C19 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md | 9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_SPEED_SEGMENTS_20261227.md | 7690bc5ea1b0b247b00627777c5b68ad6ebe9739378ca3fe989d4ba2a508d7b8
C21 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md | 30a3f3e1527f4b30f1d39a9911660ac062d18593d1c537671b73c09ffdb47414
C22 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C23 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C24 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md | 669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d
C25 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\paper_inputs.py | ed4e95eaeb1abaa15329c7eb3e275f174287ea3f9fbf7d6d51b148e281eb0bc8
C26 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\records\inputs.txt | 98cd214134780ede50db2b8763b654152702ad8ce912d04e9908b673190fae80
C27 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\premises.py | d8918d58025578b9dfae0b8838f690b90c85dd16bd37ffb5a4dbce061b1de623
C28 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\records\premises.txt | f1fa96e0baf336ad4501249bc7103f2b08738f821a0c02671aaf1bb84dff149a
C29 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\chronology.py | 42172e1062bc5e32591a653335f94622c456bede2efcfeb318032dc7ed41c831
C30 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\records\chronology.txt | 94bae41dc4d7f966ab2e21e3bc51fb798cfb103b0e8bc7fb61be927d143e4650
C31 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\comparisons.py | 5f9680300e8b07052eaea5287075476d9b958a042fd47b930a9db770bdd3343c
C32 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\records\comparisons.txt | 79050170da5c0c38aba9f382f6d4275bbaab337ed17dcf3ad407a77d53d432cb
C33 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\scan.py | ba0339701b505ffd2fd4971d992ced0ff0a14b874383c3cec550fc8df9ea376c
C34 | sha | T5\cl_mainline_private_20261226\speed_response_20261227\records\scan.txt | fb2b0f5c2c56ea4a8fb6f1834296756a46fa3126d2e73d52b36ce9edacb53f01
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt | 10 | contains "label opened 2026-12-26T20:32:27+0800"
N01 | nocode | 本轮核对范围和未做事项
N02 | nocode | 独立推导、反例、读法与建议
```
