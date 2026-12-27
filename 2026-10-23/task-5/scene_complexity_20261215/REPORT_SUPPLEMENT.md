# 现有数据无力分辨简单与复杂场景之间是否发生优势反转
<!--
Kind: supplement
-->

**AutoBot 场景复杂度 · 事后探索性分析，非登记读数**　本文修订 [原报告](REPORT.md) 的结论，原件保留历史判定和全部数值。未读取新的逐窗数据或真值，留出集分组维持未执行 [C01][C02]。

## 一　把反转与两端各自的方向分开

E = S − N6，单位为毫米。E 为正表示一次前向修正误差更低，为负表示单次换对象误差更低。按你在 12 月 14 日对施吉昇教授组会提问的转述，方向假设要求简单档 E > 0 且复杂档 E < 0。核心对比 D = 简单档 E − 复杂档 E。D > 0 是这种反转的必要条件，两端同号也可能满足它 [C01][C06]。

**是否反转？无分辨力。** 30 米原分档下，全体与有机会子集的三种子合并 D 区间，在已报告的各权重和重抽方法下均跨零。这个范围不包含改半径或单种子结果 [C01][C04][C05]。
等窗下，开发集与 WOMD 的最小可检差分别约为 5.80、6.09 mm，远大于相应的全体 E（−1.98、−1.21 mm）[C04] <sup title="[C101][C102][C103][C104]">C101–C104</sup>。

- **简单场景修正占优，未获支持。** 下表三个全体估计中，仅开发集等窗这一格的简单档区间排除零，方向偏向换对象 [C04]。整日重抽和机会子集也出现负区间，它们复用了开发数据，不能另算独立重复 [C01][C04][C05]。
- **复杂场景换对象占优，方向相符。** 下表复杂档的三个点值均为负，WOMD 区间排除零。单端方向不能确立反转 [C01][C04]。

原规则将任一端出现反向区间作为总体反对的充分条件 [C06][C07]。这对特定权重下的联合命题有逻辑依据，但把一个事后选定权重下的单端结果推广到了跨权重、跨数据集的反转问题。它没有充分考虑 D 的分辨力、种子分歧和多次比较。因此保留原规则产生的记录，撤回笼统的“数据反对”，也不能写成“选择收益不依赖复杂度” [C01][C04]。

## 二　开发集两种权重并列

两行具有同等解释地位。30 米内锚点有效非自车车辆数为 0–4 辆时记为简单，至少 10 辆时记为复杂。表中为三种子等权均值与名义 95% 区间，单位 mm [N01][C01][C03][C04]。

| 数据集与权重 | 简单档 E | 复杂档 E | D，简单减复杂 |
| --- | ---: | ---: | ---: |
| 开发集 · 登记层级权重 | −2.78 [−8.16, +3.74] | −3.24 [−8.50, +1.42] | +0.46 [−6.28, +8.25]  <sup title="[C105][C106][C107][C108][C109][C110][C111][C112][C113]">C105–C113</sup>|
| 开发集 · 等窗权重 | −2.34 [−4.59, −0.12] | −3.11 [−6.47, +0.30] | +0.77 [−3.31, +4.81]  <sup title="[C114][C115][C116][C117][C118][C119][C120][C121][C122]">C114–C122</sup>|
| WOMD · 等场景权重 | −2.98 [−6.21, +0.28] | −3.11 [−5.86, −0.37] | +0.13 [−4.02, +4.52]  <sup title="[C123][C124][C125][C126][C127][C128][C129][C130][C131]">C123–C131</sup>|

登记层级权重沿用论文的聚合顺序，各档内先对录制段内的窗等权，再对车辆日内的段等权，最后对车辆日等权，区间在城市内抽日、日内抽段。等窗权重让每个窗口贡献相同，表中按窗重抽。等窗作为原报告主口径的选择发生在**已知旧汇总之后**、新计算之前。登记的是聚合方式，复杂度分组仍属事后探索。两行区间的差别同时涉及估计权重与重抽单位 [C01][C06]。

## 三　把训练种子的波动单独列出

原区间固定 06、07、08 三颗模型，反映评估样本变化，未包含重新训练的变异。下表改用原报告的 **H = 复杂减简单 = −D**，便于直接核对种子方向。固定这批评估样本，把三颗 H 暂作独立、近似正态的训练重复，计算均值 ± t 临界值 × 样本标准差 / √3 [C03][C04]。
双侧 95% 粗略区间取自由度 2，临界值 4.303 [N01][C10] <sup title="[C132]">C132</sup>。

