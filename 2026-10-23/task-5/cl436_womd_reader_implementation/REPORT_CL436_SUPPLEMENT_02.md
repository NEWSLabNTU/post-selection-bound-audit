# REPORT_CL436_SUPPLEMENT_02 — 终审 20 条必须修复项的落实（未冻结）

2026-11-21（UTC+08:00）。派发 `cl453_reviews_gate_and_rulings\PROMPT_CL436_SUPPLEMENT_02.md`（`77b17b85…`），依据 `cl452_final_reviews\REVIEW_FINAL_DIFF_CL436.md`（`831757cd…`）。本报告只记录落实情况；**未冻结**，由审阅会话逐条复核。工作记录逐条写在 `SUPP02_NOTES.md`（每条：打开的代码行与规格行、决定、落实位置、替身覆盖）。

## 约束执行

- 没有用 workflow skill、子代理或多代理编排。
- 没有读任何评估真值、标注内容或训练集表的数值，真实提供者一次也没有构造或调用（全部运行的 `Boundary` 计数：`real_constructed = real_lookups = real_annotation_lookups = 0`）。CL429 的真实表一次也没打开：真实回执检查里 CL429 的计数直接用规格登记值代入，只核对评估与训练回执。读过的真实文件只有不含标签的：CL308 生产者代码与已有闸回执的结构、CL213 训练配置的字段名（`fields.max_epochs / train_batch_size / seed .value`），以及 CL211 回执里两个排除类别的名字（规格第 269 行已经登记了它们的个数）。
- 冻结核心与规格都没改。包里 40 个冻结成员与上一候选逐字节相同；新加的一个绑定成员是 `cl308ref/cl308_kernel.py`，它是 CL308 生产者原文件的逐字节拷贝（`87dd559b…`），只供替身做键控打分等价比对时执行，生产代码不导入它。
- 241：先跑 `nvidia-smi`；CPU 运行，`nice -n 19 ionice -c2 -n7`（普通 I/O 类里最低的一档，不用 idle 类）。没碰别人的进程，没删本任务以外的文件。ssh 记录编号 #990–#1072。

## 结论

20 条全部落实，没有哪一条被我判为与规格或冻结文本冲突（所以没有"不落实"的条目）。规格本身也没发现空缺或冲突，因此没有因此停下。全入口替身干跑（运行 19，部署包 `dev19.tar`）：1015 项检查，失败 0 项，详见"干跑结果"。

## 逐条落实（文件:行指当前候选；"替身"列是覆盖它的检查名，前缀省略 harness 文件名）

