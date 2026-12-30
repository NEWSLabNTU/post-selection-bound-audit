# 事后知道未来，能否弥补菜单的限制？

Tier 1 - 若判读错，会错写论文的贡献范围，可由已交汇总和有限手例复核。〔[C01][N01]〕
Action: none

仅供负责人和本会话内部讨论。依据第七版定稿补充前稿的四项分解，不改总表、登记和执行范围。〔[C01][C02][C03][N01]〕

**给论文的判断。** 在 DenseTNT 的 WOMD 可换窗上，即使允许选择器看到未来，单靠原生单换和不动，平均也追不上固定的直接修正 CG(F0)。在本批数据上，差约 31.58 mm。这个反例排除了“只怪选择器弱”，仍留着“把菜单整体校准后能否追上”这一问。第七版 §2.1 已有比值与方向。本页补足它同理论各项的关系，不另算一项实验发现。〔[C03][C15][N02]〕

## 一　把未来这层补回，保留原四项

同一支持、权重和 Top-1 ADE 下，q 是固定直接修正，S 是必须从给定菜单选的策略。便宜信息包括 q 所用特征，扩充信息还给出菜单。r₀、r₁ 是分别用两套信息自由输出时的最小期望误差。r_A 是用扩充信息、限于菜单的最小期望误差。r_H 是逐窗看过未来再从同一菜单选的平均误差。下文用最小值表述，必要时取下确界。〔[C01][C02][N02]〕

- 修正路线有 r(q) ≥ r₀ ≥ r₁。选择路线有 r(S) ≥ r_A ≥ r_H。两条路线以 r_A ≥ r₁ 相连。看到未来与放开可选输出各自解除不同限制，r₁ 和 r_H 没有固定次序。〔[C01][C02][C15][N02]〕
- 记 U=r(q)−r₀ 为固定修正尚未用好的部分，I=r₀−r₁ 为增加可见信息的价值，M=r_A−r₁ 为限于菜单的代价，E=r(S)−r_A 为选择器损失，F=r_A−r_H 为同一菜单内预知未来的价值。以上都是非负的风险差。F 只在这里指预知未来的价值。〔[C02][N02]〕

**四项式保留，另写一条等式。** 〔[N02]〕

> r(q)−r(S) = U + I − M − E。〔[C02][N02]〕
>
> r(S)−r_H = E + F。〔[C01][N02]〕

消去选择器损失后，得到 **M = [r_H−r(q)] + U + I + F**。于是只要事后最优仍输给一个实际可执行的 q，菜单限制的代价就至少有这段差。q 无须是理论最优，论文可以直接点名主对照。这个结论不依赖具体 S。风险关系是总体命题，本批差额则能直接约束本批的所有原生菜单选法。〔[C01][C02][C15][N02]〕

**为什么不能拿未兑现部分给选择器打分？** 取一维，未来残差等概率为 1 或 5，菜单为 0 或 6，q 恒取 4，S 取距 4 最近的 6。两个世界都测到 r(q)=2、r(S)=3、r_H=1。〔[C14][C15][N02]〕

| 便宜特征 X | r₁ | 选择器损失 E | 预知未来价值 F |
| --- | ---: | ---: | ---: |
| X 正好标明哪种未来 | 0 | 2 | 0 〔[C15]〕 |
| X 与未来独立 | 2 | 0 | 2 〔[C15]〕 |

观察分数完全相同，未兑现的两单位可以全部来自任一项，r₁ 与 r_H 的次序也相反。另对 16,384 个有限世界枚举逐组中位数与菜单最优，原四项式和补充等式均满足。枚举用于核对，推导来自可行集包含与代数消元。〔[C14][C15][N02]〕

## 二　DenseTNT 可以把哪两笔分清

以 WOMD 本格 3,247 个可换窗为限，每窗三颗等权再对窗等权。P 为原生预测。H 为原生菜单逐窗事后择优相对 P 的平均改善，含不动。G 为 CG(F0) 相对 P 的平均改善。Sᴾ 表示保留 S 选中的动作编号、在原生起点执行，关门则不动。记其平均改善为 V。〔[C03][C07][C08]〕

