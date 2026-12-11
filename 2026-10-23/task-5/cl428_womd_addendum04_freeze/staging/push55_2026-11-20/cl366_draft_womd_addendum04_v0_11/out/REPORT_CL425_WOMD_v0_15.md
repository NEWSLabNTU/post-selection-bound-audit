# CL425 回报：WOMD 补充说明 04 v0.14 → v0.15（冻结候选稿）

- 写于 2026-11-20 18:46（本机时钟，UTC+08:00）。执行方：写出 `REPORT_CL406_WOMD.md` 的同一个 Claude Code 会话。
- 依据：`T5\cl425_womd_rulings_1825_predictions_push54\DISPATCH_CLAUDE_CODE_REVISE_WOMD_ADDENDUM04_v0_15.md`，`fdc03197ffe78aec332055cc318187ceecda10c579cd21a504831bdaeb542760`（本机重算相符）。
- 动手的前提（派发第 3 行）：第 54 次推送的回报 `REPORT_CL425_PUSH54.md` 已在（文件时间 18:33，SHA `c01554551c06a23c773a74380b72965a6b86d0ebe30e6c08ea2c572efd5a69ac`）。提交 `87bb7b9f056985c6153ccc548f495ea70beeb8ec`，时间 2026-11-20 18:32:28（第 6–7 行）。
- v0.15 定稿于 2026-11-20 18:43:58（本机文件修改时间）。
- 没有运行研究代码，没有连服务器。没有打开 WOMD 评估真值、预测分片、逐窗或逐场景的结果、切分清单、留出或封存数据。
- 记号：T5 = `D:\Codex\2026-10-23\task-5\`。"v0.14 第 n 行""v0.15 第 n 行"分别指两版草稿。

## 0. 做了什么

- 照派发，没有用 workflow，没有派生子代理，一个会话做完。
- **输入**：派发列的 11 项（12 个文件，CL308 的两份续跑回报算一项）逐个重算 SHA，全部相符（第 5 节）。没有遇到两份来源冲突，没有停下。
- **做法**：先把 v0.14 原样复制，再用脚本逐处做字面替换，每处的原文在 v0.14 中恰好出现一次。旧版文件一个都没改，v0.14 的 SHA 交付前重算仍为 `a17e5c2b…`。
- **不变的部分**：
  - 8 句英文论文句（含两句诊断句）与附录 A 的 8 条披露逐字节不动。
  - 两版各 16 行引用块，逐行相同；附录 A 到文末逐行相同。
  - 没有改动任何臂、终点、判据、区间水平、数值门槛、读法或英文句，也没有遇到要动这些才能写通的地方。
- **差异**：`diff -d` 共 17 块，逐块对应派发各条，见 `CHANGES_v0_14_to_v0_15.md`。
- **引用前另行打开、读到所引行的原文**：
  - `AMENDMENT_01_SPEC_CL306_v0_2.md` 第 5、9、11、42–50、70 行；
  - `AMENDMENT_01_SPEC_CL308_v0_2.md` 第 5、10、28 行；
  - `REVIEW_EXECUTION_AMENDMENTS.md` 第 10 行；
  - `CONFIRMATION_WOMD_ADDENDUM04_v0_14.md` 第 81、87 行；
  - `REPORT_CL308_WAVE1_RESUME.md` 第 13–23 行（核对更正后的引用范围）；
  - `REPORT_CL308_WAVE1_RESUME2.md` 第 3、17–26 行；
  - `REPORT_CL308_WAVE1_RESUME3.md` 第 3、9–29 行；
  - 18:25 裁定记录第 15、29–34、38–41 行；13:06 裁定记录第 18–19 行；
  - `WOMD_PREDICTIONS_v1_0.md` 第 3 行；`REPORT_CL406_WOMD.md` 第 5 行；
  - 第 53、54 次推送的回报第 6–7 行与清单（见第 3 节）。

## 1. 新文件的 SHA-256

| 文件（`T5\cl366_draft_womd_addendum04_v0_11\out\` 下） | SHA-256 |
|---|---|
| `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_15.md`（681 行） | `f63d1bad8b4057a17767f266945f85a80f2653e3375d3fe682a8318c083f49b5` |
| `CHANGES_v0_14_to_v0_15.md` | `13cbe1d9a81af18cf2b5cefda5254c810799ed32d17baac080c08a58da4f1a90` |

本回报自身的 SHA 在回复中给出。

## 2. 没能照写的地方

1. **第 214、232 行（超出所列行号）。** 派发第 3 条列的行号里有第 277 行"三句的英文待用户逐字确认"。第 214 行"这五句的英文待用户逐字确认"、第 232 行"高、低两句的英文待用户逐字确认"是同一项 C3，派发没有列。18:25 裁定第 3 条确认的正是这五句（含第 220、228 行），所以照第 277 行的写法一并改了（v0.15 第 234、252 行）。若只应改所列的行，退回这两处即可，不牵动别处。
2. **第 3 行。** 派发第 1 条没有点名"写于"日期这一行。照 v0.14 的先例，在"v0.12、v0.13、v0.14 写于 2026-11-20"里加了 v0.15。
3. **第 9 节"时间戳推送"一行（v0.14 第 585 行，v0.15 第 607 行）。** 派发第 5 条要求其余各行写"无新记录"。这一行的事项就是时间戳推送，而 v0.12、v0.13 已随第 53 次推送留档，v0.14 已随第 54 次推送留档。写"无新记录"会与版本沿革矛盾，所以新栏写成："v0.12、v0.13：第 53 次推送；v0.14：第 54 次推送（提交、清单与回报的行号见版本沿革）。v0.15：未推送"。要严格照派发，改回"无新记录"即可。
4. **CL306 加绑的位置（派发第 4 条）。**
   - 第 0–8 节没有一处点名 CL306 规格 v0.2 作为执行依据。第 186、188、189 行只说"执行规格"，没有改。
   - 正文里点名 v0.2 并给出 SHA 的只有第 9 节 CL306 移植规格一行的"事项"格（v0.14 第 571 行）。加绑就写在那里：v0.2 连同执行修订 01（`ae30fa22…`），原有的"写的仍是旧规则……"改读作"v0.2 本身写的仍是旧规则……"。
   - 若审查方要加绑在第 1–3 节第 5 条（第 189 行"这份规格经复审并推送"）等处，须另行指示。
5. **"不改生产一侧"的原句取哪一句。** 两份修订都没有逐字写"不改生产一侧的规则"，所以取各自最接近的一句，照原文引，没有改写：
   - CL306 修订取 A10 的 "This amendment governs the downstream reader only."（第 70 行）。
   - CL308 修订取 B0 的 "All other clauses, including the remaining provisions of these two lines and §§2–5 on rosters, gates, positive production and sealing, are unchanged by this amendment."（第 10 行）。B4 的 "adds no production rule"（第 28 行）只管 B4，没有引。
6. **第 9 节表前加了一段新栏的来源说明（v0.15 第 585 行）。** 派发第 5 条没有明说这一段。但第 9 节开头规定"状态"一栏只依据列出的来源（v0.15 第 574 行），新栏不写来源就违反这条，所以照 v0.14 加栏时的先例补了一段。
7. **P2 状态句的格式。** 派发里这段写成引用块（行首 `> `）。v0.15 把它作为第 1–3 节末那一段的末尾写入同一行，不带 `> `，文字逐字照派发第 41 行（脚本从派发文件读出，没有手抄）。这样做的理由：它替换的是段内的两句；引用块在本稿里只用于英文论文句与附录 A 的披露。

## 3. 没能核实的地方

- **两次推送的提交哈希与时间**：取自推送回报（`REPORT_CL414.md` 第 6–7 行，`REPORT_CL425_PUSH54.md` 第 6–7 行）。本机没有该仓库，没有连 GitHub 核对。能核的部分已核：
  - 两份推送清单本机重算：第 53 次 `54f1aa56…`，第 54 次 `28a5be39…`，与各自回报第 8 行相符。
  - 清单中所引各行的 SHA 与本机文件相符：
    - 第 53 次：第 23、24 行（v0.12、v0.13），第 80 行（13:06 裁定）。
    - 第 54 次：第 6 行（v0.14），第 8 行（确认复核），第 19–21 行（复审、两份修订），第 34–35 行（18:25 裁定、预测 v1.0）。
- **P2 状态句**：是审查方的原文，照抄。
  - 其中两个 SHA 本机重算相符：`REPORT_CL286_AMENDMENT_04_REVISION_05.md` `7dca6c7e…`；`DEV_TRUTH_ACCESS_LOG.md` `f9d58ca5…`（文件修改时间 2026-11-19 11:24:29）。
  - 以下几点没有核：访问日志"与该演练之前所记的值相同"；"真值读取为 0 次"；"没有产生过任何带真值的结果"。我没有打开访问日志的内容，也没有读 CL286 的回报。
- **CL308 第三次续跑之后**：本机没有新回报，新栏写"之后：无新记录"。第 54 次推送清单第 24 行有续跑 4 的派发（`cl419_cl308_resume4\PROMPT_CL308_WAVE1_RESUME4.md`），但它是否执行、结果如何，本机没有记录，没有写进正文。
- **两份修订自称 "Draft supplement"**（A0、B0 第 5 行），正文按 C6 用确切的 SHA 绑定。
  - 两份修订引用的是 v0.14 的行号（如 `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md:543,571–572`）。v0.15 第 9 节整体下移了 22 行，按 v0.14 去查仍然对得上。
  - CL306 A9（第 66 行）与 CL308 B3（第 24 行）写 C1、C2 待用户定；它们现已由 18:25 裁定，与正文一致。
  - 是否要在冻结记录里说明这两点，由审查方定。
- **18:25 裁定记录的"未核"一节（第 45 行）**：冻结包装实际输出的各量，是否仍按 `WOMD_PREDICTIONS` 第 3 节的名目逐一给出。记录把它留给读取器的替身干跑，v0.15 没有写这一项。
- **沿用 v0.14 一栏的"未核"**：241 上 CL268 封存文件的权限、大小与 SHA，取自执行方回报。

## 4. 正文里还剩的"待确认""未核"

行号都是 v0.15 的。

**"待确认"**
- 第 0–11 节与附录 A（第 193 行起）：一处也没有。
- 版本沿革里有，都是 v0.11–v0.14 各"改动说明"段的历史文字，照派发第 3 条不动：
  - 第 41 行：v0.15 的改动说明，说的是把它们改掉；
  - 第 57、58、67、70、71、72、76、91、92、101、109 行："待确认"；
  - 第 87 行"待用户逐字确认"、第 107 行"待用户确认"。
- 另有第 1、25 行"待用户批准确切的字节"、第 24 行"待用户裁定冻结"（v0.14 一行的原文），说的是冻结本身，不是待确认的选择。

**"未核"**
- 新栏（"写 v0.15 时"）：没有。
- 第 9 节的旧栏，是 11-19 与写 v0.14 时的快照，不动：
  - "写 v0.11 时"一栏：第 589、590、591、592、593、595、597、598、599、600、605、606 行；
  - "写 v0.14 时"一栏：第 595 行（CL268 封存文件的权限、大小与 SHA）、第 607 行（"v0.12、v0.13：未核"，新栏已写明第 53 次推送）。
- 第 574 行：第 9 节开头的说明，规定核不到的写"未核"。
- 第 628 行：第 10 节 01:02 一条，复述当时的裁定"维持'未核'"。该段末句现已由第 308 行的状态句替换。
- 版本沿革：第 21 行（v0.11 一行）、第 56 行（v0.14 改动说明）、第 191 行（"续跑与封存的时间与状态未核"，v0.11 时写的先后说明）。

**"过目"**
- 第 41 行：改动说明。
- 第 633 行：第 10 节 18:25 一条，指"早先保留到冻结时过目的五项"这一名目。
- 正文里已没有"冻结时由用户过目"。

## 5. 输入文件的 SHA-256（本机重算，全部相符）

| 文件（T5 下） | SHA-256 |
|---|---|
| `cl366_draft_womd_addendum04_v0_11\out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md` | `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4` |
| `cl415_gate_push53_cl286_rev04_womd_v0_14\CONFIRMATION_WOMD_ADDENDUM04_v0_14.md` | `8ecb29a6ae4ffbfd10aa4863e5d297281732a8d3e0a78c9030675204681ec640` |
| `cl425_womd_rulings_1825_predictions_push54\RULINGS_2026-11-20_1825_womd_signoff.md`（与同目录 `SHA256_CL425.txt` 相符） | `41b44943adb540ee3450cdf27f3eb6b3d9354596d92c87017ba7e73811978e09` |
| `cl425_womd_rulings_1825_predictions_push54\WOMD_PREDICTIONS_v1_0.md` | `b6eab35c5d4b857a65be6e6bc0708a3e1bd357662a614754d5e78efc13bd95fd` |
| `cl407_rulings_1306\RULINGS_2026-11-20_1306_two_confirmations.md`（派发没有给 SHA；与第 53 次推送清单第 80 行相符） | `d9e8f3e949b60303b08707747b88ab91055e5ce323a0499d42628360a969928f` |
| `cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL306_v0_2.md` | `ae30fa22241124d7ca45517253cb4a0915619d06fb91c0f78e8d13b0937d7f6e` |
| `cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL308_v0_2.md` | `0c21f6edbf78059b64a7e0426b07537a1399cc61d28c9209bbe45805b53e9737` |
| `cl418_execution_amendments_cl306_cl308\REVIEW_EXECUTION_AMENDMENTS.md`（派发给前缀 `bb52f2d5`） | `bb52f2d5dd79e37379bc7be67e2e9fc2390c930548b97f2feb557bdf9b06fc85` |
| `cl414_timestamp_push53\REPORT_CL414.md` | `cafffaf010d5d44b3437a8fad85c5dffd7b0017e3de299fc6c9982a5addc54bf` |
| `cl425_womd_rulings_1825_predictions_push54\REPORT_CL425_PUSH54.md` | `c01554551c06a23c773a74380b72965a6b86d0ebe30e6c08ea2c572efd5a69ac` |
| `cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME2.md`（派发给前缀 `8670e232`） | `8670e23295177e522afb09af960ec05b0f3838dc7b7a4e32b7189080c9e775c1` |
| `cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME3.md`（派发给前缀 `079587dd`） | `079587dd7e8a9594e2b92af14aa77bad82ae15899c6ec3574d2c12714f86b09d` |

另行打开核对的：

| 文件（T5 下） | SHA-256 |
|---|---|
| `cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME.md` | `39484ddb3418b1361441fbcc896cabb2102be4015c4590be27f03bc6ffdb5e35` |
| `cl414_timestamp_push53\staging\push53_2026-11-20\SHA256SUMS_push53.txt` | `54f1aa566207454029dc38dc2c1fa47b199c488d11c0cae3a7d567147b69b3d4` |
| `cl425_womd_rulings_1825_predictions_push54\staging\push54_2026-11-20\SHA256SUMS_push54.txt` | `28a5be391e5d9148cf62687b8af75d23ab8800cf5f9abef6ebd5d1ef1c63b9e8` |
| `cl366_draft_womd_addendum04_v0_11\out\REPORT_CL406_WOMD.md` | `ce6d5137ae3bc07552026a350e5833dfa34c345057dcabab697b918157e95924` |
| `cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_04_REVISION_05.md`（只算 SHA，没有读） | `7dca6c7e2a6b94ca449fbf843555edd2ec284cf1cf813b72c3e4ec5484a28471` |
| `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`（只算 SHA，没有读） | `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3` |