| # | 类 | 落实位置 | 替身检查 | 说明 |
|---|---|---|---|---|
| 1 | C | `provider.py:41-75`（`consume_attempt`：`O_CREAT|O_EXCL` 建 `run/ACCESS_<seed>.jsonl` 并 fsync，先于首次查找）、`provider.py:129,153,223,273`（scan / annotations 每个提供者只能用一次，合成侧另有进程计数）、`provider.py:177-195`（`RealProvider` 只收 `VerifiedRelease`，运行根须等于放行的根）、`seed_main.py:52-64`（`check_seed_order`：前面的种子都 complete、本种子无状态无访问记录）、`writers.py:164-176`（`run/STATUS.json` 原子替换） | `second_attempt_same_root_refused`、`out_of_order_seed_refused_before_access`、`run_status_three_complete_products_bound_one_access_each`、`real_refused_absent_unverified_mismatched` | 重复启动被拒时不改动先前那次的状态、访问记录与停止记录 |
| 2 | C | `release.py:125-246`（`verify_release`：运行根、种子顺序、不含标签的清单根，先核路径再算哈希；每项的 `CREDENTIAL_<item>.json` 信封核 item/status/带时区且不在未来的日期/证据摘要/逐种子项覆盖三颗；时间戳记录须含推送提交与裁定摘要；登记的检查点与科学冻结提交在证据里出现；规格与补充说明摘要；`CL308_ROOT_30.json` 30 组与种子封印；最终代码清单；三颗种子的配置摘要交叉绑定）、`release.py:307-331`（`match_manifest`：必需三段、噪声配置与封印、部署树、包外已载模块、第三方版本、配置输入都与最终清单一致）、`provider.py:78-104`（真实模式只核定位与标注的元数据） | `release_granted_verifies`、`release_code_manifest_matches_loaded_code`、16 个 `release_<variant>_refused`、`release_code_manifest_input_mismatch_refused`、`release_missing_stage_refused`、`release_granted_seed_*` | 替身模式下放行可选；给了就整套核对，并照样写 `run/RELEASE.json` |
| 3 | C | `receipts.py:58-180`（`roster_totals`、按各生产者的结构逐个解析 ROSTER/P/T/U/K/R/V/PSEUDOTRUTH/封印/CODE_PIN；P/T/U 要整遍历、期望等于计数等于本缓存的总数、种子无关声明、缓存绑定、与 pin 的生产者文件等价；K、伪真值要覆盖请求的种子；R、V、封印必须写明该种子；R 的通过标志须等于数值/覆盖/调查的结果；封印里的闸摘要、pin、登记检查点、正式账本、缓存、身份图都要对上；三颗种子同一 pin）、`seed_main.py`（噪声封印改为必需） | `gate_fail_R`、`gate_fail`、`receipt_mismatch`、真实回执 `real_cl308_gates_*` | 第三颗种子的 K、伪真值回执必须含 20261008（第二波须提供） |
| 4 | C | `preflight.py:51-232`（Stage-A 五个标记与 `DONE_inputs_shared` 逐叶复核；整个缓存超集的行、meta、NPZ 键与形状、掩码、有限值；`DONE_ledger_<seed>` 内容、头部种子/存储/批量/登记检查点、动作身份文件与缓存映射和每个分片的整数动作对账、dtype、形状、有限值、概率和 1e−6、首个 argmax 的 Top-1（含次序对照）；特征行；CL429 的种子、上游摘要、计数与每个 12b 叶的结构）、`noise.py:60-300`（CL308 超集分片，见第 8 条）、`scoring.py:55-57`（加权 ADE 前恢复概率和检查）、`inputs.py`（去掉 `header_seed`） | `stage_a_bad_artifact`、`drop_partition`、基线三颗种子通过预检 | 全部发生在提供者构造之前 |
| 5 | A/C | `provider.py:223-271`（源场景与 SDC 对定位与普查行；每个场景一个独立来源；恰好 30 个二值位；只有缓存且 30 位全真才走原生路径，核对中心目标、掩码、形状、有限值，只拷 30×2，随即释放缓冲）、`seed_main.py`（坐标只收缓存的合格窗口，其余返回坐标即停） | `missing_source`、`run_status_*`、合成提供者同一规则 | 真实提供者仍未运行（只审过代码） |
| 6 | A/C | `provider.py:273-311`（同一次打开的字节在内存里按 TFRecord 解析一次；每个相关场景必须有可信计数映射；畸形字符串按场景去重计数；只保留最终名单的场景；全部标注者、原样场景 ID）、`seed_main.py`（资格与上限之后才取标注） | 基线标注各项检查 | 同上 |
| 7 | A | `items18.py:51-71`、`census.py:14-31`（预检：有效当且仅当距离有限，无效为 null） | `cl197_all_fields_boundary_*`、`boundary_defined_count_*`、`null_distance_case_exercised` | 替身里有出向无效与全部外部候选无效的场景 |
| 8 | A/C | `noise.py:60-300`（`Seal`：10 个分区齐全；清单按路径字节排序且唯一；身份图按独立 UTF-8 词典序，w 为秩，缓存映射、折、正式分片、计数与空的资格前字段；头部整字典比对；索引行 w/k/L/n_rows/q/缓存摘要与零行约定；分片文件名、限定路径、索引与清单的 SHA 和字节（无回退）、n_batches；LAUNCHES/RUNS 对 pin；30 组根；封印分区计数；每个分片的字段、dtype、形状、有限值、首个 argmax、N2 键与 dtype、对齐前缀，全部在准备阶段对整个超集做完；运行时再按摘要读一次） | `drop_partition`、基线噪声各项、`keyed_scorer_noise_rows_*` | 缺分区即停，不再按"整体不可用"处理 |
| 9 | B | `writers.py:58-68`（`addendum_cell`）；用在 `noise.py:412-440`、`item12.py:108-118`、`arms.py:146`、`item11.py:43-45`、`joint_main.py:382-425`；冻结包装器的带在 `wrappers.py:196-200` 抑制；`seed_main.py:263-268`（闸端点与 CL197 各字典、历史分位点）；`arms.py:126`（去掉 `_acted`）；`item12.py:180-183`（偏差交接只留 E、T 与个数） | `aligned_small_cell_count_only_*`、`12b_E_T_T_over_E`、`arms_independent_kernel_gains_*`（检查无 `_acted` 列）、`cl197_all_fields_*`（≤4 时的抑制状态） | |
| 10 | B/C | `environment.py:56-120`（核心转储为 0 且进程不可转储；无活动 swap；单线程、无 GPU、nice 19、I/O 最低普通档或 idle；任务根内的 TMPDIR 与 `-B`；磁盘预算与 /mnt/evo 70 GB；可用内存）、`seed_main.py:312-326` 与 `joint_main.py` 的最外层兜底（只写有界的类别与阶段）、`writers.py:220-236`、`writers.py:105-135`（写前查容量、fsync、失败删掉半成品）、`entry.py:28-44`（rc 0/4/3/5/7/1）、`arms.py:114`（只走进程内打分） | `environment_breach_refused_before_access`、`return_codes_3_4_5_7_1`、`stop_record_labels_only_*`、`stop_record_bounded_labels_only` | 241 没有 swap（ssh #990） |
| 11 | B | `seed_main.py:67-84`（第一颗种子写一次 `run/RELEASE.json`，后面的种子核对它）、`writers.py:23`（去掉 `RELEASE_<seed>`） | `run_release_record_once_by_first_seed_release_cohort`、`no_per_seed_release_copies` | |
| 12 | A/C | `joint_main.py:40-108`（`Products`：三颗 complete 且 `products_sha256` 等于各种子的 `SHA256SUMS.txt`；必需产品都在清单里；每次读取都对解析的那份字节算哈希）、`joint_main.py:110-170`（逐字的名单、规范键网格、一一对应的 ID 映射、store 偏移、窗口量）、`joint_main.py:173-300`（名单/映射/普查相同；矩阵摘要与重新生成；前缀回执重算比对；每个 CL168 比较四个来源摘要；`verify_stage` 要求恰好那些文件；`check_triplet` 从三个封存来源读回阈值；m_mm 的参照来源；CL176 从封存的 T3/T4 用唯一选择器取值） | `joint_without_three_statuses_rc7`、`tamper_unbound_edit_stops_rc7`、基线 joint 完成、`positive_tie`（rc 3） | 单个或两颗完成时不再出 DONE |
| 13 | A | `step1a.py:41-97`（`join_source`：种子、账本角色、类型、真弃权、源账本上的正最大值与并列数、源与目标两端 ID、目标账本与幅度）、`step1a.py:119-205`（只用通过的种子作来源与目标，保留每条存活方向，汇总要两条通过的入向来源）、`readings.py:310-322,514-555`（完整性停时压掉复测句、记下未发的见证与需调查的 R、清过的值标"第 10 项不完整、不作判读"；原始账本或赢家受牵连时暂停全部判读） | `two_pass_T_*_NA_one_passing_source`、`two_pass_Q_*_retained`、`two_pass_failed_seed_archived`、`tamper_*_counts/stop_status/retest_suppressed/original_implicated_hold`、`retest_integrity_stop_suppresses_and_records_witness` | 原先期望失败种子参与迁移汇总的那项检查已改成与规格一致 |
| 14 | A/D | `wrappers.py:282-289`（CL168 返回普通路径的两条定向序列）、`step1a.py:99-117`（逐抽取比较比值与分子、定义状态，容差 1e−9，不一致即停）、`wrappers.py:132`（出向 ID 不一致即停）、`wrappers.py:366-399,469-480`（B7 R² 独立重建含 NA、两项秩普查计数、第 085 行两个计数对封存的 T4） | `step1a_prefix_series_both_paths`、基线 CL176 完成 | |
| 15 | A | `item12.py`（12a 点值行的 `*_sum` 存总和）、`noise.py:432-456`（搜索 ρ 的逐抽取分量）、`seed_main.py:300-305`（`RATIO_COMPONENTS.csv` 带名单与矩阵摘要）、`joint_main.py`（`STEP1A_COMPONENTS.csv` 同样）、`readings.py:369-420`（第 158 行列举登记的键，给均值或显式 NA） | `row158_registered_keys_mean_or_NA`、`row158_scalar_statistics_included`、`step1a_every_draw_component` | 替身里第 125–142 行的同类过滤已删，改由 `row158_independent` 独立列举 |
| 16 | A | `readings.py:41-60`（从冻结文本取登记句）、`readings.py:88-98`（按通过颗数的标签与 NA）、`readings.py:131-160,190-300`（各行加档案状态与两颗通过标签、缺行发 NA 行、CL197 四分位与中位带、12a 第 163–178 行、描述读法与偏差读法用登记句、零通过的偏差记 NA）、`readings.py:653-660`（预测计数加方向数） | `cls_literals`、`two_pass_*`、`one_pass_*`、`zero_pass_*`、`forecast_*`、`row002_registered_criterion_separate_from_bitwise` | |
| 17 | A | `receipts.py:182-260`（登记的总体期望写成代码常量，配置里的登记值必须键齐全，真实模式必须等于常量；轮数与批量取自按摘要绑定的逐种子训练配置；CL429 记录数与高速格对账；第 002 行登记准则与生产者的逐位检查分开写） | `registered_incomplete`、`epochs_changed`、`registered_mismatch`、`population_complete_registered_expectation_incl_cl429`、`real_population_receipts_*` | |
| 18 | D | 各 harness 的 `close()` 改为绝对容差；`harness_s02.py:items_full`（自算 CL197 全部字段：n、均值、两端、中位数、四分位、中位带、抑制状态；比值与前 5% 份额；闸）、`harness_extra5.py:check_12b`（12b 两端与未定义状态） | 本身即检查 | |
| 19 | D | 生产：`readings.py:181-190`（W 恒等式三层不成立即停）；替身：`harness_s02.py` 的 `w_identity`、`arms_kernel`（替身自己组装输入调用绑定内核，逐场景比对各臂收益与逐折选择）、`keyed_scorer`（CL308 独立数组打分器 vs 生产打分，按键比对）、`step1a_all`（全部 20,000 次抽取）；完整字节的字面比较；缺读数即判失败 | 本身即检查 | |
| 20 | A/D | `item11.py:14-34,53-63`（倍数整数秩上的精确跨度检验） | 本地单元测试；`large_cohort_checks` | 上一轮已完成 |

