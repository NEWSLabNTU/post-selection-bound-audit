# CL665 报告：问询包第 4 稿的发送前审查与一次 Fable 调用

执行方（Claude Code 会话）。依据：派发 `DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.md`（29a93e7c…7d25）与补充 `SUPPLEMENT_01_TO_DISPATCH_CL665.md`（67c257df…1d6e）；核对纪律 v4。时间均为本机读钟，2026-11-27。

## 1 结果（编号陈述）

1. 审查结论为 CLEAN。审查文件 `PRE_SEND_REVIEW_CL665.md`，摘要 ee68933aecfc5772a20954d69c41ca735a9206dc83205b51924562ba77c2c8f1。列了 5 条倾向、4 条原题预设、5 条缺的事实，每条都标为不足以改变回答；没有哪个问题照包答不了。
2. 第 8 节摘录与源文件相同：37 个 F 块 1,572 行，差异 0；带 C35 至 C46 记号的行 12 行；M1、M2、M3 在本机重建后与包内相同。M4 没有比对。
3. 上一稿审查文件（CL660）的 8 条重要项在第 4 稿里都已消除。我是在写定自己的清单并记下摘要之后才读它的。
4. 调用发出一次，用的是第 2 版脚本的 send-stream，21:55:06 开始，21:59:46 结束，退出码 0。响应 stop_reason 为 end_turn；input_tokens 67,879，output_tokens 25,950，其中 thinking_tokens 21,392。
5. 答复原样保存：`fable_response.md` 12,576 字节，与 `fable_response.json` 里各 text 块以换行拼接的结果相同；正文非空，按空白分词 2,044 词。
6. 被发送的包摘要等于钉住的值 a4ca64b8…6cdf；请求体的键是 max_tokens、messages、model，上限 64000。
7. 预留文件 `fable.reserved` 已写出；没有 `fable_error.txt`。没有重发。原脚本 `send_packet_cl665.py` 没有用于发送，摘要未变（7dd95eb4…419a）。
8. 我没有打开 `fable_response.md` 与 `fable_response.json` 读内容；第 4、5 条的数字来自脚本输出。

没做的与需要你知道的：
- 包第 0 节要求答复约 1,500 词，实际 2,044 词。只照实报告，没有处理。
- 按脚本里的单价（每百万输入 8 美元、输出 40 美元）与第 4 条的用量，我手算的花费约 1.58 美元（67,879×8e-6 + 25,950×4e-5）；这是算术，不是账单读数。预留为 3.8612 美元。

## 2 中途两次停下

**第一次（21:39 之后，发送之前）。** 原脚本的上限是 32000。与之矛盾的文件：`T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE_r2.py` 第 22 行（派发称为成功过的请求形式，上限 64000）；本会话记忆文件里 CL252 第 14 轮的记录（32000 下额度全用于思考，没有正文）。派发不许我改上限、不许重发，所以我在对话里问了负责人，负责人选“先不发，等新脚本”。此时已对原脚本跑过 check 与 selftest（不发请求），输出留在 `records\send_check_cl665_out.txt`、`send_selftest_cl665_out.txt`。

**第二次（21:49，补充 01 的第 0 步）。** 补充的摘要、回执、13 条 claims 全部相符。diff 显示第 2 版与原脚本有五处差别，补充列了四处；多出的一处在文件头 docstring 里 send-stream 的说明（原第 12 行改成两行，加了 “at this same cap”“lines 22”“No call without streaming is on record at this cap.”），没有代码改动。补充写明有别的差别就停下，我停下问了负责人，负责人答复照第 2 版继续。diff 全文在 `records\step0_supp01_cl665_out.txt`。第 2 版文件头自己写的“and in nothing else”与这处出入不符，请审查方知悉。

## 3 第 0 步

- 派发：回执存在，末行 `RESULT: PASS`，记录的摘要等于收到的派发；17 条 claims 在本机重核全部相符。问询包旁的回执：末行 `RESULT: PASS`，记录的摘要等于 a4ca64b8…6cdf。输出 `records\step0_cl665_out.txt`（25 行，不同 0）。
- 补充 01：同上三项相符，13 条 claims 相符。输出 `records\step0_supp01_cl665_out.txt`（20 行，不同 0）。
- 与审查方理由矛盾的文件或状态：就是第 2 节的两处。此外没有。
- 一处说明：派发第 3 节第一条性质写“去掉行尾空白”。M1 与 M3 的扫描行在包里不带缩进（生成脚本对命中行两端去空白），我对这两块按两端去空白比较，F 块只去行尾空白，分别计数。

## 4 验收计划与结果

