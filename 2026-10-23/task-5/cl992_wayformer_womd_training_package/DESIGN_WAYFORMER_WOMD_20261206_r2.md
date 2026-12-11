# DESIGN_WAYFORMER_WOMD_20261206 r2（一页；配合 Wayformer WOMD 训练签字包 r2）

Tier 3 - 若设计写错，三颗 Wayformer WOMD 训练可能产出回答不了问题的读数，约 196.5 [C23] 到 236.1 [C24] 个 A100 小时；恢复途径：签字前改设计不花钱；训练后只能改分析冻结（模块 ②），不能改训练。
Action: none

写于 2026-12-06 14:21，会话「Wayformer 装批修订审查（6）」，skills 发布 `T5\cl635_skills_release_active` [C01]，配合训练签字包 r2 `WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r2.md`（填时后摘要前缀 26560c4c）[C02]。
本页取代 `DESIGN_WAYFORMER_WOMD_20261206.md`（填时后摘要前缀 255a3da2）[C38]，按跨家族终审第 16–18 条改第 2、4、5 节 [C39]。

1. **主张。** 论文句：选择策略与一次前向定步长修正 N6 的登记读数在五个模型、两个数据集上实现，12-06 原话“要在5个模型2个数据集上实现” [C03]；本格是 Wayformer × WOMD。最强版本：W4（N6 − C-eval）为甲，即带下端大于 0 且点不小于 Δ_W [C04]；W2（S(F0) − N6）照实写其状态；只有 W1/W4 为甲才可用相应的复现句 [C05]。

2. **对手解释与区分它们的观察。**

| 对手 | 区分它的观察 | 状态 |
|---|---|---|
| 训练数据或评估成员不同 | 共享 100 个原始训练分片、20 个评估分片与同一选取规则（签字包 r2 第 1.1 节）[C02]；训练目标身份按闸核，最终评估成员与过门数照实报 | 部分分离 |
| 训练配方不同（Wayformer 150 轮、非确定、142 的 A100；AutoBot 100 轮、严格确定、241） | 本设计不分离；Wayformer 在两个数据集上用同一配方，论文写“各用本架构的正式配方” | 缺口，写明不补 |
| 动作更多（Wayformer 31、AutoBot 14 [C07]）使搜索收益来自噪声最大值 | #9–10 噪声对照与 #12a 真值安慰剂按登记兑现，判据在 ② 冻结。对照若也呈现登记所判的同类优势，就不能排除噪声取大；正式量与对照按预定判据分开，只削弱这一解释，不说已隔离 31 对 14 的效应 | 有预定检验，待过闸 |
| 挑种子或挑 checkpoint | 三颗全部跑完、取末轮、不按结果挑（训练范围文本第 8、10 条）[C02] | 已由规则排除 |
| 管线错误：块映射反、配对错位、符号丢、臂互换 | 历史 20 张表复现检验共用的计算 [C07]；Wayformer 的身份、臂、符号与配对另靠原生映射核对、替身端到端与独立重算凭据 [C37]；同场景恒等式 W1 = W2 + W4 [C08] 只作内部一致性核对，整体反号或连贯换臂仍可能满足它 | 有预定检验，待过闸 |
| 缓存人口偏了（aarch64 构建） | 训练目标身份逐根与 AutoBot `cache_v2` 相同，不等即停（训练范围文本第 6 条）[C02][N01]；它只核人口，不证明跨平台数值相等 | 有预定检验，待过闸 |

3. **对照。** 正对照：模块没有植入已知效应的正对照行；最近的是 AutoBot 历史复现 [C07]，它检验管线正确，不检验效应大小。这是从 AutoBot WOMD 设计继承的缺口，训练合同不改变它；要补须在 ② 另裁。负对照：#12a 真值安慰剂（同层供体、反号、旋转）与 #9–10 噪声对照，判据按模块各行与 W 登记。

