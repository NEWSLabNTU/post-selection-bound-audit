# CL436 发布字段白名单草案 r3
Tier 1 - 字段口径和公开范围可在正式访问前复核。
Action: read-only

本版取代 PUBLICATION_FIELD_ALLOWLIST_r2.md，补充 DESIGN_CL436_RESULTS_TABLES_r3.md 和 FIELD_INDEX_CL436_r3.md。[C12]文件名与键来自本地 dev33 静态写出。表中「可列」表示规格允许该 G 级叶子在身份、完结、逐格支持及遮蔽通过后进入发布表。当前的批准发布值栏均留空。CL436 候选仍待绑定复核。[C01][C02]

## 登记量 145

逐 seed × ε=0.01、0.1 m，键为 `joint/READINGS.json → n2["seed|ε"]`。输入账本方向为 original→eps。独立核对聚合身份、该 seed/ε、最终场景集与共享重抽矩阵，再核计数和端点的各自支持。候选中 `D_agreement_exclusions.support` 是全体重抽框 `n`，`H_vs_Hprime_spearman_support` 是同块 `L_w≥1` 的场景数，`within_D_agreement.support` 是有限相关数。[C01][C02][C03]

| 字段 | 候选叶子 | 公开条件 | 发布值 |
| --- | --- | --- | --- |
| 全体重抽框 | `D_agreement_exclusions.support` | 面向重抽解释核验 `n`，按全体最终场景重抽。可替换外的场景对排除事件贡献零 | □ |
| 可替换场景数 | `H_vs_Hprime_spearman_support` | 验证同种子同 ε；用此数作小格判断 | □ |
| 排除事件数 | `D_agreement_exclusions.point` | 经身份验证，整数且与已知支持相容时可列，包括合法零。该叶子未写出时标 NA 及原因 | □ |
| 排除计数带 | `D_agreement_exclusions.A98_of_counts` | 已核身份且可替换场景数 >4 时列现成 A98；支持未知标原因并扣住端点 | □ |

当全体场景数大于四而可替换恰为四，显示可核计数并遮蔽 A98。可替换为五且排除为零时，保留零，若已核身份和区间存在则可以列 A98。场景级数据禁止补写。候选调用 `addendum_cell(..., n)`，与发布判断的支持有差异。该差异在访问前交执行线处置。[C01][C02][C03][C08]

## 四组分散行

### 037–050 候选预算

候选文件 `seed/<seed>/SEED_AGGREGATES.json`，`items_1_8` 下按下表每个键读取 `mean, ci95, n`，按登记口径附有限场景值的 `median, q25, q75`。维度为 WOMD 验证、seed、signed/abstain 与预算量。单位 mm，逐场景等权、L_w≥32 内有限支持数为 `n`。登记描述控制。G 级叶子可列，经冻结第 1–8 项规则处理小格，并将失败 seed 的误差类值归档。当前无对应 `RESULTS.csv` 写出分支。[C02][C04][C05][C07][C08][C09]

| 行 | 键 | 发布值 |
| --- | --- | --- |
| 037 / 044 | `alignment_raw_D` / `alignment_abstain_D` | □ |
| 038 / 045 | `alignment_raw_U1` / `alignment_abstain_U1` | □ |
| 039 / 046 | `alignment_raw_U32` / `alignment_abstain_U32` | □ |
| 040 / 047 | `alignment_raw_Uall` / `alignment_abstain_Uall` | □ |
| 041 / 048 | `alignment_raw_U1_minus_D` / `alignment_abstain_U1_minus_D` | □ |
| 042 / 049 | `alignment_raw_U32_minus_U1` / `alignment_abstain_U32_minus_U1` | □ |
| 043 / 050 | `alignment_raw_Uall_minus_U32` / `alignment_abstain_Uall_minus_U32` | □ |

### 086–128 注释

