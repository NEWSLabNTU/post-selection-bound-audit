# CL781 把关：CL739 补充 09 r3 交付（v1.3 r5，07 阶段时限由独立看门狗进程执行）——独立复核，并审 CL780 的把关与补充 10

级别 2 - 写错的代价是真实读取后 07 阶段挂住、链停在一次性读取之后，或冻结记录带着错的时限依据；恢复途径是这些运行只用合成收益，冻结、走查与证据 r2、GPT 一侧差异确认都还在真实运行之前。
Action: none
写于 2026-11-30 00:52，写补充 09 r3 [C02] 的审查会话（旧主会话交接 [C01] 给本会话）。skills 发布 `T5\cl635_skills_release_active`。对象：交付 [C03]；另一审查会话的把关 [C12] 与补充 10 [C13]。不运行任何东西，只写本目录。

## 1 结论

- 交付接受。四条性质都有 241 原始输出支撑，我的核对与 CL780 把关 [C12] 第 2 节第 1–11 行结论相同。
- F1（时长依据算错）成立，已重算，采纳。
- F2（P28R.hang 墙钟多出约 30 s）不作为冻结前的必做项，不派 241 诊断。理由见第 3 节。
- 补充 10 [C13] 由本目录的 `PROMPT_CL739_r2_SUPPLEMENT_10_r2.md` 取代：只留 F1，并更正我在补充 09 r3 里的一处错。

## 2 核对表

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付文件完整 | 设备上对 `SHA256SUMS_CL739_SUPP09.txt` 跑 `sha256sum -c` | 28 行全部 OK |
| 2 | 包与差异范围 | 我解开 r4 [C05]、r5 [C04] 两个包，逐文件求摘要比较 | r4 45 个、r5 49 个文件；只改 `cl162/run_planted.py`，新增 `s07_watchdog.py`、`standin_sigalrm_sigblock.py` 和两份测试；`driver_planted.py`、`supp07.py` 未变。与 `records/compare_r4_r5_final.out` 一致 |
| 3 | 看门狗结构 | `s07_watchdog.py` 全文、`run_planted.py` diff，逐行读 | 07 在组进程里算；看门狗以 `os.kill(组进程号, SIGKILL)` 结束组进程本身（不是进程组）[C06]；先写不覆盖的超时记录再结束（第 58、60 行）；等管道 EOF 最多 30 s 后以 `os._exit` 退出 |
| 4 | 超时后驱动的判定 | `driver_planted.py` 第 377–398 行 [C07] | `DONE.json` 在就记 complete，不看标准错误、不看退出码；判组是否还活着看 `/proc/<pid>/cmdline` 是否含 `cl162.run_planted`，看门狗的命令行里没有这串。看门狗写到 `stderr.log` 的超时说明不触发内存不足判定 |
| 5 | 第 1 条（组进程按时退出） | `tests_supp09b.log` 第 718–721 行；P33 用 `p.wait` 量组进程本身的退出 [C08] | r5 sigblock 2.14 s、hang 3.05 s（时限 2 s），rc −9；两例必须失败 32 s 内都没有结束。成立，并且是直接量的进程退出 |
| 6 | 第 2 条 | 同一日志 [C08] 的 P28R 各行 | 七种注入阶段都对，05 差异为空，驱动 complete、不停链、一次尝试；hang、sigblock 两例 `watchdog_parent_gone` 为 true（检查条件里有这一项） |
| 7 | 第 3 条 | `cmp05_s09_r5b_*.out`、`cmp07_s09_r5b_*.out` | 两项 `RESULT=SAME`（17 个文件），两项 `differing_paths=0` |
| 8 | 第 4 条与不留进程 | P28R.oom 行；`run_r5b.status` | rc −9、读数文件缺失、驱动 complete；`watchdog_processes_left 0` |
| 9 | 验收计划先于运行 | `acceptance_plan_digest_r9.txt`（23:44:27）、`_r10.txt`（00:17:45）；`run_r5b.status` begin 00:18:22 | r9 早于首次运行；代码与检查修正后的补记 r10 早于 241 第二次运行 |
| 10 | 检查修订只改夹具选取 | 我 diff `test_cl739_supp09_r3.py` 与 `_fix1.py` | 只有两处选取改成“排序后只取目录”加文档串，比较项与期望值未变 |
| 11 | 第 3 节实际时长（F1） | 四份标准错误的 `section 3 start` / `complete` 两行 [C09][C10][C11] 及 241 第一次运行 | 补充 08：324.2→537.8 = 213.6 s；补充 09 第一次：312.8→527.3 = 214.5 s；第二次：387.9→566.1 = 178.2 s。冻结记录 r5 第 6 条的 538、527、566 s 是进程启动以来的累计时间。补充 07 的 198 s 据演练摘要第 25 行是“从 report written 到 readings written”的差，是第 3 节时长（摘要文字，未见原始输出）。3600 s 约为最大实测 214.5 s 的 16.8 倍 |
| 12 | P28R 墙钟的来源（F2） | `run_entry` 用 [C15] `subprocess.run(..., stderr=PIPE)`；`start_watchdog` 不改看门狗的标准错误 | P28R 的墙钟要等所有持有该管道的进程退出，所以包含看门狗在结束组进程之后的存活时间；P33 只等组进程，不受影响 |
| 13 | 冻结记录 r5 引用的行号 | 打印 r5 `run_planted.py` 第 48、452、460、487、509 行 | 都对得上 |

