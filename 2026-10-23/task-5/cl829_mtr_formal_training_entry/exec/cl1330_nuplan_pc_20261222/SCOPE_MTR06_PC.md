# MTR nuPlan 06 开发原生误差单签范围稿与 07 接续边界 [C01][C02][C03]
Tier 3 - 误用正式读取机会会留下不可补读的缺口。先核齐单次访问所需产物，再另走签核。[N01]
Action: none
Kind: supplement

**仅 PC 送审，当前不能执行。** 本稿拟合并一次签署，区分两个目的和两次各自登记的访问。范围限 241 的 CPU、开发集、种子 20261006 及固定第 40 轮权重。原始身份见 C19 第 13–63 行。原生误差与最低可用性可逐颗办理，不等 08。签署范围稿不能代替实际两份目的授权和程序绑定。[C01][C02][C03][C09][C10][C19][N01]

## 拟请一次确认的范围 [C01][C03][N01]

1. 先验收无标签输入、两份生产账本和装批处置。只准一次 minimum_usability_gate，按原 matched 身份做 F3，留存结果和读取回执。已有合法原生量与 F3 分列。本入口在 F3 未通过时停，不另开一次取得缺数。[C01][C02][C10][C11][C12][C13]
2. 仅在上项通过且评分范围齐全时，准一次 scoring。先交正式误差文件及回执，再用同次访问的内存投影处理证书。每个窗口在本次评分只取一次。证书失败保留正式回执，保留失败和已消费记录，禁止补读。输出两处独立目录，任一写入异常须保留记录。两目的分别登记访问前占号和关闭状态。[C01][C10][C13][C14][C17][N01]
3. 对外只交 F3 处置、正式 S0 的 Top-1 ADE 车日等权均值及支持计数。内部两套分存，按种子、检查点、装批、窗口和动作绑定。保留原始查询编号、Top-1 ADE、保留六条的 minADE、全部 64 路未重归一的加权 ADE。每套单用本套 S0 的原生赢家编号，仅当替换使赢家变化时另存该原生编号在替换后的 ADE。禁止保存未来坐标、逐帧误差或全查询损失表。[C01][C14][C15][C16][C17][N01]
4. **只准 S0 时不消费评分机会。** v2 第 152–155 行原定首次访问产生逐动作损失及增益。本次候选只产生允许的损失标量，拟把差值计算移至后续另批的无标签阶段。须先复核这一时序与原登记能否相容。原流程还在同次利用内存投影或原始值完成数值半径和证书描述。本候选未含这两项。若仍须生成，须在首次访问前明确并绑定同次处理方式，不能事后补读。未解决前只留草稿。[C01][C03][C13][C14][C15][C17][N01]
5. 三颗正式原生值均合法齐备才锁 Delta_MTR。未锁不计算或查看任何策略增益，不取逐窗最优、不做门选择、拟合、噪声判读和留出。禁止用单颗、两颗或证书替代。依据 v2 第 89、167、169、177、257 行及继承计划第 327 行。[C01][C02][C03][C16][N01]

## 还须补齐的执行绑定 [C03][C08][C09][C10][C11][C12][N01]

