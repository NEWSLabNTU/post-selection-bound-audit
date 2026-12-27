# CL1232 | 留出分组小格互补披露选择单 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 00:35 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 本次仅决定事后探索表的披露范围 [C03][C04][C05][N01]

留出分组尚未计算。本问题是在已见开发与 WOMD 分档、留出单对象总体后提出。三档 K 为 0–4、5–9、至少 10。计算仍按半径 30 m 和 F0 总误差差 E=S−N6，原收益 G=−E。既有主表比较、原样本及其权重、两类带、门槛和后续扩模型条件均不改。先完成和固定主表，探索只可共用同一次获准的处理过程。少于 30 窗或 5 个车辆日的格仅报覆盖，原限制更严则从之。以下选择不签署运行、留存或额外访问 [C01][C03][C04][C05][C06][C09][C19][C21][C23][N01]。

**已核风险。** 一档未达门槛时，已知总体，另两档的贡献和权重就可恢复第三档原权重均值。特定等权结构下，即使不公布贡献，覆盖数和另外两档均值也可能足够。若可换入子格过小，仅藏条件均值也无效，E 除以机会率 p 即可算回它。三个系统和系统均值之间也有同样的线性约束 [C04][C06][C09][C10][C18]。

**不能忽略的差别。** 有机会的非空小格承载全部非零差。无机会格 L=0 的 E 按规则恒为零，内部必须先逐系统验证。无机会格人数少时，E 为零不等于该格的加权占比也能公开。举例说明代价，已获准报告的另一外部集高档为 2218 个场景，其中 2214 个有机会。若仅按数量看，4 个无机会场景就可能让全表被收起。这个例子不外推留出分布，也不把车辆日门槛追溯用于 WOMD [C04][C05][C06][C10][C17][C18][C23][N01]。

## 独立意见及协调判断

CL1232 依 C12、C13 单独征询一次。C01 是问题全文，C10 是原答。C11 记录台北 00:31:25 至 00:33:30，claude-fable-5-2，正常结束，正文 3663 字节。未发送任何观测、分数或凭据。外部意见倾向收紧后的 B，以 C 兜底，强调非空有机会小格要连同该档 E 和带一起处理。原答把无机会格的结构零与可披露 p 一并考虑。我同意结构零的区分，但 p 和 1−p 可互推，原限制并未豁免小格权重。下表 B 是协调方待审的较窄选择，不完全等同于外部意见。未据答复修改程序 [C01][C02][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][N01]。

| 选择 | 预先固定的发布办法 | 证据及代价 |
|---|---|---|
| A　沿用已做合成核验的候选 | 任一 K 档不足，或任一档内非空有机会、无机会子格不足，三档只报窗、录制段和车辆日覆盖。否则保留正常比较。L 或速度内部任一非空构成格不足，跨三档抑制相应整个构成向量 [C09][C15][C16][C17][C18] | 简单，原差减和 E/p 反推路径在合成例中已被阻断。可能因少数结构零而失去整张表 [C06][C09][C17][C18][N01] |
| B　区分结构零，保留可审计的主问题 | 任一 K 档不足，或非空有机会格不足，全表退回 C。若唯一问题是非空无机会格不足，全表只保留覆盖、达标 K 档 E、G 和相应带。三系统与均值同进退，不发 p、条件值、构成、质量、贡献、共同日和其他桥接项。其余情况沿用 A [C04][C05][C06][C10][N01] | 协调建议。可保留核心比较。当前无该分支验收证据。采用前需对既有公开量和候选输出核互补恢复风险，按最终字节另审。无法证明安全则退回 C [C06][C09][C10][C18][N01] |
| C　只报许可的覆盖和状态 | 不发布任何探索数值。主表照原规定办理 [C03][C04][C05][C10][N01] | 可作默认退路，放弃本次分档效应证据 [N01] |

触发条件按输入侧支持和预先规则决定。任一求和核对失败、无机会窗出现非零差或主表未安全完成，停止探索、报告异常、不重开。披露条件不清走 C，不能临场重切或换估计量。未签前不启用任何选项。请负责人在阅后选择 A、B 或 C。本页与 Q6 计次单分别决定，二者均不构成正式访问令 [C03][C04][C05][C06][C09][C10][C17][C18][C19][C20][C21][C22][N01]。

