# 判 Codex 对四张表的复核意见

Tier 1 - 若错，会把一个算术关系写成发现，或因过严的分层丢掉可用的结论；都可用已存汇总重算 [N01]。
Action: none

写于 2026-12-28 13:50，主线总表（二）（Claude 对话）。对象：Codex 的复核稿 [C01]，接我上一份 [C02]。不碰标签，不含 DenseTNT 与 MTR 的数 [N01]。

## 一　“两种效应抵消”主要要先排除菜单条数

- 三个比值我重算都相同 [C06][C04][C05]。
- 但 H/E 与 H15/H 里各有一个 H，相乘时约掉。菜单变短，H 变小，前一个比值降，后一个比值升，乘积不动。随机抽固定条数的期望，本来就不随菜单长短变（每条同分布时）[N02]。
- 现有数字正合这个读法：NDPNet 与 Wayformer 菜单条数相同，保留率是 53.0% 与 52.0%；只有平均菜单短一半的 AutoBot 是 63.0% [C06][C04][C05]。
- 粗算：按 NDPNet 抽 15 条以后每翻一倍的平均涨幅，AutoBot 菜单短约一倍，可以解释整份占比 4.3 个百分点差里的 2.2 个，约一半 [C07]。余下一半可能来自窗不同，也可能来自模型本身，现在分不开 [N02]。
- **所以表二多加一列：等量抽取。** 每个共同窗取两份菜单里较短的条数，两边各随机抽这么多条再择优。原程序的抽取函数条数可变 [C16]，不必新写方法。AutoBot 的菜单在 45 个对象以下反而更长 [C13]，所以要逐窗取较短的，不能一律按 AutoBot 的条数 [N02]。
- 读法先写下：等量抽取后占比差明显缩小，“抵消”就是菜单条数的算术，论文不当发现写；差仍在，才写模型的可选空间有集中与分散之别 [N02]。

## 二　十层复查同意，但反例的分量要说清

- 反例我重建了，三档内 +0.737、+1.610、+0.405，合并 +0.831，都相同 [C08]。它证明三档不足以排除车速，这一点成立。
- **他那张表的关联极强。** 其中，车速层与菜单档的克莱姆系数是 0.76 [C09]；v1 层 99% 的窗放在最小档，v2 层 99% 放在最大档 [C10]。这两层的切点是 0.0008 与 0.0049 米每秒以下，都是停着的车 [C15]。
- 就算只要求复现端差 0.83，最弱也要 0.25 的关联，其中 v6 层要只有 2% 的窗落在最大档，而最大档占全部窗的 32% [C14]。真实关联是多少，表一把十层也数进去就知道，不用猜。
- **十层均值本身也没有分开。** 用已印的带粗算，NDPNet 十层的 S 减 N6 同质检验是 5.5 到 8.8，九个自由度，5% 的界是 16.9 [C11][C12]。反例把这些带噪声的层均值当成了真值 [N02]。
- 所以十层照做，作用是复查，不是判死。对 AutoBot 的 S 减 CG(F0)，车速层的差别是真大，十层在那里最要紧 [N02]。
- 读法先写下：以十层为准，三档作展示。十层合并的带在零以上且三档同号，才写有优势；带含零写没有分出；两者反号，写车速构成能改变结论 [N02]。

## 三　我上一份要改的

- 合并 2.30 毫米混了不同的窗。AutoBot 最小档全在共同窗之外 [C17]。同意改成共同窗上 32–44 对至少 65 个对象，旧的 2.30 不再引用 [N02]。
- 最后一倍的上界，他的 16.4% 比我的 31.4% 紧，以他的为准 [C18]。
- 同意另列各臂自己的增量：对照在拥挤处变差，也会让差变大 [N02]。

## 四　建议

四张表同意做，表二先交。只加两处：表二加等量抽取一列；表一多数一份十层乘对象数档的窗数 [N02]。

- **作用**：前者分开菜单条数与模型本身；后者直接量出车速与拥挤绑得多紧 [N02]。
- **会改什么**：前者决定审计一写不写“集中与分散”；后者决定表三三档与十层谁说了算时有没有争议 [N02]。
- **花费**：同一个程序里各多一次汇总，不占卡，不开标签 [N02]。
- **不做会丢**：“抵消”会被审稿人一句“菜单长短不同”问倒；三档与十层若不一致，说不清原因 [N02]。

## 五　没核到的

- AutoBot 在共同窗的原生误差、真实的车速与对象数关联、三格误差的相关：都等这四张表 [N02]。
- 一半这个比例是用平均条数外推，窗也不同，只当量级看 [N02]。

SUPERSEDED-OK FIXED_SEARCH_AND_SPEED_REVIEW_20261228.md 本件所判
SUPERSEDED-OK JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.md 上一份，本件更正其合并数与翻倍上界

```claims
C01 | sha | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\FIXED_SEARCH_AND_SPEED_REVIEW_20261228.md | 094f08492b4fe7fab6296ff31d146a6c35cd4eb0f64dde4cbabaf0b91dff0284
C02 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_FIXED_SEARCH_AND_SPEED_20261228.md | 652959101ad6bcdfc96b323c747059f419391f4287f9faff86d3cd07c53f9bef
C03 | sha | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.py | eec22b380acdef46fd3a65239927693b5f5df68261dd8f04fb3846b39f480863
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 3 | contains "A menu 471.5 H15/E 0.1536 H/E 0.2440 H15/H 0.6298"
C05 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 4 | contains "W menu 922.8 H15/E 0.1645 H/E 0.3164 H15/H 0.5198"
C06 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 2 | contains "N menu 922.8 H15/E 0.1519 H/E 0.2868 H15/H 0.5298"
C07 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 5 | contains "-> 0.022 of AutoBot-NDPNet full gap 0.0428"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 13 | contains "coarse high-low [0.737 1.61  0.405] standardised 0.831"
C09 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 14 | contains "chi2 3782 on 18 df, Cramer V 0.76"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 16 | contains "[0.31 0.99 0.01"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 28 | contains "S and N6 independent Q 5.5 on 9 df"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 29 | contains "correlation 0.5 Q 8.8 on 9 df"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\offset_and_layer_check.txt | 10 | contains "(45, 434, 434)"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\least_association.txt | 2 | contains "gap 0.83: chi2"
C15 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 108 | contains "0.0004, 0.0008, 0.0049, 0.7613"
C16 | line | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | 168 | contains "def rand_m(g, m):"
C17 | line | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | 187 | contains "84.739 [78.725, 90.988]"
C18 | line | T5\cl_mainline_private_20261226\fixed_search_and_speed_1228_04\FIXED_SEARCH_AND_SPEED_REVIEW_20261228.md | 62 | contains "最后一倍相对半份至多增 16.36922%"
N01 | nocode | 本件的性质与范围声明
N02 | nocode | 本件的判断、推断、限制与建议
```