- 06 正式和证书各 2915 窗、2563170 动作，原账本清单摘要见 C04 第 18、27 行。仅引用其中完整字段，行尾被截断。两本已读回，另有六本噪声回执，不重跑。须由获批原端核真实路径、缓存及组映射、两账顺序和生成代码。用 C08 第 27 行起所需的两个派生索引摘要，不能把原始清单摘要写入 C09 第 6 行。旧绑定保持关闭。[C04][C05][C06][C07][C08][C09][N01]
- 绑定 A1、F3 输入身份、RANK、B10、全量装批和处置。既有 06 原因调查与两账生产授权不能替代全量处置回执。超线须按 C12 绑定调查及处置。保留原始失败，不平移到其他种子。[C11][C12][C13][C22][N01]
- 原签批须点名程序清单、环境、开发源及摘要、主备目录、访问日志、目的授权、原子占号与失败停报。原 C13 第 58–105 行的身份、准入和 F3 流程保留。C17 只供替换评分计算段时审阅，未导入、未执行。正式提交后可用 C16 的两个原生汇总函数核同一输出，不能运行三颗锁定主程序。须另核实际入口、权限消费及适用验收，旧演练不证明新接口通过。[C10][C11][C13][C14][C16][C17][C18][N01]
- 拒绝情形供复核。缺单颗身份、任一错绑、F3 未过、缺装批处置、缺正式回执、要求二次读窗、要求计算改善或输出未来坐标，均不应继续对应步骤。这里未新增或执行测试。[C03][C11][C12][C13][C17][C18][N01]

## 07 接续 [C19][C20][C21][C22]

07 第 40 轮见 C19 第 111–113 行。C20 仅为独立的 118 GPU1 评估候选，沿用 K5 至 K8，生产草稿未放行。08 尚不能提供正式末轮。本次只处理本机程序与记录，未发令、重跑或读取实件。07 作业、卡余量和放行按后续独立件处理。[C19][C20][C21][C22][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C03 | sha | T5\cl1108_ruling_mtr_nuplan_s06_first_and_correction\RULING_CL1108_MTR_NUPLAN_S06_FIRST_AND_CORRECTION.md | d590818d726949cd032d314f69f33d520aa8f184b1089213fa8c55e997683d9f
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_s06_20261213_1059 | bb4ba5153c9d7553b65f312526475057c06b116678c8ae5f57ab2241d622d44a
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_FORMAL_S06_END_20261212.md | c1005f967f5b507b91925f4e8cfa5398724e9fe0c405796f8a5c971c91ff9f50
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_K4_CERT_ZERO_GATES_S06_20261213.md | fb3b310705df54e5a37a14d33c94503686f69e2981226518f9507cfcecf2b368
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_27_NOISE_S06_END_20261213.md | d4e5f719f1a5683b4a8a01cae62cc8ffa30d4d489f5fc50a5f12d301a0ae127a
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\index_mtr_ledger.py | f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\mtr_binding.py | 4b299ba0e23fda3df407324ba2fe95353413e23f9126f803b25b866d00ba3ac3
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\preconditions.py | 57eeb7a5ec46fbfc7c38e03e119108e9628c361d450e47285f592e1a525281e3
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\packing_gate.py | 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\scoring_entries.py | c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\registered_scores.py | cf046893ca79156f15fa8f1ae7b65016f33ba54bf2b355f815c3a26c1ba9222d
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\bundle_s06_r2\candidate_01\wfledger\scoring.py | e0ebe722bf1861dc9e1d5b383eb99248f703571f7384df78f393dabba40b84ac
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\delta\delta_mtr_lock.py | d3d5cba62afcf58a692c9427fdfb954d6e21725a674359eeefd3e55fa401cec4
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\native06_pc.py | 594f1b6eef8f476a995ffdc4ffe9d075c8cb3fed474349bd89b28f64839f35f3
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_scoring_20261212\ACCEPTANCE_PLAN_SCORING.md | c425496af41111d8c5a08c2ede6ce1ecf54abf6527943044ebfae8ec057aa468
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3258_10.2.15.142\stdout.txt | d2e74cd8c992cc1d49114da0e5a76d51d301d1fc49dfee137326f7e30fe78b04
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\SHA256SUMS | 47ea1e2f467fd85c98745e4e8e2fa42b9faa759a9bf1d506181be66d47b54b72
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\ACCEPTANCE_PLAN_4090_CHECKS.md | 686611e57ed7168b177ff736f152e0ba97e05a42be0717f327ffd8dadc924846
C22 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b
N01 | nocode | Executor scope proposal, unexecuted interface, local work, readiness limits and decisions still needed
```
