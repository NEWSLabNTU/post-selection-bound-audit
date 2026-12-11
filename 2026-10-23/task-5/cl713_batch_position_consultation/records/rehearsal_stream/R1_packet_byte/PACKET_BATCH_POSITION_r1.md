# Consultation packet: when does a batching-dependent numerical deviation count as directional, and vhat follows

Tier 1 - if this packet leans or lacks facts, the answers cannot be used and one consultation round is lost; recovered by rewriting under a new file name.
Action: none
Written at 2026-11-28 14:20 by the reviewing session of the project. Recipients: two independent answerers. Inputs: the files in section 7. Write target: none. Downstream: the owner fixes how the check is read and what follows from it. Possible spend: one model call per answerer.

## 0 What we ask of you

Answer the seven questions in section 6, in English, in about 1,200 words in total. For each judgement say whether it rests on an excerpt of this packet (give its tag), on general numerical or statistical knowledge, or on conjecture. Do not write code or files beyond your answer. We state no preferred design in this packet. If you think the packet leans toward an answer or omits a fact you need, say so in question 7. Excerpts are verbatim lines of the project's documents and code; most are in Chinese. Sentences without a tag are our own description.

## 1 The study in brief

A trajectory predictor for the ego vehicle is frozen. Its input holds 14 surrounding agents. An action deletes one in-context agent or replaces one by an agent outside the context. For every window a label-free ledger stores the complete model output of the original input and of every action [C004]. Later, with the realised future, each output gets a loss J (Top-1 average displacement error over 3 s, in mm) and each action a gain against the original input of the same window [C008]. Three training seeds of the predictor are called systems. The development set has 2,915 windows on 40 vehicle-days. A held-out set is registered to be read once.

## 2 How the ledger batches the forwards

- Order of one window's rows: the original input, then one deletion per occupied slot, then all replacements with the slot as the outer loop and the candidate as the inner loop [C001][C002][C003].
- The rows are cut into batches from the start at a fixed batch size; batches never mix windows [C005][C004]. The batch size is a command-line parameter and is bound into the ledger header [C007][C006].
- What follows from this (our description): the row index of an action is a fixed function of its type, its slot, its candidate index and the number of candidates of the window; its position inside a batch is that index modulo the batch size. The original input is always the first row of the first batch. The other rows of a batch are variants of the same window. The last batch of a window is usually not full.
- The formal development ledgers of the three systems used batch size 128 (our description). Counts for the development set at that batch size: [C035].

## 3 What is registered and what was measured about batching

- Evaluation numerics and the two registered tolerances: [C009][C011][C012]; the registered reading and the registered statement about within-window noise: [C013][C014]; the measurement these rest on: [C010].
- That measurement in the report: [C017]; rows of its table: [C018][C019]; the reasoning given for the tolerance: [C020]. Ledger throughput reported there: [C021].
- The signed plan of the second model carries the same two lines: [C023]. Development quantities quoted in the same plan: [C022].
- Noise controls. Two registered zero-amplitude checks: [C024][C025]. Result of the second at the code freeze: [C026][C027]. So repeating the formal batching reproduces the formal ledger bit for bit; the deviation discussed here is fixed by the batching and is not a run-to-run random quantity.
- The first zero-amplitude check was run on the final checkpoints of the three systems over all windows that have candidates: [C036][C037]; result: [C038][C039]. Its batches hold copies of the original input in the batch shapes of the noise-control production, so the compared rows have the content of the original input and sit at many batch positions in batches of many sizes (our description).
- The cause of those differences was examined before the freeze: [C040]. Experiments on six windows: [C041][C042][C043][C044][C045]; scale: [C046]. Over all windows: [C047][C048][C049][C050][C051][C052].
- A label-free quantity defined in the same record, per window the largest 30-frame mean distance between a zero-amplitude Top-1 trajectory and the formal original-input Top-1 trajectory: [C053]; values: [C054][C055][C056].
- Not measured (our description of the record as far as we have read it): rows with variant content compared across packings; the formal ledger's own later and partial batches compared with any other packing.

## 4 Readings the deviation could reach