## 替身新增的真实形态

对照 CL250 Stage-A 写入器、CL308 生产者代码与 CL429 表写入器，逐项补齐（详细清单在 `SUPP02_NOTES.md` 末节）：

- **CL250**：无效锚点的 `current_distance` 为 null（外部候选与出向对象；有一个场景全部外部候选无效）；缓存行与 meta 的 `status` 为 `cached`、`t1` 标志；完整 NPZ 键集（含 L = 0 时长度为 0 的候选数组）；`DONE_ledger_<seed>`；账本头部带登记检查点；Stage-A 标记与 `DONE_inputs_shared` 的产物映射；`INPUT_SUMMARY.json` 放在正式根下。
- **CL308**：身份图按词典序（w 与存储顺序不同）；零行索引条目（file/sha 为 null，bytes 0，无 n_batches）；分片名取缓存 NPZ 的文件名；头部逐字段；LAUNCHES/RUNS；清单按路径字节排序且带 seed/method/a/amplitude_m；封印的分区计数（zero_count 只在大于 0 时出现）；ROSTER/P/T/U（含多余计数器）、K、PSEUDOTRUTH、逐种子 R（其中一颗需要并已解释调查）与 V、CODE_PIN。
- **CL429**：自己的种子、上游 RECORDS 摘要、记录数等于 P3 三格之和、`n_fast`、`error_field`、与 NPZ 相同的切点；a0 格包含在 P3 格内（不能估计 a0 的记录不在任何 a0 格）；一个空格（只有 `{'n': 0}`）；一个小格（个数、均值与 small_cell 标记，无中位数与半样本众数）。
- **总体**：CL213 格式的逐种子训练配置；含 CL429 计数的完整登记期望。
- **放行**：凭据信封、时间戳记录、`CL308_ROOT_30.json`、代码清单、运行根、不含标签的清单根；16 种拒绝变体。
- 原先就有的形态照旧保留：重复与缺失的 ID、非 ASCII ID、非有限值、只有一颗或两颗通过的种子。