同一 seed 聚合文件。按 WOMD 验证、seed、`in/out`、统计项与有规定的类型、历史档拆列。探索身份。每个概率或其差使用本叶子 `n` 作定义支持数，单位为份额或份额差，`mean, ci95, median, q25, q75` 按登记和小格规则可列。缺叶子时说明无可证实值。候选统计量的内嵌 `support` 是 150 门的文字类别。[C02][C04][C05][C07][C08][C09]

| 行，入 / 出 | `items_1_8.label_{in,out}_` 的后缀或单独路径 | 发布值 |
| --- | --- | --- |
| 086 / 106 至 092 / 112 | 依序 `selected_rate, main, matched, absolute, absolute_matched, distance, distance_matched` | □ |
| 093 / 113 至 095 / 115 | 依序 `type_VEHICLE, type_PEDESTRIAN, type_CYCLIST` | □ |
| 096 / 116 至 099 / 119 | 依序 `history_1, history_2, history_3, permutation` | □ |
| 100 / 120 至 103 / 123 | 依序 `swap_endpoint_hit, swap_hit_difference, distance_endpoint_hit, distance_endpoint_difference` | □ |
| — / 124–125 | 依序 `deletion_endpoint_hit, deletion_hit_difference` | □ |
| 104–105 / 126–127 | `grades_item8.<side>.signed/absolute`，等级与原因，支持来自相应 `matched/absolute_matched.n` | □ |
| 128 | `counts.{windows,L0,L_ge_2,L_ge_32,annotated,annotation_unresolved_ids,annotated_fit_windows,swap_abstention,deletion_abstention,annotated_fit_swap_abstention,annotated_fit_deletion_abstention}`，`census` 内的聚合计数及各叶 `n`。其他交叉支持若无聚合叶则待核 | □ |

### 129–140 噪声搜索

同一 seed 聚合文件，`noise.search["method|δ"]`，幅度键为 `0.1, 0.3, 1, 3`（米）。WOMD 验证、seed、方法、幅度各自保留。登记噪声控制，当前 `RESULTS.csv` 里讨论相关的三颗均值对应另一行 158，逐 seed 的 129–140 从以下候选 G 叶取。[C02][C04][C06][C07][C08]

| 行，N1 / N1b | 叶子 | 单位、支持与公开条件 | 发布值 |
| --- | --- | --- | --- |
| 129 / 135 | `P_bar.{point,A98,support,undefined_draws}` | mm，全最终场景。小格只留支持数 | □ |
| 130 / 136 | `rho.{point,A98,support,denominator_H_bar,undefined_draws}` | 无量纲；H̄ 为 mm，全最终场景。分母及带缺失分别留原因 | □ |
| 131 / 137 | `signed_gain.{point,A98,support,undefined_draws}` | mm，有符号，全最终场景 | □ |
| 132 / 138 | `worst_loss.{point,A98,support,undefined_draws}` | mm，损失幅值，全最终场景 | □ |
| 133 / 139 | `P_vs_H_spearman_replaceable`、`P_vs_H_spearman_support` | 相关点值，支持 L_w≥1。常量或小格缺值时随支持标原因 | □ |
| 134 / 140 | `aligned_max.{point,A98,support_L_ge_32,undefined_draws,item5_abstain_U32}` | mm，L_w≥32。U32 的 F95 等字段与 046 的同 seed/同支持/同抽样前缀对账后复用。缺 `aligned_max` 时支持待核，可用同一 seed 的 `counts.L_ge_32` 检查，禁止补造数值 | □ |

### 179–201 速度、加速度和时域 profile

候选文件 `seed/<seed>/PROFILE_AGGREGATES.csv`，写出字段为 `side,predictor,cell,time,stat,value,suppressed_small_cell`。维度为 seed、eval/train、P3（static/mid/high）或 P3×a0（dec/flat/acc）、`t10/t20/t30` 和下表统计键。单位 m，误差 e_x 为预测−实际，训练 u_x 为实际−CV。登记描述。每一格独立读取同键 `stat=n`，eval 单位为场景、train 为训练记录；≤4 时只留计数。按时刻使用源键和秒数双标。当前 `RESULTS.csv` 无对应 179–201 写出。[C02][C07][C08][C10]

