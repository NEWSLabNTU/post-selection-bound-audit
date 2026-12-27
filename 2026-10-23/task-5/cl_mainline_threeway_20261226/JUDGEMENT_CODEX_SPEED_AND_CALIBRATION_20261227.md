# 独立判断｜Codex 的速度与校准复核：同意定稿，“两处正差”分量不同，另缺一行读法

Tier 1 - 这是科学意见；判断错了，总表 4.4 与第五版的读法会偏；恢复途径：改字 [N01]。
Action: none
写于 2026-12-27 01:55，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 主线总表与统筹 [N01]。所判的是 Codex 的复核稿 [C01]。本件不含 DenseTNT 的数 [N01]。

## 一　结论

1. **第五版与改错页 01 定稿，我和它一致** [C02][N02]。另缺一行读法，写成改错页 02，不加拟合、不加读取 [N01][N02]。
2. **“N6、M1 在低速几乎没动”，我收回** [C03][N02]。能说的是逐窗误差几乎没变，见第二节 [N02]。
3. **它说的两处正差，分量不一样。** NDPNet 低三层站得住；AutoBot 高三层还只是线索 [N02]。
4. **它给负责人的话里少了一半：** 同一份记录里，AutoBot 全体上 S 反而落后 3.276 毫米 [C04]。
5. **时序那一条，它停得对，是我引错了件。** 原始记录是好的，见第五节 [N02]。

## 二　误差没变，不等于没有移动：对。但也不是正负相抵

- 逻辑它对：平均误差不变，推不出轨迹没动 [C03][N02]。逐窗位移没有存，我不再写“没动” [N05]。
- 不过“正负收益相抵”在这里可以排除 [N02]。每个场景一个窗，由所存的带反推，逐窗误差变化的标准差，AutoBot 三层 N6 是 0.17、0.18、0.31 毫米，M1 差不多；带门整段修正是 33、33、39 毫米 [N03]。要是有大赚大赔互相抵掉，带不会这么窄 [N02]。
- 剩下的可能是：动得很小，或者动的方向几乎不改误差。这一项分不开，也不影响论文 [N02]。

## 三　两处正差，分量不一样

它让每个速度层看完结果各挑一条最好的便宜修正（校准、两种整段修正、N6、M1），再拿 S 去比 [C05]。二十层我重算，全部相同 [N03]。

| 每窗，毫米 | 低三层 | 中四层 | 高三层 | 全体 |
|---|---|---|---|---|
| AutoBot | −1.113 | −8.893 | +1.696 | −3.276 [C04][C06][C07][N03] |
| NDPNet | +1.022 | −0.175 | −0.165 | +0.134 [C08][N03] |

- 它的正文列了三格，中段和全体留在记录里没有说 [C09][C04][C06][N02]。
- **NDPNet 低三层，站得住。** 三层里最好的便宜修正和校准最多差 0.24 毫米，而 S 对校准、对带门整段修正，三层的原带都在零以上 [C10][C11][C12]。
- **AutoBot 高三层，是线索。** v7 领先 0.420，v8 领先 1.699，没有配对带；v9 的对手就是带门整段修正，原带是 [−3.084, 8.851]，含零 [C13][C14][C15]。
- 两处是六段里挑出来为正的两段 [N03]。
- 把原生也放进可选，NDPNet 全体从 +0.134 变成 −0.051，低三层不变 [C08][N03]。校准在它的高速段本来就有害 [N02]。

**所以我的读法：** 查候选的净好处，现在有带撑住的一处是 NDPNet 低速 [N02]。MTR 事先页已经写好同一问的读法，“最低三层里 S 相对校准的带在零以上”，第三格正好来检验它，不用再加 [C16][N02]。

**它没有说破、对论文更要紧的一点：** 总表里“S 胜过十条修正”，比的都是一条修正用到底 [C17]。对手一旦能按速度换着用，AutoBot 上 S 就不领先了 [C04][N02]。Wayformer 是十条全胜的那一格，却没有分速度层的表 [C18][C19]。第五版的“底”就是这种对手的干净版本，可读法表里没有它和单用 S 的直接比较，所以补改错页 02 [N02]。

## 四　分母那一条：算得对，不必写成翻转

- 8.293 对 7.458，换成可替换窗是 9.014 对 9.601，我重算相同 [C20][N03]。
- 两段的差比误差小得多：高三层那个数的 95% 粗带是 1.2 到 13.7 [N03]。用哪个分母，都分不出低速和高速谁大 [N02]。论文两边都不排大小，写明分母就行 [N02]。

## 五　时序：我引错了件，结论不变

- 我上一件和给统筹的便条，引的是统筹一份没过门的草稿，回执是 REFUSE [C21]。它停在那里是对的 [N02]。
- 原始记录是服务器输出那一行：06 开标签是 12 月 26 日 20:32:27 [C22]。统筹已经独立用这一行核过，不拿草稿作依据，并收下了分界 [C23]。
- 分界在那之前写下，由 Codex 补页的摘要和我同日绑定它的判断件两头扣住 [C24][C25]。披露照便条的写法 [N02]。

