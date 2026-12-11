# CL779 把关（r2；不带 r2 的一份被提交检查拒绝，作废）：Codex 对 Wayformer 修订 03 草稿 r1 与设计页的复审（REVISE，五条 MUST）

Tier 3 - if this is wrong, a packing clause that cannot fail, or a bound that is not a bound, goes into the Wayformer registration; recovered before the owner signs the exact bytes of r2.
Action: none
Written 2026-11-29 23:59 by the CL779 reviewer; skills release `T5\cl635_skills_release_active`. Review file [C01]; draft r1 [C02]; design page [C03]. Sealed predictions: separate folder, digest prefix f339d46c4571a092 (compared in section 4). Nothing runs; writes: this file.

## 1 结论

五条 MUST 我逐条对原文或推导核过，全部成立；没有找到哪一步不成立，所以这一轮不写反驳。其中 MUST 1 与 MUST 3 的第二半是我在 r1 里没想到的实质缺口。第 2 节写各条的处置，r2 照此改；三处我取得比复审写法更强或更省的做法（MUST 1 不加新门槛、MUST 3 的存在性用已有量判、MUST 4 保留留出集的点界与日带界）。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 可及条件对任何正确算出的 Top-1 变化恒成立 | 推导：正式胜者 i、新胜者 j；m ≤ p_i − p_j ≤ (p_i − p′_i) + (p′_j − p_j) ≤ 2d（用 p′_j ≥ p′_i） | 成立。交接里的推导本身就证明了这一点；“超出可及即失败”一支只在数据不自洽时触发 |
| 2 | AutoBot 的实现另核存储 Top-1 与重算首个最大值 | `cl715_b_top1diff.py` 中 `stored_mismatch` 一行 [C04] | 成立；复审要的完整性检查在 AutoBot 已有，r1 漏写 |
| 3 | Wayformer 登记了概率加权 ADE 与 minADE@6 读数 | 计划 v1.0 第 56 行 B4 [C05]；第 318 行“概率加权用存储概率” [C06] | 成立；Top-1 的 e 界不住这些读数 |
| 4 | 登记带函数在任一重抽 se*=0 时整条带判为不可用 | `stat_inference.py`（f102a34b）`invalid_count` 一段 [C07] | 成立 |
| 5 | AutoBot 的 41 条带是否受第 4 项影响 | CL772 交付汇总 `undefined_replicates_max: 0` [C08]；表中 ŝe/S 最小 19.7（20261006 H，2.83/0.1434）[C09] | 不受影响：每次重抽 se*_r > S*_r、原 se > S，扰动后带仍存在。AutoBot 已交付的“读法不变”成立 |
| 6 | r1 第 5 节只对无带读数查点值 | r1 第 5 节第 1 条 [C02]；CL772 第 3 节“点值另查 θ̂ ± b 两个方向” [C10] | 成立，r1 改窄了 |
| 7 | 留出轮是双带：日带加两向聚类带（含回退） | 计划 v1.0 第 398–400 行 [C11][C12] | 成立；聚类带不是重抽 t 分位，CL772 的算法不适用 |
| 8 | 包络越线不等于读数已变 | 推导：同一帧上两点到真实未来等距时 e > 0 而 ADE 不变 | 成立 |
| 9 | “up to 128” 允许 64+64 | r1 第 1 节第 1 条 [C02] | 成立，措辞要写成连续满 128、末组为余数 |
| 10 | 设计页把合成核对的倍数记在 AutoBot 名下 | 设计页第 4 项 [C03]；19:36 裁定 S1 写明 4.2–5.6 与 10–80 来自合成核对 [C13] | 成立，是我的错 |

## 3 逐条：原判断、复审意见、现判断、理由（研究门槛纪律 1.2）