| 行 | side / predictor / time | stat 及发布条件 | 发布值 |
| --- | --- | --- | --- |
| 179–184 | eval / top1 / t10、t20、t30 | 每时刻先 `mean,A95_low,A95_high` 再 `median`，每格附 n | □ |
| 185–190 | eval / mix / t10、t20、t30 | 同上，概率加权轨迹 | □ |
| 191–196 | eval / cv / t10、t20、t30 | 同上，profile 的 CV 定义 | □ |
| 197–198 | train / top1_e、mix_e、cv_e / 各时刻 | 依次 `mean,median`，各自带 n，点值 | □ |
| 199–201 | train / u / 各时刻 | 依次 `mean,median,hsm`，各自带 n，点值 | □ |

### Wrapper 交叉入口

候选为 `pair/<a>_<b>_cl168/` 与 `pair/<a>_<b>_cl176/`，普通对中两颗均过门才用于解释。另有 `pair/<seed>_original_eps<index>_cl168/`，N2 只列原始→受扰方向。CSV 主键 `table,item,direction,stat`，子层包括统计标签内的分层，取 `value,n_scenes,n_na_scenes`、据生效项定义取 `primary95_low/high,nominal9875_low/high`，状态取 `band_status,suppressed_small_cell,note`。BANDS 或 WRAPPER_VALUES 有同项时按同一身份、角色、支持和等级比对。RUN_CHECKS 提供阈值及对账元数据；要求同 stage 清单与 DONE，以及 joint 认可。[C02][C03][C08][C11]

| 规格行 | 表名 | 单位与支持 | 出版值 |
| --- | --- | --- | --- |
| 054–057 | CL168 `T1_H_consistency.csv`、`T2_D_within.csv` | 相关/场景计数，按全体、可替换或有限相关区分 | □ |
| 058–060 | CL168 `T3_oracle_transfer.csv` | mm 或比值，全部最终窗，方向有别 | □ |
| 061–072 | CL168 `T4_supplement_posthoc.csv` | 规格要求呈列的后设描述；份额、计数或 mm，按可替换、来源出手或全体分别取支持 | □ |
| 073–085 | CL176 `T1_effect_agreement.csv`、`T2_transfer_split.csv`、`T3_checks.csv` | 相关、计数或 mm，共同支持、L 档及方向分解各自保留 | □ |
| 145 对账 | N2 CL168 `T2_D_within.csv` 中 excluded scenes | 登记排除事件计数与可替换支持，CSV 普通带字段不能代替指定 A98 | □ |

## 来源与公开裁决

每一项先核版本和 run、seed、最终场景摘要及适用的矩阵摘要、阈值、方向、幅度与层级，再核唯一字段和支持、点值、区间、遮蔽、状态、许可。两个来源数值相同仍需比身份。任一项未证或冲突时该叶待核。主稿的 `RESULTS.csv` 选择写出代码证实存在的记录，四组分散行用以上各自 G 级候选文件。整份文件的 GLK 或 GK 分类涵盖该文件混合字段，不能把整文件作为公开许可。细粒度和每次重抽记录没有公开入口。[C01][C02][C03][C07][C08]

```claims
C01 | sha | RULING_CL436_TABLE_REVISION_02.md | 175727fa042c899824a29f71cd284a86715abadeeb11302da4fd5f0d5d06ae15
C02 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C03 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348
C04 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py | 319 | contains "SEED_AGGREGATES.json"
C05 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/items18.py | 122 | contains "type_"
C06 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/noise.py | 363 | contains "search_stats"
C07 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
C08 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/writers.py | 33 | contains "PROFILE_AGGREGATES"
C09 | line | cl197_womd_probe_stage1/statistics_core.py | 55 | contains "alignment_"
C10 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/item12.py | 196 | contains "PROFILE_AGGREGATES.csv"
C11 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 240 | contains "excluded scenes"
C12 | sha | RULING_CL436_TABLE_CITATIONS_03.md | 37e9606bfd3c04f88771d4bd168fbafd85335d363ec6f41f9c324c574aa4773b
```
