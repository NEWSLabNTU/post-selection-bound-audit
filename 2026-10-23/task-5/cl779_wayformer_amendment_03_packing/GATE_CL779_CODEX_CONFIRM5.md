# CL779 把关：Codex 对修订 03 r6 的核对（CONFIRM5，REVISE，两条 MUST）

Tier 3 - if this is wrong, an unproved numerical tolerance decides whether a bound held, or the paper states a bound the displayed numbers contradict; recovered before the owner signs the exact bytes of r7.
Action: none
Written 2026-11-30 00:55 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Review [C01]; r6 [C02]; r7 [C03]; MTR clauses r3 [C04]. Nothing runs.

## 1 结论

两条 MUST 都成立。我没有照复审给的“省事的办法”（一有表面超出就撤下该读数的界）去做，而是换成更强的一种：表面超出时，在已存数值上做严格的区间重算来判定，判定为真超出才算完整性不符，判定为舍入就照常写界，判不出才撤下。这样既不靠一个推不出来的固定容差，也不会因为浮点舍入白白丢掉读数。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 1e-5 mm 容差对带端点推不出 | 复审反例 [C01]：一个车日内两天几乎相等、另两天 8000 mm 的序列，第 9,875 小的 \|t*\| 可超过 1e16，端点超过 2e19 mm；整体平移 1 mm 后两个 binary64 端点不可能恰差 1 mm | 成立。我的推导只算了一个四层平均的点值，没有算学生化端点的除法、次序统计量与乘法，也没有约束量级；u 也取小了（应为 2^-53 ≈ 1.11e-16 的上界写法） |
| 2 | 容差以内的表面超出会让论文写出与数字矛盾的界 | 复审例：b = 0.001 mm、实测 0.001004 mm | 成立 |
| 3 | 设计页“每个实测差都在界内”套到了没有界的读数上 | 设计页 r6 [C05] 第 1 项；r6 [C02] 第 5.1 节只给九个读数界 | 成立 |
| 4 | “位置变了”的句子缺正式支撑与固定成员的限定 | r6 第 6 节第 0 轴 [C02] | 成立 |
| 5 | 设计页把修订写成 r5 | 设计页 r6 [C05] | 成立（笔误） |
| 6 | 严格重算不需要重开标签 | e 由已存轨迹无标签可算；损失与收益在 r7 第 5A.2 条要求访问时落盘；带的日值同样落盘 | 成立：重算只用已存数值 |

## 3 处置

- **MUST 1、2（r7 第 5A.7 条）**：先用登记计算的精度比；无表面超出即一致。任何表面超出（不论多小）都做严格区间重算：每个已存的逐窗损失与收益按登记打分代码及其精度推出的舍入界放宽，e 由已存轨迹无标签重算，读数、b、S、带与范围在不少于 50 位有效数字的区间算术中、用登记的重抽索引重算。超出的区间整个为正，判为完整性不符（照旧撤证书、调查）；整个不为正，判为一致、记作舍入；跨零则判不出，撤下该读数的界陈述。任何界、范围与判法里都不加数值容差；界的句子只写算出来的 b，只写给判为一致的读数；直接算出的比较若在两种装批间不同，第 0 轴照实写不同。删去 1e-5 mm。被否的做法：复审给的“一有表面超出就撤下该读数的界”。理由：一次舍入就丢掉一个读数的界，而严格重算只用已存数值、不开标签，能判出绝大多数情形。
- **MUST 3（设计页 r7）**：界的句子只对第 5.1 节有界的九个读数；位置句只对有定义、适用的登记比较；minADE@6 与概率加权 ADE 报数值对。
- **SHOULD（r7 第 6 节）**：“位置变了”的句子同样以“在正式支撑上、选择与成员与 Δ 固定”开头；没有适用比较的读数只报数值对。
- **SHOULD（表中的下游产物）**：r7 第 5A.2 条要求正式访问同时落盘并记摘要：两份账本的逐动作损失与收益、固定的策略动作与阈值、每个覆盖读数的支撑与成员、每条带的日值。
- **NIT**：设计页 r7 改正版本号；“事先陈述”改为“规则在标签之前登记，数值由已存正式打分算出”。
- MTR 条款 r3 只把引用改到 r7 并写明区间重算一并适用。

## 4 我的错

1e-5 mm 的推导只算了点值的平均，把它套到了学生化端点上，也没有约束输入量级；而且只在“超出容差”时才触发，留下了“容差以内表面超出、论文却写≤ b”的漏洞。这是“检查没问能否在它所管的全部情形里成立”，TALLY +1。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\CONFIRM5_CL779_CODEX.md | e121f0a161a1183cf860597b35cca50a4bbd7f4b83a4d637904b762d76b82f81
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r6.md | c9f5273f3cb33acc656d1d4e0cef5cef921a877b7db2c37ad218b0b7790811be
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r7.md | 3214aa7cf8da18a697256f000698b7e805adc05df035d07debeffb2da60543ed
C04 | sha | T5\cl779_wayformer_amendment_03_packing\MTR_PACKING_CLAUSES_FOR_DESIGN_R10_DRAFT_r3.md | 9a1d22d8c1090caa007d8e5de3381b802a6b602cc9d72776c335edab80cf0aae
C05 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261130_r6.md | 3c55fe1dd5d45c4a491a72c8566a9e4aee73724d4cd123983987e238c84419ed
```