计划：`records\ACCEPTANCE_PLAN_CL665.md`（95187610…e48c）与 `records\ACCEPTANCE_PLAN_CL665_SUPP01.md`（312bc1d0…9719）。两份及各脚本的摘要在各自第一次运行前记下：`records\PLAN_DIGESTS_CL665.txt`（21:35）、`records\PLAN_DIGESTS_CL665_SUPP01.txt`（21:54）。发送后重列的摘要在 `records\AFTER_SEND_DIGESTS_CL665.txt`，各脚本前后相同。

| # | 性质 | 脚本（摘要前 8 位） | 通过的用例：观察 / 预期 | 必须失败的用例：观察 | 原始输出 |
|---|---|---|---|---|---|
| 1 | 摘录与源文件相同 | `compare_excerpts_cl665.py`（9855ffd1） | 差异 0 / 0；记号行 12 / 12 | F01 L8 改一字符：恰报该行；加 `[C12]`：报该行；M1 改一字符、改行号：各报该行 | `compare_excerpts_cl665_out.txt`、`…_selftest_out.txt` |
| 2 | 发送的字节就是审查过的包 | `send_packet_cl665_r2.py check`（a8c56803），经 `run_and_record_cl665_r2.py`（6243d1fb） | 包摘要 = PIN，退出 0 | 副本包尾加一字节：退出 1 | `send_r2_check_cl665_out.txt`、`rehearse_local_cl665_r2_out.txt` |
| 3 | CLEAN 才发送 | 同上；`rehearse_local_cl665_r2.py`（4da8b502） | 单行 CLEAN：退出 0 | 审查文件缺失、REVISE、两行：各退出 1 | 同上 |
| 4 | 最多一次调用 | 同上；`… selftest` | selftest 不同 0 行，退出 0 | 预置预留文件、预置上次响应：各退出 1 | `send_r2_selftest_cl665_out.txt`、同上 |
| 5 | 答复原样保存 | `check_send_outputs_cl665_r2.py reply`（8add5a3f） | md 12,576 字节 = 拼接 12,576 字节 | 替身：改一字符、空格拼接：各判失败 | `check_reply_cl665_r2_out.txt`、`check_send_outputs_cl665_r2_selftest_out.txt` |
| 6 | 上限 64000，无工具 | `… shape` | 键与上限相符 | 替身：加 tools、上限 32000：各判失败 | `check_shape_cl665_r2_out.txt` |
| 7（未列） | M1 至 M3 可重建且完整 | 同第 1 行 | 命中集合与合计行相同 | M1 改行号：报集合不同 | 同第 1 行 |
| 8（未列，补充 01 的停下条件） | stop_reason 非 max_tokens，正文非空 | 同第 5 行 | end_turn；12,576 字节 | 替身：max_tokens、无 text 块：各判失败 | 同第 5 行 |

针对原脚本（上限 32000）的同一套检查也跑过并保留：`rehearse_local_cl665_out.txt`、`send_check_cl665_out.txt`、`check_shape_cl665_out.txt`、`send_selftest_cl665_out.txt`、`check_send_outputs_cl665_selftest_out.txt`。它们已不对应发送，作为记录留着。

没有比较的：M4；两种 send 方式没有演练（演练就要发请求）；不用流式的 `send` 方式没有跑过。

发送方式的理由：64000 这个上限下本机有成功记录的只有流式（SEND_CL638 第 22、49、61–62 行；记忆文件里 64000 的各轮都是流式）；本机 anthropic 包 0.125.0 可导入；长请求不用流式有空闲超时的风险，没有记录可依。

## 5 我自己处理的事与另选的做法

- 解释器是本机 `python` 3.9.13（`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`）；密钥由发送脚本自己从 HKCU 读取，我没有读它的值。
- 撰写方的演练脚本是 bash 加 python3，本机没有照跑；我用同样的用例另写了 Python 版，并多加了一例“已有上次响应文件”。
- 发送脚本的各模式经一个只负责记录的包装脚本运行，命令行不加参数，给子进程设了 PYTHONIOENCODING=utf-8 以便在 Windows 管道上保存输出。
- 第 0 步最初的摘要（21:25 至 21:27）与本目录的文件清单是用内联 PowerShell 做的，随后由 `digests_cl665.py` 用脚本重做，报告只引用脚本输出。补充 01 的摘要也先内联算过一次，再由脚本核。
- 对 Wayformer 计划这一个点名文件做过一次关键词检索，查它有没有训练确定性的条款。
- 打开了 `SEND_CL638_FABLE_r2.py`：派发点名它作依据，但它不在第 2 节“可以打开的”清单里。打开了本会话的一份记忆文件（Fable 调用的历史记录）。
- 发送命令在后台运行，工具层的时限是 10 分钟，脚本自身的超时是 1800 秒；实际用时 4 分 40 秒，没有碰到时限。这个时限我事先没有依据说它够用，请知悉。
- 演练留下两个临时目录，在本会话的临时区（`…\scratchpad\cl665_rehearse_a`、`…\cl665_rehearse_r2_a`），任务目录之外，没有清理。
- 记忆索引里关于 CL660 的一行在我读包之前就在上下文里，已写进审查文件第 5 节。
- 没有使用子代理或工作流。

