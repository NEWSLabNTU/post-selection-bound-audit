# CL720 报告：发送前审查 REVISE，未发送

派发 `DISPATCH_CL720_PRESEND_REVIEW_AND_FABLE_CALL.md`（`6733a764d8f965eeb08bcd975fec0e52c3ca06c19b90ae3a4de93b0c4d6dc94f`）。执行于 2026-11-28 16:02–16:10（UTC+08:00）。子代理：未用。

**结论：** 审查结论为 `VERDICT: REVISE`（`PRE_SEND_REVIEW_CL720.md`，`b5d833da8f5350c5f3ec5bae82a25dc6076067713cea253d0b0218ababd6bd9b`）。按派发不发送：
- 真实脚本 check 与 send 都没有运行；
- 没有读密钥，没有发起任何连接；
- 拒绝用例在副本上走完，12/12 符合预期。

**决定结论的一条（D1）：** 新问询包第 2 节说拟合能否逐位重复“没有核”。而 r7 的来源 C133（`REPORT_CL231.md`）第 76 行记有：两次标签变体运行重跑的主 G_direct，其动作文件与选择文件和首轮 R-own 逐字节相同，三个系统、12 项。同一报告第 1536 行的表记有每次拟合的固定种子。
- 这条事实直接关系第 2 问（真实一侧用已存结果还是重跑）与第 4 问（拟合随机性是否作为变化来源）。
- 它只覆盖 G_direct、同一份代码、同一张表、同一台机器；P_del 没有重跑过。

## 1 第 0 步