**MUST 1 可及条件不能失败。**
- 原判断：可及条件区分“并列”与“装批缺陷”（设计页竞争解释 ii）。
- 复审：对正确算出的翻转恒满足；只能计数，不能诊断原因。
- 现判断：采纳并改写。对研究问题的作用：论文要的是“读数在两种装批间有界”，翻转的后果已经通过选中轨迹进 e(a)，再进界；复审的例子（两模态概率互换、同序号轨迹不变）里 e(a) 等于两条不同模态轨迹的距离，大于 0，界照样吸收它。所以条款的实质（计入、进界、不单独判失败）保留，与 21:52 裁定一致；删掉“超出可及即失败”这一假判据，改成完整性检查：两边概率有限、动作与模态对齐、存储 Top-1 等于重算的首个最大值（第 2 项，AutoBot 已有），不符即失败；边距与概率最大差只作描述。范围限于装批比较；重复前向、固定置换与修订 01 的地图顺序对照保留原来的 Top-1 相同要求。设计页竞争解释 ii 撤回。
- 被否的做法：另设一条概率差门槛来“抓大的概率漂移”。理由：没有推导出的数；而 Top-1 读数的后果已由 e 界住，概率加权读数的问题在 MUST 2 处理。
- 跨线影响（推断，不改任何已交付文件）：AutoBot 论文里两次翻转是数值并列的证据是边距 2.98e-8 与概率差 6.7e-8 本身，不能写“满足可及条件”作证据。记进论文写作备忘。

**MUST 2 先定义被界的量。**
- 原判断：第 5 节一句“逐窗界按读数的聚合方式聚到车日”够用。
- 复审：各读数的逐窗界不同；迁移读数在来源胜者改变时另有一项；概率加权、比值、秩、成员随装批变化的量继承不了 Top-1 的界；噪声臂只有批量账本。
- 现判断：采纳。r2 加一张附表，逐个列登记读数（编号、单位、支撑、逐窗界表达式、聚合、对 0 与 Δ 的判法），其余明列为不在声称范围内。我取得的更强一处：minADE@6 可以界住，逐窗界取六个同序号模态 30 帧平均距离的最大值（坐标线已经比这些数组）。迁移读数：来源窗有证书时用 e(S0)+e(a*)；无证书时取来源一侧界内所有可行选择（含弃权）在目标上的收益差最大值加目标的 e，收益取已存评分，不新读标签。概率加权 ADE、P7.7 的概率加权一项、秩相关、R²、B8 与噪声臂列为不在声称范围内，句子照此收窄到所列读数。

**MUST 3 带的存在性、两向点值、停下规则。**
- 原判断：引用 CL772 第 3 节加 S1 即完整。
- 复审：短写不自足；更深一层是登记函数在任一重抽 se*=0 时整条带不可用，有限的秩包络不保证带存在。
- 现判断：采纳。r2 把 CL772 的公式原样写进正文；存在性用已有量判：要求原 se > S 且每次登记重抽 se*_r > S*_r（即无穷重抽次数为 0），这时扰动后每个 se 都为正，带必然存在。这比复审建议的“另证下界”省：CL772 已经算并报告这个次数（第 5 项，AutoBot 为 0）。不满足即报“存在性未证”，停下。点值两向对所有读数都查；读法改变或未证即停下报告。端点恰在阈值上用登记的判法。

**MUST 4 留出轮的聚类带。**
- 原判断：第 2–5 节原样用于第二轮读数。
- 复审：聚类带（两向、扣车日、回退、按聚类自由度取 t）没有 CL772 的重抽结构。
- 现判断：采纳并改写，不整节删。保留：留出集证书账本（封存前建、进 7b 预算）、最佳动作证书、点值 θ̂ ± b、日带的严格范围（留出日带同一函数、同一种子，第 7 项）。聚类带的端点界另行推导，在 7b 批准之前以单独修订登记；登记之前聚类带一律报“装批不变未证”。被否的做法：整节删去留出集。理由：留出读数是第二个独立样本，开发集与留出集的数值约定会不一致，点界与日带界也就没了。

