# 负责人裁定记录：修订 04 噪声对照读法（2026-11-30 17:50）

Tier 1 - 记错的代价是修订 04 按错的裁定起草；签字前可改。
Action: none
写于 2026-11-30 18:02，审查会话“Wayformer装批修订审查”。下面三段是负责人原话，逐字照录 [N01]。

同意：Wayformer 的 N1、N1b、N2 主读数用“登记平移 + 31 槽内按原生距离重排”，不重排的登记版作次要读数并列，并披露名次违反比例。
修订里的理由写成“重排版才是物体位置变化后原生预处理给出的输入，使 Wayformer 与 AutoBot 的噪声对照测同一个量”，不要写成让步。AutoBot 无按序号的参数（autobot.py 第 223、276 行），已登记数不重算。不做 2 小时 GPU 预测，两版都打分。
补两项：(1) 用同一脚本在 AutoBot 14 槽输入上无标签测越界份额，两个模型对等披露；(2) 修订写明主读数用哪几档幅度，以及大幅度下越界比例怎么披露。然后修订 04 和设计页送 GPT 一侧终审，再交签字。

## 审查方补充（待确认）

1. 理由句加“槽内成员不变时”：对象越过 31 槽边界时，原生预处理会换成槽外对象，重排版不等于原生输入（补充 06 的越界表 [C01]）。不加这个限定，句子比证据宽。
2. 主读数的幅度已经登记，不另选：论文句只在 0.1 m（噪声补充 03 的搜索读法与重测读法 [C02][C03][C04]），更大幅度只有曲线、无句子门槛。修订照此写，并在 0.3/1/3 m 每个曲线点旁印两个模型的越界份额与固定说明句。
3. 两版逐抽配对（同一随机向量），另报 S−R 的配对差（同一万次重抽的点与带），只描述，不进句子。
4. N2 的动作键按对象身份（原槽号 o 的对象、候选 i），S 输入 = 对 R 输入做原生排序。
5. 补充 07 另加一项只查文件：AutoBot 已有的槽序或固定置换检查记录（不重跑）。

```claims
C01 | line | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 50 | contains "1,847,395 / 74.351%"
C02 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 11 | contains "在 δ=0.1 m"
C03 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 25 | contains "更大幅度的曲线及候选数对齐版均无论文句门槛"
C04 | line | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | 39 | contains "只有 0.1 m 的 S、S′ 进入第 2–5 支"
N01 | nocode | 负责人原话照录，不是对代码的断言
```
