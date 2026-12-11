# CL715 补充 01 验收计划（第一次在 241 上运行 K 计算之前写定）

**依据：** 补充 01 第 1 节五行与读法 CL716（`a0d1b29a…`）第 1–3 节。

**运行前已发生的一次：** `code\cl715_k_selftest.py` 在本机跑过一次（合成数据，14 项全部为真），在本计划写定之前，照实列出，不算验收。

**摘要：** 脚本与本计划的摘要在第一次服务器运行之前记入 `records\plan_and_script_shas_before_supp01_run.txt`。

**计算：** 每颗种子一次，在它的单行前向账本建完并与正式账本比过之后：`code\cl715_k_run.py` 写入 241 新目录 `b/s<seed>/k/`。三系统与跨种子的部分（K3 的三系统平均、K4 的最佳动作迁移与已存秩相关）在三颗都完成后另写一个脚本；它的摘要与本计划的增补在它第一次运行前记下。

**只读的已存结果（标签派生，读的文件逐个列入交付）：**

- 每颗种子打分的 `actions.csv` 与 `windows.csv`：种子 20261007 在 `cl151_scoring/out/`，20261008 在 `formal_s20261008/cl167/scoring/out/`，20261006 在 `formal_s20261006/cl182/scoring/out/`。
- 策略阶段的逐窗动作表 `policy_real_cl231/runs/own/actions/{G_direct,H_cv,P_del}_s<seed>.csv`。
- `policy_real_cl231/runs/own/report_P7.json`，提供已存的点值与带。
- 各种子的 `T1_B1.csv`，提供已存的 headroom 带：20261007 在 `cl152_desc/out/`，另两颗在各自的 `desc/out/`。

**不调用任何打分函数，不打开任何真值或标签文件。**

| # | 性质 | 检查（脚本、摘要见清单） | 对照值来源 | 必须通过的用例 | 改一处、必须失败的用例 |
|---|---|---|---|---|---|
| K1 | 逐动作 e（读法第 1 节；Top-1 序号不同照样算并计数） | `cl715_cert.e_per_action`，由 `cl715_k_run.py` 调用 | 两份账本的分片（`load_shard` 核 SHA） | `cl715_k_selftest.py` K1_identical_zero：相同轨迹 e = 0 | K1_shift_5mm：Top-1 轨迹平移 (3 mm, 4 mm) 的副本须给出 e = 5 mm；K1_top1_differs_computed |
| K2 | 逐窗最佳动作证书，含最佳为弃权的窗口；并列与收益取自已存评分表（`D_mm`、`best_swap`），不重算 | `cl715_cert.certificate` | 已存 `actions.csv`、`windows.csv` 与 e | K2_gap_above_certified、K2_abstain_certified | K2_gap_below_not_certified（收益差 0.35 mm < e 之和 0.4 mm 判未覆盖）、K2_abstain_not_certified |
| K3 | 各登记读数的界 b 与放宽后的带及读法（相对 0 与 Δ，严格大于） | `cl715_cert.agg3`、`reading_check` | 点值与带取自 `report_P7.json` 的 per_system（U、4_theta1、4_theta2、4_F_excess、4_F）与 `T1_B1.csv`（H）；Δ 取自 `report_P7.json` 的 `delta_mm` | K3_agg3_hand；K3_small_unchanged | K3_enlarged_changed：把一个窗口的界改大，使带的上端越过 Δ，须报读法改变 |
| K4 | 窗内成对动作里收益差不大于界的对数占比（保守算法：阈值取窗内最大 e 的两倍） | `cl715_cert.pairs_within` | 已存 `D_mm` 与 e | K4_known：已知小例子给出已知对数 | K4_fast_equals_brute：快算法与逐对精确算法在 e 全相同时给出相同计数；任一处不同即失败 |
| K5 | 三种分组下 e 的分布（描述）：满批或不满的末批、是否满批最后一行、动作类型 | `cl715_cert.batch_groups`、`quantiles` | 动作在窗内的序号 | K5_300、K5_256_all_full：已知分组的计数 | 同上用例的计数任一不符即失败 |

**另加两行（未列的性质）：**

| # | 性质 | 防的损失 | 必须通过 | 必须失败 |
|---|---|---|---|---|
| BIND | 已存评分表属于正式账本：每行 (window, a_type, o_slot) 与正式分片逐行相同，`top1_mode` 等于正式账本存的 Top-1；两份账本动作身份相同 | 拿错账本或错位的评分算界 | 全部相同 | 任一不符，`cl715_k_run.py` 停下（退出码 4） |
| REPRO | 由已存逐动作收益与已存策略动作，用 `agg3` 重算的点值等于已存点值（P7 per_system 的 R_swap、H_cv、G_direct、P_del 的 U，θ1–θ4，以及 T1_B1 的 H），相对差 ≤ 1e-9；全部窗口可打分 | 聚合方式或动作映射与登记的不同（要防的失误 (3)(4)） | 全部重现 | 任一不重现即停下（退出码 4），不算界 |

**判读：**

- 上述任一必须通过的用例不通过时，停下，不改脚本、不改对照值。
- 结果照读法第 4 节的表报告，由负责人读。
