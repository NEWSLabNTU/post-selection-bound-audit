# REPORT CL831 r2：审查 CLEAN，Fable 调用已发出一次，end_turn

执行会话：Claude Code，“S1问询发送”，2026-12-01（UTC+8，约 12:22–12:31）。
派发：`DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL_r2.md`，3823ca8b51f89c8cc2199254bd030156ec2bb7abdb2693d983591d51fbbaa6c3。第 1 版的交付（`PRE_SEND_REVIEW_CL831.md`、`REPORT_CL831_PRESEND.md`、`records\`）原样保留。

## 结果

- **审查：** `PRE_SEND_REVIEW_CL831_r2.md`（58e88d59be5a183c850ecf1c44763cc2ef460d8fa6d91f266c5b311ea092659c），**VERDICT: CLEAN**。
  - 第 1 版的 G0–G7 与 L1–L4 全部消除。
  - 剩下五条小问题 N1–N5，都不足以改变回答：
    - N1：“A100-PCIE-40GB”在所引的 CL829 r2 里没有出处；
    - N2：第 2 问新加的一句轻微推向更松的线，而且双精度测试的 baseline 没写清（源文件也没写）；
    - N3：“multiply-adds”可能被读成 FMA；
    - N4：第 5 行指向第 1 版包与第 1 版审查，Codex 能读到；
    - N5：S1 比较时参考实现在什么精度设置下运行，包里没写（源文件也没写）。
- **check**（`records_r2\check_out.txt`）：rc 0。
  - 包摘要等于钉住的值 ed773903…；
  - 结论行是 `['VERDICT: CLEAN']`；
  - 预留 2.7274 美元，不超过上限 4 美元；
  - 没有更早的输出；
  - 请求体 13,516 字节，sha256 71fa1673…，键为 `max_tokens`、`messages`、`model`。
- **selftest**（`records_r2\selftest_out.txt`）：5 行全部 OK，rc 0。
- **send-stream**（`records_r2\send_stream_out.txt`）：运行一次，rc 0。
  - 时间 04:25:35Z–04:29:40Z（约 4 分钟）；
  - 模型 `claude-fable-5-2`，`end_turn`；
  - 输入 5,394 token，输出 22,155 token（其中思考 19,151）。
  - 按脚本的单价，实际花费约 0.04 + 0.89 = **0.93 美元**（预留 2.73）。
- **保存的文件：**
  - `fable.reserved`：内容 2.727416；
  - `fable_response.json`：76,973 字节，sha256 43750598…；
  - `fable_response.md`：8,482 字节，约 1,467 词，sha256 45902c2f…。
  - **答复我没有读**，留给审查方对照。

## 第 0 步

核对脚本 `records_r2\check_cl831_r2_step0_and_quotes_fix1.py`（19332789…，运行前后不变）。输出 `records_r2\check_r2_step0_quotes_fix1_out.txt`，52 行 OK，ROWS_DIFFERENT=0。
- 摘要都等于派发与回执里的值：
  - 派发 r2、包 r2、脚本 r2；
  - 派发绑定的 C01、C09、C10、C11、C12；
  - 第 1 版包与偏离草稿 r2。
- 派发 r2 与包 r2 旁的回执，最后一行都是 `RESULT: PASS`，记录的摘要等于收到的字节。包 r2 旁另有一份首轮被拒的回执，已被取代：C19 行号错，第 141 行缺 claim 标签。我只看了它的内容。
- 审查方理由与证据的对照：
  - C03/C12 “第 2 版脚本只改了包名、摘要、审查文件名与文件头”：逐行 diff 为 10 行，全部落在文件头、usage、PACKET/PIN/REVIEW 这几处（脚本 D 段）。没有矛盾。
  - “第 2 版按你的 G0–G7 与 L1–L4 改写”：逐条核对属实（审查文件第一节）。
  - 没有其他矛盾。

**纪律 E 自行处理一项（只涉及我自己的工具）：**
- **第一次输出：** 第一版核对脚本 `check_cl831_r2_step0_and_quotes.py`（d5b82756…）的输出 `check_r2_step0_quotes_out.txt`，ROWS_DIFFERENT=1，是 C 段权重摘录那一行。
- **诊断：** 观察值比预期多一个结尾的 `}`。`diag_kernel_line206.txt` 打印出内核第 206 行，正是这个 `}`。
- **原因：** 我取源码时只取到第 205 行，漏了第 206 行。
- **修正：** 另存为 `_fix1.py`，唯一的 diff 是切片 `[185:205]` 改成 `[185:206]`（`diff_fix1.txt`）。比较项一项没减，预期值的含义不变，只重跑了一次。新旧输出都保留。

## 验收计划与结果

计划在运行发送脚本之前写定。前三条性质由脚本自己的守卫执行，第四条用我的脚本 `records_r2\verify_cl831_r2_saved.py`（2f175fef…，运行前已记下摘要，运行后不变）。

| 性质 | 检查 | 预期值与来源 | 必须通过的用例 | 必须失败的用例（只改一个字段） | 结果 |
|---|---|---|---|---|---|
| 被发送的字节就是审查过的包 | `send_packet_cl831_r2.py` preflight，:69–71 | PIN ed773903…（派发 r2 C07） | 原包 | 包里多一个字节，断言失败 | check 与 send-stream 都打印 observed = expected。失败用例没有实跑：改包会破坏交付，也违反派发第 2 节 |
| 结论为 CLEAN 才发送 | 同一脚本，:73–75 | `['VERDICT: CLEAN']`（C05） | 本审查文件 | 结论行改成 REVISE。第 1 版这正是实况：结论 REVISE，没有发送 | observed `['VERDICT: CLEAN']` |
| 最多一次调用 | 同一脚本，:56 独占创建，:79–81 | 预留文件或输出已存在时拒绝（C08） | 发送前的空目录 | selftest 第 2 行：同一目录第二次预留，结果 refused | selftest OK。发送后三个文件都在，所以任何再一次运行都会被拒；我没有为了验证去再跑一次 |
| 答复原样保存 | `verify_cl831_r2_saved.py` | md 字节等于 json 里各 text 块用 `\n` 拼接的结果 | 实际保存的文件，True | selftest 第 4 行用替身检验了同一拼接规则 | True，ROWS_DIFFERENT=0 |

## 前提文件节

底单来自 `records_r2\scan_session_cl831_r2.txt`（起点标记是本轮第一条命令，覆盖 29 次工具调用，没有子代理）。

| 文件 | 标注 | 支撑哪条 |
|---|---|---|
| 派发 r2 | 前提 | 全部 |
| 包 r2 | 前提 | 审查的全部条目；发送的内容 |
| send_packet_cl831_r2.py | 前提 | 验收计划；发送 |
| send_packet_cl831.py | 前提 | 第 0 步的 diff |
| PRE_SEND_REVIEW_CL831.md | 前提 | G/L 各条的对照 |
| CL829 r2、CL824 r2、DEVIATION r2 | 前提 | 第三节的转述核对；N1、N2、N5 |
| weight / value kernel_v2.cu、MTR.py、MTR.yaml、multi_head_attention_local.py、transformer_decoder_layer.py | 前提 | 第一节 G1、G4、G5；第三节的摘录比较 |
| 纪律 v4、scan_session.py | 工具 | 格式与扫描 |
| 本机 anthropic 0.125.0（`env_anthropic_version.txt`） | 工具 | send-stream 能运行 |

本轮没有新打开第 1 版之外的源文件。上表各文件的内容在第 1 版时读过；本轮由核对脚本按行号重新读取。没有服务器读数。应有却不存在的文件：无。

## 破坏性命令扫描

原样附在 `records_r2\scan_session_cl831_r2.txt`，共标出 14 条，全部是两类：
- Write/Edit 写本任务新建的文件：审查文件、核对脚本、验证脚本；
- `>` 与 `>>` 重定向写进 `records_r2\` 下本会话新建的输出文件，以及 `check_sha_before.txt`。

没有删除、移动或覆盖已有文件。
- 审查文件的 Edit 发生在 04:25:15，check 在 04:25:19 才第一次读它。按草稿编辑边界，这次改动在任何运行或摘要记录之前。
- 发送脚本写出的三个文件是派发授权的。

## 检索范围与自报

- 只在本目录与 UniTraj `models\mtr\` 下的点名文件里做了读取或 grep。没有打开或列出派发第 2 节禁读的任何路径。没有用子代理。
- 一次内联 `python -c "import anthropic; print(anthropic.__version__)"`，用来探测环境，结果存进了 `env_anthropic_version.txt`。按我的规则，这类探测也应先写成脚本；它没有进入任何核对结论。

交付后停下。Fable 的答复没有读，等审查方与 Codex 的答复对照。
