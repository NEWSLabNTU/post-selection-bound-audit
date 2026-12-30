# 判断件：Codex 对补充 03 第十二版的审阅，与 MTR nuPlan 的关键路径

Tier 1 - 判错会让一个假下界放行，或把“赢过两样替代品”写成“替代品混着用也追不上”；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 23:18，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01]。不含 MTR 首读与 DenseTNT 的数 [N01]。

## 结论

**他挑出的错成立，第十二版不签，改成第十三版 [C02]。** 另有两处我没有照他的改法，改得更强；一处不改 [N01]。

## 逐条

| 他说的 | 我原来写的 | 核对 | 现在怎么办 | 没有选的做法 |
|---|---|---|---|---|
| 五折底权重全同就去掉底，会假放行 [C03] | 去掉 | 重算：真值 0，去掉以后下端 +0.0104 [C04]。追得平的权重有 2⁴⁷ 那么大，靠存数时的舍入 [N01] | 删掉这条规则。五折权重各解各的，本来就不会全同，删了什么也不损失 [N01] | 他给的“证明该列在别的列的锥里才删”：对，但用不上 [N01] |
| “每窗每帧十来位相同才出错”是错的必要条件 [C05] | 这样写过 | 三列、两两余弦不过 0.71，旧算法给 +0.0087，第十二版的算法给 0 [C06]。我只对两列想过 [N01] | 收回。风险看整组列；每格报四个数，不预言“碰不到” [N01] | — |
| 单列 2⁻⁶⁰⁰ 会下溢 [C07] | 没有防 | 重算：第十二版给 +1.0000 [C08] | 先按二的幂缩放 [N01] | — |
| 算出来的特征值减 1e-13，缺证明 [C09] | 这样写 | 对 [N01] | 改用乘回去验过的逆矩阵。随机 2,000 组，与第十二版差不到 1e-8 毫米 [C10] | — |
| 没出手的窗有短式子 [C11] | 用权重上限 | 从三角不等式重推，成立；2,000 组里求解值减它不过 0.0002 毫米 [C12] | 第二步那两列用它 [N01] | — |
| 取小没过，不能说“至少一样没有分开” [C13] | 这样写 | 重算：+0.03、+0.01、−0.01 [C14] | 改下端，见下 [N01] | 他的改法：只改那句话，下端照旧逐抽取小 [N01] |
| 取小为正，两样混着用仍可能追平 [C15] | 没有写 | 重算：取小 0.133，“再推一步”加 0.4 份“借来的”逐窗相同 [C16] | 加第三步，见下 [N01] | 他的意见：写清边界就够 [N01] |
| 瞄准没有修成可行，宽度没带权重 [C17] | 这样写 | 重算：投影 1.0e-11，真值 0 [C18] | 瞄准带余量，宽度带帧权重 [N01] | 他的修复方向也对；余量更省一步，两边都盖得住 [N01] |
| 整批的结论不能指到某一截；“误报”改称“判正” [C19] | 混用 | 对 [N01] | 照改 [N01] | — |

## 两处改得更强

**一，取小的下端。** 两笔各用自己 97.5% 的下端，都大于零才算过；下端就取小的那个 [N01]。真值里只要有一笔不大于零，判过的机会不超过那一笔单独判过的机会，所以错判率没有变大 [N01]。逐抽取小永远不会比它高 [N01]。查出率几乎一样（信息 0.2 时 80 对 79），好处是“没过”那句话从此成立 [N02]。

**二，第三步：把借来的菜单也给对手。** 他自己的六类例子说明，取小挡不住“两样混着用” [C16]。审稿人很容易想到这一问 [N01]。做法是在同一个对手手里添一列，不添科学问题：还是“本窗的替换，顶替得了吗” [N01]。
- 剩下不高于取小的两笔，每一抽都是。所以它过了取小也过，不另占一次判正的机会 [N01]。
- 代价是查得少：有信息的 200 批，剩下判正 150 批，取小 179 批；没有信息的 300 批，两样都是 0 [N02]。信息小的时候退到取小 [N01]。
- 它同样说不了“先验之外的信息” [C20]。

## 一处不改

他说右端若是数值上界，大于零只表明没找到反例 [C19]。右端那 61 套权重的误差是逐套直接算的，不是上界；61 条下端里最低的大于零，61 条就都大于零 [N01]。那句话本来就写明“整族没有证到”，照留 [N01]。

## MTR nuPlan 的关键路径

