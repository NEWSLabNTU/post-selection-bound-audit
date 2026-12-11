# 跨模型族复审：Wayformer nuPlan 复现计划 v1.0 冻结候选

**结论：改完所列各项后可冻结。** 共 4 项 MUST，3 项 SHOULD。
最重的问题仍是沿用的程序写死了 K = 14：上一轮只给 CL152／CL168／CL172／CL176 绑定了 Wayformer 版本，计划点名沿用的另外七组冻结程序同样写死了 K = 14，照字面运行会在 Wayformer 窗口上直接停下。
第 13 行的训练集表述与实际建成的记录不符；第 325 行“科学细节已由负责人确认”目前不准确。

## 依据与记号

“计划:n”指 `cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE.md`（`e8c0ab09a4cf890c4a9e7ff6495695975efe22e4a59817f33aa31da2bef92a95`）的第 n 行。“R:n”“NC3:n”等来源代号沿用计划文末的 Source register。路径相对 `D:\Codex\2026-10-23\task-5\`，行号从 1 起。

已核：派发 `PROMPT_CLAUDE_CODE_CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md`（`6362770678ecedc7642883907996ea053387b07dc1c7b1d074b9e0b411c94632`），被审稿，以及 Source register 全部 56 项，全部与登记的 SHA-256 一致。三份此前的复审都读过；它们的结论只用作索引，凡下文用到的，都另行打开原文核过。

本会话是新开的对话，没有在本对话里做过建数据、摸底或实现任务。审阅模型属 Claude 系列（Anthropic），计划起草方是 Codex，两者属不同模型族。另须说明：据本机记忆，本项目的其他任务也曾由 Claude 系列的其他会话执行。

下文另引而不在 Source register 中的文件：

| 代号 | 文件 | SHA-256 |
|---|---|---|
| DEV | `cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md` | `39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146` |
| CL447 | `cl447_wayformer_train_h5_build/REPORT_CL447.md` | `1c56db7d01d1526d7af5d994f87e50281ddfddb9514616b68d716b21783afc37` |

## 发现

### M1　MUST · B　沿用的冻结程序写死 K = 14，第 136 行的 Wayformer 绑定清单不全

上一轮发现的问题（CL168／CL172 写死 14 槽）只按点名的四个程序修了。计划另外点名沿用的冻结程序有同类写死，而且多数由冻结文本按摘要绑定，并写明“原脚本不改”或“只包装、不改写”。照字面执行的后果如下：

| 沿用途径（计划行） | 冻结出处 | 写死之处（file:line） | 照字面执行的后果 |
|---|---|---|---|
| 策略流程 CL162 v1.1 及标签转换（计划:19–35,307,328） | P3:5（v1.1 “特征、拟合、阈值选择、嵌套评估、报告的代码逐字节不变”）；P:209 | `cl162_policy_pipeline_code/code/cl162/core.py:16`（`K = 14`），`:142`（形状检查），`:435–438`（P_del 每窗 K 行）；`cl162/features_v1.py:28`（`K = 14`），`:53`（`slot of o / 14`），`:213`（`N != K + L` 即报错）；`cl162/labels.py:119–121`（合成标签 `14 * len(win)`、权重 `1/14`）；`cl173_label_converter/code/cl173/common.py:9` | 31 槽窗口在 features_v1.py:213 报错；列名与合成演练仍按 14 |
| 第二轮终拟合所用的 CL240/CL244/CL253/CL259/CL290 函数（计划:148–159,330） | F2:28（建公共索引“slots 1–14”，引 `cl240_core.py:39–62`、`cl259_run.py:166–199`）；F2:23（“14 non-ego slots”）；F2:102；F2:126 | `cl259_direction_prior_selection_controls/code/cl240_core.py:15`（`K = 14`，CL290 part1 副本同摘要 `00ddbf73…`）；`cl259_run.py:184–185`、`cl253_run.py:196`（替换顺序须等于 `repeat(arange(1, K+1), L)`，否则 `RuntimeError('swap order')`）；`cl259_run.py:137`（`1 + C.K * Lw`） | 每个可替换窗都会以 “swap order” 停止，盲终拟合无法开始 |
| 事后分析 CL155／CL158／CL160 及 CL169 包装（计划:101–113） | A7:14（“原脚本……不改”，按摘要绑定 `4ae24d7d…`、`596cd7df…` 及 CL169 包装） | `cl131_post_seed2_tools/tools/cl131/common.py:11–12`（`K = 14`、`A = K + 1`）被三者导入；`cl158_seed2_posthoc_round2/cl158_posthoc2.py:40,213`（`N_w > 14` 与 `L_w ≥ 1` 不一致即报错）；`cl160_seed2_uncertainty_vs_headroom/cl160_uncert.py:37`；`cl155_seed2_posthoc_analyses/cl155_posthoc.py:119,231`（`14*n`、行 o = 1..14） | 标“同”的计划:104–106、110–112 照字面不能执行；例如 N = 20 的 Wayformer 窗在 cl158:213 报错 |
| 非自车的工具包与存储（计划:116–123,132） | NE:40（“新代码只能包装调用，不得改写其中的计算”），NE:44–53 | `cl131/common.py:11–12`；`cl131/semantics.py:88–103`、`ledger.py:23,72`（导入 A）；`cl172_additivity_and_cheap_estimators/cl172_sampler.py:19`（`K_AUTOBOT = 14`）；`cl172_run.py:21` | 依 NE:40 只能包装 K = 14 的工具包，与计划:116“重建该中心 31 槽”冲突 |
| T3 补充测试（计划:71–72） | A:377（`cl143_t3.py` ed438257，“各种子用同一份脚本”） | `cl143_t3_supplement/cl143_t3.py:3`（“n_occ < 14 (must be 423)”），`:68–71` | 甲组计数断言 423，在 Wayformer 上必然不符 |
| 噪声对照的生产与读取 CL286（计划:261–280） | NC3:5,41（CL286 冻结记录与包装停止条款）；NC:56（`wrap_cl168.py`“不改它的任何计算”） | `cl286_noise_controls_execution/amendment04/cl286_analysis.py:250`（方案 C 的赢家槽号须在 1..14，否则报错），`:151–152`（固定英文 “14L”“√14”）；`stageB/code/cl286_gates.py:332`（期望抽取数 1,647,996 与 ×14），`:361,470–476`（槽标记取 0:15）；各版 `vendor/cl168_cross.py:46`（`K = 14`） | 赢家槽号 15–31 时方案 C 读数在 cl286_analysis.py:250 停止；输出的论文句仍为 √14 |
| 第一轮账本与描述（计划:43–77） | A:58,148；NE:44 | `cl131/common.py:11–12` 及导入它的 `semantics.py`、`ledger.py`、`scoring.py` | 本系统账本须先有 31 槽版本，计划未写其绑定 |

计划已在 §3 写定替换后的常数（计划:303–307,310,312,314），所缺的是“绑定哪些程序的 Wayformer 版本”，以及冻结文本中“不改原脚本”条款的处置。**将计划:136 整段替换为：**

> For Wayformer, bind model-specific versions of every frozen program reused by this plan that fixes the AutoBot slot count, slot layout, swap count, L tiers, m or printed English, at the existing pre-read code-freeze points: (i) the cl131 toolkit constants and the modules that import them (`common.py:11–12`, `semantics.py`, `ledger.py`, `scoring.py`, `cache_build.py`, `native_rows.py`) and `s0_readonly_stats.sh`; (ii) the CL152 description, the CL168 transfer wrapper and reader, the CL169 store, and the CL172/CL176 additivity runner, sampler, readers and wrappers; (iii) the CL155, CL158 and CL160 post-hoc scripts and the CL169 wrappers; (iv) the CL137 writeback test and the CL143 T3 script; (v) the CL162 v1.1 policy pipeline and the CL173 label converter; (vi) the CL240/CL244/CL253/CL259/CL290 functions reused by the blind final fit and its entry under F2:23,28,87,102,126; (vii) the CL286 noise production, gates and analysis. Record the implementation and dependency SHA-256 values. Use 32 total slots including the target, 31 non-target slots on replaceable windows, one native row, one deletion per occupied slot, 31L ordered swaps, 31 policy-deletion rows, rank o/31 and rᵢ = 31 + place, 31-slot context means, 992 aligned N1b draws, the Wayformer development L cuts from §3, the m values from §3 and the signed Wayformer English of the signing table. Replace every AutoBot count or digest assertion, including the 423 underfull windows, the 1,647,996 draws and the fold replaceable counts, by the Wayformer label-free count recorded before labels. Reconcile each input against its own Wayformer ledger and full-precision reference tables. Preserve the frozen action identities, tie and abstention rules, signed gains, aggregation, reporting domains, tolerances and failure branches, including the independent transfer and self checks. Where a frozen text requires the original code unchanged or only wrapped (A7:14, NE:40, P3:5, A6:17, NC:56, A:377), record this binding as a disclosed model substitution that changes no computation other than the listed constants. Rebind the per-seed scoring unlocks of F2:112 to this plan and the Wayformer seeds. Keep the non-ego wrapper threshold as an interface argument under NE:104.

另在计划:276 末句后补：“CL286 的生产、门与读数按 §1.3 绑定的 Wayformer 版本执行。”

### M2　MUST · B　留出表的 L 档：标“同”或未写明的行仍继承 AutoBot 的 1–26／27–52／≥53

R:149、R:284 与 F2:102 把留出表的 L 档写成 1–26、27–52、≥53。计划:310 及 R0121:9 的裁定要求“B5、B7 和留出表沿用同一对开发切点”，即 Wayformer 自己的 c₁、c₂。但计划:208 标“同”（按计划:9 的读法即沿用 R:153→R:149 的固定档）；计划:199 标“同”，而它封存的五分位 × L 计数按 F2:102 的固定档；计划:200–201 标“改”，却没有写明改的是 L 档。照字面执行，同一份留出报告里会出现两套 L 档。逐字替换：

- 计划:199 → `| O4 盲难度切点 | R:213–215；F2:102 | 改。各系统 P_diff 的有限可替换窗五分位及成员在接标签前封存；随之封存的五分位 × L 计数用 §3 的 Wayformer 开发切点 (0,c₁]、(c₁,c₂]、(c₂,+∞)，替换 F2:102 的 1–26、27–52、≥53。 | 是 |`
- 计划:200 → `| O5/O13 P_diff × L | R:43,217,274–284 | 改。L 档用 §3 的 Wayformer 开发切点，替换 R:149、R:284 的 1–26、27–52、≥53；各格与边际各量按自身支持；计数、J、H、校准、两臂动作率及两差，30 窗且 5 日才显示。 | 是 |`
- 计划:201 → `| O5/O13 实际 J × L | R:43,149,213–217,274–284 | 改。L 档同上行；唯一连接后算实际 J 分位，独立支撑和同列输出；不以 J 挑窗。 | 是 |`
- 计划:208 → `| 第二轮 B1 分格相关 | R:47,153 | 改。种子对平均 J 五分位 × §3 的 Wayformer L 三档内 H 秩相关，按有效格窗数加权；每格 30 窗，无 5 日门。 | 是 |`

### M3　MUST · D　训练集的表述（专门判断 1）

计划:13 写“训练用同一批原始锚点与通过冻结过滤器的目标”。按冻结过滤器得到的是批次计划的目标集 A，共 705,826 个目标（CL447:44）。AutoBot 实际建成并用于训练的是 20 根 H5 中的 705,832 条记录（X:249；DEV:30；CL447:45）。多出的 6 条是类 I ego 轨迹：A 仅因 `trajectory_filter_vehicle_moving_distance_lt_2m` 把它们排除，原生写入器照样写入，分布在批次 0002、0003、0005、0008、0013、0019，每批 1 条（DEV:30；CL447:47）。Wayformer 逐批对齐的是 AutoBot 根的实际记录键集合（CL447:47）。所以原句把训练集说成了 A，必须改。

**将计划:13 第二句替换为：**

> 训练用 AutoBot 实际建成并用于训练的同一批记录：20 根训练 H5 共 705,832 条，比批次计划的目标集 A（705,826 个目标）多 6 条，即 AutoBot 构建在批次 0002、0003、0005、0008、0013、0019 各接受的 1 条类 I ego 轨迹（A 仅因 `trajectory_filter_vehicle_moving_distance_lt_2m` 排除，原生写入器写入）。Wayformer 各建原生 H5，逐批与 AutoBot 同批根的实际记录键集合相等，逐批对 A 的差只能是这 6 条；dev ego 豁免移动距离的覆盖以逐键核对为准。〔X:249；DEV:30；CL447:42–47〕

并在 Source register 增列上表的 DEV 与 CL447 两行。计划:7 已声明“本文没有核验任何运行完成状态”，替换句写的是要求，不是已建成的事实，与该声明相容。

### M4　MUST · D　计划:325“科学细节与逐字措辞已由负责人确认”不准确，“完成跨模型族复审”须指明所审版本（专门判断 2）

下列内容在原记录中是审查方“待确认”的补充或提议，至今没有负责人裁定（R0121:20–23、R1205、R1236 都未涉及）：Late:26（Wayformer 自己的 7b 不以暴露重训、安慰剂或 T3 为门，计划:253,329,341 据此执行，并偏离 R:294 第 7 项）；Late:27（噪声范围，计划:257）；Late:28（H5 并存及采样，计划:326）；WFReview:202（CL137 写回只用种子 2，计划:72）；R0049:30（P_diff 中断披露句，计划:367–369）。此外，计划:242 把安慰剂归入排除范围，所据是对 Late:12 括号内“历史普查、留出集按暴露分层”的读法；而 X:46 写明安慰剂只用三个正式 checkpoint，不需训练。计划对上述各项的归属写得正确（都标为审查方所提），但计划:325 的总括陈述与此矛盾，§7 Open 也没有列出它们。

关于“依登记完成跨模型族复审”：V:6 要求冻结前做一次跨模型族复审。本审阅交付后，该要求对候选稿 e8c0ab09 的字节成立。但按本审阅修改后，冻结的字节就不再是被审的字节。原句不指明所审版本与 MUST 项的处置，就不能如实描述冻结件。登记中的先例是：跨模型族复审之后处理全部意见，再收口复审，然后冻结（A:5–6）。

**将计划:325 第二栏前两句替换为：**

> 科学细节与逐字措辞已由负责人确认；其中 Late:26–28、WFReview:202、R0049:30 的审查方解释与提议，以及 §2.3 将安慰剂归入排除范围的读法，在原记录中为待确认，由负责人批准本文件确切字节时一并采纳，批准记录逐项列出。依登记（V:6）已对冻结候选 v1.0（`e8c0ab09…`）完成跨模型族复审（`cl457_plan_candidate_gate/CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md`）；各 MUST 项的处置写入修订记录，改后全文对候选稿的差异经核对后，由负责人批准确切字节并将摘要推送至外部时间戳仓库。

### S1　SHOULD · C　Wayformer 的 CL168 运行所传的 m 没有写定

`cl168_cross_seed_s2_s3/cl168_cross.py:45,363–366` 用 `M_MM` 给出表 4 第 2 项（迁移收益按 ±m 分类），`cl189_cross_seed_wrappers/wrap_cl168.py:125–155` 要求 `--m-mm` 与运行核对一致。NC:56 要求 N2 的包装“m_mm 沿用正式运行的取值”。计划:312 只为 A7／PH3 的补充分析定了主 m；计划:136 只处理非自车（NE:104）。自车跨种子迁移（计划:53,114–115）与 N2（计划:278）所传的 m 在标签后仍可选。**在计划:312 末尾加：**“Wayformer 自车跨种子 CL168 运行及 N2 包装的 `--m-mm` 均取上述主 m（Wayformer 20261007 同口径基线的 1%），CL168 表 4 第 2 项按此 m 报告；非自车仍按 NE:104 只作接口核对。”

### S2　SHOULD · C　P_diff 中断披露句尚未签署

R0049:11 只要求“要附一句披露”。计划:367 所列英文是审查方建议（R0049:30），不在逐句签署表里，标签之后措辞仍可改。**将计划:367 末句改为**“审查方建议的披露句如下（R0049:30），随本文件确切字节签署；s、k 按实际系统及中断启动次数填写。”并在签署表增一行：冻结出处 R0049:30，Wayformer 文本即计划:369 原句，状态按签署填写。若采纳 M4 的替换文本，本项只需补签署表这一行。

### S3　SHOULD · D　历史普查中 mX、mY 的归属

计划:231 写“复现。原名单及两张保留名单分别用 m0、mX、mY”。X:43,69 的两张保留名单是 AutoBot 暴露重训 M_X、M_Y 的名单；Wayformer 不训练这两臂（计划:233–234）。普查本身只用历史锚点（X:43），与模型无关。**将计划:231 第一句替换为：**“复现。m0 用 Wayformer 实际训练名单（与 AutoBot 同一批记录的录制）；mX、mY 沿用 AutoBot 暴露重训的两张保留名单，只为与 AutoBot 普查同表，Wayformer 不训练这两臂。”

## 逐个打开核过的冻结程序与规格

| 对象 | 查了什么 | 结果 |
|---|---|---|
| R（留出集登记）全文，重点 §1.6 与第 11 节 O1–O21 | 逐项从冻结文本往计划对：臂、参照、终点、对比、带、表、计数、失败分支；固定档、14 槽常数 | O1–O21 在计划中都有对应行（计划:148–223,325–353,389–406）；仅 L 档残留（M2）。R:35 的“14 槽删除均值”已在计划:33 改为 31 |
| NC、NC1、NC2、NC3 全文 | 共同规定 1–8、N1/N1b/N2 报告量 1–5、事先预测、读法、补充 01 的 P/T/U/K/R/V 与伪真值核对、分批、算术、U32 出处更正、比值带、15 次读取、方案 C、六支读法、§IV 披露 | 实验定义、门槛、读取次数、出处在计划:257–295 中都有对应；未发现漏项。实现层问题见 M1（CL286），m 见 S1 |
| X（暴露设计）§1、§3–4、§7–9 | 第一层普查、第四层留出分层、7b 关系、P1 训练样本数 | 普查与第四层不含 K 常数；第二层的“14 个槽位”（X:50）、CL173 的 14 槽（X:253）只属于未复现层。705,832 的冻结出处是 X:249 |
| F2（盲终拟合规格 v0.2） | 全文检索 AutoBot 常数及所引代码行 | F2:7,23,28,87,102,112,126 写有 AutoBot 专属内容；F2:87 的 1/(14L) 已在计划:317 改；其余见 M1、M2 |
| CL162 v1.1：`core.py`、`features_v1.py`、`labels.py`、`report.py`；`stat_inference.py` | K、111/43 列宽、P_del 行数、θ 带的调用（R:103） | K = 14 写死（M1）；111 = 5+64+18+24、43 = 3+16+18+6 与计划:307 一致；stat_inference 无 K 常数 |
| CL259 目录内 `cl240_core.py`、`cl259_run.py`、`cl253_run.py`、`cl244_core.py`（= CC）；CL290 part1 的 `cl240_core.py` | K 常数、替换顺序断言、S/N6 路径 | 见 M1；`cl244_core.py:47–56` 的 15 列 S0 摘要与 K 无关，与计划:309 一致 |
| `cl131/common.py`、`semantics.py`、`ledger.py` | K/A 的来源与导入 | K = 14、A = 15，被账本、事后分析、T3 导入 |
| `cl155_posthoc.py`、`cl158_posthoc2.py`、`cl160_uncert.py`、CL169 包装与存储 | 摘要与 A7:14 是否一致、K、m、随机流 | 摘要一致；K 写死（M1）；M_REF 为 3.2495…，计划:312 已作模型替换；CL155 随机流 `[20261113,155,窗,n]` 与计划:314 一致 |
| `cl143_t3.py` | 摘要与 A:377 是否一致、计数断言 | 摘要一致；断言 423（M1） |
| `cl172_run.py`、`cl172_sampler.py` | 摘要与 NE:50 是否一致、K | 摘要一致；K_AUTOBOT = 14；计划:64 已改子流模型名 |
| `cl168_cross.py`、`wrap_cl168.py` | 摘要与 NE:51–52 是否一致、m 的用途 | 摘要一致；见 S1 |
| CL286 `amendment04/cl286_analysis.py`、`stageA/stageB` 的 `cl286_gates.py`、`cl286_forward.py`、`cl286_constructed.py`；`CODE_FREEZE_CL286_AMENDMENT_03.md` 的权威表 | 槽号范围、固定英文、门计数、对齐抽次 | `aligned_mask` 按实际 k 计算，可随 31 槽给出 992；其余写死见 M1 |
| NE 全文中与 K 有关的条款 | 代码绑定（NE:40–55）、R1 计数（NE:62）、停止线（NE:121） | 2,742／173、2,400 与计划:116,132 一致；“只包装”条款见 M1 |
| A（Stage 2 冻结稿）A6、B3、B5、B10 及 A5/A6/A7 补充 | 26/52 与 837/818/800 的出处、T3 绑定 | A:164 与 R1157:20 一致；T3 见 M1 |
| 裁定记录 Late、R1157、R1205、R1236、R0121、R0049、Lead | 计划中逐字引文与归属 | 计划:3,5,160,181–189,209,227,257,282,326,351,357–365,371,484 引文与原记录逐字相符；待确认项见 M4 |
| DEV、CL447 第 1–3、6 节 | 训练集计数 | 见 M3 |
| V:6 | 跨模型族复审的出处 | 要求成立；见 M4 |

## 没有核的部分

- 没有运行任何程序、门、拟合或核对；“照字面执行即停止”是对源代码的静态推断。
- 没有核验第 7 型分位能否在 AutoBot 正 L 计数上复现 26、52 及 837／818／800。这要读逐窗计数表，本审阅不打开逐窗表。
- 没有打开 `OUT`（wayformer.py）与 `CFG`，逐行核对六模态输出格式与优化器设置；只沿用此前复审的结论，它们在本审阅中未另核。
- 没有找到名为 `cl137_writeback.py` 的文件，CL137 写回程序本身未打开；`cl137_inplace_equivalence/` 未读。
- CL286 的 controller、runtime、truth、preflight 及各次修订的测试未逐个通读，只检索了 K 相关常数。
- Survey、Gate、SCOPE、H1、H2、G2、G3、RD 的其余部分、PH 系列提示词、P1/P2/P4、A1–A5 未逐行通读，只在需要时定点查看。
- 没有打开任何 dev 标签、逐窗或逐日结果表、账本内容、切分清单、留出或封存数据、WOMD 数据，也没有连接服务器。
- 本审阅提出的替换文本是建议，不构成负责人签署。