**派发摘要。** 读派发正文之前，先由 `T5\cl720_presend_exec\check00_dispatch_sha.py` 核了派发摘要，输出 `T5\cl720_presend_exec\records\check00_dispatch_sha.txt`，MATCH。之后的记录都在 `cl720_planted_zero_seeds_consultation\records\`。

**回执与断言。** 脚本 `records\s00_step0_claims_cl720.py`（`38395ad0…36dc`，由 CL713 的同名脚本只改目录名与文件名派生），输出 `records\s00_step0_claims_cl720_run1.txt`。共 17 项比较，全部吻合：
- 派发摘要；派发回执存在、`RESULT: PASS`、所记摘要相同，10 条断言，flags 0；
- C01–C11 重核：
  - 新问询包 `0b8aa233…b793`；
  - 发送脚本 `1a5b9232…38ab`，及其第 42、30 行；
  - 纪律 v4；
  - 新问询包回执 `ce0caab7…e9e3`；
  - CL713 派发与我的 CL713 报告；
  - r7 `370026df…e329`；
  - C11 裁定记录第 13 行；
- 新问询包回执：所记摘要等于问询包，4 条断言，flags 0，`RESULT: PASS`。

另由 `records\check_r7_sources_cl720.py`（`df264837…467b`）核 r7 本身及其 15 个绑定来源的摘要，全部一致（`records\check_r7_sources_cl720_run1.txt`）。

**对派发理由的核对：** 没有找到矛盾。发送脚本与 `send_packet_cl713_stream.py` 的 `diff` 正是派发第 2 节说的三处：
- 摘要与文件名；
- r7 另钉摘要并以分隔行接在新问询包之后；
- 用法行。

**禁读与未打开的：**
- 台账、研究日志、`cl719_*`、`cl721_*`、`cl709_*`、`cl700_*`、名字带 sealed 的目录、设计页各稿，都没有打开。
- 新问询包的 Z03、Z04 指向 `cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt`，在禁读目录里，没有打开。Z03 的四个数我改由 r7 的摘录独立算出（审查第 4 节）；Z04 的计划组数核不到（审查 E1）。

## 2 审查结论要点（全文见审查文件）

**派发点名的三处：**
- **第 1 节转述：** 能核的部分与 C11 一致，措辞上没有看出夹带倾向。设计细节的依据在禁读目录，核不到，已列出。
- **第 2 节两条“没有核”：**
  - 可重复性：不足以作答，即 D1。
  - 置换间离散度：在读过的范围内确无读数，写“未知”如实，足以作答。
- **第 1 问括号里的三种形式：** 标明举例，三类性质不同，不构成引导。

**可改：**
- E1：11 与 4 组无法由第 1 节复原；
- E2：首轮运行也用了 GPU。

**数字与 r7 的对照：**
- -1.577 / 2.484、-1.006 / 1.182、3.185 一致；
- 4,097 s = 1,538 + 1,077 + 1,482；1,608 s = 579 + 491 + 538；2.777 = 31,369 / 11,297，均由 r7 摘录算出。

**读的范围：** 审查文件第 1 节逐一列出。

**机械核对（都由脚本完成）：**

| 核对 | 脚本 | 输出 | 结果 |
|---|---|---|---|
| r7 及其 15 个来源的摘要 | `check_r7_sources_cl720.py`（`df264837…467b`） | `check_r7_sources_cl720_run1.txt` | 16 项全部一致 |
| 审查文件所引行号（由脚本读出） | `cite_lines_cl720.py`（`9aab3d7c…6f0d`） | `cite_lines_cl720_run1.json`、`.txt` | 36 处全部唯一 |
| 审查文件引文核对 | `check_review_quotes_cl720.py`（`8c9a35fa…cb29`） | `check_review_quotes_cl720_run1.txt` | 39 项全部通过（第一次运行） |

## 3 验收计划与结果

**计划：** `records\PLAN_CL720_ACCEPTANCE.md`（`649e605a…0867`），在第一次运行用例前写定。连同用例脚本、发送脚本、审查文件、两份问询包的摘要，记在 `records\plan_and_script_shas_before_rehearsal.txt`。跑完后用例脚本与发送脚本的摘要都没有变。

**用例：** `records\rehearse_stream_cl720.py`（`53130489…7761`），输出 `records\rehearsal_stream_cl720_run1.txt`。12 项预期全部满足：
- **R0：** `CHECK_OK nothing sent`；
- **R1、R1b：** 新问询包改一位、r7 改一位，均拒绝，报错分别为 packet 与 packet r7 的摘要不符；
- **R2a、R2b、R2c：** 无审查文件、本轮真实 REVISE 审查、两行 CLEAN，均拒绝；
- **R3a、R3b：** 已有输出，均拒绝；
- **R5、R6：** 解析与拼接正确，error 事件抛出。

与上一轮相比：
- 每例按真实布局建两级目录；
- 去掉 R0b，因为本轮没有 CLEAN 审查；
- 新增 R1b。

**未覆盖：** send 模式中的 `mkdir`；拼接后的完整消息只在 send 时生成。

## 4 发送

没有发送。`fable.reserved`、`fable_response.json`、`fable_response.md`、`records\fable_stream_raw.sse` 都不存在（`ls` 核过）。

## 5 我的失误

**一次多余的命令（扫描第 027 条）。**
- 我在派生引文核对脚本前，发了一条带空 heredoc 的 `python -I -B -`。
- 它只打印了解释器横幅，没有执行任何代码，没有写入任何文件，也不是核对。
- 这是纪律 B“不用内联代码”所禁止的那类调用，照实列出。核对脚本随后用 Write 新建。

**审查草稿运行前的修改。** 审查文件在第一次核对运行之前改过三处（扫描第 021–026 条）：
- 补上两处 r7 引文的行号标记；
- 去掉一个不是脚本读出的行号。
- 当时没有运行过任何核对，没有记录摘要，所以原地修改。

## 6 前提文件节

底单为 `records\scan_session_cl720_run1.txt`，补上扫描之后的调用。
- 共用扫描：`T5\cl637_reviewer_tools_v4\scan_session.py`（`9b46d340…ec03`）。
- 起点标记：本轮第一次 Bash 调用的说明 "Save and run dispatch hash check for CL720"。

**前提**

| 文件 | 支撑 |
|---|---|
| `PACKET_ZERO_LEVEL_SEEDS_r1.md`（`0b8aa233…`） | 审查对象 |
| `PACKET_PLANTED_SIGNAL_r7.md`（`370026df…`）正文与所列摘录 | 第 4 节的数字对照；3.2 |
| C133 `REPORT_CL231.md`（`acd8d4e5…`）第 73、76、1536 行 | D1；如果它不同，D1 不成立 |
| C129 `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md`（`68e134b9…`）第 4、20 行 | D1 的种子与验收要求 |
| C11 `RULINGS_2026-11-28_1546_three_items.md`（`8fb6dea5…5edf`，本轮 `sha256sum` 读出；派发的 C11 是 ruling 类断言，只核第 13 行） | 3.1 |
| `send_packet_cl720_stream.py`（`1a5b9232…`） | 验收用例 |
| 派发与两份回执 | 第 0 步 |

**背景：** CL713 派发与它沿用的 CL689 第 2–5 节；纪律 v4；`send_packet_cl713_stream.py`，只用于 `diff`。

**工具：**
- CL713 的 `s00_step0_claims_cl713.py`、`cite_lines_cl713.py`、`check_review_quotes_cl713.py`、`rehearse_stream_cl713.py`，用作派生模板。
- 本轮新建：`check00_dispatch_sha.py`、`s00_step0_claims_cl720.py`、`check_r7_sources_cl720.py`、`cite_lines_cl720.py`、`check_review_quotes_cl720.py`、`rehearse_stream_cl720.py`；另用了 `scan_session.py`。

**应有却不存在：** `fable*` 四个输出，因为未发送，本就不该存在。

**服务器：** 没有连接任何服务器。

## 7 破坏性命令扫描

扫描原样在 `records\scan_session_cl720_run1.txt`，范围是自起点标记起的 34 次工具调用，无子代理记录。被标记的条目：

| 扫描序号 | 标记 | 实际内容 |
|---|---|---|
| 001/003 | `cmd:> "`、`cmd:> r` | `mkdir` 本人任务目录；heredoc 新建 `check00_dispatch_sha.py`；输出新建到其 `records\` |
| 005 | `cmd:> "` | `mkdir records`；`sed … >` 新建第 0 步脚本 |
| 013 | `cmd:>1` | `awk` 条件 `NR>140`，不是重定向 |
| 016、018、028、030、031 | `write:` | 新建行号脚本、r7 来源核对、引文核对、用例脚本、验收计划 |
| 020–026 | `write:`、`edit:` | 新建审查文件及运行前三处修改（重复条目无时间戳） |
| 032 | `cmd:> r` | 新建 `plan_and_script_shas_before_rehearsal.txt`（先 `test ! -e`） |
| 034 | `cmd:> /` | 扫描本身 |

**未被标记但要写明的：**
- 第 027 条的空 heredoc `python -I -B -`（第 5 节）；
- 用例在 `records\rehearsal_stream\` 下新建 9 个目录及副本，以 check 模式运行 8 个副本。

**扫描之后的调用（手工补齐）：** 一次 `grep` 定位第 027 条；写本报告；写 `records\SHA256SUMS_CL720.txt`。

本轮没有 `rm`、`mv`、覆盖或信号。

## 8 停在哪里

审查结论 REVISE，未发送，交付后停下。
