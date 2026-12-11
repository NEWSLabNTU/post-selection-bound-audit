# EVIDENCE_ADDENDUM07_DELTA_20261130_r8：补充说明 07 与 final2 各条“核对 / 记录”所需的证据（r4）

级别 3 - 写错的代价是冻结之后某条要核的事拿不到证据；恢复途径是冻结前补齐，本表不批准任何运行。
Action: none
写于 2026-11-30 10:45，审查方。skills 发布 `T5\cl635_skills_release_active`。取代 r7 [C32]：监视计时改用 `/proc/uptime`（附页 r6）。r7 取代 r6 [C31]：监视一行的计时与触发按附页 r5b 改。r6 取代 r5 [C30]：r5 的监视一行写监视结束组进程，改为只读发现与负责人手动结束（附页 r4b 第 4 节）。r5 取代 r4b [C28]：r4b 缺看门狗自身失效时由运行监视结束组进程的证据一行（审查方把关 CL792 [C29]）。r4b 取代 r3 [C19]：r3 绑定最终部署包、冻结记录 v1_3 与附页 r1，行号指最终包，第 3 节第 9 项一行没有写超时记录可能写不成。也取代本表的 r4 [C26]：r4 漏了把关记录 CL786 已采纳的一条（记录缺失时补“组进程已结束”的证据来源）[C27]。本表绑定 07 冻结候选 [C04]、final2 [C05]、冻结记录 r3 [C07] 与附页 r6 [C21]。底表是 05 的证据清单 [C02] 与 06 的增量 [C03]。行号指 final2 的代码树。

| 需要它的条文 | 证据 | 写出者 | 只在何时存在 | 由谁、何时比对 | 状态 |
|---|---|---|---|---|---|
| 07 第 3 节第 1–8 项的定义 | 已知答案的合成例子 P24 (a)–(e)、第 6、7 项一例 | 测试，241 上 final2 重跑 [C06] | 一直在 | 审查方已核；GPT 一侧差异确认 | 已有 |
| 07 第 3 节第 3 项独立随机流 | 种子表新流 `[739, 11, m, w]`；P23 | 冻结记录 r3 [C07] | 一直在 | 冻结记录 | 已有 |
| 07 第 3 节第 7 项分界值 | 读数文件里任意两窗版的等尺度值，与无标签覆盖文件比较：槽位、候选两级差在 1e-12 以内，动作对一级差约 1.9e-12（都小于 2e-12）[C08] | 运行自身 | 运行后一直在 | 读数时 | 演练已核 |
| 07 第 3 节第 9 项“未算出”的处置与次序 | 读数文件的 `status`、`failed_stage`；超时时另有 `elapsed_s`、`timeout_s`、`watchdog_parent_gone`、`written_by`；超时记录写不成时读数文件缺失，同样按“未算出”处置，此时“组进程已结束”的证据是驱动的组状态 `STATUS.json`（这次尝试的结束时间、rc、判定，驱动在进程退出后写 [C24]）与组目录的 `stderr.log` [C25]；组进程仍活着时驱动不写结束、继续轮询，两种情形由组状态区分；05 的 `DONE.json` 先于第 3 节发布 | 运行自身（`DONE.json` 发布 [C14]，第 3 节调用 [C15]；看门狗写记录 [C09]） | 运行后一直在 | 读数时 | P27、P28R、P29、P33 与写记录报错、阻塞两种注入（241，final2 [C06][C22]） |
| 05 输出的逐文件清单 | `MANIFEST.json` | 运行自身（发布 [C23]） | 运行后一直在；发布中被杀时缺失 | 读数时；比较工具载入它 | 正常运行产生；缺失时由读数脚本重算逐文件摘要并标“重建”，写入运行派发 |
| 看门狗自身失效时组进程如何结束（附页 r6 第 4 节） | 监视日志：组进程号、第一次看到 `section 3 start` 时的 `/proc/uptime` 读数 S、报告时的读数、看门狗是否在、原始输出所在 SSH 记录；看门狗不在时第 3 节若打出 complete，两个标记的秒数之差；负责人手动结束的时间与进程号；驱动的组状态与组目录 `stderr.log` 同第 9 项 | 执行方的只读监视；负责人 | 运行时写，之后一直在 | 审查方把关真实运行交付时 | 运行派发写明；未发生时日志写“无” |
| 07 第 5 节第 6 项“阶段 3 结束前不读” | 源码不引用（P22）；执行方工具记录里首次打开或取回读数文件的时间晚于阶段 3 结束 | 执行方 | 工具记录一直在 | 审查方把关真实运行交付时 | 真实运行时产生；运行派发写明 |
| 07 第 5 节第 7 项的四支 | 读数文件里对应策略的 U 位置；读数文件里的 k̄_F 与状态；L* | 运行与读数 | 读数后一直在 | 写论文句子时 | 真实运行时产生 |
| 读数依据的 07 就是签字的那份 | 真实表上读数记解锁里的 `addendum07_sha256` [C10]；派生入口在读任何数组之前核它等于包内副本的摘要 [C11]；包内副本 = 07 冻结候选，摘要 cc02811c… | 运行自身；解锁由审查方签发 | 一直在 | 解锁签发前核签字记录；读数时核读数文件 | 包内副本已核（把关 CL782；final2 与最终包这份副本逐字节相同）；解锁待签发 |
| 运行用的包就是 final2 | 241 上 final2 包的摘要回执，等于 4fda9784…，服务器端原始输出 | 运行派发的部署步骤 | 部署时 | 审查方把关部署交付时 | 补充 12 的部署已核：SSH #3259 的 stdout 里 final2 包核对通过 [C16]，meta 记 rc 0、请求摘要等于部署脚本 [C17]。真实运行时由部署脚本取得，运行派发要求同样附服务器端原始输出 |
| 冻结记录 r3 与附页 r6 一起签 | 签字记录点名两份文件的摘要；解锁键 `freeze_record_v1_3_sha256` 只绑定冻结记录本身 [C12] | 负责人；审查方签发解锁 | 一直在 | 签发解锁时 | 签字时产生 |
| 外部时间戳 | 07 冻结版、冻结记录 r3 与附页 r6 的推送记录 | 审查方 | 一直在 | 签发解锁之前 | 签字之后产生 |
| 已有输出不变 | 两项策略恒等组 05 的 18 个输出文件对 r2 逐字节相同，含 `DONE.json` 与 `MANIFEST.json` | 241 上 final2 的比较 [C13] | 一直在 | 冻结记录 r3 | 已有 |