## 六　总表 4.4 建议的文字

以它的两段为底，我改三处：加上 N6 与 M1；写明哪几条带在零以上；加最后一段 [C26][N02]。

> 在 AutoBot 的最低三个历史速度层内，CG 与 S 相对校准每窗分别变差 9.407 与 1.113 毫米，N6 与 M1 的平均误差只变差 0.075 与 0.072 毫米。S 对 CG 领先 8.293 毫米，来自少亏。NDPNet 的最低三层内，S 相对校准每窗改善 1.112 毫米，三层的原带都在零以上；相对原生改善 2.237 毫米。CG、N6 与 M1 在这三层的平均误差变化都不到 0.02 毫米 [N03]。
>
> AutoBot 其余七层的 S−CG 合计接近零，是中间四层每窗 −6.133 毫米与最高三层 +7.458 毫米抵出来的。NDPNet 相应为 +0.040 与 −0.014 毫米。分段在看过结果以后提出，只作描述 [N03]。
>
> 若允许看完结果，再给每个速度层各挑一条最好的便宜修正，AutoBot 全体上 S 落后 3.276 毫米，NDPNet 领先 0.134 毫米。总表里 S 胜过的，是一条修正用到底；对按速度换用的修正，还要等机制读取来答 [N03]。

- **作用：** 第三项审计，把少亏、多赚、以及对手能不能按速度换用，三件事分开 [N02]。
- **会改什么：** 不把“胜过十条固定修正”说成“胜过便宜修正” [N02]。
- **花费：** 都是已有的数。**不做会丢什么：** 审稿人自己按速度一分，就能指出来 [N02]。

## 七　没有核的

- MTR 的主表和保留项名单，我还没有见到 [N05]。
- Wayformer 分速度层是什么样子，没有数 [C19][N05]。
- 第三、四节的粗带由各层所存的带合成，不是重抽出来的 [N03]。

SUPERSEDED-OK MTR_WOMD_FALLBACK_POSTJOINT_20261226.md 本件引它的回执，说明我上一件引错了 [N01]
SUPERSEDED-OK CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226.txt 同上 [N01]
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md 仍有效，与改错页 02 并用 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 556a8e61d11cfe8d42e18d443f229c082593e9ebec75a37bab10e1c1dea65b4e
C02 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 7 | contains "五种组合到此收口"
C03 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 30 | contains "小净差还可能来自正负相抵"
C04 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 60 | contains "resid=-3.275744250"
C05 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 38 | contains "允许看完结果再从保留 C、无门 C(F0)、CG、N6、M1 中选"
C06 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 51 | contains "resid=-8.893010646"
C07 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 54 | contains "resid=+1.695576812"
C08 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 123 | contains "resid=+0.133553348 residP=-0.051447819"
C09 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 43 | contains "AutoBot v7–v9"
C10 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 640 | contains "A95=0.47232988399158754,1.457563893561624 S-CG"
C11 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 641 | contains "A95=0.08470930182473235,1.154049348386623"
C12 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 642 | contains "A95=0.04543429499026944,2.918039189067123 S-CG"
C13 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 30 | contains "S-best +0.420079"
C14 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | 33 | contains "S-best +1.698668"
C15 | line | T5\cl1329_keyan11\b2_1226\look_item4b_02_done.txt | 659 | contains "A95=-3.0839411703931146,8.850174724147433"
C16 | line | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 32 | contains "最低三层里 S 相对校准的带在零以上"
C17 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 116 | contains "它不能约束逐窗动态选择"
C18 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 114 | contains "1.773 [0.540, 3.006]"
C19 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 49 | contains "没出表"
C20 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 36 | contains "+9.014 和 +9.601 mm"
C21 | line | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WOMD_FALLBACK_POSTJOINT_20261226.txt | 29 | contains "RESULT: REFUSE"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12741_10.4.42.241\stdout.txt | 10 | contains "label opened 2026-12-26T20:32:27+0800"
C23 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_SPEED_SEGMENTS_20261227.md | 13 | contains "不拿该草稿作放行依据"
C24 | sha | T5\cl_mainline_private_20261226\ROUTE_AND_SPEED_20261226.md | 9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c
C25 | line | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md | 100 | contains "9017e11b90a6eeb7fb8d5ef0b1e404c081a43455b53376532bd8d2c5d219e47c"
C26 | line | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 13 | contains "来自少亏"
N01 | nocode | 本件的定级、收件、与同批件的关系
N02 | nocode | 我的科学判断、自认的错与建议
N03 | nocode | 本轮 Claude Science 的复算：run_k7292bg1pg9k58et0ne6r9mpk8、run_vjejzf3pfgqqrek2pnt8z3z31t、run_mx99exq7brpagvnr3vjmy8k1ys；粗带与粗算假定各层的带近似正态、层间窗不重叠
N05 | nocode | 没有核到的事
```
