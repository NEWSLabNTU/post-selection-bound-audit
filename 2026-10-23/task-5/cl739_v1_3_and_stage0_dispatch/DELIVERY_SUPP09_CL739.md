# CL739 r2 补充 09 r3 交付：v1.3 r5，07 阶段的时限由独立进程执行

## 第 0 步

- 补充 09 r3 `cl779_cl739_supp09_r3\PROMPT_CL739_r2_SUPPLEMENT_09_R5_TIMEOUT_r3.md`（0c60691c…）：原名回执以 `RESULT: PASS` 结尾，记的摘要等于收到的字节。C01–C10 我逐个核过，都相符：C09 在第 26 行，C10 在 `fetch_r4/files/run_r4.sh` 第 4 行。
- 之前收到的补充 09 r2（a27d276b…）我也核过：回执 PASS，C01–C06 相符。r3 取代它，以 r3 为准。
- 有据的矛盾：无。
- 一处陈述与我这边的经过不同（不是文件证据，不停）：r3 称 r2“未发出”，但 r2 已由负责人发给我，23:3x 前后发了两次。我按 r2 写完计划、开始实现之后 r3 才到，处理见下面“被取代的一轮”。
- 没有读任何真实收益或标签表；没有改 07、05、06 的字节，也没有改任何判据、读数或登记计数；驱动、读数模块、读数比较脚本都没改（逐字节同 r4）。r4 及更早的树和包都没动。没有用子代理或工作流。

## 241 的第 1 步（只读，#3220，11-29 23:44）

- `PY=` 解释器：Python 3.10.22（conda-forge，GCC 14.4.0）。注意：这一行我用了内联 `python -c` 打印版本，没有存成脚本；只是读版本，但不合“核对一律先存脚本”的做法，在此单列。
- r4 那三个进程 857328、818866、818868 当时都已不在。部署脚本里再数一次，结果为 0。

## 结果

验收计划 `ACCEPTANCE_PLAN_CL739_SUPP09_r3.md`（38146f00…），摘要 `records/acceptance_plan_digest_r9.txt`（23:44:27）；代码与检查修正后的补记 `records/acceptance_plan_digest_r10.txt`（00:17:45）。

| 性质 | 241（第二次运行，`fetch_r5b/`） | 本机（run3） |
|---|---|---|
| 1 任何挂起都在时限加余量内结束 | P33：真实链启动方式（SIGINT 被忽略，`SigIgn 0x7`）下，`sigblock` 在 2.14 s、`hang` 在 3.05 s 结束，rc −9，阶段 timeout。必须失败两例都没有在 32 s 内结束：r4 树的 `hang`，以及主进程 SIGALRM 加屏蔽信号的忙循环。P28R 的 hang、sigblock：`elapsed_s` 2.002 | P33 跳过（posix 专用）；P28R 的 hang、sigblock 在 2.0 s 结束（TerminateProcess，rc 15） |
| 2 超时照其他失败记录 | P28R 七种全部通过：阶段对、05 差异为空、驱动 complete、不停链、一次尝试；两例必须失败照预期失败 | 同 |
| 3 正常情形不变 | 恒等组：05 输出对 r2 两项策略都 `RESULT=SAME`，读数对 r4 `differing_paths=0`；P27、P34 通过 | P27、P34 通过 |
| 4 内存不足 | P28R.oom：rc −9，读数文件缺失，驱动 complete；P29 通过。07 在组进程里跑，标准错误照旧进 `stderr.log` | 同 |
| P30–P32、P20–P26、P03 | 全部通过（P03 共 202 个文件） | 全部通过 |
| 未列：不留看门狗进程 | `watchdog_processes_left 0` | — |

241 第二次运行 30 项 `OK`（`fetch_r5b/files/logs/tests_supp09b.log`）。本机 run3 30 项 `OK`，跳过 1 项（`records/local_tests_supp09r3_run3.out`）。

## 过程中查出并修好的两处代码缺陷（检查都没改）

1. **看门狗退出时偶尔往标准错误打印致命错误**：本机 P22 第一次运行失败（run1）。诊断 `tools/diag_watchdog_stderr.py` 显示 200 次里有 27 次出现 “Fatal Python error … could not acquire lock for <stdin>”（`records/diag_watchdog_stderr_run1.out`）。原因是读管道线程还停在 `readline`，解释器就退出了。改为 `os._exit` 退出后，400 次、200 次都为 0（run2、run3）。P22 第二次运行通过。run1 里 P03 失败，是我本机没有设 `CL739_V12_CODE`，属我的环境，241 脚本一直有设。
2. **超时记录比组进程退出晚出现**：241 第一次运行（`fetch_r5/`，#3223）P33 失败，两项 r5 用例都按时结束，但当时读数文件还不在。241 上的诊断（#3226，`tools/diag_p33_record_timing.py`）测得记录在退出后 0.061 s 才出现。看门狗改为先写记录（不覆盖）、再结束进程。第二次运行 P33 通过。同一次运行里 05 与读数的比较都已通过（SAME、0）。

## 自行处理的工程问题（核对纪律 v4 E 条）

