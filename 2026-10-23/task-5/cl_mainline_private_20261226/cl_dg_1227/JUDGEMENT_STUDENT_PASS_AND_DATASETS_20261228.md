# 判断件：学生的正控过了，下一问是数据集

Tier 1 - 把正控通过读成“学生在真实数据上学得到先验”，丁行会被写重；恢复途径：第二次读取之前都能改读法 [N01].
Action: none
写于 2026-12-28 11:54，主线总表（二）（Claude 对话）。对象：Codex 的复核 [C01]、科研（11）的交付 [C02]、负责人提出的数据集一问 [N01]。不含真值，不含 DenseTNT 与 MTR 的数 [N01]。

## 结论

1. **正控过线，可以收，范围限合成。** 执行方恢复 0.9973 [C03]；我另写的程序、另抽的样本，两批是 99.68% 到 99.70% [C04]。
2. **但这份样本只有三列在变。** 学生有 90 列输入，其中 27 个 F0 分量恒定，S 的 60 维先验每窗同一份 [C05][C06]。真实格的 F0 主视图是 29 列 [C07]，列列都会变 [N01]。
3. 把各列都放开，速度照 WOMD 十层切点造：**判线那一格仍过，96%** [C08]；两个难例明显掉下来。所以登记不用改，改的是怎么读 [N01]。
4. **数据集这一问，现有的表只能答一半：** 两个数据集的速度构成几乎一样；“激烈不激烈”从来没有量过 [N01]。该量的那张表 12 月 24 日就写好了，现在还是待核证 [C09]。

## 一　按真实宽度重算

造的数，4,000 个窗，每样两批，不加噪声 [N01]。学生照登记：1,200 个纯余弦特征，留一折挑参数 [N01]。

| 造的世界 | 只有三列在变 | 各列都在变 |
|---|---|---|
| 二值开关，步长一样（判线） | 99.7% [C04] | 96.1% 到 96.4% [C08] |
| 连续开关 | 78.1% 到 80.6% [C10] | 57.9% 到 59.0% [C11] |
| 二值开关，步长变、方向不翻 | 99.4% [C12] | 77.0% 到 77.6% [C13] |
| 车速过每秒半米才动 | — | 78.0% 到 78.7% [C14] |
| S 沿自己的先验走，先验够大才走 | — | 61.0% 到 64.0% [C15] |

- 最后一行最像 S 的打分方式，而且里头没有半点本窗信息，学生仍漏掉近四成 [N01]。**所以真实数据上丁行为正，不能说成“先验之外”；** 这一点与 Codex 同意见 [N01]。
- **“模仿得多像”这个数会骗人。** 同一行里，平方误差比猜零降了 90.4% 到 91.9% [C15]，好处却只恢复六成。r9 要求先报模仿 [C16]；报的时候要与丁行并排，不能单独当成绩 [N01]。
- 试过两种不看真值的改法：加原始输入，把 60 维先验压成 4 个主成分。最后一行加原始输入到 68% 和 70%，压主成分反而到 52% 和 54%；连续开关都不动 [N01]。所以不建议为此改学生 [N01]。
- 限度：各列怎么变也是我造的，相关结构不是真的。它说明正控样本偏容易，不说明真实格会漏多少 [N01]。

## 二　更正我上一份

上一份判断件 19dfd9ce 的表里，“步长随别的先验变”那一列用的是有正有负的倍率，9,738 个开窗里 4,915 个方向反了。Codex 查出来的，对 [C17]。那一列的 45% 与 28% 不能当“只变长度”读，以本件第一节的表为准 [N01]。那张表用的学生还拼了原始输入，与现在登记的纯余弦不是同一个 [N01]。

Codex 的推导我重推过，对：B 是目标长度之和，三角不等式给 U/B ≤ 0.1 + 0.9 V/B；V 为零时，动作差平均偏离不过一成 [C18][N01]。它管的是这个配对世界，不往真实格上搬 [N01]。

## 三　数据集：现有的表能说什么

**1. 速度构成解释不了两个数据集的差别。** 低于每秒半米、半米到五米、五米以上三档，WOMD 是 33.5%、24.6%、41.9%，nuPlan 留出是 34.0%、24.7%、41.3% [C19][C20]。

**2. 数据集也不能单独解释模型之间的差别。** AutoBot 与 NDPNet 用的是同一批 5,858 个窗，速度逐窗相同 [C21]。数据不变，差别就得有模型的份。这一条 12 月 23 日台账已写过，今天的表没有推翻它 [N01]。

**3. 数据集真正影响大的地方，是停着的车。** WOMD 最低三层就是几乎不动的窗，第三个切点最大是每秒 0.0261 米 [C22]。

| 格 | 比较 | 最低三层 | 其余七层 | 停着的窗占总差 |
|---|---|---|---|---|
| AutoBot | S 减主对照 | +8.293 | +0.010 | 99.7% [C23] |
| NDPNet | S 减主对照 | +1.102 | +0.013 | 96.6% [C24] |
| AutoBot | S 减 N6 | −1.038 | +2.072 | −23.8% [C25] |
| NDPNet | S 减 N6 | +1.097 | +0.300 | 55.5% [C26] |

- 单位毫米，每窗均值；都是点值，没有配对带，分组是读后定的 [N01]。前两行的数 Codex 12 月 26 日已算过 [C27]；这里的新意是把它放到“数据集”这一问上 [N01]。
- 读法：两格里停着的窗占四分之一多，S 对主对照的领先几乎都出在那里。换一个停车少的数据集，这句领先就可能没了；对 N6 的领先不是这样 [N01]。
- 所以论文里“S 胜过整段修正”必须带上停着与行驶的分段。第九版的底已经给两组各一份权重 [C28]，正好回答这一点，不用加新项 [N01]。

