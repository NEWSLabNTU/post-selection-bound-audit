# 给统筹：MTR nuPlan 有两件不读标签的小事，建议今晚就排

Tier 1 - 两件都不读标签、能重做；晚做的代价是留出账本晚两天半 [N01]。
Action: none
写于 2026-12-27 23:18，主线总表（二）（Claude 对话）。收件：统筹，由负责人转 [N01]。**这是建议，不是派发；负责人点了头才排** [N01]。不含任何首读的数 [N01]。

两件都是 08 的报告在 12 月 26 日晚请你定的 [C01][C02]。我在你的目录里按“两张卡对照”“两卡对照”查过，没有找到答复；已经排了就不用理本件 [N03]。

| 做什么 | 作用 | 会改什么 | 花费 | 不做会丢什么 |
|---|---|---|---|---|
| **07 的两张卡对照**：用 07 的检查点，在固定样本上证明 118 两张卡逐位相同。做法照 08 那一次：正式、证书两种装批各 18,832 个动作 [C03] | 留出证书账要分到两张卡，三颗各要有这一项；06、08 已有，07 没有 [C04] | 证书账的上限从 135.2 小时 [C05] 折到约 74 小时 [N02] | 用一次 GPU0。证书账每张卡要 8,192 MiB [C06]，今晚两张卡各空约 19 GB [C07]。对照本身要多久没有查到 [N03] | 约两天半的卡时；最晚起跑日 1 月 4 日，做了可以挪到 1 月 7 日 [N02] |
| **08 剩下的无标签核对**：账本索引、输入核对、槽位与重跑、完全并列的动作、周围车的槽位次序 [C08] | 08 评开发集之前必须有；开发集评分又挡着留出 [N01] | 三颗能一起往下走，不等 08 [N01] | 118 上跑，程序是现成的，换 08 的摘要 [C08] | 06、07 批下来以后，还得回头等 08 [N01] |

**提醒三件：**

1. “显存够就共卡”能早开始，但会慢。同一件证书账，独占 10.4 小时，共用 23.2 小时 [C09][C10]。排留出时照共用的上限算 [N01]。
2. 08 的两份账约 92 GB，241 的 `/home` 装进去会跌破原岗的停手线，放哪里要先定 [C11]。请和上面两件一起定 [N01]。
3. **更正我 12 月 27 日的便条。** 第二行说 DenseTNT 的 0.1 米子集能“再加一个模型” [C12]，说大了。它只能比低幅度，不能复核 3 米时的反转 [N01]。次序不变 [N01]。

卡和字节的两项清点，照负责人已批的范围收口就行；没有新的科学问题，不需要为它再加核对 [N01]。

```claims
C01 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 103 | contains "现在就做，还是等 06、07 的四次读取批了以后再做"
C02 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 104 | contains "07 的两张卡对照还没做"
C03 | line | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 26 | contains "正式、证书各 18,832 个动作，逐字节相同"
C04 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 176 | contains "还没有"
C05 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | 9 | contains "certificate 60.6 to 135.2 h"
C06 | line | T5\cl1332_mtr_nuplan_118\exec\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md | 45 | contains "两张卡各要 8,192 MiB"
C07 | line | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | 11 | contains "19005、18976 MiB"
C08 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 95 | contains "程序是现成的，要换成 08 的摘要"
C09 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | 3 | contains "measured certificate 06 (card alone): 10.41 h"
C10 | line | T5\cl1332_mtr_nuplan_118\exec\heldout_prep\TIMELINE_01.txt | 4 | contains "measured certificate 07 (shared card): 23.22 h"
C11 | line | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md | 99 | contains "拷进去就会跌破这条线，要先定放哪里"
C12 | line | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md | 28 | contains "再加一个模型"
N01 | nocode | 本件的定级、收件、建议与更正
N02 | nocode | 笔算：08 两张卡 12 小时 47 分，07 一张共用卡 23.22 小时，比例 0.55；135.2 小时折成 74.4 小时，省 60.8 小时。1 月 4 日出自按 222.6 小时从 1 月 14 日零点倒推
N03 | nocode | 没有查到的事，写明了找过哪里
```
