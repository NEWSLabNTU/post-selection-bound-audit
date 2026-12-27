# CL1240 | MTR WOMD 08 主比较批组成 · 可行范围和工时，未执行 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:50 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 在何处停止 [N01]

已核。签署 B 第 8 行绑定附录 W 所在原件。本次复核原件摘要与签署相符。第 266–267、273、288–289、301、320–321 行规定，正式账本先行，证书是单行动作，沿用正式选择与支持，不用证书重拟。在 WOMD 本地按评估场景折拟合。不能把证书沿用同一选择的制度性结果写成实测零翻转。[C01][C02][C05][C06][C16][C17]

结论。按“任一步需要观测结果即停”的要求，已停在输入审查。没有抽窗、模型加载、重新前向、策略拟合、评估访问或部署。只读了代码、签署和既有动作计数。下文为可行范围与估时，需负责人核后才可执行。08 两段共 1,358 窗仍不并入，主比较暂不进入论文和台账结论。[C01][C02][C19][C21][N01]

## 逐步拆开输入 [N01]

1. 已核可做。用已有、获准的历史与地图，固定模型、动作键、候选顺序、槽位、坐标及帧定义，保留第 0 行 S0 和每个替换。正式批每窗按 128 行带实际尾批；单行路径每个动作独立。两侧首选均从完整 64 路概率取首最大，不从六路重选。第 62 行规定的 S0 特征按列比对，1–18 为上下文，19–21 为 N/100、L/100、锚点速度，22–27 为 NMS 返回次序的六个原概率，28 为全查询前二差，29–34 为首选在 1、2、3 秒的坐标，35–36 为六路终点坐标总体标准差。此步不需观测到的未来轨迹。缺列就报告不可核，不能拿通用读取器的替代特征补齐。[C01][C09][C13][C14][C15][C16]
2. S 选择。已有动作首选轨迹和本窗 S0 特征还不够。cl298_core.py 第 142–188 行先以预测与实测轨迹之差生成误差矩阵，排折后拟合校准和残差岭回归。第 99–133、274–300 行及 cl259_core.py 第 157–167 行以先验、候选位移、所选超参数在替换行中取首个最大。应用已拟合映射可以不看本窗实测轨迹，但形成该映射需要其他折的观测误差。当前没有可核准使用的本颗逐折映射与选择件。止于此，不构造代理排序。[C01][C09][C10][C11][C17][C18]
3. S 出手。额外需要外折的正则参数、先验尺度和阈值。门槛由内层留出收益选定，有限分值严格大于阈值才出手。没有这些固定值，不能由最大候选位移复原门控。L 为 0 时没有替换机会，与门控后主动放弃分记。不得把缺参数计为未翻转。[C01][C08][C10][C11][C12]
4. N6。第 62、301 行要求与 S 共享输入表示、分别拟合。cl298_core.py 第 306–343、353–379 行和 cl259_core.py 第 84–125 行使用排折残差拟合各速度层方向 v、步长基准 m、修正预测和内积，另需选定的 κ、α、门槛和层可用性。只有速度、层索引的输入和原始特征等可以直接比。没有相应参数就不能判最终修正量或出手变化。C-train 不是 C-eval 的可互换输入。未申请任何新访问。[C01][C08][C10][C11][C18][N01]

## 可行范围 · 候选轨迹与输入变化 [C01][C13][N01]

计划。沿用正式 08 清单原序号。L 为可换入对象数，切点 3。按editor.py 第 31–40 行的动作枚举规则，有候选时动作数为 32 + 31L，无候选时不超过 32。只汇总了既有清单的 n_actions，5,858 窗中 2,611 窗 L 为 0，307 窗 L 为 1–3，2,940 窗 L 至少为 4。建议共 64 窗，两大层各 32。低层再按 8 个无机会和 24 个有机会预分配，避免低层可比替换过少。低层总体按 2,611 和 307 还原权重，候选分布与无机会覆盖分开报。抽样规则为按原序号排序，Python 3.9 的 random.Random(2026121508) 依上述三层顺序各 sample 一次，无放回、不按偏差筛选。获准后先存抽样代码与清单，不补抽。[C13][C14][C19][N01]