> G−V = (G−H) + (H−V)。〔[N02]〕

| 同一支持上的含义 | 毫米，约 | 除以 H，沿用原名义带 |
| --- | ---: | --- |
| 即便事后择优，离 CG 仍有多远 | 31.58 | 0.477 [0.241, 0.736] 〔[C03][C15]〕 |
| 从原生回放改到事后最优，可再得多少 | 51.52 | 0.779 [0.746, 0.812] 〔[C03][C15]〕 |
| 原生回放与 CG 的总差 | 83.10 | 1.256，点值 〔[C15]〕 |

G=97.72，H=66.140，V/H=0.221。按显示值 V 约 14.62 mm。原生回放落后 CG 的部分中，约 **38%** 即使把选择器换成知道未来的选择器也消不掉。其余部分合计为 E+F，不能全算成改进算法能拿到的收益。比例只给点值，未拼接两条带。正式 S 带校准，改善为 17.63 mm，落后 CG 约 80.09 mm。上述拆分及百分数不用于这笔正式差。〔[C03][C08][C15][N02]〕

另一个有用对照是不带门的 C(F0)。改善 90.85 mm，比 H 多 24.71 mm，归一化差 0.374 [0.135, 0.634]。所以连这个不带门的具体对照都能超过原生菜单上界。它与 CG 各自选参，不据此把二者差额归给门。保留 DenseTNT 的 K6 例外，P1 未认证，P2 仅支持给定植入被打断后衰减。〔[C03][C15][N02]〕

## 三　允许在选定轨迹上再动一点，会怎样

设 T 为任意最终输出，A 为同窗的原生候选轨迹集合，含 P。记 δ(T,A)=minₐ∈A L(T−a)，L 是逐帧欧氏距离的均值。取离 T 最近的原生轨迹 a，逐窗有〔[C02][C03][N02]〕

> minᵦ∈A L(y−b) ≤ L(y−a) ≤ L(y−T)+δ(T,A)。〔[N02]〕

故 **r(T)−r(q) ≥ r_H−r(q)−平均 δ(T,A)**，同样逐项适用于样本均值。若 T 要在这批窗追平 CG，它与最近原生候选的平均距离就至少要达到约 31.58 mm。限制的是输出轨迹偏离菜单的量，和原始输入里两辆车相隔多远无关。达到这一距离只说明几何上没有被排除，往错处走仍会输。〔[C03][C15][N02]〕

若每个候选随起点统一移动 C−P，则每个平移后的输出离原生菜单至多 L(C−P)。沿前稿，若同支持、同权重的折外平均位移小于未舍入的 G−H，校准菜单也追不上。校准改善 2.55 mm 是有方向的误差变化，不能充当位移上界。先看已有汇总是否含所需口径。当前不判校准菜单，也不增加访问。〔[C02][C03][C04][N02]〕

## 四　五格对论文的分工

其余四格在各自可换窗上 G−H 的点值均为负，这一界给不出正的菜单代价下限。它们的事后机会可以很大，能否在决策时兑现仍要看实际对照。沿第七版，不用不同格的显著性差异证明模型间有差异。〔[C03][C15][N02]〕

Wayformer 在全部窗上，正式 S 对 CG 的平均改善为 0.983 mm，普通配对带 [0.391, 1.577]。此处菜单必须容纳实际校准输出。由 U+I = r(q)−r(S)+M+E，正差只能给 U+I 的合计提供下界。即便借菜单也输了，仍可能是便宜特征 X 里有一个信号而给定修正没有利用。上一稿手例里压缩后的先验 p 是常量，信号在 X。借菜单检验对给定借法的优势，学生还受漏学影响。〔[C01][C02][C03][C15][N02]〕

建议把审计一问成“看过未来能选到多好，决策时我们实际拿到多少”。对照审计紧接着问“这点改善，直接修正也能拿到吗”。整族修正的实测比较依签署口径，不能从这里的理论最优风险反推已测到整族结果。〔[C01][C03][C05][C06][N02]〕