- **两件不读标签的小事，从 12 月 26 日晚等到现在。** 08 的报告请统筹定：08 剩下的无标签核对现在做不做 [C21]；07 的两张卡对照，要用一次 GPU0 [C22]。我在统筹目录里按“两张卡对照”“两卡对照”查过，没有找到答复 [N03]。
- **07 那一件最值。** 做完，留出的证书账就能两张卡一起算。08 用两张卡，12 小时 47 分 [C23]；07 一张共用卡，23.2 小时 [C24]。留出证书账的上限是 135.2 小时 [C25]，按这个比例折成约 74 小时，省两天半 [N02]。最晚起跑日从 1 月 4 日往后挪到 1 月 7 日 [N02]。
- **显存够。** 两张卡各要 8,192 MiB [C26]，今晚各空约 19 GB [C27]。
- **共卡能早开始，不等于一样快。** 同一件活，独占 10.4 小时，共用 23.2 小时 [C28][C24]。所以“显存够就上”对短活、辅助活很好；对这条线，两张卡都要算上 [N01]。

## 我的错

上表除了第五、第七行，都是我的错，另外还有：
1. 第十二版第三节 p_G 那一句，出处标错了行；内容没错，第十三版换成第五版设计的原句 [N01]。
2. 给统筹的便条把 DenseTNT 的 0.1 米子集写成“再加一个模型” [C29]。它只能比低幅度，不能复核 3 米时的反转。以 Codex 的说法为准 [C30]。

## 没有核到的

- 四格真实列的最小特征值、最大权重 [N03]。
- 他的 2,000 抽全尺寸计时（六线程 12 秒、48 秒） [N03]。
- 118 两张卡上现在是谁的任务，07 的对照要多久 [N03]。

封存判断补一份，摘要前缀 611d2df00fdf，路径不外传 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r12_THREE_TABLES.md 作出处用 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 49357343353dbd1f3386df5bc966b142fc15d54b4b26eb7c21c0880446ddb06c
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md | e734485c4a8aeb5d330f6b0061edf3a13081b2cb0a0b09ec84fd713674b06b7c
C03 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 23 | contains "2,000"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 3 | contains "twelfth edition drops it (equal fold weights) and certifies +0.01041"
C05 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 33 | contains "是错误的必要条件"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 4 | contains "no pair closer than cosine 0.71: eleventh edition +0.00866, twelfth 0.00000"
C07 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 29 | contains "单列全等于 2⁻⁶⁰⁰"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 6 | contains "one column of size 2^-600: twelfth edition +1.00000"
C09 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 60 | contains "直接对计算特征值扣 10⁻¹³"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 8 | contains "away from the twelfth edition by at most 8.6e-09 mm"
C11 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 138 | contains "A₀−a(U+F(w))"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 9 | contains "solver minus the short bound between 1.6e-09 and 2.0e-04 mm"
C13 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 122 | contains "第 153 行必须改"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 11 | contains "lower ends 0.03 and 0.01, the smaller of these 0.01"
C15 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 110 | contains "取小为正且先验可以逐窗复现"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 22 | contains "smaller of the two losses +0.1334; against one opponent that holds both +0.0000"
C17 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 124 | contains "未完全修复的投影"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 34 | contains "projection 1.0e-11, charge that covers it 1.1e-10"
C19 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 123 | contains "右端若用了数值上界"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt | 25 | contains "against one opponent that holds both +0.1251"
C21 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 103 | contains "现在就做，还是等 06、07 的四次读取批了以后再做"
C22 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 104 | contains "07 的两张卡对照还没做"
C23 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 22 | contains "12 小时 47 分"
C24 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | 4 | contains "measured certificate 07 (shared card): 23.22 h"
C25 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | 9 | contains "certificate 60.6 to 135.2 h"
C26 | line | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 45 | contains "两张卡各要 8,192 MiB"
C27 | line | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | 11 | contains "19005、18976 MiB"
C28 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | 3 | contains "measured certificate 06 (card alone): 10.41 h"
C29 | line | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md | 28 | contains "再加一个模型"
C30 | line | T5\cl_mainline_private_20261226\joint_certificate_1227_01\CERTIFICATE_AND_MENU_20261227.md | 150 | contains "米只支持低幅度比较"
N01 | nocode | 本件的定级、收件与我的科学判断
N02 | nocode | 造数出自 Claude Science 运行 run_mvz32d2m93xp10tg9twxnf34cm（七个世界，每批 600 抽）；排期是按报告里的实测笔算：135.2 × 12.78 ÷ 23.22 = 74.4 小时，222.6 小时减去差额 60.8 小时，得 161.8 小时，约 6.7 天，从 1 月 14 日零点倒推
N03 | nocode | 没有核到或没有找到的事，写明了找过哪里
```
