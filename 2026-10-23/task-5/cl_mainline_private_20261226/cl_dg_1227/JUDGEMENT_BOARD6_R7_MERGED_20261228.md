# 核总表（六）第七版合并版：合并成立，补一节、改一句、填 MTR 一列

Tier 1 - 若错，会让论文引用的总表缺机制审计的主命题，或把一处算术当成低速结论；改稿即可恢复 [N01]。
Action: none

写于 2026-12-28 19:41，主线总表（二）（Claude 对话）。只给负责人与 Codex 主线总表，不转统筹，数不入台账。对象：第七版 [C01]。没有开逐窗、标签或真值 [N01]。

## 一　核过，相同

- 五个 WOMD 格 W4 + W2 = W1，双基线各差，MTR 十臂点差、借菜单行、出手下界，我都重算过 [N02]。
- MTR 点值对过原汇总 [C02]；借菜单另三格对过原表 [C03]；十层对照对过 28G 审阅 [C04]。
- 我上次要的四条都做到了。以它接替两份第六版，同意 [N02]。

## 二　要补：D ≤ g 与新不等式不在总表里

- 第七版全文没有这条不等式，也没有它的登记读数 [N02]。12 月 27 日我已写过第六版缺这一条，应放回审计一 [C05]。上次给 Codex 的合并清单里我漏列了，是我的疏漏 [N02]。
- 可粘进第七版 §4 末尾、§9.1 审计一加索引的文字 [N02]：

> **一条不等式管三件事。** u 是起点误差，d 是换对象带来的输出位移，û 是 u 每帧的单位方向。换一次的收益 D(d) = L(u) − L(u − d)，瞄准量 g(d) = 逐帧 û·d 的均值，两者满足 g − B ≤ D ≤ g [C06]。
> 1. 看到未来再选，收益均值不超过 E[max_d ⟨û, d⟩]。决策时选，不超过 E[max_d ⟨b, d⟩]，b 是 û 在决策信息下的条件平均。两者之差来自事先不知道误差朝哪边 [N02]。适用于前三秒最高分轨迹；用真值挑轨迹的 minADE 不适用 [N02]。
> 2. 对手换成一整族直接修正时，追不回 ≤ 瞄准 + 求解缺口，瞄准 ≤ 新动作 [C07]。对手只有“不动”时回到 D ≤ g [C08]。
> 3. 已有读数：AutoBot WOMD 的删除登记站点，有害删除里 g 小于零的占 0.893 [C09]。第 2 条的真实读数未出 [N02]。证明是三角不等式加凸对偶，不说数学新；首创与否待查新 [C10]。

- 第 1 条我随机造 4,000 组找反例，三个不等号都没有越界 [N03]。

## 三　要改：低速那一句对 AutoBot 不成立

- 第 361 行写“两个模型的 S−CG 点差几乎都在低三层” [C11]，第 380 行英文写最低三层占了大部分净差 [C12]。
- AutoBot 三段是 +2.302、−2.428、+2.435，合计 2.309 [N03]。最高三层的贡献比最低三层还大。照同样的算法，也能说优势几乎都在高速 [N03]。
- NDPNet 是 +0.281、+0.015、−0.005，这句话只对它成立 [N03]。
- 建议英文 [N02]：In NDPNet, the net difference between replacement and gated direct correction came almost entirely from the three lowest speed strata, where replacement improved over calibration. In AutoBot, positive differences in the lowest and highest three strata were offset by a negative difference in the four middle strata; in the lowest strata both strategies lost relative to calibration, and replacement lost less. The grouping was exploratory.

## 四　要填：MTR 可换窗这一列不必空着

- 第 100 行说原生上界只在全窗交付，未折算 [C13]。但不可替换窗的单换增量按定义为零 [C14]，所以全窗值乘 5,858 ÷ 3,247 就是可换窗值，是恒等式，不是估计 [N02]。NDPNet、Wayformer、AutoBot 用同一式都还原出表里的数 [N03]。
- MTR：H 74.39；校准 B 1.78；S、CG、N6 相对原生占 H 为 4.6%、4.3%、3.2%；S、N6 出手占 54.6%、25.7% [N03]。只有点值，没有带 [N02]。

## 五　小处，一并改

- 菜单三分表放回第五版的带：三个模型菜单最大一层都高于零，最小一层都含零 [C15][C16][C17]。这不能写成“随菜单变大”，层间差没有带 [N02]。
- 第五版第 202 行那一句不靠任何选择器，连同带放回 §2 [C18]。
- §8.2 英文补一句：Replacement also outperformed the same policy given a donor window's menu in all four systems where this comparison was available [N02]。

## 六　不必再做

- 不需要新算、新读取，也不需要再出一轮全表复核；四处改完，我只核这几处 [N02]。

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_2.md | c3e71f40486cfdadf084ea0f25dcfa88d14f2927473c91dbfffd32df26e34558
C02 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C03 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 60 | contains "0.393 [0.027, 0.761]"
C04 | sha | T5\cl_mainline_private_20261226\four_tables_28g_review_1228_07\REVIEW_28G_20261228.md | 8a9045db92122343c70c06f13348333a6a0b00de1292ba6021c38517b1df59aa
C05 | sha | T5\cl_mainline_second_use_20261226\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md | a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d
C06 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 32 | contains "g − B ≤ D ≤ g"
C07 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 182 | contains "追不回 ≤ 瞄准 + 求解缺口，瞄准 ≤ 新动作"
C08 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 189 | contains "是它的特例"
C09 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 68 | contains "0.8929839434706445"
C10 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 196 | contains "三角不等式和凸对偶"
C11 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_2.md | 361 | contains "两个模型的 S−CG 点差几乎都在低三层"
C12 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_2.md | 380 | contains "the lowest three speed strata accounted for most of the net difference"
C13 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_2.md | 100 | contains "未按窗数折算"
C14 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_2.md | 98 | contains "不可替换窗的单换增量按原定义为零"
C15 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 256 | contains "1.661 [0.175, 3.097]"
C16 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 257 | contains "3.644 [0.215, 7.201]"
C17 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 258 | contains "3.576 [1.433, 5.716]"
C18 | line | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md | 202 | contains "这句话不靠任何选择器"
N01 | nocode | 本件的性质与范围声明
N02 | nocode | 本件的判断、推断、限制与建议
N03 | nocode | 本轮在本机计算工具里的复算与造数核验结果
```
