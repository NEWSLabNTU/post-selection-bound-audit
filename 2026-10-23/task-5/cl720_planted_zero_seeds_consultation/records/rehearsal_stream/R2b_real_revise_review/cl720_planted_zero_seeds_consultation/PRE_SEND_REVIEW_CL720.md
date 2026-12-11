# CL720 发送前审查：`PACKET_ZERO_LEVEL_SEEDS_r1.md`（与旧问询包 r7 一起读）

- **审查对象：**
  - 问询包 `0b8aa23309c697e96398c010ccc25b55959509d9dfec25d42e6c1a976ad6b793`；
  - 旧问询包 r7 `370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329`。
  - 第 0 步 17 项比较全部一致（`records\s00_step0_claims_cl720_run1.txt`）。r7 及其 15 个绑定来源的摘要今天仍与 r7 所记一致（`records\check_r7_sources_cl720_run1.txt`）。
- **审查者：** 执行 CL720 派发（`6733a764…`）的 Claude Code 会话，2026-11-28 16:02 起。
- **范围：** 派发第 1 节第 2 条要两件事：一是倾向或引导；二是对六个问题而言的事实缺漏，或与 r7 里的数对不上。别的不查。
- **尺度：** 会改变作答的才决定 REVISE。本文件不谈该用的统计量、次数或线。
- **行号与标签：** 行号由 `records\cite_lines_cl720.py` 读出（`records\cite_lines_cl720_run1.json`）。标签：
  - 问询包 = 新问询包；
  - r7 = 旧问询包 r7；
  - C133、C129 = r7 第 8 节的来源标签：r7第 134 行 "[C133] cl231_policy_stage_real_run/REPORT_CL231.md"；r7第 130 行 "[C129] cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md"；
  - C11 = 15:46 裁定记录。

## 结论

VERDICT: REVISE

**决定结论的只有一条（D1）：** 第 2 节说拟合能否逐位重复“没有核”。但 r7 自己的来源 C133 里，已有一次同一真实标签表上的重跑及其逐字节比较结果。这条事实直接关系第 2、4 问的作答。

其余各条都不决定结论，列为可改。

## 1 读取范围

| 文件 | 读的范围 |
|---|---|
| 问询包 | 全文 |
| r7 | 正文全文（第 1–140 行），以及第 9 节中新问询包所引各节涉及的摘录：C009、C010、C017、C018、C021、C025–C033、C045–C050、C084–C086、C107–C110 |
| C133 `cl231_policy_stage_real_run\REPORT_CL231.md` | 第 70–84 行；第 1530–1540 行；本文件内检索“逐位／逐字节／一致／不变／随机流／seed”等词的命中行 |
| C129 `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md` | 第 1–20 行（CL713 时读过，本轮由行号脚本再取） |
| C11 `RULINGS_2026-11-28_1546_three_items.md` | 全文 |
| 发送脚本 | 全文的 `diff`（相对 `send_packet_cl713_stream.py`） |

没有打开问询包 Z03、Z04 所指的 `cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt`：该目录在本派发的禁读清单里。第 1 节“已同意的设计”的原始依据，即 C11 所引的把关记录 U02，也在同一目录，同样没有打开。

## 2 决定结论的一条

**D1　拟合可重复性已有记录，问询包写成“没有核”。**

- 问询包第 28 行 "Whether two fits on the same label table give the same U (whether the fit is repeatable bit for bit) has not been checked by us"。同一行还说 "how the frozen code seeds its fits we have not re-read for this packet"。
- 首轮之后的两次标签变体运行各重跑了“主 93”次拟合：r7第 232 行 "[C085] First-round report, run table"；r7第 233 行 "[C086] First-round report, run table"。
- 这两次重跑的结果在 C133第 76 行 "`add_main` 与 `loso_main` 的 `actions/G_direct_s{20261006,20261007,20261008}.csv`"：
  - 两次重跑中主 G_direct 的动作文件与选择文件，与首轮 R-own 对应文件逐字节相同，三个系统、共 12 项；
  - 同一节 C133第 73 行 "`device` cuda" 记有设备与 cuBLAS 设置。
- 种子：C133第 1536 行 "| 策略 | 系统 | 外折 | outer_seed / final_seed |"，每个外折与最终拟合各有固定的种子编号。C129第 4 行 "`core.py` 按每次拟合重建随机流"。
- 登记里另有逐字节相同的验收要求：C129第 20 行 "既有输出按 v1.1 的同输入、同平台逐字节相同要求验收"。
- **这条记录覆盖到哪里：** 只覆盖 G_direct，只覆盖同一份代码（v1.2）、同一份真实标签表、同一台机器，比较的是动作与选择文件。
  - P_del 没有被重跑。
  - 换标签表（置换后的背景）时随机流是否不变，这条记录不直接回答。
- **为什么决定结论：**
  - 第 2 问（问询包第 47 行 "or a run on the unpermuted gains made with the same code and settings as the zero-level runs"）要回答者说出两种选择各自的假设。同代码、同输入重跑是否得到同样的结果，正是其中一条假设。
  - 第 4 问（问询包第 49 行 "If the fit is not repeatable, how should that enter?"）让回答者为“不可重复”的情形作答，而记录对 G_direct 已有观察。
  - 回答者照现在的写法，会把可重复性当作未知来作答。
- **怎么改（只说缺什么，不替回答者下判断）：** 把上述记录及其覆盖范围写进第 2 节，或作为 r7 来源的摘录给出。

