# CL665 验收计划补充（对应补充 01；不取代 `ACCEPTANCE_PLAN_CL665.md`，只改其中涉及发送脚本的各行）

原计划第 1、7 行（摘录与扫描）不变，已跑完，结果不受补充 01 影响。第 2 至 6、8 行改为针对 `send_packet_cl665_r2.py`，脚本另存新文件名，旧脚本与旧输出原样保留。本文件与下列脚本的摘要在第一次运行前记入 `PLAN_DIGESTS_CL665_SUPP01.txt`。

| # | 性质 | 检查脚本 | 预期值与来源 | 必须通过 | 只改一个字段、必须失败 |
|---|---|---|---|---|---|
| 0 | 第 2 版与原脚本的差别限于补充 01 所列 | `step0_supp01_cl665.py`（已跑，输出 `step0_supp01_cl665_out.txt`） | 补充 01 的 13 条 claims；diff 全文打印后由我逐行读 | claims 全部相符 | 无（diff 是打印，不是判定） |
| 2 | 被发送的字节就是审查过的问询包 | `run_and_record_cl665_r2.py … check` | 包摘要 = PIN = a4ca64b8…（补充 C05） | 任务目录真实 check 退出 0 | `rehearse_local_cl665_r2.py`：包尾加一字节须非零 |
| 3 | 结论为 CLEAN 才会发送 | 同上 | `['VERDICT: CLEAN']`（补充 C06） | 副本单行 CLEAN 退出 0 | 副本：审查文件缺失、REVISE、两行，各须非零 |
| 4 | 最多一次调用 | 同上；`… selftest` | 已有预留或上次输出时拒绝 | selftest 退出 0 | 副本：预置 `fable.reserved`、预置 `fable_response.md`，各须非零 |
| 5 | 答复原样保存 | `check_send_outputs_cl665_r2.py reply` | md 字节 = 各 text 块换行拼接（原派发第 3 节） | 同脚本 selftest 相等替身 | selftest：md 改一字符、空格拼接，各须失败 |
| 6 | 输出上限 64000，请求体不含工具 | `check_send_outputs_cl665_r2.py shape` | 键 `['max_tokens', 'messages', 'model']`（补充 C07）；`max_tokens=64000`（补充 C03） | 真实 check 输出 | selftest：加 tools、上限 32000，各须失败 |
| 8 | 补充 01“发送之后”的两个停下条件 | `check_send_outputs_cl665_r2.py reply` | stop_reason 不是 max_tokens；正文非空（补充 01） | selftest 相等替身 | selftest：stop_reason 为 max_tokens、无 text 块，各须失败 |

第 0 行的一处出入：diff 显示五处差别，补充 01 列了四处；多出的一处是文件头 docstring 里 send-stream 说明的两行文字，没有代码改动。我按“有别的差别就停下”停下问了负责人，负责人在对话里答复照第 2 版继续（读钟 21:49 之后）。

发送方式：send-stream。理由写在报告里。

顺序：`check_send_outputs_cl665_r2 selftest` → `rehearse_local_cl665_r2`（任务目录之外的副本）→ 真实 `check` → `shape` → 真实 `selftest` → `send-stream` 一次 → `reply`。
