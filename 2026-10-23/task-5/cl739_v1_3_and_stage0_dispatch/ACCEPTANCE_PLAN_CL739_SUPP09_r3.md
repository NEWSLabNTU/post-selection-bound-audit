# ACCEPTANCE_PLAN_CL739 补充 09 r3（CL739 r2 补充 09 r3，0c60691c…）

取代 `ACCEPTANCE_PLAN_CL739_SUPP09.md`（583613ff…，按补充 09 r2 写；原因见 `records/CHECK_SCRIPT_REVISION_04.md`）。运行前写定，摘要记于 `records/acceptance_plan_digest_r9.txt`。依据：补充 09 r3 第 1、2 节；补充 08 r2 第 1 条；停点记录 `STOP_SUPP08_241_CL739.md`（9676cc55…）。

## 代码

- 新树 `v1_3_r5/code/`，由 r4 复制。
- 改 `cl162/run_planted.py`：
  - `section3_phase` 去掉线程定时器加 `_thread.interrupt_main` 的做法。
  - 阶段开始时起一个独立看门狗进程 `cl162/s07_watchdog.py`（新文件），通过管道交给它失败记录模板。阶段自己结束时（完成或记下的失败）写 `done`，让它退出。
  - 到时限时，看门狗结束组进程（posix 上 SIGKILL，不能被捕获或屏蔽；Windows 上 TerminateProcess），等管道关闭（最多 30 s，这就是固定余量）。最终文件不存在时，它以临时名加原子改名写 `failed_stage = timeout` 的记录。
  - 新增注入 `sigblock`（屏蔽 SIGALRM、SIGINT、SIGTERM 后忙循环）。时限注释补上 538 s 的实测。
- 07 计算仍在组进程里跑，所以读数与 r4 逐值相同；它的标准错误（包括内存不足的文字）照旧写进组的 `stderr.log`，看门狗继承同一个标准错误。这是第 4 条要写明的“标准错误怎样到达驱动”。
- 新增 `tests/test_cl739_supp09_r3.py`（P28R、P33、P34）和 `tests/standin_sigalrm_sigblock.py`（P33 的替身，不属于流水线）。
- 驱动 `driver_planted.py`、读数模块 `supp07.py`、读数比较脚本都不改。

## 运行

- 本机：`python -B -m unittest -v tests.test_cl739_supp09_r3 tests.test_cl739_supp08_r2.P27Order tests.test_cl739_supp08_r2.P29KillUnderDriver tests.test_cl739_supp08_r2.P30Denominators tests.test_cl739_supp08_r2.P31Addendum07 tests.test_cl739_supp08_r2.P32ZeroScale tests.test_cl739_supp07 tests.test_cl739_r2.P03FamilyOne`。
  - 环境变量 `CL739_V13R2_CODE` 指 r2 树，`CL739_V13R4_CODE` 指 r4 树。
  - 旧 `P28Injections` 不再运行。
  - P33 只在 posix 上跑，本机跳过并记下。
- 241：
  - 第 1 步只读：记 `PY=` 解释器的版本，以及 857328、818866、818868 是否还在（还在也不碰）。
  - 同一组测试，在新子目录 `code_r5` 下，由 `nohup setsid … &` 起的脚本运行（真实链的启动方式，SIGINT 被忽略），临时目录用 `tmp_r5`。
  - 两项策略在 `syn_noise` 上的恒等组 `s09_r5_P`、`s09_r5_G`（预算 20,60,200，真实对象 ID）：05 输出与 r2 的 `s07_r2_*` 比，读数与 r4 的 `s08_r4_*` 比。

## 检查脚本

运行前的 SHA-256 见摘要文件：

- `tests/test_cl739_supp09_r3.py`、`tests/standin_sigalrm_sigblock.py`
- `tests/test_cl739_supp08_r2.py`（f1f0e39a…，未改）、`tests/test_cl739_supp07.py`、`tests/test_cl739_r2.py`
- `tools/compare_r2_r3_outputs.py`（0c8e6432…）、`tools/compare_readings_r3_r4.py`（1b5c54cb…）

