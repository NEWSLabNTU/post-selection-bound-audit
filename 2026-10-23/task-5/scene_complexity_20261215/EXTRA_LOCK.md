# 场景复杂度 | 事后探索的追加口径
Tier 1 - Evidence can be reproduced from existing scores. No registration or release changes.
Action: none
Kind: supplement

原快照保持不变。八项已复现，第一批结果已产生，已经看过等窗的低减高和斜率，已知原表 08 异向及 WOMD 条件均值。以下在新增诊断之前定下，只用于事后探索。沿用 research-core、research-analysis 与审查工具 v6 [C01][C02][C03][C04][C05][C91][C92]。

## 异质性与尾部

30 米原三档。全体与可换入子集均以等窗为主，按每种子及逐窗等权合并报告。原高减低另列。每侧去掉 floor(n/20) 个极值后等权平均，另取样本中位数，均在各档内部计算。前 20 名取 08 的简单档 L>0 窗，按支持该档负总和的贡献由大到小，即 E 升序，同值按原序。以原序定位，WOMD 为从 0 开始的 compact_ordinal，开发为 9008 已排序逐窗行从 0 开始。逐项给 E 及其除以带符号总和的比例，另给合计、绝对质量和去掉这批后的值。正负抵消可使净占比超过百分之百。开发另用原档内权重对照。两集合均保留原表，不以删窗替代主值 [C04][C05][N01]。

08 与另两颗均值的同窗差记作 Z。按高档 Z 除以高档窗数、低档负 Z 除以低档窗数，对异向的正贡献排序，去掉前 20 个后各种子共用剩余行重建分母。另独立检查删去前述简单档 20 个、各臂两端截尾、同窗 Z 中位与分位及非零方向。若删少量窗即消除异向则称方向对少量窗敏感。若截尾仍异向且中位同向才支持中心整体偏移，否则区分更广的尾部影响与无法判定。删除为定向压力测试，不作总体估计 [C01][N01]。

## 机会与车速

保持原半径和速度界点，速度不足每秒半米、半米至不足五米、至少五米。按主快照同索引规则另报 L>0 三档、简单减复杂的百分之九十五带，及开发整日对照。给全体及有机会的九格 n 和均值，少于 30 仅给覆盖。留出不参与 [C01][C04][C05][N01]。

按速度格写 E 均值为各格 q × p × m 之和。q 为速度组成，p 为格内机会率，m 为有机会条件均值。以低档为起点，改成高档三个因子的六种顺序取平均分配高减低，报告毫米项和剩余，不把抵消后的接近零差值用作解释百分比。格内机会样本不足 30 则不外推，另报仅按机会的对称两因素分解。三项是描述性分解，不识别因果。WOMD 速度从原 CL1231 已有逐场景历史特征取 v0，摘要绑定于原脚本 [C05][N01]。

## 方向

命题按十二月十四日的用户转述。以原快照同一判据分别评价全体及有机会两套。全体是总判断，有机会用于说明构成。结论用最新三选一“数据支持教授的假设”“数据反对”“三颗种子无法分辨”，保持原有支持、反向排除与其余的划分。仅生成 Markdown 和配图，前述诊断与主分析一道标明事后探索 [C01][N01]。

```claims
C01 | sha | T5\scene_complexity_20261215\METHODS_LOCK_r4.md | 9c13678cbbb162ec7d849bd5e67dcb92c05fb24def41f0cad924e781d61ffa6a
C02 | sha | T5\scene_complexity_20261215\REPLAY.json | f1c71b2882cf298a4e92bb7b58a42785c79a5adc15e7069d2f2130cd4c6a2c88
C03 | sha | T5\scene_complexity_20261215\RESULTS.json | 41a954890c37a92316c7c0358a1956a697412b721a4c130bbfbf4f1712c7aa4f
C04 | sha | T5\cl1218_autobot_dev_scene_groups\dev_groups.py | a230ca8f110837de19d22977dbd669c639bda0a749ce12e72e64df4638b5ed01
C05 | sha | T5\cl1231_womd_groups\w2_groups.sh | 898c54f1f63f99998ccc542c296ef9b84b2a9261c22e6ba3d34cccba7f89e52c
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Additional user questions and prospective descriptive definitions only
```
