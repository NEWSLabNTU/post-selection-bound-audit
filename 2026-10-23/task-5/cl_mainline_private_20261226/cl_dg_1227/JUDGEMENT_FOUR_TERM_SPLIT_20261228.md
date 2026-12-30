# 对第三稿四项分解的独立判断：缺了事后那一层，补上后能读出一个数

Tier 1 - 若这里有错，丢的是论文解释框架的一次判读；都可用已存文件重算。
Action: none

写于 2026-12-28 23:12。私人件，只给负责人与主线总表（二），含 DenseTNT 数值。审阅对象 [C01]，总表用第七版定稿 [C02]。

## 一　接受

- 四项恒等式成立，四项都非负。1,200 组随机小例，0 个反例 [N01]。
- 两组反例的数全部复算一致；31.58 毫米的双侧界与三个紧性手例一致 [N01]。
- DenseTNT 的 S−CG 可换窗带、五格与四格分母的写法、近似求解时在附录保留取小形式，都同意。

## 二　要改

1. **四项里没有事后上界，串不起审计一。** 五个误差是 r(q)、r0、r1、r_A、r(S) [C03]，没有一项是看完未来再选的误差 r_H。审计一量的正是 r_H 这一层。把“选择器没掌握的机会”对应到事后空间也不对，事后与 S 的差还含未来不可知的部分：r(S)−r_H = [r(S)−r_A] + [r_A−r_H]。
2. **改成两条路线。** 修正路线 r(q) ≥ r0 ≥ r1。选择路线 r(S) ≥ r_A ≥ r_H。两条路线由 r_A ≥ r1 相连。r1 与 r_H 没有固定次序 [N01]。
3. **这样能读出单向的数，不只是解释。**
   - 菜单代价 r_A−r1 ≥ r_H−r(q)。1,200 组小例 0 个反例 [N01]。DenseTNT 原生菜单、可换窗上，右边是 97.72−66.14 = 31.58 毫米 [N02]。比值带 1.477 [1.241, 1.736] 下端大于 1 [C04]，所以这个下界的下端也大于 0。含义：在这一格，只能从原生菜单里挑，平均至少损失约 31.58 毫米，不论选择器多强。
   - r(S) 低于 r(q) 时，[r(q)−r0]+[r0−r1] ≥ r(q)−r(S)。Wayformer 全窗至少 0.983 毫米，带下端 0.391 [C05]。含义：直接修正没用好的部分与候选新增信息，合起来至少这么多；两者分不开。
   - 其余三格的事后上界远高于直接修正，菜单代价这一条得不出正的下界。
4. **借菜单不能对应“候选新增的信息”。** 第三稿自己的手例里，这一项为 0 时 S 仍胜借菜单 1.5 [C06]。借菜单回答的是本窗候选是否比别处的合用。较贴近这一项的是学生对照，且学生漏学也会造成差。
5. **世界甲的说法。** 消息里写“信息已在先验里”，但两世界的先验 p 相同，是便宜特征里有一位 X 而修正没有用 [C07]。应写“已在特征里，但修正没有用”。
6. **第一个问题的问法。** “为什么事后上界很高”只剩核心命题的一半。应写“事后上界很高，决策时能拿到多少”。

## 三　查新

- Liang 等命题 2.1、2.2 我核了正式版：平方损失下，期望内积为正则小步修正有利。它是小步的充分条件；我们的 g<0 必有害是逐窗、整步的必要条件，损失也不同。§4.5 应引它，并写清这两点差别。

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 9931fbabbc856534caa337156d52ebda16d49471eaa663842e28117581f9c35f
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C03 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 95 | contains "r_A 是 I₁ 下限于菜单的最小期望误差"
C04 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 129 | contains "1.477 倍 [1.241, 1.736]"
C05 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 162 | contains "0.983 [0.391, 1.577]"
C06 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 105 | contains "0 / 1.5"
C07 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_02\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md | 101 | contains "便宜特征中有一位 X"
N01 | nocode | 本人在 Claude Science 上跑的随机小例与手例，种子 12282309，全部反例数为 0
N02 | nocode | 97.72 与 66.14 取自总表 DenseTNT 可换窗，相减得 31.58
```
