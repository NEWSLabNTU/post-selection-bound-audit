# CL689 报告：发送前审查结论 REVISE，未发送

派发 `DISPATCH_CL689_PRESEND_REVIEW_AND_FABLE_CALL.md`（`097cd232a16e77687c91d5e1bdbbb5c6da781e93f464fba1c403abeccd74daaa`）。执行于 2026-11-28 09:21–09:3x（UTC+08:00）。未用子代理或工作流。

**结论：** 审查结论为 `VERDICT: REVISE`，见 `PRE_SEND_REVIEW_CL689.md`（SHA-256 `93279cebc5db05cd763b786523ad2765553cd15399f547ef1342737769fdd896`）。按派发第 1 节，没有运行 `send_packet_cl689.py` 的 check 或 send，没有发出任何 API 请求，没有读取密钥，目录里没有 `fable.*` 输出。交付后停下。

## 1 第 0 步

脚本 `records\s00_step0_claims.py`（`d8ed60c9…2098`，运行前后不变），输出 `records\s00_step0_claims_run1.txt`。共 10 项比较，全部吻合：

- 派发实测摘要等于收到的 `097cd232…aa`。
- 派发旁的回执存在，最后一行 `RESULT: PASS`，所记摘要相同。
- C01–C06 重核吻合：问询包 `2736327b…3de`、发送脚本 `39dd9364…975e`、脚本第 21 行与第 14 行、纪律 v4、问询包回执 `0320dc34…254e`。

问询包回执 `CLAIMS_PACKET_DIRECTION_READING_r2.txt`：所记摘要为 `2736327b…3de`，等于问询包；42 条断言；最后一行 `RESULT: PASS`。

**对派发理由的核对：** 没有找到矛盾。有一处用词要说明：派发第 2 节说 cl686 中可以打开"问询包第 8 节点名的那一个脚本输出文件"。问询包第 8 节的条目只列了 C41–C46，那个输出文件 `theta_bands_cl686_run2.txt` 列在问询包的 claims 段（C61）。我把 C61 当作这一个例外。同一目录的 C62（`theta_bands_cl686.py`）不是输出文件，没有打开，也没有计算它的摘要。

**禁读：**

- 没有打开派发第 2 节禁读清单中的任何材料。
- 没有读同目录下作废的两份问询包及其回执。
- 没有读与审查无关的文件：`g.txt`、`gate*.txt`、`body_*`、`build_*`。

## 2 审查结论要点（全文见审查文件）

**缺的事实（第 2 节）：**

- **第 1、2 条决定结论：** 问题 1、问题 3 要求"按已登记的文本、用已登记的读法要素"作答。但包里只摘了登记版 Wayformer 计划第 6 节读法表的三行方向判读。没有摘的是：
  - C45 第 375 行：第一轮保留 v0.2 的五行，不设数值新线。
  - C45 第 384 行：第二轮"分别报告每系统，均值不选优"。
  - C45 第 385–389 行：两带位置五行均为"同"。
  - C44 第 21、78、80 行：登记主句同时报三系统均值与各系统值。
- **第 3 条：** C61 的标准误与 q（2.534 到 8.397）。
- **第 4 条：** C45 第 340 行的"启封前须补办的登记"。

**倾向（第 1 节）：** 第 3 节第一句把三行方向判读说成"读法表"（中）；第 6 节只列"方向相反"一格的后果（轻）；问题 3 的"无新数值线"条件没有引登记原文（轻）。

**不影响结论：** C33 是第 9 行中的一段，不是整行。第 5 节表格与 C61 逐项相同。另外 33 条摘录与源行整行相同，第 8 节摘要全部相符（`records\compare_excerpts_run1.txt`，脚本 `compare_excerpts_cl689.py`，`3eccfc67…a36d`）。

## 3 验收计划与结果