- Every gain of a window is taken against the same original-input output [C008]. A deviation on the original-input row therefore shifts all gains of the window by the same amount; deviations on variant rows can differ from row to row (our description).
- Sizes: the largest single-coordinate differences measured are at the 0.1 mm scale [C019][C038]; in the 30-frame mean of the Top-1 trajectory the measured values are in [C054][C055][C056]; the median gap between the best and the second-best action is quoted in [C022]; the same excerpt quotes deletion gains of tens of mm.
- Registered cross-seed readings: [C015][C016]; values known for them: [C028].
- A hypothesis raised inside the project, untested: because batch position is tied to slot and candidate index, a deviation with a stable direction by position could favour the same actions across windows and systems and so raise cross-seed agreement readings.

## 5 Decided conditions and open points

- Owner's ruling of 28 November: [C033]. Not ruled: [C034].
- The held-out ledger has not been generated; its batching is bound at the approval step called 7b: [C029][C030][C031][C032].
- For later models the owner has ruled (our description): the changed-batch check uses the two lines of [C023]; if it fails, the remedy is to forward one action per batch, and the tolerance is not relaxed. For the third model the choice between one action per batch and batched forwards is open and waits for a measured throughput.
- The check has to be label-free. The development labels of the first model have been read and scored for the registered analyses; scored tables are stored. No held-out data may be read.
- The ledger tool can produce a further development ledger at another batch size, including 1, without a code change; every shard stores each action's output with its identity, so two ledgers can be compared action by action (our description from [C007][C006][C004]). Its throughput at one action per batch has not been measured.
- A numeric line chosen for this check needs a derivation that can be written into the registration.
- Not decided: the quantity, the grouping, the statistic, the null, the lines, which packings are forwarded, on how many windows and systems, and what follows from each outcome. These are what this packet asks.

## 6 Questions

1. Under the formal batching the batch position of an action is a function of its identity. What should "the deviation has a direction" mean operationally: which quantity (an output displacement vector, a scalar derived from it, Top-1 changes), grouped by what (position, batch number, action type, slot, system), and measured against which reference output?
2. Which forwards are needed to separate an effect of position from an effect of action content, and to tell either from noise? Is one reference packing enough, and which packings would you forward; all windows or a subset; one system or three?
3. Which statistic and which null would you use, with which resampling unit, given 40 vehicle-days and up to several thousand actions per window?
4. By which derivation should a deviation be counted as large enough to matter for (a) which action is best in a window, (b) readings near zero, (c) cross-seed agreement readings? Which reference quantities would you use, and which of them need labels or stored scored results?
5. For each outcome you can foresee, what follows for the batching of the held-out ledger to be bound at 7b, for the evaluation batching of later models, and for the development readings already made on a ledger that is not redone? What may the paper write, and what may it not write?
6. If the held-out ledger and the ledgers of later models were forwarded one action per batch, what would this check still have to establish, and for which readings?
7. Which facts did you need and not find here? Does any wording or selection in this packet lean toward a design?

## 7 Sources (digests in the claims block)

- [C067] cl131_post_seed2_tools/REPORT_CL131_B.md
- [C068] cl131_post_seed2_tools/tools/cl131/ledger.py
- [C069] cl131_post_seed2_tools/tools/cl131/scoring.py
- [C070] cl131_post_seed2_tools/tools/cl131/semantics.py
- [C071] cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
- [C072] cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md
- [C073] cl286_noise_controls_execution/amendment02/authority/CODE_FREEZE_CL286.md
- [C074] cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md
- [C075] cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md
- [C076] cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md
- [C077] cl684_design_r7_section8/count_forwards_cl684_run1.txt
- [C078] cl685_design_r8_handoff/RULINGS_2026-11-28_0852_three_items.md

## 8 Excerpts (verbatim lines; the line number of each is in the claims block; a bracketed tag repeated inside an excerpt was inserted by the assembling script and is not source text)