| 数据集与权重 | 06 | 07 | 08 | H 均值 | 种子 t 区间，mm |
| --- | ---: | ---: | ---: | ---: | ---: |
| 开发集 · 登记层级权重 | −2.832 | −4.047 | +5.491 | −0.463 | [−13.36, +12.43]  <sup title="[C133][C134][C135][C136][C137][C138]">C133–C138</sup>|
| 开发集 · 等窗权重 | −2.738 | −3.918 | +4.353 | −0.768 | [−11.88, +10.35]  <sup title="[C139][C140][C141][C142][C143][C144]">C139–C144</sup>|
| WOMD · 等场景权重 | −4.928 | −5.447 | +9.971 | −0.135 | [−21.89, +21.62]  <sup title="[C145][C146][C147][C148][C149][C150]">C145–C150</sup>|

**08 在两个数据集都与 06、07 反号。** 06 和 07 的 H 为负，表示车多时换对象相对更有利，08 则相反。三颗均值掩盖了这种分歧。上述区间只粗略反映训练种子间变化，三颗不足以验证分布假设，也没有与样本重抽合成联合区间 [C03][C04][C10]。

## 四　哪些比较有机会出现排除零的区间？

**原报告表中有 41 个不同的三种子合并密度比较，计入曲线的 14 个逐点区间，共 55 个。** 以数据集、样本范围、权重、半径、切点和估计量区分。相同目标换重抽方法、换置信水平、交换减法方向或重复展示不另计。这是可见区间的清点，各项共享数据，不能当成独立检验 [C01][C04][C05]。

| 合并比较 | 计数依据 | 项数 |
| --- | --- | ---: |
| 原三档各自对零 | 开发两种权重与 WOMD 各 3 档 | 9 |
| 两端差，含替代切点和半径 | 30 米两集各 4 套，开发三分位与原档重合，去重后 7 套。15 和 50 米各 4 套。另加开发原层级 1 项 | 16 |
| L > 0 子集 | 两集各 3 档和 1 个两端差 | 8 |
| 连续斜率 | 两集各 3 个半径 | 6 |
| 驼峰对比 | 两集各 1 项，中间档减两端均值 | 2 |
| 分箱曲线 | 两集各 7 个点，替代切点表未单列其逐档区间 | 14 |

若把原表另列的单种子区间也计入，每颗有全体与机会子集各 8 项、斜率 6 项，三颗再加 66 项，共 **121 项**。这是原表和图的范围。若连 JSON 中未单列的替代分档区间一并清点，合并口径另加 39 项、去掉与曲线 0–2 辆重叠的 2 项，得到 **92 个合并目标**。其中 88 个另有三颗逐种子区间，共 356 个目标。九格车速表、截尾、删窗等纯描述量、全体主效应及本补充新算的种子 t 区间均不计入 [C01][C04][C05]。

所有排除零的单格结果均未经多重比较校正。以下两项尤其需要保留探索性标注 [C01][C04]。

- **探索性 · WOMD 15 米。** 固定原切点的 H 为 −9.73 [−19.09, −1.28] mm，改按同半径三分位后为 +0.51 [−4.09, +4.94] mm，点值换号 [C04] <sup title="[C151][C152][C153][C154][C155][C156]">C151–C156</sup>。
- **探索性 · WOMD 驼峰。** 30 米中间档减两端均值为 +5.53 [+1.45, +9.69] mm，开发集为 +2.30 [−1.11, +5.74] mm，这个局部起伏不足以判断优势反转 [C04] <sup title="[C157][C158][C159][C160][C161][C162]">C157–C162</sup>。

## 五　建议表述

**给施教授的三句话**

按周围车辆数分组后，现有数据还分辨不出两种方法的优势会不会随场景由简单变复杂而反转。  
在开发集、等窗权重下，简单场景反而是换对象的平均误差更低，按论文登记的层级权重计算则分不出高下。  
WOMD 复杂场景的结果与换对象占优的方向相符，但两端差异未能分辨，三颗种子的方向也不一致。

**论文修订句**

In this post hoc analysis, the simple-to-complex contrast was too imprecise to establish whether the relative advantage of object selection over one-pass correction reversed with vehicle density. In the development set, with equal weight per window, selection had lower mean error in low-density scenes, although the interval under the registered hierarchical weighting included zero. In high-density WOMD scenes, the nominal interval favored selection, but the direction of the density contrast varied across training seeds.

---

**文档检查说明**　首稿的四处退件分别是 N02、N03 的 nonvalue 声明因缺少适用的 Kind 标头而未被识别，以及第 18、19 行的分档和曲线说明缺 C 类依据标签，r3 的一处退件是第 28 行“恰为零”的“零”未标明为定义中的数值 [C08][C09][N02]。