## 五　§4.5 该怎样引 Liang

[Liang 等，ICLR 2026，命题 2.1、2.2，页 3–4](https://proceedings.iclr.cc/paper_files/paper/2026/file/6f7d90b1198fec96defd80b5ebd5bc81-Paper-Conference.pdf#page=3) 是冻结预测器输入和输出修正的近例。输出端用平方损失总体风险的精确二次式，给出改善的步长范围。输入端考察雅可比响应，一般情形给局部充分条件。不能把两者都概括成仅作线性近似，也不能把整步有害说成平方损失做不到的结论。〔[C02][N03]〕

在本问题里，d 是实际离散操作造成的输出位移，g 是逐帧单位残差对它的平均投影，零残差取零。由范数的支撑不等式，D(αd) ≤ αg 对所有 α>0 成立。g<0 是整步变坏的充分条件，D>0 必须有 g>0。残差 1、位移 3 即可见 g>0 也能变坏。α 指输出线段的缩放，不要求这些插值本身都是合法换人。〔[C03][C15][N02]〕

两帧一维手例，残差为 (10,1)，位移为 (1,−2)。原始内积为 8，平方和从 101 降至 90，ADE 却从 5.5 升至 6，g=−0.5。逐帧归一化会改变结论。论文的贡献落在损失匹配、实际离散响应，以及由此区分菜单限制与选择器能力的实验审计。〔[C15][N02]〕

> Liang et al. (2026, Props. 2.1–2.2) relate squared-risk improvement to residual alignment for output corrections and local input responses. We evaluate the realized trajectory displacement of a discrete agent edit under ADE. Negative mean projection onto the framewise residual directions certifies harm for the full edit. We then compare a fixed output correction with the best native edit chosen in hindsight to test what any selector on that menu could achieve. 〔[N02][N03]〕

## 附记　区间能支持到哪一步

原程序按同一组 20,000 抽计算均值及均值之比，取线性插值的 2.5% 和 97.5% 分位。上表归一化两行直接对比值做仿射变换。31.58 是显示均值相减，不能写成毫米置信下端。比值减一与毫米差逐抽同号，插值后的分位数却未必同号，手例见验算输出。〔[C07][C08][C09][C14][C15]〕

不用假设独立，还可保守核对量级。沿前述同抽口径，G 和 G/H 的原下端分别为 81.54 和 1.241。各自放宽到 81.5 与 1.24，低于各阈值的抽次分别至多 500 个，因此至少 19,000 抽同时满足两阈值。其上 G−H ≥ 81.5 × (1−1/1.24) > 15.7 mm。这是从印出分位推得的保守计数界，未回看原抽次，不充当原配对毫米带或总体保证。论文正文报原比值带即可。〔[C03][C07][C08][C09][C10][C15][N02]〕

<details><summary>核对范围、前提与复现</summary>

第零步核对用户判断件和对应回执，逐条对了所引五处原句。数值依据为当前总表。本轮只核相关章节、读数的生成代码和原口径，历史版只查出处，未重新验收全表。没有打开逐窗文件、原抽号、标签或未交的校准位移汇总。原文关于必要条件的措辞按第五节更正。〔[C01][C03][C11][C12][C13][N01]〕

本机 Python 3.9.13，标准库，无随机抽取。按本目录运行 python -B -u basis.py 与 python -B -u verify.py，记录在 records 内。后者核对 11 个文件摘要，按显示值计算，连同手例共 37 项通过。独立算例只核数学推论，未运行研究主程序。〔[C12][C13][C14][C15][C17]〕

本会话扫描第 34049 至 34260 行的 30 次调用。第 34224 行五处命中均为枚举中的菜单风险变量 rm。扫描后仅回读依据及扫描、查公开论文、制作与核对本页。补看论文首页时工具返回结构与显示代码不符，未使用该次输出。文献判断用此前已读的正式版命题原文。无执行端操作或对外传送研究内容。〔[C14][C16][C17][N01][N03]〕

SUPERSEDED-OK JUDGEMENT_FOUR_TERM_SPLIT_20261228.md 前提，用户本轮意见，核第一至五节。〔[C01]〕

SUPERSEDED-OK ICML_AUDIT_AND_NOVELTY_S45_r3_3.md 背景，保留原四项定义和旧例，修订第一、四节解释。〔[C02]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261228_r7_4.md 前提，唯一总表，第二至五节的研究读数及 K6 范围。〔[C03]〕

SUPERSEDED-OK CALIBRATION_COSINE_REVIEW_20261222_r2.md 背景，第三节校准平移界的历史出处。〔[C04]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提，第三节对手范围及第五节整族对照。〔[C05]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提，签署附页与第五节边界。〔[C06]〕

SUPERSEDED-OK DELIV_SEC4_20261226_r4.md 前提，第二节和附记原抽样口径，限第 57 行。〔[C07]〕

SUPERSEDED-OK deep_sec4_01.py 前提，第二节候选、动作回放及比值生成，限相应函数。〔[C08]〕

SUPERSEDED-OK deep_02.py 前提，附记均值及分位计算，限第 179 至 204 行。〔[C09]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r5.md 背景，仅查早期显示精度与取整说明，数值沿唯一总表。〔[C10]〕

SUPERSEDED-OK CLAIMS_JUDGEMENT_FOUR_TERM_SPLIT_20261228_2.txt 前提，用户原文的第二份核验记录。〔[C11]〕

SUPERSEDED-OK basis.py 工具，本轮首次核对程序。〔[C12]〕

SUPERSEDED-OK basis.txt 前提，摘要及用户引文逐处检查。〔[C13]〕

SUPERSEDED-OK verify.py 工具，本轮独立验算，精确有理数与有限枚举。〔[C14]〕

SUPERSEDED-OK verify.txt 前提，第一至五节和附记算例及复算。〔[C15]〕

SUPERSEDED-OK trace.py 工具，本会话范围扫描。〔[C16]〕

SUPERSEDED-OK trace.txt 前提，实际扫描覆盖范围。〔[C17]〕

</details>

```claims
C01 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_FOUR_TERM_SPLIT_20261228.md | 634fbd30da3e8d238433f05f307fb7f4706b8f9a84c30aa133d5431329505403
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 9931fbabbc856534caa337156d52ebda16d49471eaa663842e28117581f9c35f
C03 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C04 | sha | T5\cl_mainline_operations_20261222\CALIBRATION_COSINE_REVIEW_20261222_r2.md | 96a9d6190e283a2c40f25754f7b4f13901cf8ef7312abff088cdb0ca49ddc633
C05 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C06 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C07 | sha | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013
C08 | sha | T5\cl1329_keyan11\deep_1225\sec4\deep_sec4_01.py | e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0
C09 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C10 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506
C11 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\CLAIMS_JUDGEMENT_FOUR_TERM_SPLIT_20261228_2.txt | f06d757ac6b43ac26f1949776a8141de7c4027f96c608645be3531801ffb66be
C12 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\basis.py | bc75d7d108f6af050ab9f04170a04e25b6e3d45254d651731d384d5860af373d
C13 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\records\basis.txt | f31260f9b2c834afede2f4809af303cb49c82b4c6221f948c3d1f98294f41ceb
C14 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\verify.py | 35c6d9fb4ec5347f73fdaa1d98ab12231dc1a10c955adfd360b338aa985992f1
C15 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\records\verify.txt | 7c559be1c985f5a6c6699b036ac34f2544d1ee9fb4e776b4e721fa3083dfce91
C16 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\trace.py | ec3a72646c97b3af90bd4656ddd05af0baf3d76a132cf76b22ba253696970a1a
C17 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_03\records\trace.txt | 1a403b69dd16f35054fc9536b640207569a3155b8273e3f381fe18370c9381a4
N01 | nocode | 私人讨论的边界、核阅范围与未做的工作。
N02 | nocode | 作者数学推导、反例、科学解释及拟议论文措辞。
N03 | nocode | 公开文献的命题与评述，原文链接在第五节。
```