- [C001] Ledger tool, action enumeration (code): acts = [(A_S0, -1, -1)]
- [C002] Ledger tool, action enumeration (code): acts += [(A_DEL, o, -1) for o in range(1, nv)]
- [C003] Ledger tool, action enumeration (code): acts += [(A_REP, o, i) for o in range(1, nv) for i in range(len(cand_ids))]
- [C004] Ledger tool, module description (code): Batches never mix windows and are cut at fixed offsets, so a window's output depends only on (window, batch size,
- [C005] Ledger tool, forward loop of one window (code): for start in range(0, n, batch_size):
- [C006] Ledger tool, ledger header (code): 'split': cheader['split'], 'model': adapter.identity, 'batch_size': int(batch_size), 'store': store}
- [C007] Ledger tool, command-line arguments (code): ap.add_argument('--batch-size', type=int, required=True)
- [C008] Scoring tool (code): D = J0 - J
- [C009] Stage-2 registration amendment (frozen), section A4: - 所有评估（最低可用性门、动作账本、打分）统一用 `float32_matmul_precision = highest`，确定性算法开启，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。训练仍是 `medium`。
- [C010] Stage-2 registration amendment (frozen), section A4: - 理由 [已核，CL131 B4，epoch 48 中间 checkpoint，数字不作结果]：`medium` 下同一窗口换批内位置差 3.7 cm、打乱非目标槽位差 4.5 cm，S0 在两种精度之间最大差 15.4 cm，与要测的效应同量级；`highest` 下对应为 0.19 mm 与 0.02 mm。
- [C011] Stage-2 registration amendment (frozen), section A4: - **T5（同一输入重复前向）**：轨迹最大差 ≤ 1e-5 m，模态分数差 ≤ 1e-6，Top-1 槽位相同（V1.2 原规则不变）。
- [C012] Stage-2 registration amendment (frozen), section A4: - **置换不变性与批次组成翻转**：轨迹最大差 ≤ 1e-3 m 且 Top-1 槽位相同。这两项改变浮点累加顺序，不适用 T5 的容差。
- [C013] Stage-2 registration amendment (frozen), section A4: - 判读：两项都在容差内 → "AutoBot 在数值精度内对非目标槽位顺序与批次组成不敏感"；任一项超出 → 先查原因，不进入科学判读（并入 v0.70 §4 的不变量门）。结果无论如何都登记。
- [C014] Stage-2 registration amendment (frozen), section A4: - 账本把批大小绑定进头部，批次不跨窗口；同一窗口内不同动作的 D 带约 1e-4 m 量级以内的数值噪声 [已核，B4 批次翻转实测上界 1.87e-4 m]。
- [C015] Stage-2 registration amendment (frozen), section B3: 2. **D 的窗内一致性**：对 L_w ≥ 1 的窗口，两个种子的 D_w(·) 在 K·L_w 个动作上的窗内 Spearman；先窗内算，再日等权汇总。
- [C016] Stage-2 registration amendment (frozen), section B3: 3. **oracle 动作的迁移**（审查方新增，11-13 08:50 获批）：把种子 s 的 oracle 动作 a*_s 放到种子 s′ 下取值，报告 D^{(s′)}_w(a*_s) 的日等权均值及其与 H̄^{(s′)} 之比。a*_s 按通用规定的并列规则取；a*_s 为弃权时该窗口迁移收益为 0。
- [C017] Report of the invariance tests (seed 2, intermediate checkpoint): ## 3. B4：不变量测试（16 个有张量的窗口；GPU1；`CUBLAS_WORKSPACE_CONFIG=:4096:8`；确定性算法开启）
- [C018] Report of the invariance tests, table (columns: test, highest precision, medium precision): | 置换（每个窗口 4 种固定置换，共 64 次） | 最大 xy 差 **1.96e-5 m**；每个窗口的最大值在 1e-5 到 2e-5 之间；概率差 ≤ 4.5e-8；Top-1 变化 0/64。**有窗口超出 T5 容差 1e-5** | 最大 xy 差 **4.46e-2 m**；概率差 ≤ 2.0e-5；Top-1 变化 0/64 |
- [C019] Report of the invariance tests, table (columns: test, highest precision, medium precision): | 批次翻转（排在批首、批尾和中间，共 48 次） | 最大 xy 差 **1.87e-4 m**；每个窗口在 8e-6 到 1.9e-4 之间；Top-1 变化 0/48 | 最大 xy 差 **3.65e-2 m**；Top-1 变化 0/48 |
- [C020] Report of the invariance tests, tolerance table (columns: test, tolerance, reasoning, result): | 置换（非目标槽位换顺序）和批次翻转（同一窗口在不同批次组成和批内位置） | 最大轨迹差 ≤ **1e-3 m**，且 **Top-1 槽位不变** | 这两种操作在数学上不改变输出，但会改变浮点运算的顺序（注意力里求和的顺序、批内矩阵乘的分块），所以合理的差异是舍入误差的累积，不是非确定性；1e-3 m 比实测最大值高约一个数量级，又远小于 mm 级 ADE 的分辨需要。要求 Top-1 不变，是为了保证选模态的结果不受影响 | 置换最大 1.96e-5 m，批次翻转最大 1.87e-4 m，Top-1 变化 0/64、0/48 → **两项都通过** |
- [C021] Report of the invariance tests, timing: - **dev 账本耗时**：按 B6 同机测得的 985–992 次前向/秒（batch 128 或 512），约 28–29 分钟。B6 的数字是同机干扰下测的，正式时长以 7b-T 实测为准。
- [C022] Signed plan of the second model (Wayformer), disclosure table (columns: origin, original AutoBot sentence, sentence for the second model, note, signature): | NC3:91 | The median candidate-bearing window had 38 candidates, and available development measurements included a 0.499 mm median seed-1 winner gap and legal deletion gains of 27.71 and 32.27 mm on seeds 1 and 2. The slot-order check observed no Top-1 changes under its own intervention. The original forecasts apply to N1 and N2, while N1b has a separate reviewer forecast, the same draw count and √14 times N1’s joint displacement at equal per-object amplitude. | The development measurements and slot-order check reported in the original forecast disclosure concern AutoBot. [C022] The N1 and N2 forecasts and the separate reviewer forecast for N1b apply only to AutoBot. In Wayformer, N1b uses the same draw count as N1 and √31 times its joint displacement at equal per-object amplitude. | 原观测及全部预测属 AutoBot；联合位移按 31 槽。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
- [C023] Signed plan of the second model (Wayformer), disclosure table (same columns): | NC3:109 | The earlier highest-precision batch-position check on an intermediate checkpoint reached about 0.19 mm, and Stage 2 records a 0.187 mm batch-flip bound. An exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1. | The earlier batch-position and batch-flip measurements belong to AutoBot. For Wayformer, an exceedance of 0.1 mm requires investigation before freeze. The changed-batch pass criterion remains at most 1 mm with identical Top-1. | 既有实测来自 AutoBot，两条调查及通过条件沿用。 | 已签 · 2026-11-21 12:36（UTC+08:00）〔R1236:11,15〕 |
- [C024] Noise-control registration, addendum 01 (frozen): - **R 零幅的预测（N1 / N1b，全部批）。** 用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向，每一行与该种子正式账本的 S0 比较：6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，Top-1 相同（Stage 2 登记修订 A4 的"改批组成"容差）；模态概率的最大差照报。N1 与 N1b 的零幅输入相同，装批与存储走同一段代码时只做一遍。另记最大差；超过 1e-4 m 须在冻结前查明原因并写进报告。Top-1 不同即失败，即使轨迹都在容差内。
- [C025] Noise-control registration, addendum 01 (frozen): - **V N2 不变。** 零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致。
- [C026] Noise-control code freeze record, gate V: - 每颗种子都对 2,915 窗、14,828 批、1,688,922 个动作，用 §3 的两个扰动副本跑完整零幅账本。
- [C027] Noise-control code freeze record, gate V table (columns: seed, shards written, compared, different, identical, bytes, time): | 合计 | **8,745** | 8,745 | **0** | 8,745 | 37,354,177,983 | |
- [C028] Policy-stage registration, addendum 04 (frozen), what was known: - 跨种子迁移：窗口级 H 的 Spearman 0.82–0.85，窗内动作排序 0.18–0.28，迁移保留 50–58%（REPORT_CL183 第 1 节）。
- [C029] Held-out registration of the second round (frozen): **1.5　数据边界与先后**　dev 暴露工作须先完成，7b 获批前不读取、不列出 confirmation 数据或结果；此次起草亦不打开切分清单。sealed 始终禁读禁列。获批后按 11.21 在受保护的写入与资格环节构建 H5、独立对键并核对评分掩码，之后才做无标签前向及账本。动作进程只接收获准的决策时输入、安全键与资格标志，不能读取写入器物化的未来轨迹、目标、误差或评分标签；用冻结参数生成策略动作和 P_diff 分数，连同参照选择、P_diff 切点与归格、各系统 M2 供体映射及各自 SHA-256、跨系统共同窗口／动作身份核查、各车日暴露标志、两尺度历史命中键及标签前计数一并封存；之后才接入标签，只读一次。留出集不用于拟合、调参或选策略。 [C029] 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209〕〔裁定：11-17 00:31 记录第 3 条；11-19 21:26 记录第 4 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:420–444；F29:555–566〕
- [C030] Held-out registration of the second round (frozen): **11.21　O21 整份 H5 重建与逐键对账**　7b 批准前不打开、不列、不构建任何留出输入。获批后按封存切分清单的摘要，整份重建哈希选中的 243 段录制。另 631 段未选录制不构建，不拿来替补失败录制。整次构建只用一台机器，允许在同机按录制续跑。记录主机、CPU、操作系统及库版本。7b 前须绑定录制到锚点的枚举器、时间网格与场景配置、键的序列化、独立覆盖比较器四项的版本与 SHA-256。优先 dev 构建机；若不可用，批准前只在新机重建 dev 子集，对比字节及哈希，不读性能；所用 dev 子集的范围／摘要、字节不一致时如何处置均须在 7b 前预定，当前未核到定案。
- [C031] Held-out registration of the second round (frozen): 11. [C031] 封存次序的记录：批准 → 受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签。
- [C032] Held-out registration of the second round (frozen): **9.9　未核｜7b 预算、账本和批准**　confirmation 账本的保留内容、预算及其余安排在 7b 定。暴露分层、诊断、分析与封存清单均须就位并获 7b 批准；现有材料未核到预算定案或 7b 批准。7b 引用最后独立冻结版本与 SHA-256，逐项凭据见 11.14。 [C032] 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:430；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；PACKET_ROUND26.md:113–115〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444〕
- [C033] Record of the owner's ruling of 28 November 08:52: 3. AutoBot 开发集账本不重做；位置方向性检查排在 AutoBot 留出集揭示之前。
- [C034] Record of the owner's ruling of 28 November 08:52, reviewer's note: - “有方向”怎么判、位置方向性检查的通过线，他没有定。
- [C035] Count of actions and batches from the development window list (stored script output): NUPLAN_DEV K=14 batch=128 {"actions": 1688922, "actions_not_in_first_batch": 1382526, "batches": 14828, "deletion": 38011, "max_window": 4103, "median_window": 449, "native": 2915, "replacement": 1647996, "sumL": 117714, "windows": 2915, "windows_L_gt0": 2455, "windows_more_than_one_batch": 2200}
- [C036] Noise-control code freeze record, gate R (first zero-amplitude check, final checkpoints): - 每颗种子一遍 N1 零幅路径，覆盖 2,455 个可替换窗、14,066 批、1,647,996 行。
- [C037] Noise-control code freeze record, gate R: - 在裁成 xy30 之前取六模态、60 帧的 float32 xy，与正式 S0 逐分量比较。
- [C038] Noise-control code freeze record, gate R table (columns: seed, largest trajectory difference in m, largest mode-probability difference, largest difference of the stored 30-frame xy in m, rows with a different Top-1): | 全体 | **3.490e-4** | **5.93e-6** | 9.49e-5 | **0** |
- [C039] Noise-control code freeze record, gate R: 判读：低于 1e-3 m 的失败线，Top-1 全同，数值门通过。最大差高于 1e-4 m，按规格须在冻结前查明原因，见 §6.3。
- [C040] Noise-control code freeze record, cause of the gate R differences: **结论：差值来自批形不同。** 输入相同；同一批形下结果逐位可复现。批里行数不同时，GPU 选的计算路径不同，float32 末位随之改变。这不是代码或数据的差别。
- [C041] Noise-control code freeze record, experiments on six windows (columns: experiment, what was done, result): | E0 | 输入是否等于缓存 S0 | 正式第一批的第 0 行、R 批各行的输入都与缓存 S0 逐字节相同。 |
- [C042] Noise-control code freeze record, experiments on six windows (same columns): | E1 | 重建正式第一批（S0 加前 b₀ 个候选动作，b₀ = min(动作数, 128)） | 第 0 行的轨迹和概率与正式结果**逐位相同**。 |
- [C043] Noise-control code freeze record, experiments on six windows (same columns): | E2 | 原样重跑 R 批两次 | 两次逐位相同；批内各行逐位相同；与正式差值不变。 |
- [C044] Noise-control code freeze record, experiments on six windows (same columns): | E3 | 把 S0 复制成 1、2、4、8、16、32、64、b₀、128 及 R 批实际行数的批 | 只有批行数等于 b₀ 时第 0 行与正式逐位相同。其余行数差约 2e-6–4e-4 m，Top-1 都相同。三个最大轨迹差窗中，差值最大的是行数 1 和 12–20 的批（2.1e-4–3.8e-4 m）；三个最大概率差窗在各行数下的差都不超过 1.7e-4 m。 |
- [C045] Noise-control code freeze record, experiments on six windows (same columns): | E4 | 形状与正式第一批相同，但每行都是 S0 | 第 0 行与正式**逐位相同**（含 b₀ = 43 的窗）。 |
- [C046] Noise-control code freeze record, cause of the gate R differences: 参考值：最大差窗的 |xy| 为 18–58 m，此处 float32 的 ulp 为 1.9e-6–3.8e-6 m。最大差约为 60–190 ulp，是六十帧逐步解码累积的结果。
- [C047] Noise-control code freeze record, all-window statistics of gate R: - 有 680 个窗三颗种子都逐位等于正式结果，而且是同一组窗。按 R 末批行数（行数 mod 128）分组（20261006）：
- [C048] Noise-control code freeze record, all-window statistics of gate R: - 末批 ≤ 80 行的窗全部有差。
- [C049] Noise-control code freeze record, all-window statistics of gate R: - 只有一批（总行数 ≤ 128）且行数 ≥ 97 的窗全部无差。
- [C050] Noise-control code freeze record, all-window statistics of gate R: - 多批窗中末批 81–128 行的大多数无差（570 个无差，243 个有差）。
- [C051] Noise-control code freeze record, all-window statistics of gate R: - 全部行中 Top-1 改变的行数为 0。
- [C052] Noise-control code freeze record, all-window statistics of gate R: - 每颗约 152.8 万行与正式逐位相同：20261006 为 1,527,723 行，20261007 为 1,527,952 行，20261008 为 1,528,119 行。
- [C053] Noise-control code freeze record, label-free quantity T1D: **定义：** 对 R 的零幅输出，在每个窗里对每次抽取取"该抽取的 Top-1 轨迹前 30 帧与正式 S0 Top-1 前 30 帧的逐帧距离，取 30 帧平均（mm）"，再对该窗所有抽取取最大值。日等权均值经正式 `ego_scorer.aggregate` 计算，先窗、再 recording、再 vehicle-day。不用真值掩码，因此没有用打分的 30 帧有效性门。
- [C054] Noise-control code freeze record, T1D table (columns: seed, vehicle-day-weighted mean in mm, window mean in mm, maximum in mm, windows above 0.01 mm, windows above 0.1 mm, windows equal to 0, days / recordings / windows): | 20261006 | **0.000518** | 0.000512 | 0.0168 | 2 | 0 | 680 | 40 / 146 / 2,455 |
- [C055] Noise-control code freeze record, T1D table (same columns): | 20261007 | **0.000487** | 0.000493 | 0.0268 | 2 | 0 | 680 | 40 / 146 / 2,455 |
- [C056] Noise-control code freeze record, T1D table (same columns): | 20261008 | **0.000502** | 0.000498 | 0.0182 | 1 | 0 | 680 | 40 / 146 / 2,455 |

