# 对《ICML 审计与 §4.5 查新》第 2 稿的独立判断

Tier 1 - 若这里有错，丢的是论文定位与对照表的一次判读；都可用已存文件重算。
Action: none

写于 2026-12-28 22:54。私人件，只给负责人与主线总表（二），含 DenseTNT 数值。审阅对象 [C01]，总表用第七版定稿 [C02]。

## 一　接受

- 评估方法论文的定位、三项审计的分工、不称新数学、不为保住“首次”加实验。
- 以校正 q 为起点的推论：V_A − E D(q) ≤ E max⟨b_q, d−q⟩。3,000 组随机小例，0 个反例 [N01]。

## 二　要改

1. **AutoBot 对最好一条的全窗区间抄错。** 审计稿写 0.689 [−1.566, 3.477] [C03]；总表是 0.689 [−1.566, 2.943]，3.477 是可换窗 0.811 那一行的上端 [C04]。读法不变，仍跨 0。
2. **DenseTNT 不该写“不作判断”。** 随稿消息的结论表末列写“不作判断”，审计稿写无同口径同时带、保留 K6 例外 [C05]。但 S−N6 全窗整条带在 0 以下 [C05]，N6 是十条之一，“S 胜过全部十条”已经不成立。应写“未胜过”，论文写 1/5，不写 1/4。K6 例外只限制“没学到”的原因，不影响这句观察。
3. **S−CG 的配对带其实已有。** 总表 §2.4 的 DenseTNT 格是 −80.09 [−96.32, −65.31] [C06]，各折选的都是 CG [C07]，重抽时选法固定 [C08]，所以这条带就是可换窗上 S−CG 的配对带。同一张总表 §1 那一格写着“未交带” [C09]，应补上并注明来处。
4. **min{d_K(v), ⟨z,v⟩+ε} 不必框起来。** ⟨z,v⟩ ≤ d_K(v)，ε=0 时最小值总是后者。直接写 R ≤ ⟨z,v⟩+ε，再说 d_K(v) 的用处是不看真值就能算 [N03]。

## 三　要补

1. **一句回答题目的命题。** 令 I 含全部候选输出。任何按 I 选菜单的策略，本身就是一个由 I 决定的输出位移，所以 sup_π E D(d_π) ≤ sup_c E D(c(I))，右边遍历一切按 I 决定的输出修正，最优者是逐帧条件几何中位数。3,000 组随机小例，0 个反例 [N01]。
   - 作用：说明“换对象更好”只能来自两件事，所比的修正不够好，或修正没用上候选输出里的信息。
   - 会改什么：Wayformer 的正差不得写成“输入信息不可替代”；同时回答“是不是只有你们的选择器弱”。
   - 花费：正文两三句，附录一行证明。不做会丢：审稿人自己提出这一点时，题目没有原则性的答案。
2. **DenseTNT 是否越过校准菜单上界，可能不必等第二次读真值。** 每窗 |H_C − (H−B)| ≤ ρ，ρ 是校准平移在前 30 帧的平均长度 [C10]。所以 E[CG 相对校准] − E[H_C] ≥ E[CG 相对原生] − E[H] − E[ρ] = 97.72 − 66.14 − E[ρ]。E[ρ] < 31.58 毫米时点值成立 [N02]；要带，就用同一张抽号表算逐窗的 CG − H − ρ。
   - 作用：成立时，这份校准菜单里任何挑法都追不上直接修正，不靠我们的选择器。
   - 会改什么：总表中 DenseTNT 的 CG 对 H_C 由待定变为可写。不成立时仍待定，不能反推。
   - 花费：ρ 只用已冻结校准与预测输出，不读新的标签；要读受限账本，需负责人点头。不做会丢：这句最强的话要一直等第二次读真值。
   - 我没有打开受限文件夹，E[ρ] 的值未查到。
3. **摘要缺了审计一和 DenseTNT 的结果。** CG 相对原生的平均改善是原生事后上界的 1.477 倍 [1.241, 1.736] [C11]，它不依赖选择器强弱，比毫米级的 S−CG 更有力。建议进摘要，写明“原生菜单、本格可换窗”。
4. **查新补一篇。** Liang 等，The Forecast After the Forecast，ICLR 2026，arXiv 2601.20280。同一冻结时间序列预测器上比较输入端微调与输出端修正，另有带预算的输入掩码。我读到第 5 节：掩码只与随机选择比，没有与输出修正比，也没有事后上界。它不推翻我们的窄主张，但应与 DeFeeNet 并列。

## 四　没核到的

- Zenodo 23137015 原页和 FutureLift 正文两次都因抓取服务限流没读到。前者只核到索引摘要，没有提到输出修正；全文仍待查，它仍是最该先看的一篇。

```claims
C01 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\ICML_AUDIT_AND_NOVELTY_S45_r2.md | f3bc7cc123084832dfc678bb786f4cb484c2aaf55b3af7c05b8144cd863a0931
C02 | sha | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2
C03 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\ICML_AUDIT_AND_NOVELTY_S45_r2.md | 46 | contains "+0.689 [−1.566, 3.477]"
C04 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 174 | contains "0.689 [−1.566, 2.943]"
C05 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_01\ICML_AUDIT_AND_NOVELTY_S45_r2.md | 48 | contains "−3.739 [−5.182, −2.301]"
C06 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 204 | contains "−80.09 [−96.32, −65.31]"
C07 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 205 | contains "都是 CG"
C08 | line | T5\cl1329_keyan11\deep_1225\sec4\deliv\DELIV_SEC4_20261226_r4.md | 94 | contains "带是同一张重抽表上的配对带，选法固定"
C09 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 123 | contains "−80.09（未交带）"
C10 | line | T5\cl_mainline_operations_20261222\CALIBRATION_COSINE_REVIEW_20261222_r2.md | 36 | contains "误差至多变动 ρ，取最小值后仍成立"
C11 | line | T5\cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md | 129 | contains "1.477 倍 [1.241, 1.736]"
N01 | nocode | 本人在 Claude Science 上跑的随机小例，种子 122822，3,000 组，两条不等式与 ρ 不等式的反例数都是 0
N02 | nocode | 97.72 减 66.14 等于 31.58，两个数取自总表 DenseTNT 可换窗
N03 | nocode | 纯数学关系，由帧平均单位方向场的内积不超过长度得到
```
