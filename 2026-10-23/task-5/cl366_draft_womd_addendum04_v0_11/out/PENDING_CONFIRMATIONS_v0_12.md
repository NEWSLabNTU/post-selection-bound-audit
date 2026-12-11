# WOMD 补充说明 04 v0.12：待确认项（CL394）

- T5 = `D:\Codex\2026-10-23\task-5\`。"v0.12 第 n 行"指 `out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_12.md`。"F31:n"指 `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND31.md` 第 n 行。
- C1–C3 是派发第 3 节点名的三项。C4 起是起草中发现、裁定没有覆盖的。
- 每项写：要确认的是什么、现稿怎么写、出处、可选做法与后果、与冻结规则或既有裁定的关系。不写推荐。
- P1–P9 已由用户 11-20 01:02 与 10:47 裁定，不再列。

## C1 带缺失时 P13、P14 怎么判分（派发第 3 节第 1 项）

- **现稿**：
  - v0.12 第 431 行："带为 NA 时无法确定两个水平是否一致，记'不判分：带不可用'"，标"待确认"。
  - 第 414 行指向这里。
- **出处**：F31:170（"Scoring with an NA band … record 'not scored: band unavailable'. This fills a gap in the rule without changing it, and needs confirmation."）。
- **与既有裁定**：12:22 的规则（`cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md` 第 12 行）只写了两个水平一致与不一致两种情形，没有写带为 NA。本项是对它的补充，不改它的两种情形。
- **可选做法与后果**：
  - (a) 照现稿：带为 NA 的 P13、P14 记"不判分：带不可用"，与"取决于水平，不判分"分开记。
  - (b) 并入现有的"不适用"：v0.12 第 340 行写"终点或所需的量为 NA 时，相关预测记'不适用'"。两种记法的含义相近，但标签不同。
- **与冻结规则**：都不碰冻结的登记。

## C2 P13、P14 判分的对象是合并量（派发第 3 节第 2 项）

- **现稿**：v0.12 第 431 行："P13、P14 判分的对象是合并量（依据：98.75% 带只给合并量，P6；待确认）"。
- **出处**：
  - 派发第 65 行；〔1047〕P6"旁列带只给合并量"。
  - v0.12 第 340 行写 P1–P15"一律按通过的种子的平均判，至少要两颗通过"，即合并量。
- **可选做法与后果**：
  - (a) 照现稿：P13、P14 按合并量的两条带判。
  - (b) 按每颗种子判：须另给每颗种子的 98.75% 带，与 P6 的"只给合并量"不合；F31:175 也写 "Scope B would be needed if P13/P14 are registered per seed"。
- **与冻结规则**：(a) 与第 340 行的一般规定一致；(b) 要改 P6 的裁定。

## C3 P3.1、P4 的五句英文论文句（派发第 3 节第 3 项）

- **现稿**：
  - 五句都逐字照第 31 轮 Fable 的回答写入，标"待用户逐字确认"（v0.12 第 182、200、245 行）。
  - 与补充说明 03 冻结版相比，只多了下面加粗的部分。
- **五句**：
  - 高分支（v0.12 第 188 行；F31:99）：For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits**, treating scenarios as independent**).
  - 低分支（第 196 行；F31:101）：With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits**, treating scenarios as independent**).
  - 第 3 支（第 234 行；F31:15）：At the nominal 98.75% lower limits **(treating scenarios as independent)**, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.
  - 第 4 支（第 238 行；F31:16）：At the nominal 98.75% lower limits **(treating scenarios as independent)**, each checkpoint's own winners keep at least half of their normalized excess over cross-seed transfer under a 0.1 m perturbation.
  - 第 5 支（第 242 行；F31:17）：Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale **(nominal 98.75% bands, treating scenarios as independent)**.
- **没有改的**：
  - √14 句（第 192 行）与第 2 支两句诊断句（第 228、230 行）与补充说明 03 逐字相同。
  - 上面加粗只为标出差别，正文里不加粗。
- **要确认的**：
  - "假定场景彼此独立"的英文写法 "treating scenarios as independent"。F31:42、116 都把"approved English rendering"列为缺失。
  - 第 5 支另加的 "nominal 98.75% bands"。F31:19、222 写明它须与限定一并批准。
- **与冻结规则**：补充说明 03 冻结版只管 nuPlan（第 7 行），不冲突。

## C4 版本表 v0.11 一行仍写"[起草时间]""未推送"

- **事实**：v0.11 已随第 52 次推送留档。依据：
  - `cl386_timestamp_push52\staging\push52_2026-11-20\SHA256SUMS_push52.txt` 第 69 行列着 `233a4916…  cl366_draft_womd_addendum04_v0_11/out/WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md`；
  - `cl386_timestamp_push52\REPORT_CL386.md` 第 6–7 行：提交 `276cac77ee07fda7d0ace3cb5c5eefe533391f5f`，`2026-11-20T01:11:31+08:00`。
- **现稿**：v0.12 第 21 行没改。派发只授权改 v0.9 一行（P2）。
- **可选做法与后果**：
  - (a) 下一版照推送记录改 v0.11 一行。"写于"一栏仍须审查方填。
  - (b) 冻结时一并改。
  - (c) 不改：版本表与推送记录不一致。
- **与冻结规则**：不冲突。与 P2 改 v0.9 一行的做法同类（把关意见 K1）。

## C5 第 9 节仍是"写 v0.11 时"的状态

- **现稿**：
  - 第 9 节表头仍为"状态（写 v0.11 时）"。
  - "独立的 Codex 会话复审"一行写"v0.8–v0.11 的改动尚未复审"（v0.12 第 500 行），没有提 v0.12。
  - 派发没有要求更新第 9 节。
- **可选做法与后果**：
  - (a) 冻结前按当时的执行记录整节重写，表头改为冻结时：各行反映冻结时的真实状态。
  - (b) 只把复审一行改为"v0.8–v0.12"：其余各行仍是 11-19 的状态。
  - (c) 不改：第 9 节明确是 v0.11 时的快照。
- **与冻结规则**：不冲突。

## C6 第 8 节第 8 条引用的 CL308 规格版本

- **现稿**：v0.12 第 468 行引 CL308 规格 v0.2（`cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md`，`5e17c74b…`）。这是本机现有的最新版本。
- **事实**：
  - 该规格第 3 行自称 "Draft for review"，并以补充说明 04 v0.8 为底（行号指 v0.8）。
  - 派发要求"CL308 规格填版本与 SHA"，没有说填哪一版。
- **可选做法与后果**：
  - (a) 照现稿绑 v0.2：冻结后若 CL308 规格再改，第 8 条指向的仍是 v0.2，须另出补充说明才能改绑。
  - (b) 冻结时改绑当时生效的版本：要先确认那一版已复审。
  - (c) 写成"CL308 规格（冻结时生效的版本，SHA 记入冻结记录）"：不在正文里钉死版本。
- **与冻结规则**：不冲突。F31:55 原句也留了 "[version/hash]" 待填。

## C7 第 7 节"带"是否加一句"假定场景彼此独立"的一般说明

- **事实**：
  - F31:12 写：草稿的一般带说明"已经说了带假定场景彼此独立"（WD:281–296）。
  - v0.11、v0.12 的"带"一节没有这样的话。v0.12 第 353 行只写"带只含以这几颗 checkpoint 为条件的场景抽样误差，不含重新训练的差异"。
  - F31:12 是 Fable 的理由，不在派发点名的行号里。但它是"第 2 支诊断句不加限定"的理由之一，而这个前提不成立。
- **相关**：第 26 轮两份回答都把终点的带描述为假定场景独立（`response_codex\RESPONSE_ROUND26.md` 第 7 行；`response_fable52\RESPONSE_ROUND26.md` 第 27 行）；CL366 报告建议 5 也提过。
- **可选做法与后果**：
  - (a) 在第 7 节"带"里加一句"带假定场景彼此独立"：第 2 支诊断句与终点的带也被这句覆盖，F31:12 的前提成立。
  - (b) 不加：只有加了限定的五句论文句点明这一假定。
- **与冻结规则**：都不改任何带的算法、水平或判据。

## C8 冻结的时点要等第三颗种子训完（后果，供知悉）

- **事实**：
  - 第 8 节第 9 条第 1 步要求训练集一侧的误差与位移表、C-train 的取值在本补充说明冻结之前封存。这本是第 3 条的原有规定（11-18 12:02 裁定）。
  - C-train 是"每颗种子用自己的模型在训练记录上的误差 e"（v0.12 第 276 行），第 12b 项的训练集表也按种子算。所以冻结要等第三颗种子训完，并做完 CL268 第二阶段的前向与封存，但不必等它的正幅预测生产。
  - F31:87、224 与审查方读后对照第 5 节第 5 条都指出这一点。
- **可选做法与后果**：
  - (a) 维持：冻结排在第三颗种子训完、训练集一侧的表封存之后。
  - (b) 只要求已训完的种子的表先封存，第三颗另行封存：要改 12:02 的裁定与第 3 条。
- **与既有裁定**：(b) 与 12:02 的裁定冲突。

## C9 阈值比较用不用舍入后的数

- **事实**：
  - F31:3 提议一条新约定："comparisons use unrounded values and that division by zero counts as undefined, never ±∞"。
  - F31:148、227 把"比较的精度与舍入约定"列为缺失。
  - 这几行不在派发点名的范围内，本稿没有采用。
  - v0.12 已有"分母为零即无定义"的规定（第 153 行等），但没有写比较用未舍入的值。
- **可选做法与后果**：
  - (a) 加一句"与门槛比较一律用未舍入的值"：边界情形（如 l 恰为 0.50）按计算值判，不因显示的位数而变。
  - (b) 不加：由执行规格定。
- **与冻结规则**：不改任何门槛。
