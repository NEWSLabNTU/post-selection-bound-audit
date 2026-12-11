# CL788 补充 06 · 名次比例验收计划

Tier 1 - 输入扰动或分母算错会影响修订 04 的措辞。可凭本机历史缓存重算。
Action: none
写于 2026-11-30 15:19（台北时间）。

执行范围为补充 06 r4 的本机 CPU 统计。测量脚本、验收脚本及已验收缓存分别绑定下列摘要。最近一次补充 05 归档传输提供同一本机 tar。[C01][C02][C03][C04][C05][C06][C07][C08]

| 性质 | 检查脚本、口径和来源 | 通过例 | 单项变化拒绝例 |
| --- | --- | --- | --- |
| 随机流、窗口顺序和幅度 | 复用冻结生成器的原函数体，以 Wayformer 的 31 槽计数入参。全部缓存 `window_id` 的 UTF-8 字节序确定窗编号。N1 / N1b / N2 依实验号 1 / 3 / 2，按登记幅度顺序从 0 编号。[C04][C05][C09][C10][C17] | 三种流的冻结向量与独立 PCG64 实现字节一致。N1b 合位移范数为 √31·δ。 | 仅将幅度序号改成相邻值，由独立复算发现向量不同。[C01][C17] |
| 平移字段与未修改字节 | 以原 `shift_row` 核对有效历史的 xy、相应位置及最后位置，float64 加法后转回原 dtype。N1/N1b 测量使用同一操作的锚帧投影，对照冻结函数构造的完整历史张量。[C04][C05][C09][C18] | 目标和非目标变动字节在替身上与独立逐坐标实现一致。对 N1 / N1b 核算锚帧排名与冻结完整张量得到的事件一致。 | 仅改 ego 的一个坐标字节，由结果核验发现。[C05] |
| 排名、精确并列和无效锚点 | 在源 dtype 使用 CL133 写入器距离，锚点无效记 1e10，空槽位于压紧序列末端。比较实际动作的槽 1–31，不重排。[C04][C05][C21][C22][C13][C01] | 四个 I3 窗的原始 S0 皆为零违反。精确距离并列与两个无效对象的相对顺序允许。[C11][C12] | 对调一个实机窗中相邻的两个有效、距离不同的槽，判成违反。无效锚点与较近有效槽倒置也判成违反。 |
| 覆盖、动作与分母 | 正 L 窗的 N1/N1b 各 31L 次。N2 先占用槽后候选，一窗一物体一向量供原生、删除和替换复用。按缓存压紧删除和末槽追加的方式重现动作顺序。[C04][C05][C19][C20][C18][C13][C14] | L=2 且 31 槽时，N1/N1b 各 62 次，N2 94 个输入。L=0 时，N1 和 N1b 共零次，N2 保留 S0 与占用槽删除。 | 将一个方法的候选移入已使用的替换槽后继续算作同次动作的外部成员，替身的独立枚举结果会不同。 |
| 31 槽边界 | 正 L 窗的分母为对应实验的实际输入。外推事件以扰动后槽内最大有效距离与原槽外最小有效距离比较，N2 内推事件以扰动后槽外最小有效距离与原槽内最大有效距离比较。同时记录 N2 双侧扰动后的事件、扰动前事件及原先无事件的新增数。替换候选进入槽后，从本动作的槽外候选中排除。[C01][C23][C13][C04][C05] | 精确等距不计。无有效槽外候选时保留输入分母并记边界比较不可用。替身逐动作枚举复核两个方向和双扰动读数。 | 将一个最小候选距离改为略小于槽内距离，原本等距的输入变为越界。 |
| 表格与聚合 | 记录 2,915×10 逐窗行。以输入为权重计算总体份额，按有输入的窗口等权计算线性中位数、第 90 分位与最大值。L=0 独列。N1 的名次变化用严格更近的非目标对象数，距离并列共享名次。[C01][C04][C05][C14] | 回读独立验每组 2,915 窗、10 组、L=0 窗数、分子分母、分位数与 N1 名次变化直方图。 | 单改一窗的输入计数，动作分母身份拒绝，或改单元值触发汇总不同。 |
| 训练与开发写入器基底 | 读取已绑定训练计划的 `provenance_base_dataset`，和开发写入器代码 SHA-256 比较。记录训练入口的相应检查。[C15][C24][C16][C04] | 两个摘要由本机资料复算一致。 | 变更原训练计划任一字节即无法通过计划摘要校验。 |

测量归档、索引和分片按已存摘要校验。测试先核四窗与替身，再读全量缓存并生成新目录下逐窗 CSV 与 JSON 汇总。读回使用独立标量与聚合检查。[C04][C05][C06][C07][C14]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_06_CL788_RANK_RATES_r4.md | 2e2f825a6ce9e0c2e2dd21766eb09e45e99386ed8cf59cb8da5e200a8c32069e
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_SUPPLEMENT_06_CL788_RANK_RATES_r4.txt | 8ad114e249e0893c47ffb1e8b23272107e85cf7c9dbfff06dbcb4986d99f8fbc
C03 | sha | cl788_wayformer_ledger_stage_b/records/S06_STEP0_BYTES_RAW.txt | 5e6da2e73e589fa0a5841c69637694d0fc720ad938f32fad9e37db1d11d443fc
C04 | sha | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C05 | sha | cl788_wayformer_ledger_stage_b/records/check_rank_rates_s06.py | b55f7842ffbb238faf7d3ecda94fd0188de479c20b42093161ab305858c915d5
C06 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C07 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/history_cache.receipt.json | a6fff1c97bc58f37283d301a371b8d922f73e3456b803f881b66121bb6ba45ec
C08 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_RESUME_R3_RAW.txt | 76f1a61a9d0d111cbfe3c4209b0423f50b4156fce3f24d7287d5a87a1466bef1
C09 | sha | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C10 | sha | cl286_noise_controls_execution/SHA256SUMS_CL286.txt | 6dffe04bb0247e8f4b5c82b5cf04886f87ad540cd48cf577ed78d29b94a6bee6
C11 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C12 | sha | cl788_wayformer_ledger_stage_b/records/i3_r5_actual/I3_SUMMARY.json | 670bf6352a37b05b3852d37cae3306f61609fbf8ce2b8bd63e905b8282a0f44c
C13 | sha | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C14 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | 19ea1e283fa37e35fbc2012ec9e2ac3cb5451cd7c9eadf6ae85105c1da404f6b
C15 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/plan.json | c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0
C16 | sha | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C17 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "PCG64/SeedSequence [20261117,实验号,幅度序号,窗序号]"
C18 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C19 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 261 | contains "每窗 31L 次"
C20 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 265 | contains "重走全部原生、删除、替换"
C21 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 627 | contains "np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)"
C22 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 629 | contains "= 1e10"
C23 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 630 | contains "np.argsort(object_dist_to_center, axis=-1)"
C24 | line | cl447_wayformer_train_h5_build/code/run_full_wayformer_h5.py | 91 | contains "provenance base_dataset SHA mismatch"
```
