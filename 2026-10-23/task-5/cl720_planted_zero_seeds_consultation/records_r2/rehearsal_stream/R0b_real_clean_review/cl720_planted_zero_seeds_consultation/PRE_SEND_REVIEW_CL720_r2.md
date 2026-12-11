# CL720 r2 发送前审查：`PACKET_ZERO_LEVEL_SEEDS_r2.md`（与旧问询包 r7 一起读）

- **审查对象：** 问询包 r2 `e31dd951def828d88217918f76b4703eda73cb6ad2e77ea053e537da3260efbd`；旧问询包 r7 `370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329`。
  - 第 0 步 16 项比较全部一致（`records_r2\s00_step0_claims_cl720_r2_run1.txt`）。
  - 问询包 r2 的 10 条断言在本机重核，加两条对来源的事实核对，共 12 项全部一致（`records_r2\check_packet_claims_cl720_r2_run1.txt`）。
  - r7 及其 15 个绑定来源的摘要仍一致（`records_r2\check_r7_sources_cl720_r2_run1.txt`）。
- **审查者：** 执行 CL720 r2 派发（`9ec70fc9…`）的 Claude Code 会话，2026-11-28 16:37 起。
- **范围：** 照 CL720 第一份派发第 1 节第 2、3 条，对 r2 全文重做。两件事：倾向或引导；对六个问题的事实缺漏，或与 r7 的数对不上。
- **尺度：** 与上一轮相同，会改变作答的才决定结论。本文件不谈该用的统计量、次数或线。
- **行号与标签：** 行号由 `records_r2\cite_lines_cl720_r2.py` 读出（`records_r2\cite_lines_cl720_r2_run1.json`）。标签：
  - 问询包 = 问询包 r2；
  - r7 = 旧问询包 r7；
  - C133 = `REPORT_CL231.md`；
  - C129 = 补充说明 04；
  - 成本文件 = `cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt`。

## 结论

VERDICT: CLEAN

上一轮决定结论的缺漏（D1）已补上，转述与来源相符，覆盖范围写得不重不轻。新加的事实没有让第 2、4 问反过来推向某一种做法。计划组数可以数出。另有 3 条可改，都不决定结论。

## 1 读取范围

| 文件 | 读的范围 |
|---|---|
| 问询包 r2 | 全文；另与 r1 逐行 `diff`，r2 自述的改动之外没有别的差异 |
| r7 | 同上一轮：正文全文与新问询包所引各节的摘录 |
| C133 `REPORT_CL231.md` | 第 70–88 行；第 1530–1640 行（选择表）；上一轮的检索命中行 |
| C129 补充说明 04 | 第 1–20 行 |
| 成本文件 | 全文（11 行）。本派发第 3 节放开的唯一一个文件；该目录其余文件没有打开 |
| C11 15:46 裁定记录 | 上一轮读过全文，本轮未再读 |

## 2 派发点名的三处

### 2.1 可重复性记录的转述与覆盖范围

**逐句对照来源：**
- 问询包第 29 行 "each re-ran the main G_direct (93 fits) on the same real label table [Z05]"：与 C133第 86 行 "变体主流程各 93 条" 相符。“同一张表”见 C133第 74 行 "`label_header` 与 241 上 `HEADER.json`"：三次运行的标签表头与表 HEADER 完全相等。
- 问询包第 29 行 "for the three systems, 12 comparisons [Z06]"：与 C133第 76 行 "12 项全部 SAME" 相符。
  - 同一行把三颗种子的动作与选择文件写作“6 个文件”，并说 241 上 `cmp` 与本机 SHA 都核过。“12 项”是哪 12 项，原文不完全明确：两次重跑 × 6 个文件，或 6 个文件 × 两种比较。
  - 包里照原文写 12，没有替它解释，不算说重。
- 问询包第 29 行 "lists a seed number for every outer fold and final fit of each policy and system [Z07]"：C133第 1536 行 "| 策略 | 系统 | 外折 | outer_seed / final_seed |" 之下 G_direct、P_del、H_cv、G_rank 各 18 行（3 系统 × 5 外折加最终），由脚本数过（F1）。相符。
- Z08（随机流按每次拟合重建）与原文相符。
- **问询包第 29 行 "existing outputs are accepted under a requirement of byte-identical output for the same input on the same platform [Z09]"：** 原文 C129第 20 行 "v1.2 关闭变体时，既有输出按 v1.1 的同输入、同平台逐字节相同要求验收"，说的是 v1.2 关闭变体时与 v1.1 的比较。
  - 包里的转述去掉了“v1.2 对 v1.1、关闭变体”这个限定，读起来像一条一般的验收规则。见可改 F1。
  - 同一行另有 C129第 20 行 "开启变体时，另核对既有策略的动作、选择与数值报告不变"，Z06 的那次比较正是这一条的执行。
  - 不决定结论：包里写的是“要求”，没有写成“已通过的一般结果”，覆盖范围一句又写明了只及同代码、同表、同机。

