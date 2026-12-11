# CL703 报告：发送前审查结论 REVISE，未发送

派发 `DISPATCH_CL703_PRESEND_REVIEW_AND_FABLE_CALL.md`（`d532c0617bec840721804a1032832c1852a67cf95b25492d3a210385a264b269`）。执行于 2026-11-28 11:48–12:0x（UTC+08:00）。

- 子代理：尝试过一次工作流调用，被权限检查拒绝，没有任何子代理运行，见第 5 节。

**结论：** 审查结论为 `VERDICT: REVISE`，见 `PRE_SEND_REVIEW_CL703.md`（SHA-256 `9ab4ec242c8b280187227ff9ef85653a2bb83bfb02e51ad3cf4ac9401fb1eaaa`）。

- 按派发第 1 节第 3 条，没有运行 `send_packet_cl703_stream.py` 的 check 或 send，没有读取密钥，没有发出任何 API 请求。
- 目录里没有 `fable.*` 输出，也没有 `records\fable_stream_raw.sse`。
- 交付后停下。

## 1 第 0 步

脚本 `records\s00_step0_claims_cl703.py`（`494e35e9…f252`，运行前后不变），输出 `records\s00_step0_claims_cl703_run1.txt`。共 14 项比较，全部吻合：

- 派发实测摘要等于收到的 `d532c061…b269`。
- 派发旁的回执 `CLAIMS_DISPATCH_CL703_PRESEND_REVIEW_AND_FABLE_CALL.txt` 存在，最后一行 `RESULT: PASS`，所记摘要相同；7 条断言，flags 0。
- C01–C07 重核吻合：
  - 问询包 r2 `5bf5dc51…96b2`。
  - 发送脚本 `60e18cbc…f9b9`，及其第 33 行与第 24 行。
  - 纪律 v4。
  - 问询包回执 `2351a976…c3bc`。
  - 上一份派发 `097cd232…aa`。
- 问询包回执 `CLAIMS_PACKET_PLANTED_SIGNAL_r2.txt`：存在，最后一行 `RESULT: PASS`，所记摘要等于问询包；26 条断言，flags 0。

**对派发理由的核对：** 没有找到矛盾。

- 发送脚本与我上一轮的流式脚本相比（`diff`），只改了派发所说的几处：钉住的摘要、问询包与审查文件名、输出目录 `records`，并在写预留文件之前加了 `OUTS[3].parent.mkdir(exist_ok=True)`。
- 文档字符串开头仍是上一轮的文字，见第 6 节。

**禁读：**

- 没有打开派发第 2 节禁读清单中的任何材料：台账、研究日志，以及 cl698、cl699、cl700、cl701、cl702。
- 没有读同目录的 r1 及其回执。
- 没有读与审查无关的 `g.txt`、`g2.txt`、`g3.txt`、`body_*`、`build_*`、`*.nowfill`；对后者只核了派发回执。

## 2 审查结论要点（全文见审查文件）

**影响作答、决定结论的六条：**

- **倾向 1.1：** 标题写 `whose registered policies realised no gain`。问题 5 要回答者判断论文可以就真实结果写什么，标题先替它写了。
- **倾向 1.2 与缺漏 2.1：** 第 4 节只给三系统平均，而它们的带都低于 Δ。同一来源 C65 记有逐系统结果，被略去：12 条逐系统的带中有 3 条达到 Δ（G_direct 第二、三个系统，H_cv 第二个系统）。H_cv 的平均 0.531 主要来自第二个系统。
- **缺漏 2.2（问题 3）：** 包里只有合成标签运行的 3 小时 8 分。同样计算量的真实标签运行用了 8 小时 43 分（C64 第 57 行）。
- **缺漏 2.3（问题 1、2）：** 真实收益在单个动作上相对 Δ 的大小（C64 中 R_swap 的占比等），包里只有定性描述。
- **缺漏 2.4（问题 2）：** 2,915 个评估窗口中只有 2,455 个有合法替换，其余按 0 计入 U（C61 第 14、15、42 行）。