- 结论：没有只在某一时刻存在、运行不保留的证据；没有“拿不到”的行。清单在发布中被杀时会缺，但输出文件都在，读数时可重算；部署回执、签字记录、推送记录与解锁都在运行之前产生。

```claims
C02 | sha | T5\cl736_planted_signal_prelaunch\EVIDENCE_PLANTED_SIGNAL_20261128.md | 0e13e1f012300decdfb829db4ba32033f4309aa092b73b7e51b2d2a0ce81e17b
C03 | sha | T5\cl740_family2_construction_amendment\EVIDENCE_ADDENDUM06_DELTA_20261128.md | 5a23622698431ccbd5b37ce58ddfcd3bc2a675643b7c9245c67f67e178c2f4b9
C04 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C08 | line | T5\cl763_gate_supp07_delivery\GATE_CL739_SUPP07_DELIVERY.md | 15 | contains "0.9710450368836 对 0.9710450368855"
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 58 | contains "ours = write_new(final, rec)"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 117 | contains "'binding': 'CL739 unlock key addendum07_sha256'"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 108 | contains "if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 100 | contains "('freeze_record_v1_3_sha256', a.freeze_record)"
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\launch.log | 120ff88d6aa6ea6aa6b2e75af70d327f1881d5d4e191487e92bcd870d7936c67
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 443 | contains "atomic_output(os.path.join(a.out, 'DONE.json'))"
C15 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 462 | contains "section3_phase("
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\stdout.txt | 48 | contains "V1_3_PACKAGE_CL739_final2.tar: OK"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\meta.json | 5 | contains "e1ce4ebe32bd9217dd4254346025675faf25333e050cd1ab272ed103dc16c036"
C19 | sha | T5\cl784_cl739_prelaunch_r2\EVIDENCE_ADDENDUM07_DELTA_20261130_r3.md | 322b8fe5540e48372f5dd57c87f155ebb6ff27ed9887b990addb008674b552fa
C21 | sha | T5\cl797_cl739_gate_cl796\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C22 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C23 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 451 | contains "'MANIFEST.json'"
C24 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 389 | contains "t.update(end=now(), rc=rc, outcome=outcome)"
C25 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 379 | contains "stderr.log"
C26 | sha | T5\cl790_cl739_prelaunch_r4\EVIDENCE_ADDENDUM07_DELTA_20261130_r4.md | 366b0c68cd5566cb7ef66b08e934396d46c0360c271cad83ec5f4d89665ef3b7
C27 | line | T5\cl786_cl739_gate_cl785_review\GATE_CL785_CODEX_REVIEW_r2.md | 37 | contains "补上“组进程已结束”的证据来源"
C28 | sha | T5\cl790_cl739_prelaunch_r4\EVIDENCE_ADDENDUM07_DELTA_20261130_r4b.md | 8d5384ce73b00ae394999945470cd26aed3abc60dbe6619b3135d106ce1fc1ff
C29 | sha | T5\cl792_cl739_gate_cl791\GATE_CL792_CL791_CONFIRM_r2.md | d9e4c281e12900b3948b2f0d16f4b1b05c4c824b7f83d9640b5ed7dbae9cb7ac
C30 | sha | T5\cl792_cl739_gate_cl791\EVIDENCE_ADDENDUM07_DELTA_20261130_r5.md | d39ad3aba0ff802197743bba2ed9780b02fad44fe70976eb318006bdaad479fc
C31 | sha | T5\cl794_cl739_monitor_rule\EVIDENCE_ADDENDUM07_DELTA_20261130_r6.md | 92b5c192897f5a1bf036427d95aebcb3aa4f82a618664cbcef4b13c21289fff2
C32 | sha | T5\cl795_cl739_gate_cl793\EVIDENCE_ADDENDUM07_DELTA_20261130_r7.md | eb05b9e6526b15befc3528555c3a37fd6843ce3c78047b53679dbccf4ec4f319
```
