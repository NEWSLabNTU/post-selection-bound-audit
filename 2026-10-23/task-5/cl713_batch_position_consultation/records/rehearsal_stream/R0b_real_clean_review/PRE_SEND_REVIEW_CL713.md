# CL713 发送前审查：`PACKET_BATCH_POSITION_r1.md`

- 审查对象：问询包 `9834f86752d4bf32b4f7861b40dde8bcf20529382730db581ab0d8fc21b543cb`。第 0 步 16 项比较全部一致，见 `records\s00_step0_claims_cl713_run1.txt`。
- 审查者：执行 CL713 派发（`69990f06…`）的 Claude Code 会话，2026-11-28 14:54 起读源，15:13 前后写完本文件（准确时间以文件的修改时间为准）。
- 范围：派发第 1 节第 2 条只要两件事：一是倾向或引导；二是对七个问题而言的事实缺漏，限于第 7 节十二个来源里本可读到的。别的不查。
- 尺度（派发第 2 节）：会改变回答者作答的倾向或缺漏才决定 REVISE，其余列为可改，不决定结论。
- 本文件不谈检查该用什么量、分组、统计量或线。
- 行号由 `records\cite_lines_cl713.py` 读出（`records\cite_lines_cl713_run1.json`）。标签：问询包 = 问询包本身；C067 等 = 问询包第 7 节的来源标签。

## 结论

VERDICT: CLEAN

我没有找到会改变作答的倾向或缺漏。下面列出 12 条可改项（A1–A3、B1–B2、C1–C7），都不决定结论。

- 第 3 节从噪声对照代码冻结记录的取舍漏了几条描述性事实（A1–A3），但同一节已给出能界定它们的量。
- 第 4 节末条假设标明了“未经检验”。判断它所需的反向事实就在同一份包里，问题的问法也不预设它，所以不构成决定性的引导（见 2.2）。

## 1 核对与读取范围

**摘录逐字核对。**
- 第 8 节 56 条 line 摘录，与所引源文件的整行逐字相同，只去掉了插入的标签。
- 第 7 节 12 个来源的 SHA-256 全部与 claims 一致。
- 原始输出：`records\compare_excerpts_cl713_run1.txt`。

**各来源读了哪些部分。** “事实有没有缺”的结论只对下表的范围成立。

