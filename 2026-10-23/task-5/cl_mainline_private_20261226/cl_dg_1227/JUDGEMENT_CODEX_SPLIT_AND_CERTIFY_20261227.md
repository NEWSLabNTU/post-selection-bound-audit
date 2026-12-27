# 判断件：Codex 对补充 03 第十一版的审阅，与 241 身份核对

Tier 1 - 判错会把借来的菜单帮的倒忙写成本窗菜单的功劳，或让一个假下界放行；恢复途径：补充 03 放行前都能改 [N01]。
Action: none
写于 2026-12-27 22:25，主线总表（二）（Claude 对话）。对象：他的审阅稿 [C01] 与统筹 21:56 的核收 [C02]。不含 MTR 与 DenseTNT 的数 [N01]。

## 结论

**他说的我逐条核过，成立。第十一版不签，改成第十二版：框架不动，换下界的算法，收回一句话，加一笔取小。** [N01]

## 三个问题

**一，极大的正负权重，真实格里会不会遇到？** 大概不会，但没有量过 [N03]。
- 没出手的窗上，两列一个只有横向、一个只有纵向，天生垂直，不会近重复 [N01]。
- 出过手的窗上，要两路修正在每个窗每一帧都有十二位以上相同，旧算法才开始出错；差得最坏的目标，十二位时多给 0.000008 毫米，十五位 0.05 毫米 [C03][C04]。
- 七个造数世界解了 168 万道小题，最小特征值 8.4e-7，大约三位相同 [N02]。
- 真有可能的一种：五折的底权重全同，“底”就是前三列的组合，列线性相关。按权重认出来，去掉 [N01]。

**二，有没有既严格又算得动的下界？** 有 [N01]。
- 不要求内积正好是零：在原始列上量出来，乘上最好那套修正的权重上限，整笔扣掉。证不出的块按 0 记，抽次照留 [N01]。
- Codex 的例子：第十一版给 +0.0103，新办法给 0 [C05]。随机 2,000 组，扣掉的最多 6e-8 毫米，全都证得出 [C06]。
- 全尺寸：一抽求解 0.54 秒，下界 0.06 秒，2,000 抽一格一个核 20 分钟 [C07]。

**三，两笔取小，能说到哪一步？** 到“比三样指定的替代品都多降至少 z 毫米”为止：不动、再推一步直接修正、换用供窗的菜单 [N01]。
- 它是上限：再添一样不用本窗菜单的替代品，只会变小 [N01]。
- 它不是“先验之外”的证明。造一个世界，菜单露出来的就是两个先验特征的乘积，100 批里 51 批照样判正 [N02]。Codex 自己的八类例子换到全部窗，取小 0.25，S 却整个是一个先验标记 [C08]。
- 值得加：没有本窗信息的 300 批，没出手那一截误报 0 批；己行同一截误报 11 批。有信息的 200 批，查出 178 批，己行 188 批 [N02]。

## 逐条

| Codex 说的 | 核对 | 我的处理 | 否掉的另一种做法 |
|---|---|---|---|
| 己行两截的账对，“其中 x 毫米要靠本窗的菜单”写过了头 [C09] | 八类例子重算相同：本窗的降 0，借来的降 −0.125，己行 +0.125 [C10] | 收回。两份并排报 [N01] | 留着加限定词：句子本身说的就是别的事 [N01] |
| 取小 [C11] | 恒等式对 [N01] | 收进正文，四格都报；全部窗也报一个 [N01] | 照他“点值解读就够”：论文要写“至少”，得有下端 [N01] |
| 下界没有在原始列上核，会假放行 [C12] | 对，是我的错 [N01] | 换算法 [N01] | 他的有理数逐块修正：只在小例上做过，2,000 抽没有验 [N01]。限权重：换了科学问题 [N01] |
| 证不出就让该块取 0，抽次留着 [C13] | 对 [N01] | 照收 [N01] | — |
| 0.01 毫米的宽度在近似解上不算证明 [C14] | 重算相同：旧宽度 0，两个方向差 0.0222 [C15] | 用他的式子，我手推过一遍；2,000 对方向无一超出 [C16] | — |
| 性质 25 在他的机器上缺口 0.71 [C17] | 重复列惹的 [N01] | 先去掉逐位相同的列；调换次序结果不变 [C18] | — |
| 三个窗的门标记例子 [C19] | 重算相同 [C20] | 照收，另加一种错法 [N01] | — |
| 5/48 与 11/300 分母不同 [C21] | 对 [N01] | 分开写 [N01] | — |
| “出过手的窗”那句写成“至少一路已出手” [C22] | 对 [N01] | 照改 [N01] | — |