**其余各条（可改或可补，单独不构成修改的理由）：**

- 倾向 1.3：问题 2 只点名两个参照尺度。
- 倾向 1.4：问题 4 的问法不对称。
- 缺漏 2.5：登记的报告量，包括预测与实现的对照。
- 缺漏 2.6：植入信号测试中其余策略的读数。
- 与来源不符 3.1：所谓 "one smooth form" 含有带阈值的交互项。
- 与来源不符 3.2：噪声 40 只对 D 成立。
- 找不到出处 3.3–3.5："operational reference"、"median of several hundred"、"second and third predictor (K = 31)"。
- 3.6：headroom 的 "one system" 没有说是哪个。

**审查文件不谈该用什么档位或形式。** 每条只写倾向或缺漏、影响哪个问题、出处在哪。

**机械核对（都只运行一次）：**

| 核对 | 脚本 | 输出 | 结果 |
|---|---|---|---|
| 第 8 节摘录与源行；第 7 节摘要 | `compare_excerpts_cl703.py`（`1e5bf701…5956`） | `compare_excerpts_cl703_run1.txt` | 21 条摘录整行相同，5 个摘要相符 |
| 第 4 节表格与 C65、C64 | `check_table_cl703.py`（`e095fc53…3755`） | `check_table_cl703_run1.txt` | 4 行相同；半宽等于 C64 全精度带的一半 |
| 审查文件所引行号（由脚本读出） | `cite_lines_cl703.py`（`557da6c1…5476`） | `cite_lines_cl703_run1.json`、`.txt` | 47 处引文，每处在其文件中唯一或按锚点定位 |
| 审查文件引文核对 | `check_review_quotes_cl703.py`（`bf942a3a…7874`） | `_run1.txt`（对草稿 1）、`_run2.txt`（对终稿） | 两次都是 54 项全部通过；文中写出的 55 处行号都来自脚本；结论行恰一行 |

## 3 验收计划与结果

**计划：** `records\PLAN_CL703_ACCEPTANCE.md`（SHA-256 `4b42c2024983dbad6d8a06f962aa25d939cfd984a5d74418f9b6f11fbb19219e`），在第一次运行用例前写定。

- 摘要连同用例脚本、发送脚本、问询包与审查文件，记在 `records\plan_and_script_shas_before_rehearsal.txt`（12:01:52）。
- 用例跑完后从任务目录复核，五个文件都没有变。

**为什么结论为 REVISE 仍跑用例：** 派发第 2 节要求在发送前照上一轮做法走一遍拒绝用例。本轮不发送，跑这些用例是为了证明"结论不是 CLEAN 时脚本不会发送"，做法与上一轮的 REVISE 轮相同。

**用例：** `records\rehearse_stream_cl703.py`（`e2c389f0…96a2`），输出 `records\rehearsal_stream_cl703_run1.txt`。