## 干跑结果

241 `/home/thsxw/cl436_womd_reader/harness_19`（部署目录 `dev_19`，就是本候选的部署包），`python -B -m standin.harness`，rc 0，墙钟 46 分 42 秒，最大常驻内存约 876 MB。证据 `exec/STANDIN_EVIDENCE_19.json`，SHA-256 `24642f1cdf47f7493c6cc7050b2660a9581451e570e96734fb4143082d4810f2`（241 上与本机一致）。

| 类 | 检查数 | 失败 |
|---|---|---|
| Boundary | 4 | 0 |
| Receipts/Scalar | 211 | 0 |
| Fit/Annotations | 198 | 0 |
| Pair | 136 | 0 |
| Draws | 67 | 0 |
| Placebo/Profile | 84 | 0 |
| Arms | 13 | 0 |
| Step 1a | 31 | 0 |
| Noise | 190 | 0 |
| Literals | 20 | 0 |
| Census/Forecasts | 61 | 0 |
| **合计** | **1015** | **0** |

步骤错误记录为空（所有分步都跑完）。走生产入口的队列 23 个：基线、各停止分支（`cap_fail`、`empty_final`、`unrecognized_failure`、`missing_source`、`receipt_mismatch`、`gate_fail`、`gate_fail_R`、`control_fail`、`population_mismatch`、`registered_mismatch`、`registered_incomplete`、`epochs_changed`、`stage_a_bad_artifact`、`drop_partition`）、`positive_tie`（rc 3）、`n2_zero_Hprime`、`repeat_bitwise_only`、两颗/一颗/零颗通过、`release_granted`、600 场景的 `item11_large`；另有在已完成的运行根里重复启动、乱序种子、环境违规、缺三颗状态的 joint 四个分支，以及 6 个篡改夹具（含未重新绑定摘要的编辑，rc 7）。每个停止分支的类别与阶段都与期望一致，停止记录只含 `stage` 与 `category` 两个键。16 种放行变体全部按各自的理由被拒（摘要不符、缺裁定、提交号格式、缺项、未绑定配置输入、时间戳未写裁定、信封状态、未来日期、种子覆盖、检查点证据、30 组根不全、运行根不符、清单根之外、种子顺序、与受保护位置重叠，另有代码清单输入不符与缺必需段）。全部运行里真实提供者的构造与查找计数都是 0。