- P28R 必须失败步骤的夹具选取：241 第一次运行时，`os.listdir` 不排序，取到了计时文件 `p28Room_014.timing.json`，抛 `NotADirectoryError`。第一次输出、原因、新旧 diff 见 `records/CHECK_SCRIPT_REVISION_05.md`。
- 新文件 `tests/test_cl739_supp09_r3_fix1.py` 只把两处选取改成“排序后只取目录”，比较项与预期值都不动，只在 241 再跑一次（第二次运行），通过。

## 被取代的一轮（按补充 09 r2 做的部分）

- 按 r2 写的计划 `ACCEPTANCE_PLAN_CL739_SUPP09.md`（583613ff…，摘要 r8）、测试 `test_cl739_supp09.py` 和替身 `standin_r4_timer_chang.py`，原样存于 `records/superseded/supp09_r2_design/`，已从树里移除。
- 那一轮唯一一次本机运行，r3 到达时我在跑完前停了它，没有读输出，也确认没有留下进程。输出 `records/local_tests_supp09_run1.out` 原样保留。修订记录 `records/CHECK_SCRIPT_REVISION_04.md`。
- r3 的更正成立：我原来的 `chang`（灾难性回溯的正则）分不出主进程信号做法，已换成 r3 的屏蔽信号忙循环。

## 更正（我写的记录里的时间）

以下三处的摘要已经记下，所以不改原文件，在此更正：

- `records/CHECK_SCRIPT_REVISION_03.md` 写“2026-11-30”，实际写于 11-29 约 23:39。
- `records/CHECK_SCRIPT_REVISION_04.md` 写“23:5x”，实际约 23:44。
- `records/CHECK_SCRIPT_REVISION_05.md` 写“00:2x”，实际约 00:17。

## 交付物

| 文件 | SHA-256 / 说明 |
|---|---|
| `v1_3_r5/code/`（`V1_3_R5_FILE_SHA.txt`） | 与 r4 的差异（`records/compare_r4_r5_final.out`）：改 `cl162/run_planted.py`（90c965f6 → 439c69eb）；新增 `cl162/s07_watchdog.py`（deeaf577）、`tests/test_cl739_supp09_r3.py`（fbc57be3，被 fix1 取代，不运行）、`tests/test_cl739_supp09_r3_fix1.py`（6ec18f05）、`tests/standin_sigalrm_sigblock.py`（ff076b57）；其余 44 个文件逐字节相同 |
| `V1_3_PACKAGE_CL739_candidate_r5.tar` | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5（49 个文件；241 上 `code_r5b.tar` 相同）。第一次打的包（b251a810，看门狗两处修正之前；241 `code_r5.tar`）存于 `records/superseded/r5_first_build/` |
| `FREEZE_RECORD_v1_3_CANDIDATE_r5.md` | 取代 r4；“补充 09”一节写实际结构、超时处理、内存不足的标准错误路径、时限依据；不定稿 |
| `ACCEPTANCE_PLAN_CL739_SUPP09_r3.md` | 摘要 r9；补记 r10 |
| 241 原始输出 | 第二次运行 `fetch_r5b/`（raw 3543275…，34 个文件，与服务器端 sha256 全部相符）；第一次运行 `fetch_r5/`（raw 703783a3…）；部署脚本 `remote/s_supp09_deploy_01.sh`（e053079c）、`_02.sh`（ac344c92） |
| 本机输出 | `records/local_tests_supp09r3_run1.out`、`run2.out`、`run3.out`；诊断 `records/diag_*` |
| 会话扫描 | `records/scan_session_supp09.md`（`cl637_reviewer_tools_v4/scan_session.py` 9b46d340，起点为补充 09 r2 的文件名，139 次工具调用） |

## 会话扫描的标记项

- \#026 `cmd:kill`：误报。那是一条 `sed` 修改帮助文字的命令，替换文本里有 “kill” 一词，没有结束任何进程。
- \#065 `rm`：先存好副本（摘要相同），再从 r5 树里移除我自己的、被取代的两个 r2 设计测试文件。
- \#130 `mv`：把我自己第一次打的包和 SHA 清单移到 `records/superseded/r5_first_build/`。
- 不在扫描里的：一次 `TaskStop`（停本机被取代的那次运行），以及一条空的 `python -c ""`（什么也没做，是我手误多打的）。
- 241 上的进程：我只结束过我自己测试起的进程会话（P33 必须失败两例，按设计在 32 s 后由测试结束）；看门狗只结束它所属的组进程。没有碰别人的进程。

## 前提文件（摘要）

- 前提：
  - 补充 09 r3（0c60691c）
  - 补充 08 r2（49dc3ab5）
  - 停点记录（9676cc55）
  - r4 包（d31d131d）：r5 由它复制而来；它若不同，差异清单就不成立
  - 241 上的 `code_r2`、`code_r4`、`runs/s07_r2_*`、`runs/s08_r4_*`：部署脚本先查它们存在；它们若不同，第 3 条的比较就不成立
- 工具：`tools/build_tar.py`、`fill_template.py`、`decode_fetch.py`、`compare_*`、`smoke_import_r5*.py`、`diag_*`、`ssh_log.py`（#3220–#3237 是本补充的调用）
