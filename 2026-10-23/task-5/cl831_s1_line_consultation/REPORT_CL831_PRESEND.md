# REPORT CL831：发送前审查结论 REVISE，未发送

执行会话：Claude Code，“S1问询发送”，2026-12-01（UTC+8，约 12:07–12:20）。
派发：`DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL.md`，fc589e2c83e42bc5caaf38f3f5b283ed95ae000c7c12e34dd5fb09ccc80fd597。

## 结果

- `PRE_SEND_REVIEW_CL831.md`（sha256 5e3da9b4784ab31262d79eef467b12e7ee8a03a0f61542c27d8e8b756b2a31bd），**VERDICT: REVISE**，全文只出现一次（`records\check_verdict_out.txt`）。
- 按派发第 1 节，`check`、`selftest`、`send-stream` 三条**都没有运行**。没有调用 API，没有花费。`fable.reserved`、`fable_response.*`、`fable_error.txt` 均不存在（同一输出文件）。
- 问询包与发送脚本一字未改（摘要见第 0 步）。

**REVISE 的主要理由**（详见审查文件）：
- **G0：** 包要求回答者读源文件并引 file:line，但 Fable 只收到包的文本，没有工具。
- **G1：** 包里没写批偏移取键（`key_batch_cnt` 等三个整型输入）。第 2 问的故障清单与第 3 问的输入设计都要用到。
- **G2：** 包里没写定线之前已经允许双精度正确性测试（CL829 r2:84），也没写单精度不过就停下（CL829 r2:86）。第 2、4 问要用到。
- **G3：** 包里没写两种卡型（142 整卡 A100、118 RTX 4090），也没写每种卡型各做一套验收。第 1、3 问要用到。

次要的：G4 写了每个元素的项数与入度上限，并指出包第 27 行“hundreds or more”说过头了；G5 至 G7 是缺的其他事实；L1 至 L4 是有倾向的句子，其中 L1 省掉了负责人把验收要求委托给审查会话这一事实（CL824 r2:12）。

## 第 0 步

`records\check_cl831_step0_and_quotes.py`（运行前后 sha256 都是 bdb664d6…77fa，见 `records\check_sha_before.txt`）。输出在 `records\check_step0_quotes_out.txt`，ROWS_DIFFERENT=0，rc 0。
- 本派发、问询包、发送脚本，以及派发绑定的 C01（纪律 v4）与 C09（cl665 r2 脚本）的摘要，都等于派发里的值。问询包引的 C01、C02、C05，以及 CL824 r2，也都核过。
- 派发旁与问询包旁的两份 CLAIMS 回执，最后一行都是 `RESULT: PASS`，记录的摘要等于我收到的字节。问询包旁还有一份首轮被拒的回执（`…_REFUSED_first_run_superseded.txt`，RESULT: REFUSE，摘要 dbd947ed…）。它已被取代，我只看了它的内容。
- 审查方的理由与证据：
  - C09 “脚本由 CL665 第 2 版逐字派生，只改了包名、钉住的摘要、审查文件名与文件头”：逐行 diff 证实，只有文件头 docstring、usage 行与 PACKET/PIN/REVIEW 三行不同；请求体、模型、输出上限、花费上限都相同。没有矛盾。
  - C06 “CL638 与 CL665 记录为成功过的请求形式”：我没有打开 CL638 的脚本（它不在可打开的清单里）。我的记忆记录里，CL665 用流式 64k 发送成功过一次，这与派发一致。没有矛盾，但这一条我没有在文件上核。
  - 派发里没有其他与文件相矛盾的理由。

## 验收计划（派发第 3 节的四条性质）

计划写于运行任何发送命令之前。因为结论是 REVISE，按派发不运行发送脚本，所以下面四行都**没有执行**。“当前状态”一列是 `records\check_cl831_verdict.py`（a1df9101…）实际看到的结果。

| 性质 | 检查（脚本、SHA） | 预期值与来源 | 必须通过的用例 | 必须失败的用例（只改一个字段） | 当前状态 |
|---|---|---|---|---|---|
| 被发送的字节就是审查过的包 | `send_packet_cl831.py check`（8183648c…），:71 | PIN 96c2f565…（派发 C07） | 原包，摘要相等，打印 CHECK_OK | 包里多一个空格，断言 “packet digest differs” 失败 | 未运行；第 0 步另行核过包的摘要相等 |
| 结论为 CLEAN 才发送 | 同一脚本，:73–75 | `['VERDICT: CLEAN']`（派发 C05） | 审查文件只有一行 `VERDICT: CLEAN` | 那一行改成 REVISE，断言失败 | 当前结论行是 `['VERDICT: REVISE']`，脚本会拒绝；未运行 |
| 最多一次调用 | 同一脚本，:56、:79–81 | 三个输出文件都不存在（派发 C08） | 空目录 | 先放一个 `fable.reserved`，断言 “an output of an earlier send exists” 失败 | 输出文件都不存在；未运行 |
| 答复原样保存 | 同一脚本，`save()`/`answer_text()`，:60–64 | `.md` 等于 json 里各 text 块用 `\n` 拼接的结果 | selftest 的替身响应 | 替身的第二块文本改一个字，`saved md` 行出现 DIFF | 未运行（selftest 也属于派发第 1 节规定不运行的三条） |

