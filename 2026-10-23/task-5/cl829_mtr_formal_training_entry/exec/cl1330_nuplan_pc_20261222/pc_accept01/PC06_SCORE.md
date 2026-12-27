# MTR nuPlan 06 开发用途二 · 正式评分与同次证书 [C01][C02][C03]
Tier 3 - 单签原生均值不足以消费正式评分机会。本稿仅说明待定范围和本机合成证据。[C01][C02][N01]
Action: none
Kind: supplement

**先保留 scoring 机会。** 请决定是否允许首次只写逐动作误差和规定的原生赢家误差，将逐动作增益推迟至另批的无标签阶段。还须决定两套误差半径和证书可用性描述如何在同次处理。原登记未改，未裁定前不能按本候选开读。[C01][C02][C03][C07][C10][N01]

- 范围限 241 开发集和 20261006。原绑定第 6 行仍关闭。原端须绑定两份生产索引、检查点、模块摘要、A1、组映射、RANK、B10、原 F3 通过回执、装批处置与独立授权。仅 F3 匹配均值无法满足这些要求。第一个目的 F3 已通过方可另占一次 scoring，原访问日志同号列两本，证书沿用本次内存投影，失败不得补读。两目的各限一次。[C01][C02][C03][C04][C05][C06][C07][N01]
- v2 第 153–155 行和修订第 57–59 行规定首次得出损失与增益、正式先交、证书后算。原入口还调用半径计算并用本次原始值做证书描述。候选 C10 未实现这些增益、半径和描述，且证书失败在留存事件后向外抛出。接入前须核定失败状态与原访问日志的对应关系。若按原规定保留同次产物，须先完成相应接入，不能靠事后重读补足。[C01][C02][C05][C07][C10][C11][N01]
- 两套各以本套 S0 的全部 64 路确定 q0，逐动作保留赢家编号、Top-1 ADE、保留六路最小 ADE 和全路加权 ADE。仅替换后赢家 qa 改变时，另存该动作下 q0 的 ADE 即 Ea0，单位毫米。未切换沿用该动作 Top-1，放弃替换用 S0。两套分开存放，按账本、窗和动作回溯，不输出未来坐标、逐帧误差或全查询误差表。[C01][C10][C11][C12][N01]
- 对外拟只列正式 S0 车日等权均值及支持计数。原生汇总仅取正式回执，两路重算一致再用。三颗正式值合法齐备才锁定 Delta_MTR。单颗、匹配窗或证书均不得替代。策略增益、选门、拟合及留出均在本稿之外。[C01][C02][C03][C10][C13][N01]

**独核原合成。** C15 列运行前摘要。C08 与 C14 仅在合成进程用虚拟身份和读取替身，直接进入假定已准入的计算段。C16 第 1 行原字段为 `q0_F=0 Ea0_F=3000 q0_C=1 Ea0_C=4000 qa=2 changed=3/packing no_gains`。两路正式均值一致。第 2、3 行分别记录证书成功和故意错绑摘要，两者正式回执摘要一致，均为 `get=3 certificate_extra=0`。C14 第 104、125 行核对取窗顺序和两例正式回执。C16 第 4 行 `scoring=1 F3=0` 说明每例模拟的用途。未实测签发、文件访问或服务闭合，未重做合成。[C08][C09][C10][C13][C14][C15][C16][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\SCOPE_MTR06_PC.md | abb8aae8c105c74a19892634efb7cf1a4018b168fffa4c49d15836ac16253bd2
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\mtr_binding.py | 4b299ba0e23fda3df407324ba2fe95353413e23f9126f803b25b866d00ba3ac3
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\preconditions.py | 57eeb7a5ec46fbfc7c38e03e119108e9628c361d450e47285f592e1a525281e3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\synthetic_common.py | 2c06ead7fbe1387fbad29a3b76754fdabd90012fc859c66627d9a4cb6639c626
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PLAN.txt | 5845c9fb6b27fdf8c1ed17e8a9fcebc61505321bb4b3a6c48c6a1f7186428d1c
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\native06_pc.py | 594f1b6eef8f476a995ffdc4ffe9d075c8cb3fed474349bd89b28f64839f35f3
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\registered_scores.py | cf046893ca79156f15fa8f1ae7b65016f33ba54bf2b355f815c3a26c1ba9222d
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\scoring.py | e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\delta\delta_mtr_lock.py | d3d5cba62afcf58a692c9427fdfb954d6e21725a674359eeefd3e55fa401cec4
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\synthetic_score.py | ddd30664bb3fd83118657dbb8bc11e08f3f2cb8440f56cf6bbcc83a74cf1baed
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\PRE_SCORE.sha256 | 702b754c933e593c40cb1f0f0f18d4b83e7f9fd5f4d71ef18de07e662477876e
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\pc_accept01\RUN_SCORE.txt | 8c5765f784e80e0d2daae1aa7a2c4033df55df6362e21e39a5858a164cf35aab
N01 | nocode | Local synthetic scope, interpretation, limits and proposed decisions. No execution authority.
```
