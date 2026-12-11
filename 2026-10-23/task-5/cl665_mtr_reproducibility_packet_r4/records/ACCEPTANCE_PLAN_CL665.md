# CL665 验收计划（执行方写；第一次运行前记下本文件与各脚本的摘要，见 `PLAN_DIGESTS_CL665.txt`）

对应派发第 3 节的六条性质，另加两行“未列的性质”。脚本都在本目录 `records\` 下，摘要见 `PLAN_DIGESTS_CL665.txt`。解释器：本机 `python`（3.9.13）。预期值的来源只有两类：管辖文本（派发及其 claims 块），或脚本自己的输出格式。

| # | 性质 | 检查脚本与调用 | 预期值与来源 | 必须通过的用例 | 只改一个字段、必须失败的用例 |
|---|---|---|---|---|---|
| 1 | 第 8 节每一行摘录与源文件该行相同（去行尾空白；去掉 C35 至 C46 的记号） | `compare_excerpts_cl665.py <包> <T5> <输出>` | 差异 0；带记号的摘录行 12（派发 C16、C17）；块头的 sha 前 16 位与行数等于源文件现值（由脚本从源文件读） | 真实问询包 | 同脚本 `selftest`：内存副本里把 F01 L8 改一个字符，须恰好报该行；加一个不在 C35–C46 内的记号 `[C12]`，须报该行；M1 一行改一个字符、改行号，须各报该行 |
| 2 | 被发送的字节就是审查过的问询包 | `send_packet_cl665.py check`（由 `run_and_record_cl665.py` 原样记录） | 打印的包摘要 = PIN = `a4ca64b8…`（派发 C01、C06）；我审读的文件的摘要由 `digests_cl665.py step0` 读出，须等于同一值 | 任务目录里的真实 check，退出码 0 | `rehearse_local_cl665.py`（任务目录之外的副本）：包尾加一个字节，check 须非零退出 |
| 3 | 结论为 CLEAN 才会发送 | 同上 | 结论行恰为 `['VERDICT: CLEAN']`（派发 C03） | 副本上单行 CLEAN：退出 0 | 副本上：审查文件缺失、结论 REVISE、两行结论，各须非零退出 |
| 4 | 最多发生一次调用 | 同上；`send_packet_cl665.py selftest` | 已有 `fable.reserved` 或上次输出时拒绝；selftest 的“second reservation … refused” | selftest 退出 0 | 副本上：预置 `fable.reserved`，须非零；预置 `fable_response.md`，须非零 |
| 5 | 答复原样保存 | `check_send_outputs_cl665.py reply <任务目录> <输出>`（发送之后） | 保存的 md 字节 = 响应 JSON 各 text 块以换行拼接（派发第 3 节第 5 行） | 同脚本 `selftest` 的相等替身 | 同脚本 `selftest`：md 改一个字符须失败；以空格拼接须失败 |
| 6 | 输出上限 32000，请求体不含工具 | `check_send_outputs_cl665.py shape <check 的输出> <输出>` | 键恰为 `['max_tokens', 'messages', 'model']`（派发 C14）；`max_tokens=32000`（派发 C05） | 真实 check 的输出 | 同脚本 `selftest`：键里加 tools 须失败；上限改为 64000 须失败 |
| 7（未列） | 第 8 节的机器扫描 M1、M2、M3 在本机可重建且完整。防止的损失：第 4 问的算子清单依据一份漏行的扫描 | `compare_excerpts_cl665.py`（同第 1 行的一次运行） | 用包里打印的同一模式重扫 `unitraj\models\mtr`，命中的（文件，行）集合与包内相同；合计行相同 | 真实问询包 | selftest 里 M1 行号改动一例，须报集合不同 |
| 8（未列） | 答复里有正文。防止的损失：把一份只有思考块、没有正文的响应当成答复交回 | `check_send_outputs_cl665.py reply` 的 INFO 行 | 不设预期值，只照实报告块类型、stop_reason、用量、正文字节数 | 无 | 无（只报告，不判） |

不比较的：M4（两个克隆的 git 状态；Beyond Accuracy 的克隆不在我的可读清单内）；包第 0 至 7 节正文与摘录之间的语义对应（那是人工精读，结果在 `PRE_SEND_REVIEW_CL665.md`）。

两种 send 方式不演练（演练就要发请求），与派发所述一致。

顺序：`digests step0` → `compare`（真实包）→ `compare selftest` → `check_send_outputs selftest` → `rehearse_local`（副本，任务目录之外）→ 写审查文件 → 结论 CLEAN 时：真实 `check` → `shape` → 真实 `selftest` → 一次 `send` 或 `send-stream` → `reply`。
