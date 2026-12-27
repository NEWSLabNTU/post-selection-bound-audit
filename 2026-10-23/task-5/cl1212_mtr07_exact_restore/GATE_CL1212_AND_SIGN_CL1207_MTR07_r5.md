# CL1212｜CL1207 签字单 r5　07 事先安排的排程暂停及恢复判据 [C01][C18]
Tier 3 - An invalid restart could compromise the designated run. Preserve the original and hold release.
Action: none

科研（9） · 2026-12-14 21:43 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**待签、未生效。** 按两条新指示整体替代 r4 的续跑阻断、等价性与损失条款。r4 和早期原件留档。现只收本机合成核验及静态修订，禁止部署、让卡、停续或新增数据读取。本次未改训练循环、科学登记或原签字件 [C01][C02][C03][C18][C19][C20][N01]。

SUPERSEDED-OK OWNER_CL1212.txt First and complementary owner instruction on exact checks and synthetic execution. C18 supersedes the timing only and is applied here [C01][C18].

## 1　登记原文与可认定的等价范围

**已核，正式 MTR nuPlan 训练没有要求全程逐位确定。** 负责人签过的设计页 r10 _r7 第 6 节第 129 行写明「“逐步损失一致”与“检查点状态一致”在正式训练所用的原核上不作要求」，同时要求「样本身份与次序、初始模型状态仍在正式配置上照原文验收」。确定反向的逐位验收限预定短段。签字排除的是 8.6 节。CL675 第 26–29 行、CL676 第 11 行、CL829 第 27 行与此相符。07 配置 deterministic 为真、benchmark 为假，两个自编注意力反向算子不受严格报错机制覆盖。种子登记身份与配置内绑定摘要相符 [C08][C29][C30][C31][C32][C33][C34]。

**裁定范围。** 两次训练各自走到同一轮的状态可能不同。本次要求从同一个已发布且副本核过的父件出发，恢复状态与续接的样本起点完全一致。符合下述两项才可记“该检查点的恢复状态和采样接续符合要求”。不得宣称与不暂停训练的以后损失、权重或最终模型逐位相同，也不宣称统计等效。撤销 r4 新加的连续训练对照要求，不另跑训练。续跑未经真卡逐位验证 [C01][C02][C18][C29][C31][N01]。

## 2　第一步之前的两项精确核对

**A　状态。** 离线从可信父件重新加载逐项算摘要，恢复进程用独立取得的实际对象比较每个键、类型、张量形状和字节。核对参数与缓冲、AdamW 参数组及按参数名定位的槽和计数、每组 LR、LambdaLR 完整进度与已完成轮步、AMP。正式 32-true 明确核对无活动缩放器。加载器生成器在还原后、创建迭代器前核。Python、NumPy、Torch CPU 和每张可见 CUDA 的随机状态在恢复后首次使用前核。各时点结果汇合到首步前一个决定。不得用父件数据填充实际侧，不得抽随机数或改训练状态 [C01][C04][C05][C06][C08][C14][C15][C16][C18][C23]。

**B　采样。** 07 训练不打乱，不丢尾批。按独立绑定的冻结次序、清单、顺序采样器、下一训练轮及批 0 验证既有前五批计划的 320 个身份。同步对照自然到达首批的 64 个实际编号，必须逐个等于 0 至 63 并与对应身份一致。后四批目前只能核计划，不能把尚未到达的 256 项称为实收。禁止迭代或额外预取。后续实际次序由既有暴露记录事后复核，无新增循环内关卡 [C01][C06][C07][C08][C11][C17][C18][C23][C35][N01]。

两项均在续后第一次训练前向前完成。缺证、不等或不能核实即在第一步前停报。放行后不设由损失决定的停点，不等待第五条，不拦第六批，不影响原训练自身的异常处理 [C01][C18][C23][C25][N01]。

## 3　损失只在事后报告

已核。CL829 新源码与训练入口分离。用已有 rank 0 记录，A 为停前末五个微批的损失，B 为续后前五个微批的损失。**S = median(|A₁|, …, |A₅|)，取五个损失本身的绝对值中位数，不作相邻差分。** 仅报告 (B₁−A₅)/S 和 (median(B)−median(A))/S，保留方向。没有逐条限制。限值未绑定，未运行、导入、编译或测试损失脚本 [C01][C06][C09][C10][C18][C22][C25][C37]。

独立 Codex 复审意见。1 和 0.5 可留为两项绝对比值的提示候选，严格大于才提示。1e−8 是与损失单位有关的近零候选，不能由 float32 精度推导。五条不足以标定误报率。尾批 40、首批 64 且样本不同，提示可能来自自然波动，也会漏孤立尖峰。负责人未定值，禁止自动采用。尺度不可用、字段缺失、非有限、门槛未定等只报无法判读。任何提示均不得控制训练、挑选检查点或充当恢复失败证据 [C01][C08][C11][C18][C25][C36][N01]。

## 4　合成验收与真实证据边界

已核。按计划、执行方工具顺序、执行前清单及回传逐件验 SHA。四项先记，随后仅运行本机 CPU 合成 fixture。23 个情形中 1 个匹配，22 个在指定差错处拒绝，退出 0。匹配件两侧各 22 项摘要相同，23 例观察快照前后不变。反例覆盖权重、缓冲、组序、槽映射与计数、学习率、调度、进度、精度、随机源、缺项、错轮、错清单、错键及首批错号与缺号。两路 CUDA 只用模拟字节。旧 11 项与 241 单项补测另见 CL1207A [C12][C21][C22][C23][C24][C26][C27][C28][C37]。