## 3 派发点名的三处

**3.1 第 1 节对“已同意的设计”的转述。**
- 能核的部分与 C11 一致：
  - 问询包第 13 行 "our description of the agreed design; it is not yet a registered text"，与 C11第 24 行 "第 3 条的“同意”不是登记补充说明的签字" 一致；
  - 第 1 节末段与 C11第 13 行 "零档种子数送问询"、C11第 25 行 "比的是哪个量、真实运行那一侧用已存的数还是在同一批里重跑" 一致。
- 各项设计细节的原始依据在禁读目录里，我核不到（见第 5 节）。
- 措辞上，我没有看出它夹带对本次问题的倾向：
  - 问询包第 19 行 "the zero-level fit's actions obtain on the same planted surface" 是已同意的恢复判据，写的是零档在植入档读数里的角色，不是本次要定的“真实对零档”的比法；
  - 问询包第 20 行 "one draw can keep chance alignment" 是已同意设计自带的局限，与第 3 问有关。它如实，不规定次数。
- 不决定结论。

**3.2 第 2 节两条“没有核”。**
- 拟合能否逐位重复：不足以作答，见 D1。
- 置换之间 U 的离散度：问询包第 28 行 "The spread of U across permutation draws is not known"。
  - 在我读过的范围里没有任何置换抽次的读数。r7 第 3.1 节的噪声标签是独立高斯噪声，问询包第 27 行 "those labels were independent Gaussian noise, not permuted real gains" 已写明，与 r7第 174 行 "[C027] Pipeline-code report (synthetic labels)" 一致。
  - 问询包第 34 行 "these describe day-to-day variation of one fitted table and are not a statement about permutation draws" 与 r7第 168 行 "[C021] Policy-stage registration (frozen)"（带不含重新拟合的不确定性）一致。
  - 写“未知”如实，也足以作答，第 3 问本身就要回答者说明推导。

**3.3 第 5 节第 1 问括号里的三种形式。**
- 问询包第 46 行 "for example a rank among draws, a difference with an interval, a description"。
- 三者标明是举例，分属排序、带区间的差、描述三类不同性质的读法，没有排除别的形式。第 6 问又请回答者指出倾向。
- 我判断不构成引导。

## 4 数字与 r7 的对照（可改与已核）

**已核，一致：**
- 问询包第 26 行 "The three-system mean U of G_direct was -1.577 mm"：r7第 52 行 "| G_direct | three-system mean | -1.577 | -4.061 to 0.907 | 2.484 | no |"。
- P_del 的 -1.006 mm 与半宽 1.182 mm：r7第 60 行 "| P_del | three-system mean | -1.006 | -2.188 to 0.176 | 1.182 | no |"。Delta 3.185 mm 与 r7 第 1 节相同。
- 问询包第 29 行 "one G_direct set of fits for three systems took 4,097 s and one P_del set 1,608 s"：
  - 由 r7 摘录算得 1,538 + 1,077 + 1,482 = 4,097 s（r7第 193 行 "[C046] Pipeline-code report (synthetic labels), time by segment"）；
  - 579 + 491 + 538 = 1,608 s（r7第 194 行 "[C047] Pipeline-code report (synthetic labels), time by segment"）。
- 慢倍数 2.777：r7第 231 行 "[C084] First-round report, run table" 的 8:42:49（31,369 s），除以 r7第 192 行 "[C045] Pipeline-code report (synthetic labels)" 的 3:08:17（11,297 s），得 2.777。
- 所以 Z03 所引的数虽然出自禁读目录里的文件，都能由 r7 的摘录独立算出。
- 第 2 节关于登记的一条，与 r7第 104 行 "The policy stage was registered to run once on the real labels, and a rerun must be recorded with its reason" 一致。

**可改：**
- **E1　计划的拟合组数不能从第 1 节复原。**
  - 问询包第 30 行 "with all levels and forms, 11 G_direct sets and 4 P_del sets [Z04]"，出处在禁读目录，我核不到。
  - 第 1 节没有写负向形式跑哪几档，也没有写 P_del 跑哪些形式。回答者无法由第 1 节数出 11 与 4。
  - 与第 3、5 问的代价推算有关。不决定结论：两个总数已给出。
- **E2　同机并行的说明。**
  - 问询包第 29 行 "Whether several sets can run side by side on the available machine without slowing each other has not been measured" 如实。
  - r7 第 3.1 节只说 CPU 为瓶颈；首轮真实运行也用了 GPU（C133第 73 行 "`device` cuda"）。可补一句运行同时用到 GPU，不决定结论。

## 5 没有标签的句子：核不到的

- 第 1 节各项设计细节，包括背景标签的置换方式、信号大小的定义、各档、各形式与恢复判据。原始依据（C11 所引 U02）在禁读目录 `cl709_planted_signal_answers_gate\`。
- 第 2 节的计划组数（见 E1）。
- 第 2 节 "the owner has agreed to that route in principle"：C11第 24 行与之相容，但“动用已存真实收益”这件事本身写在 U02 第 4 节，我没有读。

## 6 独立性说明

- 禁读清单照守：没有打开台账、研究日志、`cl719_*`、`cl721_*`、`cl709_*`、`cl700_*`、名字带 sealed 的目录及设计页各稿。
- Z03、Z04 只由问询包的 claims 回执得知其存在与匹配结果；它们所指的文件我没有打开。
- 同目录没有 `body_*`、`build_*`、`excerpts_*` 文件。没有使用子代理。
