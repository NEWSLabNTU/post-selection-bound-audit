# CL720 r2 报告：发送前审查 CLEAN，已发出一次调用

派发 `DISPATCH_CL720_R2_PRESEND_REVIEW_AND_FABLE_CALL.md`（`9ec70fc975e1961fa6f80eaac5651411103ed4e6510648573b71f1bd4b841f72`）。执行于 2026-11-28 16:37–16:48（UTC+08:00）。子代理：未用。

**结论：** 审查结论为 `VERDICT: CLEAN`（`PRE_SEND_REVIEW_CL720_r2.md`，`a06d7f4a98ba4f2d9b244eec6b08d1893a71b9063732cd40cc99a429fe8f99b8`）。按派发，先运行 check 一次，再运行 send 一次。

- **调用：** 16:42:45 开始，16:45:51 结束，`stop_reason` 为 `end_turn`。
- **token：** 输入 33,234（问询包 r2 后接 r7，75,826 B），输出 16,146，其中思考 13,650。
- **答复：** 1,249 个以空白分隔的词。问询包要求 "about 900 words"，超出约四成，照实记下，不重发。
- **原样保存：** 核对通过。
- 我没有阅读答复的内容。交付后停下。

## 1 第 0 步

**派发摘要。** 读派发正文之前，先由 `T5\cl720_presend_exec\check00_dispatch_sha_r2.py` 核了派发摘要，输出 `T5\cl720_presend_exec\records\check00_dispatch_sha_r2.txt`，MATCH。

**回执与断言。** 脚本 `records_r2\s00_step0_claims_cl720_r2.py`（`b07f9ce9…24c2`，由上一轮同名脚本只改文件名派生），输出 `records_r2\s00_step0_claims_cl720_r2_run1.txt`。共 16 项比较，全部吻合：
- 派发摘要；派发回执存在、`RESULT: PASS`、所记摘要相同，9 条断言，flags 0；
- C01–C10 重核：
  - 问询包 r2 `e31dd951…efbd`；
  - 发送脚本 `dae2fb7d…090d`，及其第 44、32 行；
  - 纪律 v4；
  - 问询包 r2 回执 `23bcf314…3dd0`；
  - 上一轮派发与我的上一轮报告；
  - r7 `370026df…e329`；
- 问询包 r2 回执：所记摘要相同，10 条断言，flags 0，`RESULT: PASS`。

**另做的两项核对：**
- `records_r2\check_packet_claims_cl720_r2.py`（`2999a6bf…ed5f`）在本机重核问询包 r2 的 10 条断言，另加两项对来源的事实核对，12 项全部一致：
  - F1：选择表四个策略各 18 行；
  - F2：成本文件里只有审查方那一行是 11 组。
- 上一轮的 `records\check_r7_sources_cl720.py`（`df264837…467b`，未改）以新输出名重跑：r7 与 15 个来源摘要一致（`records_r2\check_r7_sources_cl720_r2_run1.txt`）。

**对派发理由的核对：** 没有找到矛盾。
- 问询包 r1→r2 的 `diff` 只有派发第 1 节列的改动：标题、写作时间、第 2 节三条、第 4 问末句、六条 claims。
- 发送脚本相对 `send_packet_cl720_stream.py` 的 `diff` 只有派发第 3 节列的改动。