4. **分辨率。** 单位是场景；AutoBot WOMD 最终 5,858 个场景、三颗种子 [C09]。下面的数由脚本从已打开的联合读数读出 [C31][C32][C33]。AutoBot 的 Δ_W 为 3.789 mm [C15]。W4 点 15.406，95% 带 [13.006, 17.788] mm，半宽 2.391 mm，是 Δ_W 的 0.631 倍 [C10]。W2 点 1.209，95% 带 [−0.574, 3.071] mm，半宽 1.822 mm，是 Δ_W 的 0.481 倍 [C16]。带端照外舍写。这只说明在 AutoBot 的场景变异与阈值下，半带宽小于其 Δ_W；对 Wayformer 只作分辨率参照，不是功效保证。同样的分片与种子不固定 Wayformer 的过门数、最终场景数、配对差的方差或 Δ_W；分不分得开，看本模型未舍入的带与一次记定的 Δ_W，不据此补跑。

5. **结果表。** 区域按模块的 W 状态 [C04]。审查方的概率封存于 `T5\cl992s_wayformer_womd_sealed_prior\SEALED_PRIOR_CL992.md`，SHA-256 前缀 71aec926（全长摘要记在本线台账条目；提交检查不读封存路径），读数出来之前不打开。

| W4 区域 | 论文可写 | 下一步 |
|---|---|---|
| 甲 | Wayformer 在 WOMD 上 N6 相对 C-eval 收益为正，点达到 Δ_W；可用复现句 | 与 AutoBot 合写跨模型句，注明各自过门颗数 |
| 乙 | 收益为正，点低于 Δ_W，带仍容许达到 | 照写；看分辨率 |
| 丙 | 有收益，但上界低于 Δ_W | 照写；说明冻结构造与对照的局限 |
| 丁，带上端 ≥ 0 | 未显示收益，上界低于 Δ_W | 先查对手、分辨率与构造，再写这一格没有复现 [C04] |
| 丁，全带负 | N6 较 C-eval 差 | 照写；查对手与构造的局限 |
| 戊 | 分辨不了（带同时容许不正和达到阈值） | 照写，不补跑 |
| NA | 该终点不适用（所需点或带缺失；过门情形见表注） | 照登记报告，不改落戊 |

| W2 区域 | 论文可写 | 下一步 |
|---|---|---|
| 甲 | S 高于 N6，点达到 Δ_W | 写选择超出修正的部分在本格成立 |
| 乙 | S 比 N6 误差低，点优势小于 Δ_W，带仍容许达到 | 照写 |
| 丙 | S 高于 N6，优势上界低于 Δ_W | 照写 |
| 丁，带上端 ≥ 0 | 未显示 S 超出 N6，上界低于 Δ_W（与 AutoBot WOMD 同） | 照写；与 AutoBot 合写 |
| 丁，全带负 | N6 高于 S | 照写 |
| 戊 | 分辨不了 | 照写 |
| NA | 不适用 | 照登记报告 |

表注：用未舍入的点、带与本模型一次记定的 Δ_W 按序判 [C34]；丁且全带负时用上表“全带负”一行的句子 [C35]。所需点或带非有限或缺失时该终点 NA，不改落戊 [C05]。两颗过门照判并逐处披露；一颗过门只列该颗数值，Δ_W 与合并量 NA，不判 W 状态；零颗列全部门；任一未过门不出 #9–10 的文字 [C36]。W2 只解释 S 对 N6。丙、丁之后的“查构造”只说明冻结构造与对照的局限，不改构造再读。

两个区域写同一句的情形：没有。

6. **最强构造。** 方法照 AutoBot WOMD 已登记的 N6 与选择策略，不在 Wayformer 上调参；Wayformer 用其 nuPlan 正式配方。携带的教训：AutoBot WOMD 上 W2 为丁，选择收益按点值的绝大部分由 N6 拿到 [C22]；Wayformer 照同一登记读 W2，不另设成功线。