**覆盖范围：**
- 问询包第 29 行 "P_del was not re-run" 与 "it does not concern a changed label table" 都与来源相符。
- “同一代码版本”：三次运行都用同一个 v1.2 部署包，见 C133第 21 行 "v1.2 部署 tar"。
- “同一台机器”：都在 241 上。
- 我没有看出说重：包里没有说 U 或模型参数逐位相同，只说动作与选择文件。也没有看出说轻：没有遗漏同一记录里与之相反的观察。

### 2.2 写进这条事实后，第 2、4 问是否反过来推向某一种做法

- 第 2 问未改：问询包第 48 行 "or a run on the unpermuted gains made with the same code and settings as the zero-level runs"。它仍要回答者说出两种选择各自的假设。第 2 节给了一条相关事实及其边界，没有替回答者下结论。
- 第 4 问末句改为问询包第 50 行 "Given what section 2 records about repeatability and its scope, how should fit randomness enter?"。它同时指向记录与它的范围，没有预设拟合随机性该放进来还是排除。三种变化来源仍并列在前一句里。
- 第 2 节里，“可重复”的记录与“不覆盖换表、换机、换版本”的限定在同一条里先后写出，篇幅相当。
- 我判断不构成引导。

### 2.3 计划组数能否由第 1 节数出

- 第 1 节给出：主形式五档、门控形式三档（问询包第 18 行 "(levels 4, 8, 16); a negative form whose sign flips per window"）、第二次抽取在 0 与 4 两档、P_del 到 8 倍为止。由此可得 5 + 3 + 2 = 10 组 G_direct 与 P_del 的 4 档。
- 第 1 节没有写的两点，现在只在第 2 节：
  - 负向形式跑几档、哪一档：问询包第 31 行 "the negative form at one level"，只说一档，没说哪一档；
  - P_del 只跑主形式、只有一次抽取：问询包第 31 行 "P_del has 4: the main form at 0, 2, 4 and 8 Delta"。
- 第 2 节已逐项列出，所以 11 与 4 能由包本身数出。总数与成本文件第 10 行 "PLAN reviewer_cl709 g_direct_sets=11 p_del_sets=4" 一致（F2 由脚本核过，只有这一行是 11）。
- 见可改 F2。不决定结论。

## 3 全文重做：其余各处

- **第 1 节、第 1 问括号、第 2 节其余各条：** 与 r1 逐字相同（`diff`），上一轮的判断不变。
  - 第 1 节能核的部分与 C11 一致，没有看出倾向；
  - 第 1 问括号里的三种形式标明是举例，不构成引导；
  - 置换间离散度写“未知”如实，r2 还补了“没有任何置换运行”。
- **数字与 r7：** -1.577 / 2.484、-1.006 / 1.182、3.185 一致。4,097、1,608、2.777 既由 r7 摘录算得（上一轮），也与成本文件原行一致（Z03，本轮由脚本核过）。
- **标题：** 问询包第 1 行 "r1 was returned by the pre-send review for one missing fact and is void" 告诉回答者有过一版作废稿。它没有说缺的是哪条，不影响作答。

## 4 可改（不决定结论）

- **F1　Z09 的限定。** 可写明那条验收要求是“v1.2 关闭变体时与 v1.1 的输出逐字节相同”（C129第 20 行），并写明 Z06 的比较是“开启变体时另核既有策略的动作与选择不变”这一条的执行。
- **F2　负向形式的档位。** 第 1 节可写明负向形式跑哪一档；第 2 节只写了 "the negative form at one level"。
- **F3　合成运行也用了 GPU。**
  - 问询包第 30 行 "The synthetic run was reported as CPU-bound (r7, section 3.1)" 与问询包第 30 行 "names a GPU device and four threads [Z10]" 前后对照，读起来像只有真实运行用了 GPU。
  - 但 r7第 192 行 "[C045] Pipeline-code report (synthetic labels)" 记有合成运行中 GPU1 利用率 0–12%。可补半句。

## 5 独立性说明

- 禁读清单照守：台账、研究日志、`cl719_*`、`cl721_*`、`cl723_*`、`cl724_*`、`cl700_*`、名字带 sealed 的目录、设计页各稿都没有打开。
- `cl709_planted_signal_answers_gate\` 只打开了放开的那一个文件。该文件另有两行记着两位回答者对 r7 设计的计划组数（13 组与 8 组）。它们关于植入档位的设计，不涉及零档次数，我没有据此作任何判断。
- 没有使用子代理。