未列的性质（我自己加的工具）：
- 审查引文与源文件一致。由 `check_cl831_step0_and_quotes.py` 的 B 段完成，39 条全部一致。防止的损失：审查文件里转述错了行号或原文。

## 前提文件节

底单来自 `records\scan_session_cl831.txt`（scan_session.py，起点标记是我第一条命令的文本，覆盖 50 次工具调用，没有子代理）。逐行标注：

| 文件 | 标注 | 支撑哪条（如果它不同，则哪条不成立） |
|---|---|---|
| 本派发 | 前提 | 全部（任务范围、REVISE 规则） |
| 问询包 | 前提 | 审查的全部条目 |
| send_packet_cl831.py | 前提 | G0（请求体只有正文，:82）；验收计划 |
| CL829 r2 派发 | 前提 | G2（:84、:86）、G3（:49、:50、:76）、G7（:27） |
| CL824 r2 决定 | 前提 | L1（:12）、G3（:29） |
| DEVIATION r2 | 前提 | G6（:35）；第三节“核过” |
| weight / value kernel_v2.cu | 前提 | G1（:58、:60、:43）、G4（:200–205、:201–205）；第三节 |
| MTR.py | 前提 | G1（:185、:505）、G4（:540、:566） |
| MTR.yaml | 前提 | G4（:15、:17、:28、:30、:31） |
| multi_head_attention_local.py | 前提 | G4（:58）、G5（:207、:209） |
| transformer_decoder_layer.py | 前提 | G4（:50，解码器 D 取 64/32） |
| attention_utils_v2.py | 背景 | 输入签名（与 G1 一致） |
| transformer_encoder_layer.py | 背景 | 只 grep 了 dropout 与版本 |
| DISPATCH_CHECK_DISCIPLINE_v4.md | 工具 | 报告格式 |
| cl637_reviewer_tools_v4\README.md、scan_session.py | 工具 | 扫描 |
| cl665 r2 发送脚本 | 前提 | 第 0 步 C09 的 diff |
| 本机记忆 cl802 / cl660 / cl665 记录 | 背景 | 以往审查的格式；scan_session 的位置 |
| knn 目录 `ops\knn`（只列了名字，并在 knn_utils.py 里 grep） | 背景 | 查 -1 的填充方式，审查里没有用到 |

应有却不存在的：纪律 v4 C 节写的 `reviewer_tools\scan_session.py` 不存在，实际在 `T5\cl637_reviewer_tools_v4\`（与 CL660 时的记录相同，用 `ls` 看到）。

没有服务器读数。

## 破坏性命令扫描

原样附在 `records\scan_session_cl831.txt`，共标出 6 条（flagged calls: 6）：
- 3 条 Write 写的是本任务新建的文件：审查文件与两个核对脚本；
- 2 条 `>` 重定向写进 `records\` 下本会话新建的输出文件；
- 1 条 `2>/dev/null`。

没有删除、移动或覆盖已有文件。扫描未覆盖的项：其他会话、子代理（本会话没有用）、SSH（本会话没有用）、shell 展开的路径。最后一项我对照了命令文本：用到的 shell 路径都在上表里。

## 检索范围

- 内容检索只做在派发点名的文件和目录里：UniTraj `models\mtr\` 下的文件，以及本目录。
- 越出点名范围的有两处，都是只列名字或读说明：
  - `ls T5\cl637_reviewer_tools_v4\`，并读了其中的 README。为的是找纪律 C 节要求的扫描脚本。
  - 对两份本机记忆文件做了 grep（我自己的记录）。
- 没有打开或列出第 2 节禁读的任何路径：cl832、cl833、含 sealed 或 own_judgement 的目录，以及两份云端文档。
- 没有用子代理。

## 自报的瑕疵

- 第 0 步一开始用的是内联 `sha256sum`，随后用保存的脚本重做，进报告的数都以脚本输出为准。
- 审查文件 G0 里有一句“读不到任何源文件”，这是根据请求体与派发“不给模型任何工具”推出的，没有向 API 实测。

交付后停下，等审查方改包。改后的包需要另存新文件名，发送脚本也要另存一份，钉住新的摘要，然后重新审查。
