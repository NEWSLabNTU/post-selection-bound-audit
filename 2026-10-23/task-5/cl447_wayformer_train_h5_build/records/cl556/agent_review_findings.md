# CL556：独立审阅的意见与处理

范围见 `records/cl556/agent_review_scope.md`。代理自述：只用 Read 打开了点名的 7 个文件，各一次；没有检索、通配或列目录，没有执行任何东西。下表是它的意见的转述（原文为英文），以及我的处理。它的意见只是审阅意见，不是核对结果。

| 文件 | 意见 | 级别 | 处理 |
|---|---|---|---|
| 0006 脚本 v1 :86 | 步骤合并成 dict，同名时 attempt 2 的条目会悄悄顶掉 carried 的 | risk | **采纳**：v2 在 PRE 里要求 carried 与 attempt 2 自己的步骤没有同名，有就 STOP |
| 0006 脚本 v1 :121-122 | `h5_bytes`、`seconds` 若缺会在 17 项之后崩；`seconds` 是 attempt 2 单独的时间 | risk | 两个键在 attempt 2 的回执里都有（设计时读过键名）；**采纳后半**：v2 加一行 NOTE，写明 seconds 只是 attempt 2，并印 attempt 1 的 seconds |
| 0006 脚本 v1 :55-56 | PRE 要求 WRITE=0，使 R2 的第一类分支走不到 | nit | **采纳**：v2 的 PRE 只要求 WRITE 为 0 或 1，由 R2 判定 |
| 0006 脚本 v1 :59 | XCHECK 的排除区分大小写、只精确匹配 `xcheck` | nit | **采纳**：v2 不分大小写、名字里含 xcheck 即排除 |
| 0006 脚本 v1 :54、:61 | `resumed_from` 为空或 `resume_preconditions` 不是 dict 时会崩 | nit | **采纳**：v2 改为印 STOP |
| verify_receipt_v1 | :68、:77 判真值而不是 `is True`；:76 取该批最后一条台账而不是该次尝试的 | nit | 不改：裁定要求这份脚本不改 |
| inventory v2 | 摘要由参数给出；FETCHED 相对当前目录（与 POLL 相同）；tar 成员名须是 `runtime/...` | nit | 不改：都是安全方向（不符即 STOP） |
| s_d13 :36 | 只给 bash 发 TERM，它的子进程会成孤儿；循环型子进程会继续采样 | risk | 不改：`code/memwatch.sh` 的循环里只有短命令和 `sleep 30`，孤儿最多是一个 `sleep`，30 秒内自己结束；报告里写明 |
| s_d13 :39 | 父进程不回收时僵尸进程会让 `/proc/$p` 还在，印 NOT_GONE | nit | 不改：它由 `setsid` 起动，父进程是 init 一类，会回收；若出现 NOT_GONE 就照实报告 |
| s_d13 :23、:40 | comm 含空格时第 22 字段会错位 | nit | 不改：命令行核对通过时 comm 就是 bash |
| s_d13 :11-12、:24 | 窗口与 btime 都按 243 的时钟；若 243 的时钟被校正过，起动时间会跟着移，可能落到窗口外 | risk | 不改：落到窗口外只会“什么都不做”，是安全方向；报告里写明 |
| s_d13 | 无 `set -u`、总是退出 0、"supplement" 含 su 子串 | nit | 不改：变量都有引号或保护；结论看 RESULT 行；`guard_check_v1.py` 用包装器自己的模式（词边界）判定带 `--allow-term-own` 时 ACCEPTED |
| run_receipts 文档串 | 说“全部输入先印出”，实际每批的回执与配置在该批之前才印 | nit | 已经运行过，不改；报告里照实写 |

0006 脚本 v1（`b372318e…`）原样保留，没有运行过；送审的是 v2（`5397eb09…`）。v1→v2 的 diff：`records/cl556/verify_receipt_0006_resume_v1_to_v2.diff`；原脚本→v2 的 diff：`records/cl556/verify_receipt_v1_to_0006_resume_v2.diff`。
