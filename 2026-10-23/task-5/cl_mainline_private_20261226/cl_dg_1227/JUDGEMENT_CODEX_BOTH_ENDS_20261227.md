# 判断件：Codex 对补充 03 第九版与 MTR 的审阅

Tier 1 - 判错会把“S 的门开得多”写成“换对象才有的好处”；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 20:34，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01]。**含 MTR 的数，只给负责人与 Codex 主线总表；不进台账和日志，不外发** [N01]。不含 DenseTNT 的数 [N01]。

## 结论

**他的反例成立，第九版那个判法撤掉；他的 953 窗引出一个更大的漏洞，第十版一并补上。** [N01]

- 反例：公式挑中的权重，和真正最难赢的权重，不是同一套 [C02]。我用真求解器、真场景抽号重跑：点值 +0.0125，公式找到 +0.0125，实际最低 −0.0129 [N02]。
- 漏洞：对手能改权重，不能开门。直接修正没出手的窗上，它怎么配都是零 [N01]。造数里 S 没有任何本窗信息、门开得多，第九版也会写成“追不上” [N02]。
- 补法：给对手再加不带门的整段修正 C(F0)。造数里两种世界就分开了 [N02]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 收回旧混合权重的负号 [C03] | 与我上轮的 60 万次一致 [C04] | 收 [N01] | — |
| 近似公式与重抽分位数不是一把尺子，会漏掉最难赢的对手 [C02] | 成立，见上 [N02]。是我的错 [N01] | 照他的两头夹改 [C05]。左端是凸问题，有下界作证；右端是真实存在的一套权重。两边各自证明自己，不再靠“找得全不全” [N01] | 他的省钱做法：删掉整族那一句 [C06]。不删：左端就是追不回自己的重抽下端，全尺寸量过，花得起 [N02] |
| 两头夹的计算量没有估 [C07] | 量了：全尺寸一格一个核，两档对手各 18 与 25 分钟，抽次可以并行 [N02]。也量了它有多严：两端平均差 0.1 到 0.3 毫米，最多约半毫米 [N02] | 夹在中间时写“试过的 61 套都没追上，整族没有证到” [N01] | 照他记“未定”、什么也不写：右端是真算出来的，能说到哪就说到哪 [N01] |
| 平滑方向会让链断一点点 [C08] | 成立，手例复现 [N02] | 改用可行方向，附求解缺口 [N01] | 留着 0.002 毫米的容差：那样写不成严格的一条链 [N01] |
| 新动作是不看目标时最紧的上限 [C09] | 成立，两行就能证 [N01]。目标往 v 上靠，追不回 ÷ 新动作从 0.01、0.48、0.92 走到 1.00 [N02] | 写进理论那一段 [N01] | 照他来信写成“给整个领域提供了一种可复用的审计方法”：先查新再说 [N04] |
| 四个残差那一例：瞄准为正，右侧斜率为负 [C11] | 成立 [N01] | 瞄准不当方向检验用，第十版没有这种用法 [N01] | — |
| 07 至少 953 窗，S 出手而两路直接修正都没出手 [C12] | 减法对；全部直接修正列在这些窗上为零，也对 [C13][N01] | 比他走得远：不止分账，把门交给对手 [N01] | 照他把新动作拆成门外、门内两截 [C14]：分完账，对手在门外还是动不了，“追不上”照样会写错 [N01] |
| 来信说这一条“此前双方都没有注意到” [N04] | N6 那一路的门外、门内，总表第三节已经记过 [C15]；CG 与 N6 都不出手的下界是新的 [N01] | 写论文时两处并着引 [N01] | — |
| 1.66 倍不能拿来支持“胜过十种固定修正” [C16] | 成立，十种那句是 1.43 [N02] | 倍数写明是哪条带的，下表补齐 [N01] | — |
| 判正的行都列倍数，不拿 1.6 当线 [C17] | 同意 [N01] | 第十版删掉“小于 1.6 才写” [N01] | — |

## 门这件事，手里的实测能说到哪

可替换窗，单位毫米 [C15][N01]：

| 格 | S 减 N6 | 其中：N6 没出手、S 出手的窗 | 都出手的窗 | N6 出手、S 没出手的窗 |
|---|---|---|---|---|
| NDPNet | 0.908 | +0.729 | 约 −0.008 | +0.187 |
| AutoBot | 1.424 | +3.085 | 约 −1.741 | +0.080 |
| Wayformer（拿增量非零当出手） | 2.607 | +0.297 | 约 +1.854 | +0.457 |

- NDPNet：S 胜 N6 的八成来自 N6 没出手的窗，其余是 N6 单独出手时赔掉的；都出手的窗上打平。AutoBot：N6 没出手的窗上赚 3.085，都出手的窗上点值反而输。Wayformer 反过来，大头在都出手的窗 [C15][N01]。
- **是不是把门全开就行？现有的点值说不是。** 不带门的整段修正每个窗都动，点值仍低于 S：NDPNet 0.73 对 1.30，Wayformer 4.20 对 6.21，AutoBot 16.22 对 25.38，都是相对原生、可替换窗 [C15]。MTR 全部窗相对校准，0.604 对 0.905，差 0.301，带 [−0.005, 0.616]，同时带 [−0.077, 0.679] [C18]。Wayformer 那格，十种固定修正的同时带下端都在零以上，里面就有它 [C15]。
- 这几个数用的是它训练时的权重。看着答案重调以后还差不差，第十版的对手二来答 [N01]。
- **作用：** 答“是不是你们的门开得多”。**会改什么：** 对手二追得上的格，好处改口成“多出手”。**花费：** 不多读真值；C(F0) 的位移表一本来就要。**不做会丢什么：** 对手一追不上的格，写进论文的那句可能是错的 [N01]。

