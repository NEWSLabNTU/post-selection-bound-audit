# CL786 把关：Codex CL785 签字前终审（REVISE）

级别 3 - 写错的代价是签字冻结一个在真实运行里可能停住或让驱动崩溃的包，或为不影响任何东西的意见多开一轮；恢复途径是签字之前，本记录只定处置，不运行任何东西。
Action: none
写于 2026-11-30 02:00，审查方。skills 发布 `T5\cl635_skills_release_active`。对象：审阅 [C01]；最终包代码 [C02][C03][C04]；走查与证据 r3 [C05][C06]；冻结记录 [C07]。送审前的封存判断 [C08]（审阅已回，路径现在公开）。

## 0 本轮服务的论文句子

这一轮不碰任何读数或论文句子。它只关乎植入信号对照这次一次性真实运行能否不停、不崩地跑完，从而让 05 与 07 已登记的读数都拿得到。

## 1 逐条（事实核对、必要性、方向、归属、处置、否决的另一做法）

### A 看门狗：先写超时记录、再 SIGKILL

- 事实（已核）：到时限时 `write_new` 先打开、写入、`fsync` 临时记录 [C02]，然后才 `os.kill` [C09]。写记录抛出 OSError（配额或磁盘满）时，异常落到入口的 `except BaseException`，看门狗打印后 `os._exit(1)` [C10]，没有发信号；组进程若正挂在计算里，驱动按 `/proc/<pid>/cmdline` 判它还活着，一直等 [C11]。`fsync` 阻塞时，信号同样被推迟。
- 对研究问题的作用：不改任何读数。触发时 `DONE.json` 已在，05 输出不受影响；人工结束组进程后驱动记完成。损失是链停住、要人工介入，不是数据或访问。
- 必要性：补充 09 r3 第 1 条性质写的是“07 阶段无论在做什么，都在时限加余量之内结束”。这条路径违反它。P33 只覆盖了输出目录可写时的挂起，Codex 说得对。
- 方向：不削弱任何结论。
- 归属：工程，执行方在科学约束之内改。
- 处置：采纳，改成性质交补充 12：结束组进程不取决于写超时记录成败或快慢；记录写不成时读数文件缺失，这是 07 第 3 节第 9 项已登记的“缺失”。
- 无法用代码消除的部分照实写进冻结记录：组进程卡在不可中断的 I/O（例如输出目录所在文件系统停顿）时，SIGKILL 要等那次 I/O 返回才生效，任何顺序都救不了。
- 否决的另一做法：只在冻结记录里写明“记录写入失败时不受保护”，运行派发里加人工规则。负责人 11-29 10:14 对同一类情形说过“刚刚就是在‘概率低’上判轻过一次。从结构上消掉它的代价很小”，当时审查方也否决了“写明不受保护”的退路 [C12]。这里结构上的改动只在看门狗与写记录的次序，代价是一轮执行与一次小范围差异确认。

### B 05 完成记录与清单的写入窗口

- 事实（已核）：`DONE.json` 直接打开写入，不是原子发布 [C13]；清单在其后遍历输出目录（清单里含 `DONE.json` 本身）再直接写出 [C14]。写 `DONE.json` 时被杀或配额耗尽，会留下空的或半截的文件；驱动 `read_json` 不处理解析失败 [C15]，`finish` 抛异常，驱动进程退出，链停住，重启后同样崩。`DONE.json` 写完、清单没写完时被杀，组记完成而清单残缺。
- 对研究问题的作用：前一种让链停住且要人工清理；后一种让一个组的输出缺完整性清单，读数时少一道核对。都不改读数本身。
- 必要性：窗口很窄（一个约 80 字节的文件），但触发条件具体：真实读取之后，被杀或配额。补充 08 r2 没有覆盖 05 自身的发布窗口。
- 方向：不削弱结论。
- 处置：采纳，交补充 12：两份文件都原子发布，从不留下半截；字节与 r2 相同。清单要列出 `DONE.json`，所以“有完成记录就一定有完整清单”这一点不强求改次序；剩下的“完成记录在、清单缺”窗口由文件本身可判（没有清单），在走查里写明，读数时据此标出。
- 否决的另一做法：改驱动，让它对不合法的完成记录记为工程失败。驱动自 r3 起未改、已走查多轮；改发布方式就能让不合法的文件不出现，不必动驱动。

