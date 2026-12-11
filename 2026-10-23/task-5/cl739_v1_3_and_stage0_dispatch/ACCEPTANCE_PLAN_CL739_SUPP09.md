# ACCEPTANCE_PLAN_CL739 补充 09（CL739 r2 补充 09 r2，a27d276b…）

运行前写定，摘要记于 `records/acceptance_plan_digest_r8.txt`。依据：补充 09 r2 第 1、2 节；补充 08 r2 第 1 条；停点记录 `STOP_SUPP08_241_CL739.md`（9676cc55…）。

## 代码

- 新树 `v1_3_r5/code/`，由 r4 复制。
- 改 `cl162/run_planted.py`：
  - `section3_phase` 去掉线程定时器加 `_thread.interrupt_main` 的做法。
  - 阶段开始时起一个独立看门狗进程 `cl162/s07_watchdog.py`（新文件），通过管道给它失败记录模板。阶段自己结束（完成或记下的失败）时写 `done` 让它退出。
  - 到时限时，看门狗结束组进程（posix 上 SIGKILL，Windows 上 TerminateProcess），等管道关闭（最多 30 s，即固定余量），再在最终文件不存在时以临时名加原子改名写 `failed_stage = timeout` 的记录。
  - 新增注入 `chang`：对 `'a'*64+'b'` 做灾难性回溯的正则匹配，是持有 GIL 的一次 C 调用。
  - 时限依据的注释补上 538 s 的实测。
- 新增 `tests/test_cl739_supp09.py`（P28R、P33、P34）和 `tests/standin_r4_timer_chang.py`（P33 用的替身，不属于流水线）。
- 驱动 `driver_planted.py`、读数模块 `supp07.py` 和读数比较脚本都不改。

## 运行

- 本机：`python -B -m unittest -v tests.test_cl739_supp09 tests.test_cl739_supp08_r2.P27Order tests.test_cl739_supp08_r2.P29KillUnderDriver tests.test_cl739_supp08_r2.P30Denominators tests.test_cl739_supp08_r2.P31Addendum07 tests.test_cl739_supp08_r2.P32ZeroScale tests.test_cl739_supp07 tests.test_cl739_r2.P03FamilyOne`。环境变量 `CL739_V13R2_CODE` 指 r2 树，`CL739_V13R4_CODE` 指 r4 树。旧 `P28Injections` 不再运行（修订记录 `records/CHECK_SCRIPT_REVISION_03.md`）。P33 只在 posix 上运行，本机跳过并记下。
- 241：同一组测试，在新子目录 `code_r5` 下，由 `nohup setsid … &` 起的脚本运行，也就是真实链的启动方式，SIGINT 被忽略。另跑两项策略在 `syn_noise` 上的恒等组 `s09_r5_P`、`s09_r5_G`（预算 20,60,200，真实对象 ID），与 r2 的 `s07_r2_*` 比 05 输出，与 r4 的 `s08_r4_*` 比读数。临时目录用新的 `tmp_r5`。

## 检查脚本（运行前的 SHA-256）

- `v1_3_r5/code/tests/test_cl739_supp09.py`：见摘要文件。
- `tests/standin_r4_timer_chang.py`、`tests/test_cl739_supp08_r2.py`（f1f0e39a…，未改）、`tests/test_cl739_supp07.py`（7e6c5fc1…）、`tests/test_cl739_r2.py`（d0b265de…）。
- `tools/compare_r2_r3_outputs.py`（0c8e6432…）、`tools/compare_readings_r3_r4.py`（1b5c54cb…），241 上用来比较 r2 与 r5、r4 与 r5。

## 性质

| # | 性质 | 测试 | 期望与来源 | 必须通过 | 必须失败 |
|---|---|---|---|---|---|
| 1 | 07 阶段无论在做什么，都在时限加固定余量之内结束，组进程退出：Python 循环 / sleep、持有 GIL 的 C 调用，并且是在 SIGINT 被忽略的真实链启动方式下 | `P33LaunchMode`（241）；`P28R` 的 hang、chang（本机与 241） | 从 `section 3 start` 起不超过 2 + 30 s 进程退出；起来的进程 SIGINT 被忽略（读 `/proc/<pid>/status`）；读数 failed/timeout；`DONE.json` 在（补充 09 第 1 节第 1 条） | r5 的 `chang`、`hang`，时限 2 s | 同样启动方式、同样判据下：r4 树的 `hang`（即 241 上卡住的那种）；以及 r4 的线程定时器做法包着同一个 C 调用的替身。两者都必须**不**在 32 s 内结束（之后由测试结束它自己起的进程会话） |
| 2 | 超时与其他失败一样记录；05 输出与正常运行逐字节相同；驱动记完成、一次尝试、不停链 | `P28RInjections` | 载入、计算、写出、写到一半：rc 0，阶段分别为 load / compute / write / write。hang、chang：rc 非 0（被看门狗结束），阶段 timeout，`elapsed_s` ≤ 32，`watchdog_parent_gone` 为真。oom：rc 非 0，读数文件缺失。七种的 05 差异都为空（只许 `CONFIG.json` 的 `test_inject` 与对应清单项不同，读数文件不算 05 输出），驱动 `finish` 判 complete、不停链、一次尝试（补充 09 第 1 节第 2 条；修订记录 03） | 七种注入 | 删掉 `DONE.json` 后同样的 oom 标准错误：驱动停链；`DONE.json` 末尾加一个空格：比较报出 `['DONE.json']` |
| 3 | 正常情形不变：05 输出与 r2 逐字节相同（含 `DONE.json`），07 读数与 r4 逐值相同 | `P27Order`（与 r2）、`P34NormalCaseVsR4`（与 r4，逐字节，夹具）；241：`compare_r2_r3_outputs.py` s07_r2 对 s09_r5、`compare_readings_r3_r4.py` s08_r4 对 s09_r5 | P27 同补充 08；P34 两项策略中 r4 的每个文件（含读数）在 r5 里逐字节相同，r5 没有多出的文件；241：两项策略 `RESULT=SAME`，`differing_paths=0`（补充 09 第 1 节第 3 条） | 两项策略 | P27 的次序必须失败照旧；P34 把 r5 读数改一个值，比较报出读数文件 |
| 4 | 被杀在 07 阶段中途：驱动记完成（补充 08 r2 原有性质，r5 下仍成立，看门狗随之退出不留进程） | `P29KillUnderDriver`（未改） | 同补充 08 | 一次 | — |
| — | P30–P32、P20–P26（`tests.test_cl739_supp07`）、P03 | 未改的原测试 | 照原期望 | — | — |

## 未列的性质（最多三行）

- 正常完成的组不留看门狗进程。防止的损失：真实链 26 组每组留一个进程。在 241 的运行结束后，用只读的 `ps` 查 `s07_watchdog.py` 进程数，期望为 0。

## 停下的情形

- 照补充 09 第 3 节。
- 同一条检查第二次不过：存原始输出，停下，不改检查。