真实回执（241 上的只读、不含标签的文件）：三颗种子的 CL250 控制回执都按新的第 002 行准则通过；第 269 行的真实评估与训练回执在真实模式下与登记常量逐项相符（20261006、20261007，用各自按摘要绑定的 CL213 训练配置 `9dd4e6ea…`、`78d0f562…`）；CL308 第一波的 ROSTER/P/T/U/K/PSEUDOTRUTH/R/V/CODE_PIN 都在，`passed` 都为真，绑定器在第一个缺失的回执处按设计拒绝（20261006、20261007 缺 `SEED_SEAL`，20261008 缺 R），说明这一步在真实封印产出之前还不能完成。

迭代过程：运行 16 发现生产的一处错误，A:464 的三种情形后面还有说明句，取登记句的函数据此误停，已在 `readings.py` 改为只取前三种情形；运行 17 发现 12b 严格带在有抽取无定义时正确地写空，而替身期望的是数值，替身已改为比较定义状态，另有几处替身期望仍是旧格式，也已更新；运行 18 剩三项替身期望还是旧的英文读法片段，已改为逐字比较登记句。运行 18 与运行 19 之间生产代码没有变化（只改了 `standin/harness_extra2.py`）。

## 新冻结候选

`exec/stage/dev19.tar`，SHA-256 `af8ee6186b806db1f77ff2caf3f438e1ad667fa62f57bcda506753a96ed0a600`；逐文件 SHA-256 见 `CODE_SHA256SUMS.txt`（同时写在 `exec/stage/dev19.tar.sha256`）；`FREEZE_CANDIDATE_CL436.md` 已更新。**未冻结。**

## 需要审阅者注意的判断

1. 第三颗种子的 CL308 回执：我要求 K、伪真值回执覆盖请求的种子，身份图的 `formal_shards` 含 20261008，封印的 `gate_receipts_sha256` 含 `R_20261008`、`V_20261008`。第二波若沿用第一波只含两颗种子的 K 或身份图，读取会在访问前停下。
2. ROSTER/P/T/U 的摘要必须列在 `CODE_PIN.json` 的 `gate_receipts` 里（第一波 pin 的写法），这是"共享证据的 pin 等价"的落实方式。
3. 有活动 swap 时停下（241 没有 swap）；没有用 mlock，因为内存锁上限不够覆盖打分的临时数组。
4. 前缀序列比对用 1e−9 的绝对容差（两条路径的矩阵乘法顺序不同，逐位相等不能保证）；定义状态要求完全一致。
5. 替身模式下放行可选，便于多数停止分支；给了放行就走完整核对。真实模式没有放行在 `release` 阶段停下（rc 4），不写访问记录。
6. 重复启动同一颗种子（访问记录已存在）时只返回 rc 4，不写停止记录也不改状态，保留第一次的记录原样。
7. 真实回执检查：CL308 第一波封印尚未产出，绑定器读到第一个缺失回执即按设计拒绝；CL429 计数没有从真实表读取。
