# 07 开发 K7 原生 S0 同窗定位与误差界 [C01][C08][C09]
Tier 2 - 将未知量填零会漏报概率质量变化的影响。保留双系数，尚未授权定位。[C02][N01]
Action: none
Kind: supplement

本稿取代 K7_S0_PC.md，初稿和拒绝回执只存沿革。仅为本机方案，补充原设计中的界和证据复用。A01 维持异常中止。没有访问现场，未读输入、模型或分片，未改变阈值。[C01][C12][C13][N01]

## 哪些可直接确认 [C09][C10][C14]
C09 第 40–74、97–109 行按原查询、帧比较位置，第 46 行用逐数相等。C10 第 131–142 行的批首、批末是同一组输入的轮转，非单独固定其他行的干预。按 C14 第 5 行，两者全部窗的五字段数值相等，所以相对于单独的两路超线窗集相同。超过一百微米的十一窗已经包含超过一毫米的一窗。不能把这两路计数相加，不能据此确认引起数值差异的计算环节。[C09][C10][C14]

C14 中 kept_ids 未改变。记保留轨迹逐坐标绝对差的最大值为 u，则保留六路最大逐帧欧氏差不超过 √2 u。按 C14 的 kept_traj 上界小于一百微米。全查询首选在同分时可能位于六路外，首选编号不变不能证明该轨迹和数值不变。C15 是已有计算程序，现有 C12–C14 没有逐窗名单或概率质量差。若只需上述结论，建议不再打开原件。[C05][C08][C09][C12][C13][C14][C15][N01]

## 需要再审的原域步骤 [C01][C02][C10]
只在另获批准时按 C01 核来源和汇总，之后才可确认逐窗归属。按 C02 第 48–50 行，每窗对每条超线查询记录最大差、达到该差的全部帧索引、是否首选及是否保留。逐窗逐查询明细只留在原域。C02 是内存计算段，不包含现场接收、鉴真、列读或写出。C05 的 validate_prediction 必须先核各路形状、概率、赢家和保留对应关系。[C01][C02][C05][N01]

对同窗单独和成批的原生 S0，按相同原始编号记轨迹 x_i、z_i 和概率 p_i、q_i。用 d 表示三十帧欧氏距离的均值，统一用毫米。按 C08 第 54 行，不重归一或再筛查询。原首选和同序保留六路最小 ADE 的变化绝对值分别由首选轨迹间 d、六路对应 d 的最大值控制。全六十四路中任一对应查询的 ADE 差受全体对应 d 最大值控制。依据均为反三角不等式，取最小也不放大最大差。[C02][C05][C08][C11][N01]

固定共同参考 b 为单独 S0 的全查询首选轨迹。对任意 y，令 W 为两边原概率加权的 ADE 之差，δ_i=p_i−q_i，则

W = Σ p_i [d(x_i,y)−d(z_i,y)] + Σ δ_i [d(z_i,y)−d(b,y)] + (Σ δ_i) d(b,y)。

逐项取绝对值并用反三角不等式，正向常数 A₁ = Σ p_i d(x_i,z_i) + Σ |δ_i| d(z_i,b)。反向交换两侧仍用同一 b，得 A₂ = Σ q_i d(x_i,z_i) + Σ |δ_i| d(x_i,b)。保留 A=min(A₁,A₂) 和 B=|Σ δ_i|，则 |W| ≤ A + B d(b,y)。若 B > 0，则当 y 整体平移至任意远时，前两项有界、末项绝对值可任意大。因此不能给与 y 无关的有限常数。跨窗只能报系数上界和非零数，不能直接把 A 当总误差界。原生结果不外推到替换动作。[C02][C08][C11][N01]

C02 沿用 C04 的 fine 和 ade_grid，按精确整数概率质量求和，对距离和系数向上包围。界针对存档坐标与概率定义的数学量，不包括另一次评分程序的算术舍入。C06 是运行前摘要。C07 的十二窗替身覆盖嵌套计数、首选在六外、等质量重分配、非零质量差和轮转反例。替身没有测得真实首选归属或实际两系数。[C02][C03][C04][C06][C07][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\design.txt | 61e3d37773b5dc5d3086526ea8a59479786f39d3d43acb7b2653352daf6dbe2d
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\s0_bounds.py | 547568a19bf54bcb8192aaf07c0418acba59ae758a804cfdbc9f1b61c6836f25
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\synthetic.py | 7651b9389e14ae4492a2c7c35e129d0dea3539ba992468596bfcec07ace064d7
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\radii.py | d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\PRE.sha256 | 923a7e566358ee236dd12aa5f7fd5e71c7ffbd6672c30e587bbe044a5164b65e
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_localization_pc01\records\synthetic01.txt | 5ea79df2c79ed16e949945f869c3e79c2cff26f6e6d79c0b404eee7c7dc165ea
C08 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\scoring.py | e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt | bd8d963a2160b3aae7eac31cc365e72ad622963c7e03a613c255a132abeaeb43
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S005.txt | 767ea1a5041dd7500ac83a8d732f0e13be0b5d6eaa53e3ab27e47c38a2454bc0
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt | 6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\top1_gap.py | f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8
N01 | nocode | Administrative scope, budget assumptions, dispatch conditions and limits. No execution authority.
```