已核限制。未在真实入口联接，真实互锁、续跑和 GPU 状态一致性尚未实测。须由受信入口提供父件与独立参数布局、冻结前缀和实际清单，核对正式模型是否存在无优化器槽参数或非持久缓冲，不能以跳过不一致解决。首轮内把交权、实际首步前的 A/B 凭据、恢复时刻与结果、已有样本暴露和损失粗筛追加到同一记录。后补记录不构成第三道续跑阻断 [C01][C02][C04][C06][C18][C23][C24][C25][C35][N01]。

## 5　负责人拟签范围

只限 142 GPU1、20261007、a0001 至 a0002，为主线 Wayformer nuPlan 留出前向一次事先安排的排程暂停。决定在 07 任何验证或测试结果前做出，与结果无关，保留依据。登记外偏离如实披露，禁止写成基础设施中断。若前向先就绪且 07 未初启，本次例外作废 [C02][C12][C13][C18][C34][N01]。

原交权条件不变。另有签署与工程放行、7b、受保护构建、键与掩码及前向批准后，服务器互斥交接。保留请求、下一轮末完整检查点、父链、副本摘要与回执、受控停止、前向起止、终态和交还时间，凭同一父件续接。08 的 infoROM 依负责人裁定不单独阻塞，统筹放行及相邻 PASS、负责人亲口确认归还、完整 MIG 编号一致仍须同时满足 [C02][C12][C13][C18][N01]。

负责人拟签　同意本单限定的一次排程暂停与首步前两项精确核对。损失只作事后提示，判据定值另记。签署不代替工程放行 [C01][C18][N01]。

负责人 ______　台北时间 ______　签署摘要 ______　工程放行 ______　未使用 [N01]

```claims
C01 | sha | T5\cl1212_mtr07_exact_restore\OWNER_CL1212.txt | 9a0b32457008edee2ebbcdc27948d6328790f52f3e8a0b36369374e4d4d21f71
C02 | sha | T5\cl1211_mtr07_offline_gate\GATE_CL1211_AND_SIGN_CL1207_MTR07_r4.md | 937418205acf52cd36646b7867ca86e6cd60c3473d2c550a1bd704c48fb2ec33
C03 | sha | T5\cl1211_mtr07_offline_gate\CLAIMS_GATE_CL1211_AND_SIGN_CL1207_MTR07_r4.txt | 671f3409841c26a07a54f95c24b4ef2a4a9069cac493dd3a264f784295c11267
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\loss_guard.py | b149be42b0e2c6ff78fddc9fc11e77637f420ec7941136208a8718c87d4a73bc
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1211_loss_proposal\PROPOSAL_CL1211.txt | dd244b8d1d002b8d201b21b16b1d4cf8fde9ddc722add866cd8f5e610f63b98b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C12 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C13 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_samples.py | 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
C18 | sha | T5\cl1212_mtr07_exact_restore\OWNER_CL1212_POSITION.txt | 62371a3ad2df395e8602db15a50f866778d3ed52047b4599d83461e536900117
C19 | sha | T5\cl1212_mtr07_exact_restore\DISPATCH_CL1212_CL829_EXACT_STATE_AND_ORDER_r2.md | f44a3dcb4f5d7e4abef1cddbce8630855f2e86ebe9703dd0c6711f9170092538
C20 | sha | T5\cl1212_mtr07_exact_restore\CLAIMS_DISPATCH_CL1212_CL829_EXACT_STATE_AND_ORDER_r2.txt | 780b69d7bb79855ce16f1145036834f94a0d3936b8787e5b7efe498d0a97afab
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\PLAN_r2.txt | 336c5518296148d724236f6077ac5ef33c786d71ae5f465be93e7d5947b14c34
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\PRE_RUN_SHA.txt | 49bda9351888a3e7ea6c19d06711669e05d01d86c78dc79052f3a85de475be16
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\exact.py | 88d94da377ca314d7682729debbd0a984a11239e4cc2729dd9cc301ab21d2a92
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\fixture.py | f302ff0c7ccde82538bcca57f294179cc2ef863bf054ca05387f4c0d9a3aca27
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\loss_advisory.py | 94255b4e624e5a51f6cc7c7889491ba507e80ac8f625372b1b98223b487cd1cf
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\RUN.txt | e1c22dd7ddba9b129cad442369ec07ba4026ca5c3d05ef8ebf1a9ba4a2f1b0d7
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\match.json | cb75497d4ed5715ba80911e1a3c6323693f84e9bc74750ce2527e17db31df8f5
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\synthetic.pt | d9efa8bbe661cb01ccc08a0bcce706b095b19438ef6fdfbbbec00c7d37f4cfd7
C29 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C30 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C31 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C32 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
C33 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s07.json | fe64079c438703d312bc3c04faa39096af7c893f1c927524e514ea3636cd254d
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_ordered_data.py | 1030aa74f788115ad897733349e283f27bb0b393592597b3b0d9c1fa1d0c0396
C36 | sha | T5\cl1212_mtr07_exact_restore\CODEX_LOSS_REVIEW_EXTRACT.txt | 451c3da6a0613586161b102ccb3a2c5ca6e973943734b2a822cb9ce0938c4f60
C37 | sha | T5\cl1212_mtr07_exact_restore\SYNTHETIC_COMMAND_ORDER.json | 0150d35409cc22494d7acc6738fdacb03cf500a0ac65b97f2711ac502821c901
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
