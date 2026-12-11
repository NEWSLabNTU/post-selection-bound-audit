# CL739 补充 08：241 确认的停点记录（2026-11-29 23:2x）

补充 `DELIVERY_SUPP08_CL739.md`（0cf2655c…），不改它。

## 发了什么

- #3144 只读检查：r4 路径一样都不存在。
- #3145 部署：原样发 `remote/s_supp08_deploy_01.sh`（0da45705…），241 上 `code_r4.tar` = d31d131d…，各工具 SHA 相符，可用 4.3 TB。
- 之后只发只读脚本：`remote/s_status_r4.sh`、`s_status_r4_tests.sh`、`s_status_r4_tree.sh`、`s_sigmask_r4.sh`、`s_fetch_r4.sh`（#3147–#3206）。取回在 `fetch_r4/files/`，49 个文件，与服务器端 sha256 全部相符。

## 第 3 节确认的结果

| 项 | 结果 |
|---|---|
| 恒等组 s08_r4_P、s08_r4_G（syn_noise，真实对象 ID） | rc 0；07 阶段 132 s / 538 s，状态 complete |
| 05 输出与 r2 比（`logs/cmp05_*.out`） | 两项策略都 `RESULT=SAME`：17 个文件逐字节相同（含 `DONE.json`），r4 只多 `supp07_readings.json`，MANIFEST 去掉该项后与 r2 相等 |
| 07 读数与 r3 比（`logs/cmp07_*.out`） | 不同之处只在：`addendum07_sha256`（值改为解锁绑定）、新增 `binding`，以及每个层级 `units` 下的 `recordings_dropped`、`window_pairs_dropped`（分母改为全体）和新增的 `recordings_total`、`vehicle_days_total`、`denominators`。其他读数逐值相同 |
| 驱动下 SIGKILL（`logs/kill_r4.out`） | 07 阶段开始后杀进程，rc −9；驱动记 complete、一次尝试、没有停链；`DONE.json`、`MANIFEST.json` 在，读数文件缺失 |

## 停下的原因：07 时限在 241 的启动方式下不生效（代码缺陷，不是检查写错）

- 测试套件卡在 P28 的 `hang` 注入：子进程 857328（`cl162.run_planted`，我自己的）从 21:32 起一直在 `time.sleep` 循环里，CPU 为 0，过了 1 h 44 min 都没有到 2 s 的时限。
- 原因（#3204 只读看 `/proc/<pid>/status`）：run_r4.sh、unittest 和子进程的 `SigIgn` 都含 0x2，也就是 SIGINT 被忽略。`nohup` 加上后台 `sh` 启动的进程都继承这个状态。Python 启动时看到 SIGINT 已被忽略，就不装自己的处理器，于是 r4 用来实现时限的 `_thread.interrupt_main` 什么也不做。
- 本机测试之所以通过：Windows 前台进程的 SIGINT 不是忽略状态。
- 后果：真实链和演练链都是用同一种方式（`nohup setsid … &`）起驱动的，所以 07 阶段如果挂住，时限永远不会触发，组进程不会退出，驱动会一直等着，链就停住了。这违反补充 08 第 1 条里“超时不得使链停住”的要求。被杀、内存不足、抛异常、写失败都不受影响，241 上已分别确认。
- 改法建议（未做，等裁定）：在 `section3_phase` 里不再依赖 SIGINT，改用 `signal.setitimer(ITIMER_REAL)` 加自己的 SIGALRM 处理器，抛出专门的超时异常并在退出时恢复原处理器；或者在阶段开始时显式 `signal.signal(SIGINT, signal.default_int_handler)`。前者不依赖继承状态。测试要在 Linux 下、以 SIGINT 被忽略的方式起子进程来跑 `hang` 注入（241 上做）。这样会出 r5，按“代码改了就是新树”的做法办。

## P28 在 241 上的其他结果

- 载入、计算、写出、写到一半四种在 241 上都记对了阶段（`load`、`compute`、`write`、`write`）。241 比本机快，2 s 内就到了写出这一步。驱动都记 complete、不停链、一次尝试。
- 四种都只因为检查里丢了“读数文件不算 05 输出”的过滤而记 FAIL，也就是之前报过的检查写法 (a)。
- `hang` 卡住，见上节；`oom` 和其后的 P29–P32、P20–P26、P03 在 241 上都还没跑到。

## 现在 241 上的状态

- run_r4.sh（818866）在 `wait`，unittest（818868）在等子进程 857328。三个都是本任务的进程，没有占 GPU，CPU 为 0。
- `logs/run_r4.status` 没有 `tests_rc`，也没有 `end`。
- 我没有动它们：ssh 包装器拒绝 kill，而且结束进程要你同意。