## 241 身份核对

- 核收本身可以收：九个源文件都在、摘要都对；没有一格能整体判“原样” [C02][C23]。
- **缺口多半是范围定出来的，不是找不到。** 派发写明，凡含逐窗数的文件，连算摘要都不许 [C24]。我的便条要的是账本、特征、折、供窗的摘要 [C25]。所以这一趟答不了那一问 [N01]。
- 真正的把关在读取那一步：重算出的旧臂，逐窗对首读私表，不等就停 [C26]。事先核摘要，只为早几天知道哪格会停 [N01]。下一步怎么走，写在给统筹的便条里 [N01]。

## 没有核到的

- 四格真实列的最小特征值、最大权重 [N03]。
- 七个世界之外的造数没有用新下界重跑 [N03]。
- 四格账本、特征、折、供窗表今天的摘要 [N03]。

封存判断补一份，摘要前缀 8a0ecb113ebb，路径不外传 [N01]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r11_THREE_TABLES.md 作出处用 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主体仍是现行版 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | e1e93f3a77ab7f20f9b9859a987a39d39e428509a57ed7d6cad0801eee90057b
C02 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | 5 | contains "九个固定源码在站且摘要与各自基准相符"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 12 | contains "12 digits: eleventh edition"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 14 | contains "15 digits: eleventh edition"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 3 | contains "2 windows: eleventh edition +0.01031, here 0.00000"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 17 | contains "largest charge 6.2e-08 mm"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 38 | contains "one draw: solving"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 20 | contains "smaller of the two over all windows 0.250"
C09 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 28 | contains "必须靠本窗菜单"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 19 | contains "there the own swap improves by 0.000 and the borrowed one by -0.125"
C11 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 46 | contains "O_Z-\max(P_Z,O_Z^{借})"
C12 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 70 | contains "浮点 QR 算出的正交基上的残差"
C13 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 74 | contains "若某块不能证明，保留该抽"
C14 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 82 | contains "不能在近似解上当证明"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 22 | contains "eleventh edition 0.0000; here 0.0319"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 23 | contains "2,000 pairs of directions: 0 outside the width"
C17 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 76 | contains "与 0.71"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 26 | contains "columns swapped 1.414213"
C19 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 93 | contains "三个窗，依次为双关"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.txt | 25 | contains "right split 0.333 and 0.667"
C21 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 94 | contains "即筛后 5/48"
C22 | line | T5\cl_mainline_private_20261226\debt_r11_review_1227_01\REVIEW_SPLIT_AND_CERTIFY_20261227.md | 20 | contains "在至少一路直接修正已出手的窗上"
C23 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | 37 | contains "四格均不足以判定实际特征矩阵"
C24 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_FIRST_ID_241_20261227.md | 14 | contains "连为取表头和摘要也不行"
C25 | line | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md | 22 | contains "路径、大小、摘要"
C26 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 88 | contains "与首读私表逐窗相等"
N01 | nocode | 本件的定级、收件与我的科学判断
N02 | nocode | Claude Science 运行，都是造数，不是实测：run_z7y0wsn3nccadmmp4kxq6e4rcn（七个世界，每批 600 抽）、run_71mp4777xata7ywagh3k8h442k（按甲过的批计数）、run_5szp48cenqxbgy9n26ypb3b70e（随件程序）
N03 | nocode | 没有核到的事
```