## 3 对 CL780 两项的判断

- **F1，采纳。** 它让冻结记录与 07 读数无关的一条依据写对。错的方向是“时限比写的更宽”，不改行为。处理：冻结记录定稿稿第 6 条由脚本从原始标准错误重算。代码注释 [C17]的处理留到最终部署包：最终包本来就要换入冻结版 07 的字节，届时把这行注释一并改正，并以语法树相等证明 `run_planted.py` 只改了注释。这一条写进最终包的派发，不在本补充。否决的做法：现在为一行注释出 r6 包、重跑一轮。理由：最终包反正要重打，现在重打是白做一次。
- **F2，不采纳为冻结前必做。**
  - 它对研究问题的作用：没有。读数、05 输出与驱动判定都不经过这段时间。
  - 有界性已由代码保证：看门狗等 EOF 最多 `KILL_WAIT_S` = 30 s，然后 `os._exit` [C16][C18]；组进程在时限处已被 SIGKILL（上表 #5，直接量得）。
  - 两例都过了 `watchdog_parent_gone is True` 的检查，说明 EOF 在结束后 30 s 内就到了。
  - 真实链里：驱动只看组进程号，标准错误是文件，看门狗多活至多 30 s，不挡下一步，也不留进程（上表 #8）。
  - 推断，未核：241 上 hang 比 sigblock 多出的时间里，有一部分是看门狗等 EOF 的时间，其余可能是同时在跑的 G 恒等组造成的负载波动（第二次差 41.9 s，超过 30 s）。说不清的只是测试工具测到的墙钟，不是哪条性质的证据。
  - 否决的做法：照补充 10 第 2 节派 241 只读诊断。代价是一轮执行加一轮把关；无论诊断结果如何，冻结与否都不会因此改变。会改变判断的情形只有组进程在时限后没有退出，而这已由 P33 直接量过。
- **CL780 核对表 #13**把“r2 未发出”归给写 r3 的会话，这是对的，这句话是我写的，错在我，见本目录补充 10 r2 开头。

```claims
C01 | sha | T5\cl778_cl739_supp09_and_handoff\HANDOFF_CL778_PLANTED_SIGNAL_LINE.md | af8637bae7c44552cd9801be791b95784c8215ff7bd60803369b5a7f4f7f3acb
C02 | sha | T5\cl779_cl739_supp09_r3\PROMPT_CL739_r2_SUPPLEMENT_09_R5_TIMEOUT_r3.md | 0c60691ce6cd89374b00641c95b2a240e3dbcb5652edf269c1f4c173941813c2
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | e43fe618971124cf9a621f32ea6e346701a54cd62a2b97a330dc11e52906722f
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r5.tar | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r4.tar | d31d131d20f489c49a645d5ba495b28ad5dea98e0d6644ad134882734fee70e3
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\s07_watchdog.py | 60 | contains "os.kill(pid, signal.SIGKILL"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\driver_planted.py | 388 | contains "outcome = 'oom' if"
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\files\logs\tests_supp09b.log | ded631c78da77e9735da0bc7b5bf5e4eab816f876d066ddc88d716ccad12c5f9
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r4\files\logs\s08_r4_G.stderr | 794a763510d34a6afb79474a890f62254beea1fb2312f7a3a6bd488181c117e4
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\files\logs\s09_r5b_G.stderr | 73cc976a77c8a955d1bf45d18f04b43c4795683f3d2d610204f5b5d4862becb5
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5\files\logs\s09_r5_G.stderr | b88329dbaafc5c8a2bb78e691ea1ca1e049a8d55e2a2d07920b73a54cfed61b1
C12 | sha | T5\cl780_cl739_supp09_gate\GATE_CL780_SUPP09_DELIVERY_r2.md | 30e246f8bf7e22bec924aa017bf7b88e9acb4cb806022b9c9293257780d044ce
C13 | sha | T5\cl780_cl739_supp09_gate\PROMPT_CL739_r2_SUPPLEMENT_10.md | 0e26e38e5f7210934b080e74e94abb6b7496c92591ab9f5ca3358834d9462d7a
C15 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\tests\test_cl739_supp08_r2.py | 31 | contains "stderr=subprocess.PIPE"
C16 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\s07_watchdog.py | 64 | contains "gone = ended.wait(KILL_WAIT_S)"
C17 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 48 | contains "538 s (supp 08"
C18 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\s07_watchdog.py | 122 | contains "os._exit(code)"
```
