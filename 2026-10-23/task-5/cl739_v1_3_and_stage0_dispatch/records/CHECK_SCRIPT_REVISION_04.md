# 检查脚本修订 04：补充 09 r3 更换必须失败的注入

写于 2026-11-29 23:5x，任何 r3 检查运行之前。

- 被取代：`tests/test_cl739_supp09.py`（d327a4ec…）和 `tests/standin_r4_timer_chang.py`（e774c93d…），按补充 09 r2 写，计划 `ACCEPTANCE_PLAN_CL739_SUPP09.md`（583613ff…，摘要 `records/acceptance_plan_digest_r8.txt`）。三者原样存于 `records/superseded/supp09_r2_design/`，并已从 r5 树里移除。
- 那份计划下的唯一一次本机运行，23:41 起跑；补充 09 r3 到达后，我在跑完之前停了它（任务停止，并确认本机没有留下进程）。输出 `records/local_tests_supp09_run1.out` 原样保留，我**没有读**。原因：r3 更换了注入，而那次运行的子进程会导入我接着要改的 r5 代码。
- 新文件：`tests/test_cl739_supp09_r3.py`、`tests/standin_sigalrm_sigblock.py`。

## 改了什么、为什么

- 注入 `chang`（灾难性回溯的正则）换成 `sigblock`：先用 `pthread_sigmask` 屏蔽 SIGALRM、SIGINT、SIGTERM，再进入忙循环，即补充 09 r3 第 1 条点名的情形。r3 的更正写明：CPython 的正则匹配过程中会检查信号，主进程 SIGALRM 的做法照样能打断它，所以 `chang` 分不出实现。代码 `run_planted.py` 跟着改：`S07_INJECTS` 与帮助文字里的 `chang` 换成 `sigblock`。在没有 `pthread_sigmask` 的 Windows 上，只剩忙循环。
- P33 的替身由“r4 的线程定时器加 `interrupt_main` 包着正则”换成“主进程 `setitimer` 加 SIGALRM 处理器包着 `sigblock`”。这正是 r3 说必须失败的那类实现（只在主进程里投递信号）。r4 树的 `hang` 这条必须失败用例保留。
- 其余比较项、预期值、时限（2 s）、余量（30 s）都不变。