## 6 前提文件节

底单由共用扫描脚本生成：`records\scan_session_cl665_final_out.txt`（覆盖 109 次工具调用，起点为派发文件名，无子代理记录）；较早的一份 `scan_session_cl665_out.txt` 是 21:48 的中间结果。扫描之后的调用只有读扫描输出与写本报告。

前提（如果它不同，所标陈述就不成立）：

| 文件 | 支撑的陈述 |
|---|---|
| `PACKET_CL665_MTR_REPRODUCIBILITY_r4.md` | 1、2、6 |
| `DISPATCH_CL665_…md` 及其回执、`SUPPLEMENT_01_…md` 及其回执、`CLAIMS_PACKET_…txt` | 第 3 节；4、7 |
| `send_packet_cl665_r2.py`；`send_packet_cl665.py` | 4、6、7 |
| 第 8 节点名的源文件：`cl86_training_gate_prep` 两份裁定、`cl117_port_entry\rev11\src\entry_determinism.py`、`DISPATCH_CL649_…md`、Wayformer 计划、`cl612` 两份、`GATE_CL417_…r2.md`、`run_record.json`、`HANDOFF_THIRD_MODEL_LINE_20261127.md`、`SUPPLEMENT_01_TO_CL656_HANDOFF.md`、`ba_pdftotext_layout.txt`、UniTraj 克隆里 `models\mtr\` 下的文件、`MTR.yaml`、`train.py`、`setup.py` | 1、2 |
| `cl660_…\PRE_SEND_REVIEW_CL660.md` | 3 |
| `SEND_CL638_FABLE_r2.py`；`cl252_external_view_round14\response_fable52\` 下两份 META.json（由脚本读指定行）；记忆文件 `fable52-api-max-tokens.md` | 第 2 节 |
| `fable.reserved`、`fable_response.json`、`fable_response.md`（由脚本读） | 4、5、7 |

背景：`DISPATCH_CHECK_DISCIPLINE_v4.md`；`assemble_cl665.py`、`build_excerpts_cl665.py`（读它们是为了写比对脚本）；`records\rehearse_send_check_cl665.sh` 与它的两份输出。
工具：`scan_session.py`；我写的各脚本与它们的输出（`records\` 下，名单见扫描输出的 written 一节）。

应有却不存在：`fable_error.txt`（请求没有失败，所以没有；`AFTER_SEND_DIGESTS_CL665.txt` 里记为 ABSENT）。
没有打开的：派发第 2 节禁读的全部材料；本目录的 `DELIVERY_CL665_R4.md`、`body_packet_cl665_r4.md`、`EXCERPTS_CL665_run1.md`；`EXCERPTS_CL665_run2.md` 只算了摘要。
没有连接任何服务器。

## 7 破坏性命令扫描

原样输出在 `records\scan_session_cl665_final_out.txt` 的 “destructive-command scan” 一节，范围是本会话自派发起的全部工具调用。带标记的行有两类：一条 PowerShell 命令里的 `2>$null`（环境探测，丢弃 pip 的错误输出）；若干 Write 调用，标记来自所写文件正文里的字符（脚本里的 `>`、`rename` 等），不是执行的命令。

本会话没有删除、移动或覆盖任务目录里的任何文件：我写的文件全部是新文件名，脚本的输出一律用独占创建。两次演练在各自新建的临时目录里对副本做过改名与追加一个字节，不涉及任务目录。脚本报告的未覆盖项里与本会话有关的只有“shell 展开的路径”：命令里用到的变量是 `$T`、`$K`、`$R`、`$S`，分别是 T5 根、任务目录、`records\`、上述临时目录。

## 8 交付清单

`PRE_SEND_REVIEW_CL665.md`；本报告；`fable.reserved`（cab44f14…）、`fable_response.json`（db08f41d…，91,723 字节）、`fable_response.md`（a50ac2e8…，12,576 字节）；`records\` 下的验收计划两份、脚本、原始输出与摘要记录。到此停下。