### C 记录与走查的措辞

- 冻结记录相应段落与走查 7‴ 行：按 A 改后的实际行为重写，并写明不可中断 I/O 的限度。采纳，放进新包的冻结记录修订与走查 r4。
- 走查 7⁗ 行写“有 `DONE.json` 即记完成”，不准确：`rc` 非 0 时记 `fit_incomplete` [C16]，也不重跑。这是审查方的措辞错，采纳。
- 证据清单第 9 项一行默认超时记录总在：A 改后可能缺失，补上“组进程已结束”的证据来源（驱动的组状态与标准错误）。采纳。

### D 确认的部分

- 07 第 3 节第 1–8 项、真实解锁对包内 07 的核对与摘要传递、第 9 项保住 05 输出、设计页 r12 四支与 05 的优先次序、冻结候选对 v0.17 正文不变、附页的两件事：Codex 都确认，与审查方此前的核对一致，无需处置。

## 2 与封存判断的对照（四栏）

| 问题 | 封存判断 | 审阅 | 现在的判断与理由 |
|---|---|---|---|
| 总判 | CONFIRMED 0.55 | REVISE | REVISE 成立，问题落在我认为最可能出事的问题 2 |
| 2 恒等路径 | 0.15；最弱一步是 `write_new` 依赖 `os.link` | 就在 `write_new` 这一步，但是写失败或阻塞挡住了发信号，不是 `os.link` | 我找对了函数、找错了机制：我只想到链接是否可用，没想到写记录与发信号的先后 |
| 5 走查 | 0.30 | 7‴、7⁗ 两行措辞 | 成立 |
| 4 冻结记录 | 0.20 | 只要求限定措辞 | 成立 |
| 1、3、6 | 0.10、0.15、0.05 | 无问题 | 一致 |

- 审查方的错：r5 把门时（把关记录 CL781）我读了看门狗全文，判它“先写记录再结束”合理，没问写记录失败或阻塞时信号还发不发。这属于“同意执行方的机制而没问它受什么约束”（gatekeeping 第 2 节所列 11-23 模式第 3 条），TALLY +1。

```claims
C01 | sha | T5\cl785_cl739_final_review_gpt\REVIEW_CL785_CODEX.md | 11c44353e58f60fccb412be5aa249337446ad35ba2f2e698f8f2d70f1bb4368a
C02 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 58 | contains "ours = write_new(final, rec)"
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 711fa0692968941fbef7a452f10c510bb421abe4a8e399610f884de67c5abf63
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\driver_planted.py | 2b9c5cebbe0b6d390b1450be5fbe3420f42a34abf39e066aca7bd99935c5066b
C05 | sha | T5\cl784_cl739_prelaunch_r2\WALK_ADDENDUM07_DELTA_20261130_r3.md | 05a6b70a75ec797b1ebb18cddcd4fac403b715b1eb2e48e3ca3057ee723f4c98
C06 | sha | T5\cl784_cl739_prelaunch_r2\EVIDENCE_ADDENDUM07_DELTA_20261130_r3.md | 322b8fe5540e48372f5dd57c87f155ebb6ff27ed9887b990addb008674b552fa
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C08 | sha | T5\cl785s_cl739_final_review_judgement\SEALED_JUDGEMENT_CL785_FINAL_REVIEW_r2.md | 128a7b4f19ab8bf7058a954ac6180676c896c7382583c8b0c08d85ed5a32a8ae
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 60 | contains "os.kill(pid, signal.SIGKILL"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 115 | contains "except BaseException:"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\driver_planted.py | 369 | contains "return b'cl162.run_planted' in f.read()"
C12 | sha | T5\cl768_gate_cl764_review\RULINGS_2026-11-29_1014_supp08_order.md | e64184cf5b5bb475e648eee3e42b5e092fe40837c6d32d890ca0658782dad8ff
C13 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 433 | contains "with open(os.path.join(a.out, 'DONE.json'), 'w', encoding='utf-8') as f:"
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 441 | contains "with open(os.path.join(a.out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:"
C15 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\driver_planted.py | 384 | contains "d = read_json(done)"
C16 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\driver_planted.py | 385 | contains "outcome = 'complete' if d['rc'] == 0 else 'fit_incomplete'"
```