- 副本在 `records\rehearsal_stream\`，每个副本运行前都核过与原脚本同摘要 `60e18cbc…`。
- 只用 check 模式；解析函数以导入副本的方式测试。
- 没有运行真实脚本，没有读密钥，没有发起连接。
- 11 项预期全部满足：

| 性质 | 必须通过 | 必须失败（实际） |
|---|---|---|
| 被发送的字节就是审查过的问询包 | R0：`CHECK_OK nothing sent` | R1：问询包改一位，拒绝（packet digest differs） |
| 结论为 CLEAN 才发送 | R0 | 均拒绝：R2a 无审查文件；R2b 本轮真实审查文件的副本，报 `pre-send review verdict is ['VERDICT: REVISE']`；R2c 两行 CLEAN |
| 调用不多于一次 | R0 | 均拒绝：R3a 已有 `fable.reserved`；R3b 已有 `records\fable_stream_raw.sse` |
| 答复原样保存 | R5：合成事件流重建结果与预期相同，答复为 text 块换行拼接 | R5：改一字判不等；R6：error 事件抛出 |

**未覆盖：** 新加的 `mkdir` 一行。它在 send 模式里，要覆盖就得走到读密钥与发请求；真实的 `records\` 已经存在。

## 4 审查文件的两次修改与一处未改的错误（纪律 C："没要求的测试算你自己的工具"）

**第一次引文核对之前改了两处（当时文件未运行过、未记摘要、未被引用）：**

- 3.4 中一段含反引号的引文改用双反引号，否则无法正确显示。
- 2.6 中原写"问询包第 30 行"。这个行号不是脚本读出的，派发要求行号由脚本读出，所以删去行号，改写"问询包第 3 节"，引文另由核对脚本按"包中短语"核对。

**引文核对 run1 通过之后，我重读来源，发现自己有三处说法不准：**

- 2.3：R_swap 的占比是按全部窗口日等权、不可替换窗口记 0 的平均（C61 第 192 行的定义），不是"一个可替换窗口里"的占比。
- 1.2：包里写表格 "generated from the report"。我核到的只是它与 C65 逐项相同，不应写"由 C65 生成"。
- 2.2：我写过合成运行"负载较轻"，这一点没有依据；同时把"同卡另有作业"与机器负载分开写。

**处理：**

- 审查文件是派发固定的文件名，只能原地改。修改前原样保存了草稿 1：`records\PRE_SEND_REVIEW_CL703_draft1_preserved.md`（`b0264897…996d`）。
- 改了 5 行，结论与条目不变。diff 在 `records\diff_review_draft1_to_final.patch`。
- 核对脚本没有改，对终稿另跑一次，输出 `check_review_quotes_cl703_run2.txt`。两次输出去掉摘要后逐行相同。

**未改的错误：** 审查文件开头写"审查者：Claude Code，2026-11-28 12:3x"，时间写错了，实际写于 11:58–12:00。发现时它的摘要已经记入 `plan_and_script_shas_before_rehearsal.txt`，所以没有再改，在此更正。

## 5 子代理

**授权依据：**

- 本派发第 2 节沿用 CL689 派发第 5 节："可以使用子代理，子代理受同样的禁读清单与检索范围约束"。
- 用户随本派发调用了 workflow-authoring。

**尝试：** 我写了一个只读工作流：4 个审查者各取一个视角，各配 1 个反驳核对者，共 8 个。

- 每个提示都只点名问询包与第 7 节五个文件，并写明禁读清单。
- 纪律 D 原样放进了提示。

**结果：** 调用被权限检查拒绝（auto mode 分类器，理由 "Destructive or Unwanted Actions"），没有任何子代理运行。

- 我没有重试，也没有改用 Agent 工具去绕过。
- 审查全部由我自己完成。
- 没有子代理，因此没有子代理的工具调用范围记录可附。被拒的调用在扫描中为第 029 条，未被标记。

## 6 不属审查范围的观察（未作任何改动）

**发送脚本文档字符串：** `send_packet_cl703_stream.py` 第 2–7 行的文档字符串仍是上一轮的文字，例如 "CL689 r4, streaming variant of send_packet_cl689_r4.py" 与 "(REPORT_CL689_PRESEND.md section 5)"。

- 代码本身已按派发所说改好。
- 下一轮若沿用这一脚本，可以由审查方决定是否更正这段说明。

## 7 前提文件节

底单为 `records\scan_session_cl703_run1.txt`，补上扫描之后的调用。

- 共用扫描：`T5\cl637_reviewer_tools_v4\scan_session.py`（`9b46d340…ec03`）。
- 起点标记：本任务第一次 Bash 调用的说明文字 "Verify dispatch SHA and list the task folder"。

**前提**

| 文件 | 支撑 |
|---|---|
| `PACKET_PLANTED_SIGNAL_r2.md`（`5bf5dc51…`） | 审查的对象 |
| C64 `cl231_policy_stage_real_run\REPORT_CL231.md` 第 57–59、65、209、215、238、275、281、457、458、822、824、826 行，以及第 0–6 节 | 1.1、1.2、2.1–2.3、2.5、3.6；它不同则 REVISE 的主要依据不成立 |
| C65 `cl693_wayformer_amendment_02_draft\u_bands_cl693_run1.txt` 全文 | 1.2、2.1；第 4 节表格的核对 |
| C61 `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` 第 14、15、42、172、175、188、192 行 | 1.2、2.4、2.5；第 4 节对 2.3 定义的更正 |
| C63 `cl162_policy_pipeline_code\REPORT_CL162.md` 第 34、71、122–124、135、139、141、148 行 | 2.2、2.6、3.1、3.2、3.4；审查文件第 4 节 |
| `send_packet_cl703_stream.py`（`60e18cbc…`） | 验收用例 |
| 派发与两份回执 | 第 0 步 |

**背景**

- C62 `PROMPT_CL162_policy_pipeline_code.md`：通读，并经摘录比对（C08、C12），审查条目没有依赖它。
- 上一份派发 CL689（C07）：第 2、3、5 节作为约束、验收与授权。
- 纪律 v4：第 D 节的原文用于工作流提示。
- `REPORT_CL689_PRESEND.md`：只用作本报告的结构参照。
- 本人记忆 `no-workflow-orchestration.md`：使用子代理前的规则。
- `tool-results\b61czru2b.txt`：C61 全文输出过长时，工具把输出另存在这个文件里，内容即 C61。

**工具**

- 上一轮的模板：`records_r4\` 下的 `s00_step0_claims_r4.py`、`compare_excerpts_r4.py`、`check_table_r4.py`、`cite_lines_r4.py`、`check_review_quotes_r4.py`，以及流式发送脚本 r4。只读，用作派生模板。
- 本轮：`s00_step0_claims_cl703.py`、`compare_excerpts_cl703.py`、`check_table_cl703.py`、`cite_lines_cl703.py`、`check_review_quotes_cl703.py`、`rehearse_stream_cl703.py`、`scan_session.py`。

**应有却不存在**

`fable.reserved`、`fable_response.json`、`fable_response.md`、`records\fable_stream_raw.sse` 不存在，因为没有发送；check 与 send 的输出也因此没有。

**服务器**

没有连接任何服务器。

## 8 破坏性命令扫描

扫描原样在 `records\scan_session_cl703_run1.txt`。

- **范围：** 本会话记录中自起点标记起到扫描本身为止的 67 次工具调用，无子代理记录。
- 标记了 27 次，全部是新建文件、编辑本人的审查文件，或输出到 `/dev/null`：

| 扫描序号 | 标记 | 实际内容 |
|---|---|---|
| 009、017、033、037、044、063、064 | `write:` | 新建第 0 步脚本、摘录比对、表格核对、行号脚本、引文核对、验收计划、用例脚本 |
| 039 | `write:` | 新建 `PRE_SEND_REVIEW_CL703.md` |
| 040、041（042、043 为重复条目，无时间戳） | `edit:` | 审查文件在第一次核对前的两处修改（第 4 节） |
| 048–052（053–057 为重复条目，无时间戳） | `edit:` | 保存草稿 1 之后的五处修改（第 4 节） |
| 045、058 | `cmd:> /` | 引文核对 run1、run2，`> /dev/null` |
| 065 | `cmd:> r` | 新建 `records\plan_and_script_shas_before_rehearsal.txt`，先以 `test ! -e` 确认不存在 |
| 066 | `cmd:> /` | 用例脚本，`> /dev/null` |
| 067 | `cmd:> /` | 扫描本身，`> /dev/null` |

**未被标记但要写明的：**

- 一次 `cp -n`：新建审查草稿的保存副本。
- 用例脚本在 `records\rehearsal_stream\` 下新建 8 个目录及其中的副本，并以 check 模式运行 7 个副本。
- 第 029 条是被拒绝的工作流调用，见第 5 节。

**扫描之后的调用（手工补齐）：**

- 新建 `records\diff_review_draft1_to_final.patch`。
- 写本报告。
- 写 `records\SHA256SUMS_CL703.txt`。

本任务没有 `rm`、`mv`、覆盖或信号，也没有发起网络请求。

## 9 停在哪里

审查结论 REVISE，按派发不发送，交付后停下。
