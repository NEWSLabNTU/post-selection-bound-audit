# 执行任务 CL v0.69.1：STAT-INFERENCE 合成验证 20 格正式运行（云端电脑，纯合成环境）

状态：DRAFT_FOR_APPROVAL，修订 r2（10/28 22:07 按用户意见加入三处执行规则：串行、逐格身份绑定、执行错误与统计否决分开；统计判据、白名单、基线复现规则不变）。本提示替代 CL v0.69（ae2e8f1b…）；v0.69 的三处错误已修正：「其余 18 个组合」应为 19（本版改为含基线重跑的 20 格）、否决范围被无依据收窄到两个情景、未提供 `--confirmation-manifest`。
启动条件：用户粘贴行「批准 CL v0.69.1：传输白名单与云端合成运行」。未见该行不传输、不运行。
依据：`SYNTHETIC_DGP_SPEC.md`（2d0a99ec…）；用户 10/28 21:14、21:39、21:54 三次裁定；审查方对三份原件的核对（研究日志 §47.16–§47.17）。

## 0. 边界（全程有效）
- 只在云端电脑的纯合成环境运行。唯一真实元数据输入是 §1 的 `confirmation_recordings.csv`（确切 SHA 版本），只经 `--confirmation-manifest` 读取，用途限于读取冻结的 vehicle/date 依赖结构与核验来源。该文件含 recording_id、archive、selection_sha256 等登记列：**不得据此查找、下载、解压或读取任何 confirmation 数据**；不访问 `split_registration_v2` 的其他文件；不连实验室服务器；不读任何轨迹、模型结果或其他真实数据。
- 不改 `synthetic_validation.py`、`stat_inference.py`、`SYNTHETIC_DGP_SPEC.md` 的任何字节；不改 DGP、阈值、种子、规模；不为通过门改数据生成。只允许新写一个调度脚本（§3）。
- §4 的判定规则在结果产生前固定；执行方只抄录数字与规则结论，不写「通过统计门」；超线时只登记，不解释原因（查因由审查方与用户另行安排）。
- 「执行错误」与「统计否决」分开处理：输入 / SHA / 退出码 / 输出完整性不符，或基线 DIFFERENT（§5），属执行错误——停止启动后续组合，保存已有结果并报告，不补造、不重试改参数；V1 超线（§4）属统计否决——只登记，按预先固定的顺序继续完成剩余组合。