7. **成本。** 训练 196.5 [C23] 到 236.1 [C24] 个 A100 小时，即 8.19 [C23] 到 9.84 [C24] 天（nuPlan 批时外推）；缓存构建写缓存 2.01 [C27] 到 16.09 [C28] 小时，lzf 单进程 3.21 小时 [C29]，都是 CPU 情景外推；真值读取每颗一次，再出联合读数 [C30]；其余步骤的天数估不了（签字包 r2 第 2.3、4 节）。

读数出来后：填观测区域，与封存概率比较，在 CALIBRATION.md 记一行。

SUPERSEDED-OK DESIGN_WAYFORMER_WOMD_20261206.md 本页就是它的取代件，绑定它只为记录所取代的字节。

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r2.md | 26560c4c5f96ec49659f925914062548bc99ef32f9267dbe4d52b691c26c617a
C03 | ruling | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 6991 | contains "要在5个模型2个数据集上实现"
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 90 | contains "l>0 且 g≥Δ_W"
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 96 | contains "只有 W1/W4 为甲才可采用 W:448 的相应复现句"
C07 | line | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_REVIEW_6_20261206.md | 21 | contains "Accepted AutoBot historical reproduction covers the migrated kernels, Replay and aggregation on 20 tables"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 70 | contains "同场景 W1=W2+W4"
C09 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 7001 | contains "最终场景 5858 个"
C10 | output | T5\cl992_wayformer_womd_training_package\records\DESIGN_NUMBERS_02.txt | regex ^W4 point 15\.406134 A95 13\.006884 17\.787986 .* half_width 2\.391 half_width_over_delta_W 0\.631$ | exactly 1
C15 | output | T5\cl992_wayformer_womd_training_package\records\DESIGN_NUMBERS_02.txt | regex ^delta_W_mm 3\.789281$ | exactly 1
C16 | output | T5\cl992_wayformer_womd_training_package\records\DESIGN_NUMBERS_02.txt | regex ^W2 point 1\.208618 A95 -0\.573425 3\.070297 .* half_width 1\.822 half_width_over_delta_W 0\.481$ | exactly 1
C22 | line | T5\cl992_wayformer_womd_training_package\records\LEDGER_SNAPSHOT_20261206.txt | 7004 | contains "按点值选择收益的 92.7% 由 N6 拿到"
C23 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | regex three seeds serial hours 196\.5 days 8\.19 | exactly 1
C24 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_02.txt | regex three seeds serial hours 236\.1 days 9\.84 | exactly 1
C27 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex 8-way ideal native write hours 2\.01$ | exactly 1
C28 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_OUTPUT_02.txt | regex ratio\) 16\.09$ | exactly 1
C29 | output | T5\cl992_wayformer_womd_training_package\records\ESTIMATE_SUPPLEMENT_03.txt | regex raw bytes 3\.21$ | exactly 1
C30 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每颗只读一次"
C31 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C32 | sha | T5\cl992_wayformer_womd_training_package\code\design_numbers_02.py | 5e4f5484fb244d2d42ed19813e2339663eae0641215f359975eee4a3777af975
C33 | sha | T5\cl992_wayformer_womd_training_package\records\DESIGN_NUMBERS_02.txt | 689595e148694ca3253daaf2ce412a8e3b8f81b97f7010b0fa8a7bb1064e5844
C34 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 86 | contains "以未舍入点 g、95% 场景带 [l,u]、本数据集 Δ_W 判"
C35 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 93 | contains "全带负时说该策略较差，W2 写 N6 高于 S"
C36 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 86 | contains "一颗过门只列该颗数值"
C37 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "替身端到端与独立重算凭据"
C38 | sha | T5\cl992_wayformer_womd_training_package\DESIGN_WAYFORMER_WOMD_20261206.md | 255a3da2d7e17e812e251a51bdaecfe4db1eab31466edf75bd1d1970d18e5922
C39 | sha | T5\cl992_wayformer_womd_training_package\review\response_gpt62astra\RESPONSE_CL992_GPT62ASTRA.md | 0655f5afdb63faabff3d41ea669b80401880efc522fbf24fce2720e14ab3df59
N01 | nocode | 引签字包对执行方的要求，不是对现有代码行为的断言
```
