# CL787 把关：CL739 补充 12 交付（最终部署包第二版 final2，第二次构建）

级别 2 - 写错的代价是签字冻结的记录引错代码行、漏掉解锁要求，或冻结一个看门狗仍会停链的包；恢复途径是签字之前，本轮只用合成收益。
Action: none
写于 2026-11-30 02:36，审查方。skills 发布 `T5\cl635_skills_release_active`。对象：交付 [C01]；补充 12 [C02]。不运行任何东西，只写本目录。

## 1 结论

- 代码与 241 验收：接受。final2 包 [C03] 对最终包 [C04] 只改看门狗与 05 两份文件的发布方式，两条性质都有 241 原始输出支撑，正常情形逐字节、逐值不变。
- 冻结记录 r2 [C05]：不接受，两处要改，交补充 13；改的只是记录文字，不动包。

## 2 核对表

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 包与差异范围 | 我解开 final2 包与最终包逐文件求摘要 | 都是 49 个文件；不同的只有 `cl162/run_planted.py`、`cl162/s07_watchdog.py` |
| 2 | 看门狗的新次序 | 我读 diff | 到时限：后台线程写记录，主线程至多等余量的一半（15 s）[C06]，然后发 SIGKILL；写记录报错或阻塞都不挡发信号；之后至多等 30 s 看管道关闭，确认自己的记录已发布时才改 `watchdog_parent_gone` |
| 3 | 05 两份文件的发布 | 我读 diff | 新增 `atomic_output`：以独占方式写同目录的临时文件，写完再 `os.replace` [C07]；清单仍在完成记录之后遍历，所以列入完成记录的字节照旧 |
| 4 | 第 1 条性质（写记录失败或阻塞仍按时结束） | `faults.log` [C08] | final2：写记录报错时 2.04 s、阻塞 65 s 时 16.98 s 结束，rc −9；最终包两种情形 32 s 内都不结束（必须失败照旧失败）。注入方式是替换看门狗模块里的 `write_new`，包源码不改 |
| 5 | 第 2 条性质（不留半截文件） | 同上 | 在完成记录、清单各写出一个字节后杀进程：final2 两种情形都没有可见的目标文件，驱动分别判工程失败、完成；最终包两种情形都留下 `{`，半截完成记录使驱动解析报错 |
| 6 | 原有 30 项 | `tests_supp11.log` [C09] | 30 项 ok，没有失败的检查；P33 两例 2.24 s、3.26 s 结束且有超时记录；日志里的代码目录全是 `s12_final2b/code` |
| 7 | 第 3 条性质（正常情形不变） | `launch.log` [C10] | 两项策略各 18 个 05 文件对 r2 逐字节相同（含完成记录与清单，这次清单按原始字节比）；读数对 `s11_final_*` 逐值相同 |
| 8 | 验收计划先于运行 | `acceptance_plan_digest_s12.txt` 首行时刻；`run_final.status` 的 begin 行 [C11] | 摘要时刻早于开始时刻，成立 |
| 9 | 第一次构建的失败 | 交付第 11–13 段 | P33 在 1 s 发布窗口内看不到超时记录，检查未改，改的是代码（把窗口放到 15 s），属执行方在约束内自行处理；首次的包与日志保留 |
| 10 | 运行后有无残留看门狗 | `run_final.status` [C11] | 这次没有 `watchdog_processes_left` 一行，补充 11 那次有。按代码，看门狗在管道关闭或 30 s 后 `os._exit`，阻塞的写记录线程随进程结束；但这次没有观测。交补充 13 做一次只读核对 |
| 11 | 冻结记录 r2 的行号 | 我在 final2 里定位：`DONE.json` 发布从第 433 行移到 443 行，第 3 节调用从 452 到 462，`start_watchdog` 从 509 到 519，`os._exit` 从 122 到 129，时限常量从 48 到 49 [C14] | 记录 r2 正文仍引旧行号 [C12]。最终包时“行号仍然成立”靠的是行数不变；final2 新增 10 行，这句前提已不在，行号却没重生成。不接受 |
| 12 | 冻结记录 r2 的取代说明 | diff [C13] | 删掉了 v1_3 版的整段取代说明，而不是像以前各版那样保留在下面；其中“真实运行时解锁的 `addendum07_sha256` 要等于 cc02811c…”“旧版里‘仍是测试值’一类句子由本条取代”“07 再改时只换副本并重跑”三句随之消失。不接受 |

## 3 审查方的错

- 补充 12 没有要求冻结记录里的 `file:line` 引用按新字节重生成。补充 11 能不提，是因为它要求行数不变；补充 12 允许改代码，就该把这条写进性质。属“写依赖既有文本的规则之前没把那段文本走一遍”，TALLY +1。

## 4 处置

- 补充 13（只改记录文字，加一次 241 只读核对）：冻结记录 r3 由 r2 改出；全部 `run_planted.py:NN`、`s07_watchdog.py:NN` 与 `:NN` 形式的引用，用 `tools/locate_lines.py` 一类脚本按 final2 字节重新生成并核对；恢复第 12 行所列三句的内容并写成现状；v1_3 版的取代说明整段保留在下面；“补充 09”一节的证据加上 final2 在 241 上的数。
- 否决的另一做法：把这两处留给附页说明。签字的是冻结记录本身，解锁绑定的也是它的摘要；引错行号、少了解锁要求的记录不该被签。

```claims
C01 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP12_CL739.md | 8ad598ca7e8fd2f0f1b203ded1ce88c7dd6349a2d1ddad2629ff06098dd91ecd
C02 | sha | T5\cl786_cl739_gate_cl785_review\PROMPT_CL739_r2_SUPPLEMENT_12_FINAL2.md | bfbf490f18c78158aa44e635e7be6bd69292dfcf6c9d73130195827ec87077eb
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r2.md | 0e4c5fd107a50551ffb35d8039b69755209e52b07398fea9c35b78dd5b8ff832
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 65 | contains "published.wait(KILL_WAIT_S / 2)"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 285 | contains "os.replace(tmp, path)"
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\launch.log | 120ff88d6aa6ea6aa6b2e75af70d327f1881d5d4e191487e92bcd870d7936c67
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\run_final.status | e7ff4b9eefcb3d83caa3ced0c73775f2926cc70a7de2720b94066884c7dfbfa3
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r2.md | 127 | contains "`:452` 调用"
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\records\FREEZE_RECORD_v1_3_r2.diff | 580e00da54afd6374e7156c6ea175565b7dd1d9a607f14a35e038c67d0c8946a
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 462 | contains "section3_phase(a, dev, derived"
```