## 1. 传输白名单（传输前后各核一次全 SHA，不符即停）
| 文件 | 本地位置（`NL` = `D:\Codex\NewsLab RTX5090\数据集`，`PR` = `NL\pretraining_readiness_2026-10-21`） | SHA256 |
|---|---|---|
| `synthetic_validation.py` | `PR\code\` | `e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a` |
| `stat_inference.py` | `PR\code\` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df` |
| `SYNTHETIC_DGP_SPEC.md` | `PR\` | `2d0a99ecd7aec1cd5872207d773f6dc5c0e6ba14282fa7164f2d45763d98f0ed` |
| `synthetic_iid_null_formal.json`（登记基线，只作 §5 比对） | `PR\` | `f42b3d99aa1ee9d457c2bacb925e844ec28d4b7ffe89fa34a87bdbbd298757ea` |
| `confirmation_recordings.csv` | `NL\split_registration_v2\splits\` | `e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494` |

只传这五个文件；放入云端 `WORK\inputs\`（`WORK` 由执行方选定并记录）。两份 `.py` 必须同目录（`synthetic_validation.py` 以 `from stat_inference import …` 导入）。

## 2. 运行前检查与环境记录
- CSV 输入检查（在调度脚本中做，不改冻结脚本）：数据行 243；列含 `city` 与 `vehicle_day`；`vehicle_day` 唯一且为 243；城市计数恰为 boston 21 / las_vegas 141 / pittsburgh 19 / singapore 40 / 未认证 22，无其他城市；每个 `vehicle_day` 含 `_veh-`；按 `split("_veh-", 1)` 解析得 86 个日期、27 个车辆编号；`split` 列全为 `confirmation`。任一不符即停。
- 写 `RUN_ENVIRONMENT.json`：python 版本、numpy 版本、平台与 CPU 数、主机标识、`WORK` 路径、五个输入的路径与 SHA、调度脚本 SHA、开始时间。环境信息直接记录，不从结果相同反推。

## 3. 调度规则（随机流语义，运行前固定）
- 调度脚本 `dispatch_v0_69_1.py`（新写，交付时登记 SHA）：每个组合一个独立进程，命令行固定为
  `python synthetic_validation.py --output WORK\out\<scenario>__effect_<effect>.json --confirmation-manifest WORK\inputs\confirmation_recordings.csv --outer 2000 --replicates 10000 --scenarios <scenario> --effects <effect>`
  `<scenario>` ∈ {iid_normal, iid_heavy_tail, skew_shared_j0, sparse_swap, vehicle_date_dependence}，`<effect>` ∈ {0.0, 0.005, 0.01, 0.02}，共 20 格。
- 语义（登记）：外层 PCG64(20261022) 在每个进程内从种子起点开始；内层索引束由脚本默认的 PCG64(20261021) 建立。组合间共享随机数结构，20 格**不是**彼此独立的实验重复，汇总与解读不得按独立重复处理。
- 顺序：先单独运行基线 `iid_normal × 0.0`，完成 §5 复现检查并判 REPRODUCED 后，才启动其余 19 格。**全程串行，最大同时运行组合数为 1**（本轮不做并行资源标定）；19 格按固定顺序：情景按 §3 第一行列出的次序，情景内效应按 0.0 → 0.005 → 0.01 → 0.02。
- 输出目录 `WORK\out\` 必须是本次新建的空目录；某格的目标输出文件若已存在即停，不覆盖、不续用旧结果。
- 每格登记（`DISPATCH_LOG.jsonl`）：命令行全文、开始/结束时间、退出码、输出文件 SHA。
- 每格完成后立即做身份与规模检查：进程退出码 0；JSON 可解析；`results` 恰有一项；`results[0].scenario` 与 `results[0].effect`（按解析后数值）与本格调度任务一致；顶层 `schema_version == "synthetic-validation-v1"`、`outer_seed == 20261022`、`frozen_city_counts == {boston 21, las_vegas 141, pittsburgh 19, singapore 40, 未认证 22}`、`formal_scale_completed == true`；`results[0].outer == 2000`、`results[0].bootstrap_replicates == 10000`、`results[0].bootstrap_index_sha256 == 9161af3c87954a6b477de3df54f853ae1a08bcf4f027dae50210f45657074e70`；字段齐全（`all_four_usable`、`family_noncoverage_rate`、`family_noncoverage_mcse`、`family_false_positive_rate`、`mean_marginal_interval_width`、`elapsed_seconds` 均存在）。以下**不是**格式错误，是要报告的结果：非基线格的 `all_four_usable < 2000`；非零效应格的 `family_false_positive_rate` 为 null；完全不可用时 `mean_marginal_interval_width` 为 null。
- 上述任一检查不符、进程非 0 退出或输出缺字段 → 执行错误：不再启动后续组合，保存已有结果，报告；未完成的格在 SUMMARY 中标「未运行」或「失败」，不得呈现为 20 格齐全。索引 SHA 一致只说明索引束一致，不证明其他；不一致不预先归因。

## 4. 判定规则（结果产生前固定；不改 DGP 与阈值）
- 真值定义：四个参数在五个情景下的真值均为 `effect`。依据：估计量为城市加权均值之比，权重 n_c/N 使之等于全日平均；`skew_shared_j0` 的 0.02·(b − b̄) 每次生成在全部日求和为零；其余噪声在给定 B 与登记结构下均值为零；`vehicle_date_dependence` 的真值是对车辆/日期潜变量取平均的边际目标。脚本第 105 行按 `effect` 判覆盖，与此一致。
- 正式量：效应 0 格——`family_noncoverage_rate`（退化重抽计为失败，分母 2,000）为正式比较量，`family_false_positive_rate`（分子跳过退化次）并报，两者分开命名；非零效应格——只报 `family_noncoverage_rate` 与 `family_noncoverage_mcse`，不设阈值；`all_four_usable` 每格并报，分母始终 2,000。
- G1 基线：新基线 `iid_normal × 0.0` 的 `family_false_positive_rate ≤ 0.0646201915` 且 `all_four_usable == 2000`（等价于该 JSON 顶层 `independent_finite_variance_release_gate_passed == true`）。
- V1 保守否决（本次结果产生前明确采用的保守验收规则，不是旧条款字面推导。理由：`iid_normal`、`iid_heavy_tail`、`sparse_swap` 在给定 `city_levels` 后日级创新为独立抽样；`skew_shared_j0` 含 0.02·(b − b̄) 的样本中心化耦合且噪声与 B 相关；因此 V1 不依赖独立性条款，把三个非基线情景的零效应格一并作为保守否决检查）：`iid_heavy_tail × 0.0`、`skew_shared_j0 × 0.0`、`sparse_swap × 0.0` 中任一格的 `family_noncoverage_rate > 0.0646201915` → 登记统计否决（暂不放行、待查因），**继续按固定顺序完成剩余组合**以得到诊断矩阵；不改参数、不重跑挑结果、不以其他格的结果抵消该否决；超线不等于代码 bug，不反向调 DGP。
- `vehicle_date_dependence` 四格：只报告；超线为预期风险信号，不判放行。
- 非零效应 15 格：只报告，不临时增加阈值。
- 整套结论只由 G1 与 V1 按上述规则逐条给出。各 JSON 顶层 `independent_finite_variance_release_gate_passed` 抄录但不作整套判据：含基线的单组合运行为 true/false，不含基线的为 null。

## 5. 基线复现检查（新基线 vs 登记 `synthetic_iid_null_formal.json` f42b3d99…）
- 解析两个 JSON 后比较（不比较文件 SHA、JSON 排版与键顺序）：
  (a) 必须精确相同：顶层 `schema_version`、`outer_seed`、`frozen_city_counts`、`formal_scale_completed`、`independent_finite_variance_release_gate_passed`；`results[0]` 的 `scenario`、`effect`、`outer`、`bootstrap_replicates`、`all_four_usable`、`family_noncoverage_rate`、`family_false_positive_rate`、`bootstrap_index_sha256`。预期两种率均为 0.0305、`all_four_usable` 为 2000。
  (b) 浮点按解析后数值精确相等：顶层 `release_threshold`、`results[0].family_noncoverage_mcse`、`results[0].mean_marginal_interval_width`。
  (c) 不作相等条件：`elapsed_seconds`（只登记）、`note` 文本（抄录）、路径、环境记录。
- 全部相等 → REPRODUCED：写 `BASELINE_REPRODUCTION.json`（逐字段 old / new / equal），继续 19 格。任一不等 → DIFFERENT（执行错误）：保存差异，不启动其余 19 格，不扩大容差、不改脚本、不认定方法失效，报告待查因。
- 成功的证明范围只写：「在此次绑定输入、代码和运行条件下，基线的登记统计输出得到复现。」不写「历史环境已证明一致」，不从结果相同反推历史命令行或 manifest 来源。旧 f42b3d99… 保留为历史对照；新基线占矩阵一格；两次基线不合并为 4,000 次重复。

## 6. 交付
- `WORK\out\`：20 个 JSON、`BASELINE_REPRODUCTION.json`、`RUN_ENVIRONMENT.json`、`DISPATCH_LOG.jsonl`、`dispatch_v0_69_1.py`、`SHA256SUMS.txt`、`SUMMARY.md`。
- `SUMMARY.md`：5×4 表，每格 `family_noncoverage_rate ± family_noncoverage_mcse`、`all_four_usable`；效应 0 格另列 `family_false_positive_rate`；G1、V1 逐条结论（只写「满足 / 不满足」与数字，V1 的统计否决如实列出）；`vehicle_date_dependence` 与非零效应只列数字；未运行 / 失败的格如实标注，不得呈现为 20 格齐全；注明 20 格共享随机数结构；注明基线复现结论的证明范围（§5）。
- 回传本地新目录 `NL\stat_synthetic_v0_69_1\`（不写入 `PR` 归档目录，PR 的 MANIFEST / SHA256SUMS 不动）；`CL69_1_REPORT.md`：传输核验、环境、基线复现、20 格检查、未决项；交付后停。

## 7. 排期（只作参考）
基线约 5 min（登记值 290.8 s）；20 格串行合计约 100 min；`elapsed_seconds` 只登记，不作相等条件。