计划 `records\PLAN_CL689_ACCEPTANCE.md`（SHA-256 `7f0e3c9e34dc2ad4c03efea2c84c1a40d5e54cea9b7321ab3f0503180216f58e`）。在第一次运行用例前写定，摘要记在 `records\plan_and_script_shas_before_rehearsal.txt`（09:30:46）；用例跑完后该清单中五个文件的摘要不变。

用例全部在发送脚本的副本上、只用 check 模式。脚本为 `records\rehearse_send_gates_cl689.py`（`b7f7b7d1…6afc3`），输出 `records\rehearsal_gates_run1.txt`。副本在 `records\rehearsal_gates\`，每个副本运行前核过与原脚本同摘要 `39dd9364…`。8 项预期全部满足：

| 性质 | 必须通过 | 必须失败（实际） |
|---|---|---|
| 被发送的字节就是审查过的问询包 | R0：`CHECK_OK nothing sent` | R1：问询包改一位，`AssertionError: packet digest differs from the pinned one` |
| 结论为 CLEAN 才发送 | R0 | R2a：无审查文件，`FileNotFoundError`；R2b：真实审查文件，`pre-send review verdict is ['VERDICT: REVISE']`；R2c：两行 CLEAN，同样拒绝 |
| 调用不多于一次 | R0 | R3：已有 `fable.reserved`，`an output of an earlier send exists` |
| 答复原样保存 | R4：合成 JSON 与 md 相等 | R4：md 改一字，判不等。没有真实答复，因为未发送 |

另加两条：U1 摘录比对（上节）；U2 审查文件引文核对，r2 在 19 条中 0 条不符，结论行恰一行（`records\check_review_quotes_r2_run1.txt`）。

## 4 自己工具的一次修正（纪律 C："没要求的测试算你自己的工具"）

- **首次输出：** 审查文件引文核对 `check_review_quotes_cl689.py`（`34a3c3e1…9017`）第一次运行，19 条中 11 条不符（`records\check_review_quotes_run1.txt`）。原因是我在审查草稿与核对脚本里按 `sed` 区间手数行号，数错了 C45 的四处行号，C44 第 78 行的原文也写错了；C61 两行的行号同样数错。
- **诊断（只打印原始值）：** `records\diag_line_numbers_cl689.py`，输出 `records\diag_line_numbers_run1.txt`。真实行号为 C45 第 375、384、385–389 行。C44 第 78 行原文是 "the mean of three separately trained systems ({a}, {b}, {c} mm)"。
- **修正：**
  - 审查文件是派发固定的文件名，只能原地改。修改前原样保存了草稿 `records\PRE_SEND_REVIEW_CL689_draft1_preserved.md`（`eb28fc92…e1db`）。改了 7 行：行号与 C44 第 78 行的引文；结论与条目内容不变。diff 在 `records\diff_review_draft1_to_final.patch`。
  - 核对脚本另存 `check_review_quotes_cl689_r2.py`（`b783a725…bc87`），开头写明原因，只改行号并为审查中带空格的两个数另给审查侧文字，条目一条不减；diff 在 `records\diff_check_review_quotes_r1_to_r2.patch`。
  - 这个 r2 文件先用 `cp` 复制再整体写入，写入前没有运行过、没有记过摘要。
  - 只重跑一次：19 条全部通过。

## 5 不属审查范围的观察（给下一轮，未作任何改动）

发送脚本用 `urllib` 发**非流式**请求，超时 900 秒，`max_tokens` 为 64000。

- 我的工作记录里，此前对同一模型的调用都用流式，最长一次用时约 560 秒，输出 52,929 个 token；CL665 也是流式发送。
- 非流式请求若超过 900 秒，或在长时间空闲时被网络中间设备断开，那一次调用就用掉了而没有答复。
- 下一轮重写问询包时，可以考虑由审查方决定是否改用流式发送。这只是观察，本轮没有发送，也没有改脚本。

## 6 前提文件节

底单为 `records\scan_session_cl689_run1.txt`（共用扫描 `T5\cl637_reviewer_tools_v4\scan_session.py`，`9b46d340…ec03`；起点标记为本任务第一次工具调用的文字 "Verify CL689 dispatch SHA and read it"），补上扫描之后的调用。

**前提**

| 文件 | 支撑 |
|---|---|
| `PACKET_DIRECTION_READING_r2.md`（`2736327b…`） | 审查的对象 |
| `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md`（C45）第 1–12、186–190、328–342、368–394 行 | 缺漏第 1、4 条与倾向第 1、3 条；它不同则 REVISE 的主要依据不成立 |
| `cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`（C44）第 21–25、72–80、99 行 | 缺漏第 2 条 |
| `cl686_design_r8\theta_bands_cl686_run2.txt`（C61） | 缺漏第 3 条与第 5 节表格的核对 |
| `cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md`（C42）第 76–90 行 | 倾向第 1 条中 v0.2 第 6 节五行 |
| `send_packet_cl689.py`（`39dd9364…`） | 验收用例 |
| 派发与两份回执 | 第 0 步 |

**背景**

- 第 8 节其余源文件 C41、C43、C46：只经摘录比对与摘要核对。
- 纪律 v4。
- 本人记忆中关于此前调用与编辑重跑的记录（扫描第 005 条）。
- 扫描路径表里的 `DISPATCH_CL674…`、`CLAIMS_DISPATCH_CL674…` 只是 `sed` 替换命令中的文字，用来从 CL674 的第 0 步脚本派生本任务的版本，没有打开那两个文件。

**工具**

`s00_step0_claims.py`、`compare_excerpts_cl689.py`、`check_review_quotes_cl689.py` 与 r2、`diag_line_numbers_cl689.py`、`rehearse_send_gates_cl689.py`、`scan_session.py`。

**应有却不存在**

`fable.reserved`、`fable_response.json`、`fable_response.md` 不存在，因为没有发送。

**服务器**

没有连接任何服务器。

## 7 破坏性命令扫描

扫描原样在 `records\scan_session_cl689_run1.txt`。范围：本会话记录中自起点标记起到扫描本身为止的 45 次工具调用，无子代理记录。标记了 22 次：

| 扫描序号 | 标记 | 实际内容 |
|---|---|---|
| 006 | `cmd:> "` | `sed … > records\s00_step0_claims.py`，新建本任务的第 0 步脚本 |
| 008、009 | `edit:` | 改 `s00_step0_claims.py` 文档字符串一行（009 是同一调用在记录中的重复条目，无时间戳） |
| 013、021、023、039、041、042 | `write:` | 新建比对脚本、引文核对脚本 r1、诊断脚本、引文核对脚本 r2、用例脚本、验收计划。039 写入的是刚用 `cp` 复制、尚未运行的 r2 文件 |
| 020 | `write:` | 新建 `PRE_SEND_REVIEW_CL689.md` |
| 027–030、032–035 | `edit:` | 审查文件改行号的四处编辑（032–035 为重复条目，无时间戳） |
| 024、045 | `cmd:> /` | `> /dev/null` |
| 036 | `cmd:> r`、`cmd:>]` | 新建 `records\diff_review_draft1_to_final.patch`；`>]` 是 grep 模式 `[<>]` 中的字符 |
| 040 | `cmd:> d`、`cmd:>]` | 新建 `records\diff_check_review_quotes_r1_to_r2.patch`；同上 |

**未被标记但要写明的：**

- 两次 `cp`，分别新建审查草稿的保存副本与 r2 核对脚本。
- 用例脚本在 `records\rehearsal_gates\` 下新建 7 个目录及其中的副本，并以 check 模式运行 6 个副本。

**扫描之后的调用（手工补齐）：** 写本报告；写 `records\SHA256SUMS_CL689.txt`。

本任务没有 `rm`、`mv`、覆盖或信号，也没有发起网络请求。扫描列为 ssh 的唯一一条是扫描本身。

## 8 停在哪里

审查结论 REVISE，按派发不发送，交付后停下。