每个候选用自身完整概率的首选，配对物理动作键，算前 30 帧每帧欧氏位移，给出每动作最大值和帧均值。逐窗报各候选最大值的分位数 50/90/95/99 与全窗最大值、首选序号变化数，分位数用线性插值。另列 S0 输入特征与原生输出差异。无候选只报 S0，非适用格不记为零。诊断不改正式证书选择。若以后获准比较真实翻转，任一选择或门控翻转只报数量与窗号，不算 W2。[C01][C09][C13][C15][C16][N01]

部署条件。08 正式清单来源为 139，241 测量需逐窗对上原分片摘要、检查点、历史特征、动作键及设备路径，否则混入跨机差异。优先复用核准的同机同字节凭据。GPU1 的有限验证不能替代 GPU0，CL1200 也没有签发本次双卡诊断。若无法绑定任一所抽窗或任一卡，停报缺项，不换窗、不自动增加正式批前向。逐机逐件核 SHA 后才谈部署。[C04][C07][C13][C16][C19][C20][C21][C22][N01]

## 时间估算与结果边界 [N01]

估计。低层有机会子层和高层原动作数和分别为 28,641、3,071,723。扣除每窗 31 个删除动作后，期望单行动作数为 8 + 24 × (28641/307 − 31) + 32 × (3071723/2940 − 31)，约 33,945。241 GPU0 历史证书段 16,824 行用 557.590 秒，约每秒 30.173 行。CL1239 三次单行格距前格记录约 0.19–0.22 秒，含逐格检查，非稳态。分别按每秒 30.173 和 4.5 行给出情景，单卡约 19–126 分钟，双卡理想均分约 10–63 分钟。建议预留双卡 90 分钟，装载和传输耗时另计。实际取决于抽中的 L、两卡负载和依赖；不是保证。等待批准，不预占卡。[C03][C13][C19][C20][N01]

上界推导。第 321 行 W2 = J(N6) − J(S)。令 D 为两种装批下同一臂最终轨迹的逐帧欧氏位移均值，单位 mm。按反三角不等式和相同场景权重，绝对变化不超过 D(S) 与 D(N6) 之和的加权平均。即使选择和出手均不变，若 N6 最终轨迹也移动，只用 D(S) 仍缺一项。仅当 N6 最终轨迹相同或有另证抵消时，才可只取选中轨迹的平均平移。若校准项改变须用最终轨迹，不能只用原生行。样本内界也不是完整总体的确定性界。当前翻转状态未知，不给 W2 数值或方向。[C01][C08][C10][C11][C12][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C02 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR_WOMD06_GPU0_THROUGHPUT_20261209_EN.md | 59bf3b922c919ea6bc85fccc2ba99738ac7718f93b9036628e35b0178ddb60ee
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\REPORT_MTR.md | 4362ca9a7fd56a29bdbd0c2530b8118adf6f6aa3825737b6a823aa9d3d3176ed
C06 | sha | T5\cl1177_nine_excluded_windows_closed_and_mtr_read_release_text\RULING_CL1177_NINE_WINDOWS_CLOSED_AND_MTR_DUAL_SCORING_TEXT.md | 083105e4efa7d1b8d1fa8dffb6ab6456938434a443ad49cda77a799d0750c932
C07 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C08 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 62556a4b3b28f9fd964525111444e2304d688f43511eddaa1a2c8808d06ac497
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C11 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C12 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C14 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C15 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\STATUS_CL1152.md | 167564a117b183d532cb5ce86f9411cad6dc1d6db2c84f61251aa9169d15506d
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\formal_LEDGER_s08.jsonl | 0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55
C20 | sha | T5\cl1239_mtr_position_length_241\CELLS_CL1239.txt | 9fbabc4f239651a30cda33a45f9f975413d302aeee121d532ea6a1273ec42510
C21 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C22 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