**禁读：**
- 台账、研究日志、`cl719_*`、`cl721_*`、`cl723_*`、`cl724_*`、`cl700_*`、名字带 sealed 的目录、设计页各稿都没有打开。
- `cl709_planted_signal_answers_gate\` 只打开了放开的 `cost_levels_cl709_run1.txt`。它另有两行记着两位回答者对 r7 设计的计划组数；审查文件第 5 节已写明，我没有据此作判断。

## 2 审查结论要点（全文见审查文件）

**派发点名的三处：**
- **可重复性的转述（Z05–Z09）：** 与来源逐句相符，覆盖范围（只及 G_direct、同代码、同表、同机，比较的是动作与选择文件，P_del 未重跑）不重不轻。
  - “12 comparisons” 照原文；原文那 12 项是哪 12 项不完全明确，包里没有替它解释。
  - Z09 去掉了“v1.2 关闭变体时与 v1.1 比较”的限定，列为可改 F1。
- **第 2、4 问是否被反推：** 不构成引导。第 4 问同时指向记录与范围；第 2 问未改。
- **计划组数：** 主形式 5、门控 3、第二次抽取 2 可由第 1 节数出。负向形式“一档”与 P_del 只跑主形式两点只在第 2 节，但已逐项列出，11 与 4 能由包本身数出。没写负向形式是哪一档，列为可改 F2。

**全文重做的其余各处：** 与 r1 逐字相同的部分，上一轮的判断不变；数字与 r7、成本文件一致。

**可改 F3：** 合成运行也用了 GPU（r7 C045）。

**机械核对：**

| 核对 | 脚本 | 输出 | 结果 |
|---|---|---|---|
| 问询包 r2 断言与两项来源事实 | `check_packet_claims_cl720_r2.py`（`2999a6bf…ed5f`） | `_run1.txt` | 12 项一致 |
| 审查所引行号 | `cite_lines_cl720_r2.py`（`3af482aa…5a60`） | `cite_lines_cl720_r2_run1.json`、`.txt` | 23 处唯一 |
| 审查引文核对 | `check_review_quotes_cl720_r2.py`（`8717b548…e0c4`） | `_run1.txt` | 27 项全部通过（第一次运行） |

## 3 验收计划与结果

**计划：** `records_r2\PLAN_CL720_R2_ACCEPTANCE.md`（`11f63e36…620b`），在第一次运行用例前写定。连同用例、发送后核对、发送脚本、两份审查与两份问询包的摘要，记在 `records_r2\plan_and_script_shas_before_rehearsal.txt`。跑完后用例脚本与发送脚本摘要没有变。

**用例：** `records_r2\rehearse_stream_cl720_r2.py`（`3e3b1788…a673`），输出 `records_r2\rehearsal_stream_cl720_r2_run1.txt`。13 项预期全部满足：
- **R0、R0b：** 本轮真实 CLEAN 审查的副本通过；
- **R1、R1b：** 问询包或 r7 改一位，均拒绝；
- **R2a、R2b、R2c：** 无审查、上一轮 REVISE 审查、两行 CLEAN，均拒绝；
- **R3a、R3b：** 已有输出，均拒绝；
- **R5、R6：** 解析与拼接正确，error 事件抛出。

**未覆盖：** send 模式中的 `mkdir`。

## 4 发送与答复

- **check：** `records_r2\check_out_run1.txt`：`packet_bytes=75826 reserve_usd=3.2321 cap_usd=4.0`，`CHECK_OK nothing sent`，rc 0。运行前 `ls` 确认四个输出都不存在。
- **send：** 一次，后台运行，`records_r2\send_out_run1.txt`：
  - 16:42:45–16:45:51，rc 0；
  - `claude-fable-5-2 end_turn`，usage 输入 33,234、输出 16,146（思考 13,650）；
  - 没有轮询。
- **写出的文件：**
  - `fable.reserved`：8 B，值 3.232144；
  - `fable_response.json`：59,959 B；
  - `fable_response.md`：7,146 B；
  - `records\fable_stream_raw.sse`：114,770 B。
  - 原始流由发送脚本按其设计写在 `records\` 下，是一个新文件；上一轮的 `records\SHA256SUMS_CL720.txt` 不含它，本轮 SHA 清单收录了它。
- **原样保存：** `records_r2\verify_saved_cl720_r2.py`（`90876092…2d0b`，由 CL713 的同名脚本只改字数目标与文件头派生），输出 `records_r2\verify_saved_cl720_r2_run1.txt`，PASS。
  - md 等于 JSON text 块拼接；
  - 唯一 text 块（index 1）等于原始流同 index 的 text_delta 拼接。
- **花费：** 按预留算式的保守单价约 0.91 美元（33,234 × 8e-6 + 16,146 × 40e-6），低于 4 美元上限；实际计费以账户为准。
- 只发送了这一次。

## 5 我的修正与观察

- **审查草稿：** 第一次核对运行前，把第 5 节里一处不是脚本读出的行号改成了文字（扫描第 022 条）。当时没有运行过核对，没有记录摘要，原地改。
- **用例脚本：** 由 `sed` 改名派生后，用 Edit 改了文件头、R0b、R2b 与一处标签文字（扫描第 029–041 条），都在第一次运行之前。
- **引文核对脚本的文件头：** `sed` 替换使第 10、11 行的说明读起来不连贯，只影响文档字符串，代码不受影响，没有再改。
- **答复长度：** 1,249 词，长于要求的约 900 词。是否影响使用由审查方判断。

## 6 前提文件节

底单为 `records_r2\scan_session_cl720_r2_run1.txt`。共用扫描 `T5\cl637_reviewer_tools_v4\scan_session.py`（`9b46d340…ec03`），起点标记 "Save and run r2 dispatch hash check"。

**前提**

| 文件 | 支撑 |
|---|---|
| `PACKET_ZERO_LEVEL_SEEDS_r2.md`（`e31dd951…`）、`PACKET_PLANTED_SIGNAL_r7.md`（`370026df…`） | 审查对象与被发送的字节 |
| C133 `REPORT_CL231.md`（`acd8d4e5…`，摘要由 `check_r7_sources` 读出）第 21、74、76、86、1536 行及选择表 | 审查 2.1；如果它不同，2.1 的“相符”不成立 |
| C129 补充说明 04（`68e134b9…`）第 20 行 | 审查 2.1 与 F1 |
| `cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt`第 8、10 行 | Z03、Z04 与 2.3 |
| `send_packet_cl720_r2_stream.py`（`dae2fb7d…`） | 传输与验收 |
| 派发与两份回执；上一轮 `PRE_SEND_REVIEW_CL720.md`（`b5d833da…`） | 第 0 步；R2b |

**背景：** 上一轮派发与 CL713 派发；纪律 v4；问询包 r1 与 `send_packet_cl720_stream.py`，只用于 `diff`。

**工具：** 上一轮 `records\` 下的派生模板与 `check_r7_sources_cl720.py`；本轮新建的 7 个脚本；`scan_session.py`。

**应有却不存在：** 无。

**服务器：** 没有连接任何服务器。

## 7 破坏性命令扫描

扫描原样在 `records_r2\scan_session_cl720_r2_run1.txt`，范围 52 次调用，无子代理记录。被标记的条目：

| 扫描序号 | 标记 | 实际内容 |
|---|---|---|
| 001/003、005 | `cmd:> "`、`cmd:> r` | heredoc 新建 `check00_dispatch_sha_r2.py`，输出先 `test ! -e`；`mkdir records_r2`；`sed >` 新建第 0 步脚本 |
| 016 | `cmd:>=` | `awk 'NR>=1537'`，不是重定向 |
| 017、019、021、043 | `write:` | 新建来源核对、行号脚本、审查文件、验收计划 |
| 022/024 | `edit:` | 审查文件运行前一处修改 |
| 023/025、027 | `cmd:> "` | `sed >` 新建引文核对、用例脚本 |
| 029–041 | `edit:`、`cmd:> "` | 用例脚本运行前的修改；`sed >` 新建发送后核对脚本 |
| 044 | `cmd:> r` | 新建 `plan_and_script_shas_before_rehearsal.txt`（先 `test ! -e`） |
| 046/048 | `cmd:> r` | 真实 check，输出新建（先 `test ! -e`） |
| 049 | `cmd:> r` | 真实 send，输出新建并 `>>` 追加同一文件；本轮唯一的网络请求 |
| 052 | `cmd:> /` | 扫描本身 |

**未被标记但要写明的：** 用例在 `records_r2\rehearsal_stream\` 下新建 10 个目录及副本，以 check 模式运行 9 个副本；send 写出四个输出。

**扫描之后的调用（手工补齐）：** 写本报告；写 `records_r2\SHA256SUMS_CL720_R2.txt`。

本轮没有 `rm`、`mv`、覆盖或信号。

## 8 停在哪里

发送完成，答复已原样保存并核对，交付后停下。我没有阅读答复。