**4. “激烈”没量过。** 速度快不等于激烈。要看的是急刹、急转、贴得近，现有三种分档都不是 [N01]。

## 四　我建议做的两件

**甲　把范围表做出来，现在就做。** 底稿是 12 月 24 日那份说明 [C29]，负责人当天同意过 [C30]。我只提两处小改：先做 WOMD 与 nuPlan 开发集，留出集按它自己的规矩另说；各量分“全部窗”和“可替换窗”两列报，并加一格“速度低于每秒 0.05 米” [N01]。
- 作用：给论文“评测窗有多激烈”一句真数，正面回答施教授和审稿人 [N01]。
- 会改什么：急刹、急转的窗够多，就按它分档看 S 与 N6；太少，就在适用范围里写明，不再从分档里找规律 [N01]。
- 花费：只读历史帧，CPU，不占卡、不读真值；用时没有实测 [N01]。
- 不做会丢：这一问只能回答“我们觉得”，而速度构成那张表已经说明速度回答不了 [N01]。

**乙　第二次读取之前，先看学生在真实数据上像不像 S。** 只用已存的 S 动作与决策时特征，不读真值；先不放 60 维先验，因为重算它要用标签 [N01]。逐格、分停着与行驶报 [N01]。
- 作用：把“造的数”换成真的分布，正是负责人问的那一点 [N01]。
- 会改什么：学得很差的格，丁、乙、戊、辛先定为附录描述；不改九成线，不改学生 [N01]。
- 花费：CPU；要由各格保管岗读逐窗私存，所以要负责人点头；用时没有实测 [N01]。
- 不做会丢：第二次读完真值才发现学生没学到，那几行白读，也没有第三次 [N01]。
- 次序：甲先。乙等各格身份核齐，与原域验收搭同一次，不另开一趟 [N01]。

补充 03 不再加项，这一点同意 Codex。甲是旧单，乙是第九版已有那句话提前看，两件都不改已签的文字 [C16][N01]。

SUPERSEDED-OK speed_mix_check.py 现行件 [N01]

```claims
C01 | sha | T5\cl_mainline_private_20261226\student_bar_review_1228_01\STUDENT_BAR_REVIEW_20261228_r2.md | b2b4b0ec85105bb6555849950f7dd6afef3ae5f4e24ef4b01cfd0745382b336a
C02 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C03 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | 22 | contains "0.9973045760103076"
C04 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 38 | contains "three_live binary batches=2 recovery_min=99.68 recovery_max=99.70"
C05 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 12 | contains "其余 27 个 F0 分量恒定"
C06 | line | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 12 | contains "S 的 60 维先验固定为同一动作模板"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 29 | contains "**F0-29** on eligible windows"
C08 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 41 | contains "all_live binary batches=2 recovery_min=96.12 recovery_max=96.35"
C09 | line | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 81 | contains "动态范围表与尺子表"
C10 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 39 | contains "recovery_min=78.05 recovery_max=80.63"
C11 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 42 | contains "recovery_min=57.94 recovery_max=59.01"
C12 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 40 | contains "recovery_min=99.41 recovery_max=99.45"
C13 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 43 | contains "recovery_min=76.99 recovery_max=77.64"
C14 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 44 | contains "recovery_min=77.95 recovery_max=78.73"
C15 | line | T5\cl_mainline_private_20261226\cl_dg_1227\real_width_check.txt | 45 | contains "recovery_min=60.98 recovery_max=63.96 imitation_min=90.36 imitation_max=91.85"
C16 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 61 | contains "先报它模仿得多像"
C17 | line | T5\cl_mainline_private_20261226\student_bar_review_1228_01\STUDENT_BAR_REVIEW_20261228_r2.md | 22 | contains "4,915 个倍率为负"
C18 | line | T5\cl_mainline_private_20261226\student_bar_review_1228_01\STUDENT_BAR_REVIEW_20261228_r2.md | 12 | contains "九成能约束学到的开关效应"
C19 | line | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 5 | contains "WOMD   33.5% 24.6% 41.9%"
C20 | line | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 6 | contains "nuPlan 34.0% 24.7% 41.3%"
C21 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 29 | contains "5,858 窗全相同"
C22 | line | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | 115 | contains "0.0005, 0.0008, 0.0261, 1.1325"
C23 | line | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 3 | contains "low3=8.293 other7=0.010 all=2.309 low3_share_of_total=0.997 low3_window_share=0.278"
C24 | line | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 1 | contains "low3=1.102 other7=0.013 all=0.291 low3_share_of_total=0.966 low3_window_share=0.255"
C25 | line | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 4 | contains "low3=-1.038 other7=2.072 all=1.209 low3_share_of_total=-0.238"
C26 | line | T5\cl_mainline_private_20261226\cl_dg_1227\speed_mix_check.txt | 2 | contains "low3=1.097 other7=0.300 all=0.503 low3_share_of_total=0.555"
C27 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420
C28 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | 47 | contains "每一路两份权重"
C29 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C30 | sha | T5\cl_mainline_owner_20261224\OWNER_AGREE_MEMO_AND_RANGE_TABLE_20261224.txt | a186aaef64cf5140215f315fff04621a46d5408cd2a3aedc9e2cb5ed40c10d02
N01 | nocode | 本件的判断、建议、手推与读法；造数由本轮程序产生，改法两行见 real_width_check.txt 第 23 到 36 行
```
