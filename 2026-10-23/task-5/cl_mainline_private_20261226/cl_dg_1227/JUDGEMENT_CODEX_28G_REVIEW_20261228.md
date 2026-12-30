# 判 Codex 对 28G 四表的复核：数都对，两条推论要改

Tier 1 - 若错，会把菜单变长的算术写成三个模型共同的发现；都可用已印汇总重算 [N01]。
Action: none

写于 2026-12-28 17:37，主线总表（二）（Claude 对话）。只给负责人与主线总表（二），不转统筹，数不入台账。对象：Codex 复核稿 [C01]。没有开逐窗、标签或真值 [N01]。

## 一　核过的

- 他粘贴的份额、保留率、速度占比、关联系数、各臂增幅、66.3% 与 58.3%，我另写程序从两份汇总重算，全部相同 [N02]。
- 四表收口、拥挤一项放附录、两项增幅只差 0.045 毫米不能当成有别，都同意 [N02]。

## 二　保留率下降，方向由菜单变长带来

- 菜单条数 = 位数 ×（周边对象数 − 位数） [C02]。所以对象越多，菜单必然越长。抽 15 条的期望不随条数变，整份择优随条数升，两者之比自然下降 [N02]。
- 用低对象档拟合搜索曲线，只把菜单加长，不改候选好坏：NDPNet 预测的上界增幅跨 2.28 到 7.16，实测 5.85 [C03][C04]；Wayformer 预测跨 3.68 到 12.47，实测 6.28 [C05][C06]。两格都落在里面。曲线形状与档内对象数分布是我的假设，所以只当量级 [N02]。
- 三个模型同向，又是同一批窗，不能当三份独立证据 [N02]。
- **真正由数据说出来的是另一半：** 抽 15 条的份额没有随拥挤升高。NDPNet −0.22 [−1.76, 1.32] [C07]，Wayformer 0.23 [−1.42, 1.88] [C08]，AutoBot 反而降 −2.78 [−4.58, −0.98] [C09]。

## 三　“缩小六成”换一种口径只剩三成

- 逐窗取较短菜单，低档只截 AutoBot，高档只截另一格。截短只会让上界变小，所以差距增幅必然缩小，缩小量恰是两处截掉的量之和 [C10][C11]。两端方向相反是截法决定的，不是发现 [N02]。
- 两档两格都固定抽 15 条时，差距仍随拥挤扩大：NDPNet 减 AutoBot 2.56 [0.50, 4.62] [C12]，Wayformer 减 AutoBot 3.01 [0.95, 5.08] [C13]。相对整份菜单只缩小 32.7% 与 29.0% [C14][C15]。
- 逐窗等长后的增幅自己也含零 [C16][C17]，60% 是两个带噪声的差之比 [N02]。
- 所以“菜单长度对差距扩大影响很大”不稳。剩下的扩大，主要来自 AutoBot 在拥挤窗里随机一换的价值下降，−0.61 [−0.92, −0.30] [C18]。为什么下降，现有表答不了 [N02]。

## 四　我自己要改的

- 我写过“拥挤抬高上界，主要因为可试的换法更多”。对 NDPNet、Wayformer，现有数与它相容；对 AutoBot 不能写，它的上界增幅本来就没有分出 [C19]。同意 Codex 收窄 [N02]。

## 五　论文怎么写

- 正文一段加一张小图，不单列为一条贡献。主句：从 32–44 个到至少 65 个对象，整份菜单的事后上界在两个模型里升高，而固定次数的搜索在三个模型里都没有升高 [N02]。
- 第三步不写“尚未转化为决策优势”。S 减 CG(F0) 的点值是正的，带太宽，只能写“没有分出” [N02]。
- 作用：告诉读者上界升高来自更多次的事后挑选。会改什么：审计一多一条场景层面的证据。花费：不加实验。不做会丢：审稿人会问上界是不是只因为候选多 [N02]。
- 若放正文，要标明三个 WOMD 模型；另两格是否补同一张表，等写到那一节再定 [N02]。

本件的带都把两档当近似独立，不是配对带 [N02]。

SUPERSEDED-OK REVIEW_28G_20261228.md 本件所判

```claims
C01 | sha | T5\cl_mainline_private_20261226\four_tables_28g_review_1228_07\REVIEW_28G_20261228.md | 8a9045db92122343c70c06f13348333a6a0b00de1292ba6021c38517b1df59aa
C02 | line | T5\cl1329_keyan11\four_tables_28g\cells_g.py | 92 | contains "for i in ids[1:] for j in other"
C03 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 40 | contains "LENGTH ONLY right NDPNet rise predicted 2.28 observed 5.85"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 37 | contains "LENGTH ONLY left NDPNet rise predicted 7.16 observed 5.85"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 41 | contains "LENGTH ONLY right Wayformer rise predicted 3.68 observed 6.28"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 38 | contains "LENGTH ONLY left Wayformer rise predicted 12.47 observed 6.28"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 9 | contains "NDPNet rm15 -0.22 [-1.76, 1.32]"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 14 | contains "Wayformer rm15 0.23 [-1.42, 1.88]"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 4 | contains "AutoBot rm15 -2.78 [-4.58, -0.98]"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 23 | contains "IDENTITY NDPNet AutoBot loss low 1.26 + other loss high 1.02 = 2.28"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 31 | contains "IDENTITY Wayformer AutoBot loss low 1.26 + other loss high 1.24 = 2.51"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 19 | contains "NDPNet -AutoBot rm15 2.56 [0.50, 4.62]"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 27 | contains "Wayformer -AutoBot rm15 3.01 [0.95, 5.08]"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 22 | contains "SHRINK pct NDPNet per-window equal length 60.0 fixed 15 in both bands 32.7"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 30 | contains "SHRINK pct Wayformer per-window equal length 59.1 fixed 15 in both bands 29.0"
C16 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 21 | contains "NDPNet -AutoBot eq 1.52 [-1.77, 4.81]"
C17 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 29 | contains "Wayformer -AutoBot eq 1.73 [-1.69, 5.15]"
C18 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 1 | contains "AutoBot rm1 -0.61 [-0.92, -0.30]"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt | 5 | contains "AutoBot H 2.04 [-0.88, 4.96]"
N01 | nocode | 本件的性质与范围声明
N02 | nocode | 本件的判断、推断、限制与建议
```