```claims
C01 | sha | T5\cl1232_heldout_small_cell_review\QUESTION_CL1232.md | 185edb2f6f106512b2168ebcbcfc941c41a103bc506ba68bbc2c55ad3badfaa7
C02 | sha | T5\cl1232_heldout_small_cell_review\consult_once.py | 792e8625bfe1b9451905b50886bc383091ad45da54adc15dd70d05cbdc122fe0
C03 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C04 | sha | T5\cl1218_autobot_dev_scene_groups\LOCK_CL1218_DEV_GROUPS.md | cdafaf387d13dbe4e17263d9224170ab9e375937623de71e131726d23fbe45f4
C05 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C06 | sha | T5\cl1230_cl253_q6_interfaces\independent\REVIEW_CL1230_OFFLINE_r2.md | 62e25257dfac089f6d075a811e28aded7d5135f6d91932d983337833248ccab7
C07 | sha | T5\cl1221_scientific_consultations\PLAN_CL1221_API_r2.md | 68e2d973d3f84d07c48c9fc0d748ab0a2eeefac4373320aa0baf145ad4608d36
C08 | sha | T5\cl1221_scientific_consultations\stream_b_once.py | c9b147b6fafb948bc8dee0375a567e8fb7aebbbfccd554c16df06ffdfdaac617
C09 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\REPORT_CL1230B_r2.md | fbf8fb85456234997abee7d9a7234e346442a95be628c3d72b5101b16d237bfd
C10 | sha | T5\cl1232_heldout_small_cell_review\RAW_CL1232.md | 0ad7ff442230347ba67aafeccf39983f653090b346ee1a542c0a6159f93f85d2
C11 | sha | T5\cl1232_heldout_small_cell_review\CL1232_FIRST_RECEIPT.txt | 353337f1166ca9aaa235f51d57f3b4f13ec716d061d4178dd9998b509e32c4bd
C12 | sha | T5\cl1232_heldout_small_cell_review\PLAN_CL1232.md | 84dd7c82c1fe6b01cc7f4c757080bb32c9d1209eb370840248d793d975b667e8
C13 | sha | T5\cl1232_heldout_small_cell_review\CLAIMS_PLAN_CL1232.txt | 6f71b203c55b6fc3608a9fa62790a92638ce4439fada9c225a4b2a483024431d
C14 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\CLAIMS_REPORT_CL1230B_r2.txt | 2b4a547ef1028de6adc6eeae78fc508da46725525097fc17836d1a7d49621921
C15 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\CHANGES_CL1230B.diff | 0e7f3cf8c9233dcad30ce6883c806da3cbcc103a98eee089391c4b7d7fe137e4
C16 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\SHA256_CL1230B.txt | 4d241fb6a96bbad5e9c169e4d918d1cd20ddbf63d5eca1e33bc44633294b006f
C17 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\AFFECTED_01.txt | ecccb15be1ac56fd53ebbd3fbe4a87ada56ec3aca5b5baad9e590d23e89cb57b
C18 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C19 | sha | T5\cl1230_cl253_q6_interfaces\WALK_CL1230B_HO_MULTI_20261215_r2.md | 96aaefdfec25ca706fc768d0a7a260071540c2cee00343f4ebfb59d88c294475
C20 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_WALK_CL1230B_HO_MULTI_20261215_r2.txt | 3b4be7d17ee229712ae8bab12fbd6cdfe76e01f8dcbd8679c32b30859cdaf2f9
C21 | sha | T5\cl1230_cl253_q6_interfaces\EVIDENCE_CL1230B_HO_MULTI_20261215.md | 184f162637c7e8c47a2938489d337db92ad9b15cb91b3a2509d44502f35030c8
C22 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_EVIDENCE_CL1230B_HO_MULTI_20261215.txt | 9b0a5f98d95f53a93d89e364f7b948ebfdc6443e60eeba9ab971bb1e9efaa19c
C23 | sha | T5\cl1231_womd_groups\REPORT_CL1231_WOMD.md | cbac9b336f7d343ab89250e050cb12a992fa0dca2e73d5cc13cea07b518dda47
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