**MUST 5 未证不等于已变。**
- 原判断：结果表第二种结果写“该读数取决于装批”[C02]。
- 复审：包络越线只能说“界不足以证明不变”；四行不构成划分；“substantial”没有界线。
- 现判断：采纳。结果改成两个轴：每个读数的状态（已证不变 / 界未能证明不变 / 带不可用或存在性未证 / 重现失败），最佳动作覆盖按分子分母报，“X of N 窗”写明是下界。读数真正是否改变，只能用标签给证书账本打分得到，这是一次新的开发集标签访问，须负责人另批。删去“substantial”这一行。

**其余。** 批 128 的措辞照第 9 项改；设计页的负对照改为证书账本重建两次后逐数组逐位比较（键、轨迹、概率、存储 Top-1）；真实数据上的“收窄必有反例”改为事先写定的合成反例，真实扰动只作经验核对；倍数的出处照第 10 项改正。Q4（三角不等式）复审判成立，与我的推导一致。

## 4 与封存判断对照

预测五条：REVISE 且有 MUST 0.60（发生）；批 128 未绑定工具成 MUST 0.35（未发生，复审判措辞问题）；第 7 节越出裁定 0.25（未发生，复审的 MUST 4 是区间构造，不是授权）；可及条件的向量 0.15（未发生，实际问题更深：条件恒成立）；要求 WOMD 进本修订 0.20（未发生）。我没有预料到最重的两条（可及恒成立、带的存在性）。CALIBRATION 记一行。

## 5 我的错

- 可及条件：交接里的推导就是“恒成立”的证明，我照抄成判据，没有问这条检查能不能失败（research-core 第 3 节的审计问题）。TALLY +1。
- 第 5 节把 CL772 的点值两向检查改窄成只查无带读数；把“每个登记读数”写成声称范围而没有逐个核读数类型（概率加权读数见 [C05]）。
- 设计页把合成核对的倍数写在“AutoBot:”名下。

## 6 下一步

写 r2（附读数表）与设计页 r2，交同一 Codex 会话做差异确认，然后请负责人对确切字节签字。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\REVIEW_CL779_CODEX.md | 683ec49589963e35c91d4a15b00aa99f9e449c97f1f4a093026e677d223bd399
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r1.md | 5485e10d159067035b8f4591c503af38a05f3c03af2de64f36a6d3f0f2b92d3e
C03 | sha | T5\cl779_wayformer_amendment_03_packing\DESIGN_WAYFORMER_AMENDMENT03_PACKING_20261129.md | a1d5587a8c4545772621f26d9f609039ea2c6e9a3abecf570440235ffc6a58fc
C04 | line | T5\cl715_autobot_single_sample_ledger\code\cl715_b_top1diff.py | 70 | contains "stored_mismatch = int(np.sum("
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 56 | contains "B4 概率加权 ADE"
C06 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "概率加权用存储概率"
C07 | line | T5\cl162_policy_pipeline_code\code\inputs\stat_inference.py | 248 | contains "at least one bootstrap replicate had denominator<=0, SE*=0"
C08 | line | T5\cl715_autobot_single_sample_ledger\REPORT_CL772_SUPP02_20261129.md | 247 | contains "undefined_replicates_max"
C09 | sha | T5\cl715_autobot_single_sample_ledger\records\M_TABLE_run1.md | b7a0aacb50dd3683cc080fff1d09f570c414fb7a8b50d8f18b7da67b4b6c912b
C10 | line | T5\cl772_cl715_rulings_1936_supp02\DISPATCH_CL772_CL715_SUPP02_REBUILD_AND_BAND_BOUNDS_r2.md | 55 | contains "点值另查 θ̂ ± b 两个方向"
C11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 398 | contains "每次新建 PCG64(20261021)，B≡1"
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 400 | contains "V=V_ID+V_日期−V_车日"
C13 | line | T5\cl772_cl715_rulings_1936_supp02\RULINGS_2026-11-29_1936_cl715_r2.md | 34 | contains "合成数据核对"
```