<!--
Tier 1 - Exploratory interpretation recoverable from archived summaries.
Action: none
research-core and research-analysis, v6 [C91][C92].
SUPERSEDED-OK REPORT.md 用户要求保留原报告，本文补充其解释，历史交付的数字和判定按原件引用 [C01][C02]。
SUPERSEDED-OK CLAIMS_METHODS_LOCK.txt 首次退件证据 [C08]。
SUPERSEDED-OK CLAIMS_METHODS_LOCK_r3.txt 第二次退件证据 [C09]。
-->

```claims
C01 | sha | T5\scene_complexity_20261215\REPORT.md | 9bd4d4e5e6f7f11c0e300fbe41d9926bd1ac4789741b2489513172bbcf0d5a50
C02 | sha | T5\scene_complexity_20261215\CLAIMS_REPORT.txt | 59cec46ad6b48878cb3ad95c47f1734a2a307ffa9197ecd652c11dbbc7babcf3
C03 | sha | T5\scene_complexity_20261215\REPLAY.json | f1c71b2882cf298a4e92bb7b58a42785c79a5adc15e7069d2f2130cd4c6a2c88
C04 | sha | T5\scene_complexity_20261215\RESULTS.json | 41a954890c37a92316c7c0358a1956a697412b721a4c130bbfbf4f1712c7aa4f
C05 | sha | T5\scene_complexity_20261215\EXTRA.json | 8418532a68b63d5bc70f4ed1fe2a39d531b5b29943dec9be3bb2f5736b91b535
C06 | sha | T5\scene_complexity_20261215\METHODS_LOCK_r4.md | 9c13678cbbb162ec7d849bd5e67dcb92c05fb24def41f0cad924e781d61ffa6a
C07 | sha | T5\scene_complexity_20261215\EXTRA_LOCK.md | 6aa2aa6cf202e5a034bd688bad389545ccfc8474763ee987fa86b2c6a2dd5211
C08 | sha | T5\scene_complexity_20261215\CLAIMS_METHODS_LOCK.txt | f955ff8308a74194c5cc473961ca07769be9b5054969dc6ecabf08625b9a5f34
C09 | sha | T5\scene_complexity_20261215\CLAIMS_METHODS_LOCK_r3.txt | 4f98c0214d1fc300267d17eb8cc2b1f09456c33fe8df75b59b54ba22c45cf4c0
C10 | sha | T5\scene_complexity_20261215\drafts\supplement_derived.txt | ca144e42f33e1a39662431ed62852246fb5f76609166f481c58b65afe764f744
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N02 | nonvalue | 零 | Quoted literal in the historical checker refusal concerning exact ties
N01 | nonvalue | 95% | Nominal two-sided interval level in the report and the illustrative t calculation
C101 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 32 | ^devmde ([-0-9.]+)$ | 5.80 | point | pooled
C102 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 62 | ^WOMDmde ([-0-9.]+)$ | 6.09 | point | pooled
C103 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 33 | ^devmain ([-0-9.]+)$ | −1.98 | point | pooled
C104 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 63 | ^WOMDmain ([-0-9.]+)$ | −1.21 | point | pooled
C105 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 2 | ^devhx00 ([-0-9.]+)$ | −2.78 | point | pooled
C106 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 3 | ^devhx01 ([-0-9.]+)$ | −8.16 | point | pooled
C107 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 4 | ^devhx02 ([-0-9.]+)$ | +3.74 | point | pooled
C108 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 5 | ^devhx10 ([-0-9.]+)$ | −3.24 | point | pooled
C109 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 6 | ^devhx11 ([-0-9.]+)$ | −8.50 | point | pooled
C110 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 7 | ^devhx12 ([-0-9.]+)$ | +1.42 | point | pooled
C111 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 8 | ^devhx20 ([-0-9.]+)$ | +0.46 | point | pooled
C112 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 9 | ^devhx21 ([-0-9.]+)$ | −6.28 | point | pooled
C113 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 10 | ^devhx22 ([-0-9.]+)$ | +8.25 | point | pooled
C114 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 17 | ^devx00 ([-0-9.]+)$ | −2.34 | point | pooled
C115 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 18 | ^devx01 ([-0-9.]+)$ | −4.59 | point | pooled
C116 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 19 | ^devx02 ([-0-9.]+)$ | −0.12 | point | pooled
C117 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 20 | ^devx10 ([-0-9.]+)$ | −3.11 | point | pooled
C118 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 21 | ^devx11 ([-0-9.]+)$ | −6.47 | point | pooled
C119 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 22 | ^devx12 ([-0-9.]+)$ | +0.30 | point | pooled
C120 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 23 | ^devx20 ([-0-9.]+)$ | +0.77 | point | pooled
C121 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 24 | ^devx21 ([-0-9.]+)$ | −3.31 | point | pooled
C122 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 25 | ^devx22 ([-0-9.]+)$ | +4.81 | point | pooled
C123 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 47 | ^WOMDx00 ([-0-9.]+)$ | −2.98 | point | pooled
C124 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 48 | ^WOMDx01 ([-0-9.]+)$ | −6.21 | point | pooled
C125 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 49 | ^WOMDx02 ([-0-9.]+)$ | +0.28 | point | pooled
C126 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 50 | ^WOMDx10 ([-0-9.]+)$ | −3.11 | point | pooled
C127 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 51 | ^WOMDx11 ([-0-9.]+)$ | −5.86 | point | pooled
C128 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 52 | ^WOMDx12 ([-0-9.]+)$ | −0.37 | point | pooled
C129 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 53 | ^WOMDx20 ([-0-9.]+)$ | +0.13 | point | pooled
C130 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 54 | ^WOMDx21 ([-0-9.]+)$ | −4.02 | point | pooled
C131 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 55 | ^WOMDx22 ([-0-9.]+)$ | +4.52 | point | pooled
C132 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 1 | ^t ([-0-9.]+)$ | 4.303 | point | single
C133 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 11 | ^devht0 ([-0-9.]+)$ | −2.832 | point | per-system
C134 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 12 | ^devht1 ([-0-9.]+)$ | −4.047 | point | per-system
C135 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 13 | ^devht2 ([-0-9.]+)$ | +5.491 | point | per-system
C136 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 14 | ^devht3 ([-0-9.]+)$ | −0.463 | point | pooled
C137 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 15 | ^devht4 ([-0-9.]+)$ | −13.36 | point | pooled
C138 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 16 | ^devht5 ([-0-9.]+)$ | +12.43 | point | pooled
C139 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 26 | ^devt0 ([-0-9.]+)$ | −2.738 | point | per-system
C140 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 27 | ^devt1 ([-0-9.]+)$ | −3.918 | point | per-system
C141 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 28 | ^devt2 ([-0-9.]+)$ | +4.353 | point | per-system
C142 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 29 | ^devt3 ([-0-9.]+)$ | −0.768 | point | pooled
C143 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 30 | ^devt4 ([-0-9.]+)$ | −11.88 | point | pooled
C144 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 31 | ^devt5 ([-0-9.]+)$ | +10.35 | point | pooled
C145 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 56 | ^WOMDt0 ([-0-9.]+)$ | −4.928 | point | per-system
C146 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 57 | ^WOMDt1 ([-0-9.]+)$ | −5.447 | point | per-system
C147 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 58 | ^WOMDt2 ([-0-9.]+)$ | +9.971 | point | per-system
C148 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 59 | ^WOMDt3 ([-0-9.]+)$ | −0.135 | point | pooled
C149 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 60 | ^WOMDt4 ([-0-9.]+)$ | −21.89 | point | pooled
C150 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 61 | ^WOMDt5 ([-0-9.]+)$ | +21.62 | point | pooled
C151 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 67 | ^WOMDr150 ([-0-9.]+)$ | −9.73 | point | pooled
C152 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 68 | ^WOMDr151 ([-0-9.]+)$ | −19.09 | point | pooled
C153 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 69 | ^WOMDr152 ([-0-9.]+)$ | −1.28 | point | pooled
C154 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 70 | ^WOMDr15q0 ([-0-9.]+)$ | +0.51 | point | pooled
C155 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 71 | ^WOMDr15q1 ([-0-9.]+)$ | −4.09 | point | pooled
C156 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 72 | ^WOMDr15q2 ([-0-9.]+)$ | +4.94 | point | pooled
C157 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 64 | ^WOMDhump0 ([-0-9.]+)$ | +5.53 | point | pooled
C158 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 65 | ^WOMDhump1 ([-0-9.]+)$ | +1.45 | point | pooled
C159 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 66 | ^WOMDhump2 ([-0-9.]+)$ | +9.69 | point | pooled
C160 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 34 | ^devhump0 ([-0-9.]+)$ | +2.30 | point | pooled
C161 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 35 | ^devhump1 ([-0-9.]+)$ | −1.11 | point | pooled
C162 | value | T5\scene_complexity_20261215\drafts\supplement_derived.txt | 36 | ^devhump2 ([-0-9.]+)$ | +5.74 | point | pooled
```