## 放宽倍数，按带分开

| 句子 | 带 | 倍数，向下取 [N02] |
|---|---|---|
| Wayformer，S 胜 CG，可替换窗 | 单条 | 1.66 [C15] |
| Wayformer，S 胜十种固定修正，可替换窗 | 同时带投影 | 1.43 [C15] |
| Wayformer，S 胜 N6，可替换窗 | 单条 | 2.34 [C15] |
| NDPNet，S 胜 N6，可替换窗 | 单条 | 1.22 [C15] |
| MTR，S 胜 N6，全部窗 | 单条 / 同时带 | 1.61 / 1.31 [C18] |
| MTR，S 胜借菜单，全部窗 | 单条 | 1.59 [C19] |
| MTR，S 胜 M1，全部窗 | 单条 / 同时带 | 1.29 / 1.05 [C18] |

造数里带偏窄的倍数在 1.1 到 1.6 之间 [N02]。“胜过十种”落在这个范围里头，“胜过 CG”在它外面。真实格是多少没有量 [N01]。

## 我的错

1. 第九版拿近似公式找对手，却报重抽分位数 [N01]。
2. 从第一版起，对手就不能开门；我没有看出来 [N01]。
3. 平谷底那两个造数世界，我的快速求解器重调时会停在“误差为零”的角上，最多差 0.57 毫米 [N02]。点值重核无误，重调那一步的数全部重算 [N02]。随件程序的求解器没有这个毛病，抽查的差距不超过 0.0007 毫米 [N02]。这次是左端高过右端，自己露的馅 [N02]。

## 没核的

- 真实格一个机制数都没有，要等第二次读真值 [N01]。
- 对手二管“门全开”。中间的门槛没有逐个试；N6 自己的门打开会怎样，也没有管 [N01]。
- 他引的 Duchi 等人第 12 页：我读到的是网页工具转述，说下端一般不是凸问题、作者改用一步估计，与他讲的一致；定理原文没逐条读 [N03]。
- 他的程序没有逐份重跑，核的是推导、输出和我自己另走的一路 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r9_THREE_TABLES.md 本件判的就是它，已由第十版接替 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | e107c34faab1a41f6b411d26093857cedcd0923b0c71c7fb78916f5ccadcc213
C02 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\family_check.txt | 16 | contains "0.03380747 -0.012504312"
C03 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 12 | contains "我收回拿旧混合权重的负号说明稳定翻号"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.txt | 8 | contains "400,000 draws +0.001085"
C05 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 52 | contains "\inf_w a_j(w)"
C06 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 48 | contains "不增加求解预算"
C07 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 54 | contains "计算量需要另估"
C08 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 73 | contains "0.000707"
C09 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 62 | contains "M 是最紧的一致上界"
C11 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\family_check.txt | 25 | contains "0.0625 -0.125 -0.125"
C12 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\records\support.txt | 3 | contains "20261007 3247 2901 1025 923 953"
C13 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 37 | contains "没出手就是零"
C14 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 81 | contains "若第一个数大"
C15 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C16 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 90 | contains "十臂最小差的同时投影"
C17 | line | T5\cl_mainline_private_20261226\debt_r9_review_1227_01\REVIEW_CHAIN_AND_FLOOR_20261227.md | 95 | contains "建议对所有判正行统一列示原带与临界倍数"
C18 | sha | T5\cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json | 946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8
C19 | line | T5\cl_mainline_private_20261226\debt_r8_review_1227_01\records\mtr.txt | 66 | contains "all donor 0.5902591092087048"
N01 | nocode | 我的判断、推导、处理与定级
N02 | nocode | Claude Science 运行，都是造数或对现成数的算术，不是新读数：run_w135c2gkvnfrr24d64050z2mwk 与 run_f0cajm4nnb2c02gc4zxhpv91ab（反例用真求解器重跑）、run_jcktd6tmsbps6prs8czh8syb6f 与 run_nr0fcm3gn8pp182j8me0ebtd04（门的世界，720 批）、run_794dmwr66r9ts6s8afcy402jw0（直接修正每窗都动的世界）、run_2778v1e6w6vsb87bqdmwv3xcse、run_ttp2cg4mp55q6yzhk57vnbx43s、run_4z5xm88frev5qcf7pz28kygjmc（求解器停住的原因与差距）、run_zp0cb67napkabzxjbsw5enecyf 与 run_bg0grx5qntq46e45wxnn4atzx5（平谷底重算）、run_qsksj5pxgay7r18fhe3y3672nx（随件程序全程）；放宽倍数由表列点值与下端相除
N03 | nocode | arXiv 1610.03425，读到的是网页工具转述，不是逐条读定理
N04 | nocode | 负责人转来的来信正文，不在他的审阅稿里，所以没有绑行
```