| 标签 | 文件 | 读的范围 |
|---|---|---|
| C067 | `REPORT_CL131_B.md` | 第 55–204 行（B4 不变量、B5 账本、B6 测速、B8 计数、§7） |
| C068 | `tools\cl131\ledger.py` | 全文（226 行） |
| C069 | `tools\cl131\scoring.py` | 第 80–115 行 |
| C070 | `tools\cl131\semantics.py` | 第 1–60 行 |
| C071 | `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | 第 125–150 行（A4）、第 285–310 行（B3） |
| C072 | `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md` | 第 1–20 行 |
| C073 | `CODE_FREEZE_CL286.md` | 第 150–294 行（§6.1–§7、§8 开头） |
| C074 | `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` | 第 1–40 行（共 54 行） |
| C075 | `HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` | 第 183–195 行。另在本文件内检索过装批相关词（无命中）和带符号的 mm 小值。其余只读了摘录行。 |
| C076 | `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md` | 第 1–8 行；第 490–502 行（每行前 300 字）；本文件内检索 batch / 128 / 账本 等词的命中行 |
| C077 | `count_forwards_cl684_run1.txt` | 全文（9 行） |
| C078 | `RULINGS_2026-11-28_0852_three_items.md` | 全文 |

## 2 派发点名要专门看的两处

### 2.1 第 3 节对已有测量的取舍与写法

**写法核对：以下几句有来源支持。**
- 问询包第 27 行 "So repeating the formal batching reproduces the formal ledger bit for bit"：闸 V 按正式分批重做 8,745 片，0 不一致（C026、C027）；E2 原样重跑两次逐位相同（C043）。
- 问询包第 28 行 "sit at many batch positions in batches of many sizes"：与 C074第 28 行 "同一窗口的抽取按 q 的顺序连续装批" 一致。同一行规定批大小取账本头的 batch_size、尾批取实际长度。
- 问询包第 31 行 "Not measured (our description of the record as far as we have read it)"：我读的 C073 §6.2–§7 里，闸 R 只拿 S0 内容的行与正式 S0 比较，闸 V 用同一分批。这与该句一致。
  - CL131 B4 的批次翻转（C019）翻的是哪些行，C067 没写，我核不到。
- 写法与先后：先放登记的容差（C009–C014），再放实测，再放原因与无标签量。我没有看出措辞把回答者推向哪一边。

**取舍：代码冻结记录里没进包的几条。** 都与七个问题有关，但都不决定结论。

- **A1（可改）跨窗分布。** 包里有 T1D 的均值、最大值与超阈窗数（C054–C056），没有跨窗分布。
  - 出处：C073第 230 行 "| 20261006 | 1.48e-5 | 0.00150 |" 及下两行：中位数约 1.5e-5 mm，P99 约 0.003–0.004 mm。
  - 与第 4 问的“大小”有关。不决定结论：包里已有的均值、最大值与超阈窗数已经界定了它。
- **A2（可改）差值落在哪些帧和模态。**
  - 帧：C073第 245 行 "差值集中在打分不用的后 30 帧"。
  - 模态：C073第 246 行 "各窗最大差值多落在概率最低的两个模态"。
  - 与第 1 问“用哪个量”有关。不决定结论：C038 已并列六模态 60 帧的最大差（3.490e-4 m）与存储 30 帧的最大差（9.49e-5 m）；T1D 本身就是 Top-1、前 30 帧上的量。
- **A3（可改）T1D 最大的窗。** C073第 269 行 "它们都是末批只有 6–28 行的窗"。
  - 与第 1、2 问的分组有关。不决定结论：C044（行数 1 与 12–20 的批差值最大）与 C048（末批 ≤ 80 行全部有差）已给出同一方向的事实。
- **未取的判读句。** C073第 271 行 '"不远小于 1 mm 即在冻结前停"的条件不成立' 是执行方的判读，不是测量。没进包不构成缺漏。

**措辞上的一处可改。**
- **B1（可改）** 问询包第 36 行 "the largest single-coordinate differences measured are at the 0.1 mm scale"：所指的两个值是 0.187 mm（C019）与 0.349 mm（C038）。
  - 后者是 0.1 mm 的三倍多，而同一行引的赢家差中位数是 0.499 mm（C022）。
  - 不决定结论：两个原值就在紧接的摘录里。直接写出两个值更不易被读成“约 0.1 mm”。

### 2.2 第 4 节末条：项目内部未经检验的假设

问询包第 38 行 "A hypothesis raised inside the project, untested"。

**为什么不构成决定性的引导：**
- 这一句标明了是项目内部的假设、未经检验，并用了 “could”。
- 负责人裁定（C033）给这项检查起的名字本身就是“位置方向性检查”。不写这一句，回答者就不知道这项检查为什么要做，第 4 问 (c) 也就缺了来由。
- 判断这一假设所需的事实在同一份包里，而且有的与它相反：
  - 原因记录写的是批形，即批的行数（C040）；同一条记录写明 C073第 189 行 "同一批形下结果逐位可复现"；
  - 同一批内各行逐位相同（C043）；
  - 问询包第 35 行 "A deviation on the original-input row therefore shifts all gains of the window by the same amount"。
- 问题的问法不预设这一假设：问询包第 52 行 "grouped by what (position, batch number, action type, slot, system)" 并列了五种分组。第 7 问又明确请回答者指出倾向。

**它可能带来的偏向：**
- 只写了一种作用方向（抬高跨种子一致性读数）。
- 只说“位置”，而记录把差值归因于批的行数。这可能让回答者先想到按批内行号分组。

**判断：不改变作答，列为可改。**
- **B2（可改）** 可以写明这里的“位置”同时指批内行号与所在批的行数，两者都由动作身份决定（C044、C048）。
- 也可以写明这句话是负责人裁定这项检查的理由，作用方向本身未知。

## 3 其他可改项（事实）

- **C1 环境也是输出的决定因素之一。**
  - 问询包第 80 行 "a window's output depends only on (window, batch size," 是源文件的一整行，句子在下一行才结束。
  - 下一行是 C068第 9 行 "checkpoint, environment) - a resumed run reproduces an uninterrupted one"，也就是说输出还取决于 checkpoint 与环境。
  - 与第 5、6 问有关（留出账本在哪台机器、哪套库上跑）。不决定结论：C040 已写明差值来自 GPU 选的计算路径。可以把这一行补进摘录。
- **C2 第二个模型计划的地位与已绑定的批大小。**
  - 问询包第 26 行 "The signed plan of the second model carries the same two lines"：该文件自述是冻结候选稿，C076第 3 行 "本文件为第二份冻结候选稿"；签了字的是披露表的各行（C022、C023 的签署列）。
  - 该计划已为 Wayformer 的非自车账本写定批大小：C076第 132 行 "两颗均须 batch 128、full store、highest 与确定性"。
  - 与第 5 问“后续模型的评估装批”有关。不决定结论：问询包第 44 行 "For later models the owner has ruled (our description)" 已给出后续模型的路径（改批检查、失败则逐动作前向）。但回答者若建议换装批，应当知道已有这条绑定。
- **C3 批大小与吞吐的实测表。**
  - 包里只有 C021 的汇总句。
  - 原表：C067第 114 行 "| 64 | 36.1 | 335 |"（批 64 每秒 335 次，批 128 为 985 次）；报告同时说明 C067第 119 行 "吞吐随批大小不单调"，同机干扰，不能外推。
  - 与第 2、6 问的前向代价有关。可改。
- **C4 登记的跨种子读数不全。**
  - 问询包第 37 行 "Registered cross-seed readings: [C015][C016]" 只摘了 B3 的第 2、3 项。
  - 第 1 项 C071第 298 行 "1. **H 的窗口级一致性**" 的数值在 C028 里出现，定义却没摘。
  - 第 4 项 C071第 301 行 "4. **选择器的迁移**" 没有出现。
  - 与第 4 问 (c) 有关。可改。
- **C5 “靠近零的读数”指哪些，包里没说。**
  - 问询包第 55 行 "(b) readings near zero, (c) cross-seed agreement readings"。
  - 在我读过的范围内，十二个来源里只有一处相关数值：C075第 193 行 "均值从 +5.118 降到 +0.264 mm"。这是开发集披露，不是登记读数。
  - 所以按派发的定义，这不算“本可从来源读到”的缺漏。包里点名所指的读数即可。可改。
- **C6 登记的操作参照 Δ 没有进包。**
  - C076第 490 行 "Δ = 3.185 mm (1% of development native error"。
  - 第 4 问问用哪些参照量，回答者不知道有这一项。不决定结论：包里已有更严的尺度，即赢家差中位数 0.499 mm（C022）。可改。
- **C7（只记录，不需改）** 问询包第 46 行 "every shard stores each action's output with its identity"：与 `ledger.py` 的 `run_window`、`action_table`、`align` 一致。
  - 换批大小要用新的输出目录：C068第 142 行 "was written with another header (checkpoint/cache/batch/tools); use a new dir"。
  - 这与“不改代码”一说不矛盾。

## 4 没有标签的句子：核到的与核不到的

**核到的：**
- 问询包第 20 行 "The formal development ledgers of the three systems used batch size 128 (our description)"：闸 V 按正式分批重做账本，得 14,828 批（C026），等于 C035 中 batch=128 的批数。
- 第 2 节的行序与切块：C001–C005 与 `semantics.py`、`ledger.py` 的代码一致。
- 替换动作只在 14 个非目标槽全满时才有；这时删除行数固定，所以行号是类型、槽位、候选序号与候选数的函数。
- 第 3 节第 27、28 行的推断：见 2.1。
- 问询包第 35 行 "A deviation on the original-input row therefore shifts all gains of the window by the same amount"：与 C008 的 D = J0 − J 一致。
- 第 5 节关于账本工具的一句：见 C7。
- 开发集 2,915 窗、40 个车日：C067 B8 表。

**核不到的**（派发第 1 节第 3 条：列出，不因此单独判 REVISE）：
- 问询包第 44 行 "For later models the owner has ruled (our description)"：十二个来源里我没有读到这条裁定的原文。
  - 另外，问询包第 44 行 "For the third model the choice between one action per batch and batched forwards is open" 只说第三个模型的选择未定。
  - 而裁定记录把单样本吞吐也与 Wayformer 连在一起：C078第 15 行 "Wayformer 的单样本前向吞吐与 MTR 的一并测"。
  - 审查方说明写的是：C078第 22 行 "评估装批在单样本前向与批量前向之间选哪个，他没有定，等吞吐读数"。
  - 从这两处我判断不了这一未定的选择是否也包括 Wayformer。
- 问询包第 36 行 "the median gap between the best and the second-best action is quoted in [C022]"：C022 原文写的是 “winner gap”，我读过的范围内没有它的定义。
- CL131 B4 批次翻转时被比较的行是什么内容（见 2.1）。
- 第 5 节 "scored tables are stored"：没有核。

## 5 独立性与读取的说明

- 禁读清单照守。我没有打开假设与推理台账、研究日志，也没有打开 `cl712_*`、`cl714_*`、`cl715_*`、`cl695_design_r9` 及更早的设计页。
- C077、C078 分别位于 `cl684_design_r7_section8\`、`cl685_design_r8_handoff\` 目录。这两个目录也是 r9 之前的设计工作目录。
  - 派发第 1 节第 2 条把第 7 节十二个来源列为可读，所以我只逐个打开了这两个点名文件（一份计数输出、一份裁定记录），没有打开这两个目录里的设计页，也没有列这两个目录。
  - 这是我的取舍，报告里单列。
- 本会话启动时自动载入的记忆索引里，有一行关于 CL715 任务运行状态的记录（只写了运行阶段与机器）。我没有打开那条记忆，也没有打开 CL715 目录。那一行不含对“有方向”如何判的任何看法。
- 同目录的 `body_*`、`build_*`、`excerpts_*` 没有读。没有使用子代理。