## 性质

| # | 性质 | 测试 | 期望与来源 | 必须通过 | 必须失败 |
|---|---|---|---|---|---|
| 1 | 07 阶段无论在做什么，都在时限加固定余量之内结束，组进程退出。覆盖 Python 循环或 sleep，以及处理器永远不执行的挂起；条件是 SIGINT 被忽略的真实链启动方式 | `P33LaunchMode`（241）；`P28R` 的 hang、sigblock（本机与 241） | 从 `section 3 start` 起，2 + 30 s 之内进程退出；起来的进程 SIGINT 被忽略（读 `/proc/<pid>/status`）；读数 failed/timeout；`DONE.json` 在（补充 09 r3 第 1 条） | r5 的 `sigblock`、`hang`，时限 2 s | 同样启动方式、同样判据下，两者都必须**不**在 32 s 内结束（之后由测试结束它自己起的进程会话）：r4 树的 `hang`（241 上卡住的那种）；主进程 `setitimer` + SIGALRM 处理器包着同一段屏蔽信号的忙循环（r3 点名的实现类别） |
| 2 | 超时与其他失败一样记录；05 输出与正常运行逐字节相同；驱动记完成、一次尝试、不停链 | `P28RInjections` | 载入、计算、写出、写到一半：rc 0，阶段 load / compute / write / write。hang、sigblock：rc 非 0（被看门狗结束），阶段 timeout，`elapsed_s` ≤ 32，`watchdog_parent_gone` 为真。七种的 05 差异都为空：只许 `CONFIG.json` 的 `test_inject` 与对应清单项不同，读数文件不算 05 输出。驱动 `finish` 判 complete、不停链、一次尝试（补充 09 r3 第 1 节第 2 条；修订记录 03） | 七种注入 | 删掉 `DONE.json` 后同样的 oom 标准错误：驱动停链；`DONE.json` 末尾加一个空格：比较报出 `['DONE.json']` |
| 3 | 正常情形不变：05 输出与 r2 逐字节相同（含 `DONE.json`），07 读数与 r4 逐值相同 | `P27Order`（对 r2）；`P34NormalCaseVsR4`（对 r4，逐字节，夹具）；241 上 `compare_r2_r3_outputs.py`（s07_r2 对 s09_r5）、`compare_readings_r3_r4.py`（s08_r4 对 s09_r5） | P27 同补充 08；P34：两项策略中 r4 的每个文件（含读数）在 r5 里逐字节相同，r5 没有多出的文件；241：两项策略 `RESULT=SAME`、`differing_paths=0`（补充 09 r3 第 1 节第 3 条） | 两项策略 | P27 的次序必须失败照旧；P34 把 r5 读数改一个值，比较报出读数文件 |
| 4 | 07 阶段内存不足：驱动不停链、不重跑恒等组，05 判据不变；标准错误经组的 `stderr.log` 到达驱动 | `P28R` 的 oom；`P29KillUnderDriver`（未改，驱动下 SIGKILL） | oom：rc 非 0，读数文件缺失，05 差异为空，驱动 complete、不停链、一次尝试；P29 同补充 08（补充 09 r3 第 1 节第 4 条；补充 08 r2 第 1 条） | 一次 | 没有 `DONE.json` 时，同样的 oom 标准错误使驱动停链（P28R 内） |
| — | P30–P32、P20–P26（`tests.test_cl739_supp07`）、P03 | 未改的原测试 | 照原期望 | — | — |

## 未列的性质（最多三行）

- 正常完成的组不留看门狗进程。防止的损失：真实链 26 组每组留下一个进程。241 运行结束后，`run_r5.sh` 用只读的 `ps` 数 `s07_watchdog.py` 进程，期望为 0。

## 停下的情形

- 照补充 09 r3 第 3 节。
- 同一条检查第二次不过：存原始输出，停下，不改检查。