```claims
C001 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 31 | contains "acts = [(A_S0, -1, -1)]"
C002 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 32 | contains "acts += [(A_DEL, o, -1) for"
C003 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 36 | contains "acts += [(A_REP, o, i) for o"
C004 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 8 | contains "Batches never mix windows an"
C005 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 88 | contains "for start in range(0, n, bat"
C006 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 138 | contains "'split': cheader['split'], '"
C007 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 212 | contains "ap.add_argument('--batch-siz"
C008 | line | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 99 | contains "D = J0 - J"
C009 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 135 | contains "- 所有评估（最低可用性门、动作账本、打分）统一用 `f"
C010 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 136 | contains "- 理由 [已核，CL131 B4，epoch 48 中"
C011 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 138 | contains "- **T5（同一输入重复前向）**：轨迹最大差 ≤ 1"
C012 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 139 | contains "- **置换不变性与批次组成翻转**：轨迹最大差 ≤ 1"
C013 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 141 | contains "- 判读：两项都在容差内 →"
C014 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 143 | contains "- 账本把批大小绑定进头部，批次不跨窗口；同一窗口内不同"
C015 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 299 | contains "2. **D 的窗内一致性**：对 L_w ≥ 1 的窗"
C016 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 300 | contains "3. **oracle 动作的迁移**（审查方新增，11"
C017 | line | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 67 | contains "## 3. B4：不变量测试（16 个有张量的窗口；GP"
C018 | line | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 73 | contains "置换（每个窗口 4 种固定置换，共 64 次）"
C019 | line | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 74 | contains "批次翻转（排在批首、批尾和中间，共 48 次）"
C020 | line | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 93 | contains "置换（非目标槽位换顺序）和批次翻转（同一窗口在不同批次组"
C021 | line | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 195 | contains "- **dev 账本耗时**：按 B6 同机测得的 98"
C022 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 497 | contains "NC3:91"
C023 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 500 | contains "NC3:109"
C024 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "- **R 零幅的预测（N1 / N1b，全部批）。**"
C025 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "- **V N2 不变。** 零幅时按正式账本的分批重做"
C026 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 275 | contains "- 每颗种子都对 2,915 窗、14,828 批、1,"
C027 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 284 | contains "**8,745**"
C028 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 11 | contains "- 跨种子迁移：窗口级 H 的 Spearman 0.8"
C029 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "**1.5　数据边界与先后**　dev 暴露工作须先完成"
C030 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "**11.21　O21 整份 H5 重建与逐键对账**"
C031 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "11. 封存次序的记录：批准 → 受保护构建、独立逐键核"
C032 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "**9.9　未核｜7b 预算、账本和批准**　confi"
C033 | line | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 17 | contains "3. AutoBot 开发集账本不重做；位置方向性检查排"
C034 | line | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 23 | contains "- “有方向”怎么判、位置方向性检查的通过线，他没有定。"
C035 | line | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | 2 | contains "NUPLAN_DEV K=14 batch=128 {"
C036 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 165 | contains "- 每颗种子一遍 N1 零幅路径，覆盖 2,455 个可"
C037 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 167 | contains "- 在裁成 xy30 之前取六模态、60 帧的 floa"
C038 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 175 | contains "**3.490e-4**"
C039 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 177 | contains "判读：低于 1e-3 m 的失败线，Top-1 全同，数"
C040 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 189 | contains "**结论：差值来自批形不同。** 输入相同；同一批形下结"
C041 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 197 | contains "输入是否等于缓存 S0"
C042 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 198 | contains "重建正式第一批（S0 加前 b₀ 个候选动作，b₀ ="
C043 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 199 | contains "原样重跑 R 批两次"
C044 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 200 | contains "把 S0 复制成 1、2、4、8、16、32、64、b₀"
C045 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 201 | contains "形状与正式第一批相同，但每行都是 S0"
C046 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 203 | contains "参考值：最大差窗的"
C047 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 207 | contains "- 有 680 个窗三颗种子都逐位等于正式结果，而且是同"
C048 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 208 | contains "- 末批 ≤ 80 行的窗全部有差。"
C049 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 209 | contains "- 只有一批（总行数 ≤ 128）且行数 ≥ 97 的窗"
C050 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 210 | contains "- 多批窗中末批 81–128 行的大多数无差（570"
C051 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 213 | contains "- 全部行中 Top-1 改变的行数为 0。"
C052 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 214 | contains "- 每颗约 152.8 万行与正式逐位相同：202610"
C053 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 218 | contains "**定义：** 对 R 的零幅输出，在每个窗里对每次抽取"
C054 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 222 | contains "20261006"
C055 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 223 | contains "20261007"
C056 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 224 | contains "20261008"
C067 | sha | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b
C068 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C069 | sha | T5\cl131_post_seed2_tools\tools\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C070 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C071 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C072 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc
C073 | sha | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C074 | sha | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C075 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C076 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C077 | sha | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | c6e21e25f0f2415df473d7bdf199a8002dbf72167bb139cce1906b43c32c8647
C078 | sha | T5\cl685_design_r8_handoff\RULINGS_2026-11-28_0852_three_items.md | 4687102e3b50ed47927f1b3e7343501e53bae2f1b3a88455117811382b3243e7
```
