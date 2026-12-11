# WALK_ADDENDUM07_DELTA_20261130_r8：补充说明 07 对植入信号对照真实运行走查的改动（r8，绑定 final2 与 07 冻结候选）

级别 3 - 写错的代价是冻结之后才发现真实运行的某一步走不通，或某一步在已用访问之后失败；恢复途径是冻结前的 GPT 一侧差异确认与负责人签字，本表不批准任何运行。
Action: none
写于 2026-11-30 10:45，审查方。skills 发布 `T5\cl635_skills_release_active`。取代 r7 [C40]：监视计时改用 `/proc/uptime`（附页 r6）。r7 取代 r6 [C38]：r6 的 7′ 行仍把清单发布中断写成“驱动判完成”；监视规则按附页 r5b 改（看门狗不在时不提前结束组进程，计时改用服务器时间）（Codex 的 CL793 确认 [C39]）。r6 取代 r5 [C37]：r5 写由运行监视结束组进程，执行方做不到（SSH 包装器拒绝结束进程），且“看门狗不在”条件会命中正常收尾；改为只读发现、停下报告、负责人手动结束（附页 r4b 第 4 节）。r5 取代 r4 [C32]：r4 的 7′ 行把“完成记录已在”写成“驱动记完成”，不准确；7‴ 行没写看门狗自身失效（Codex 的 CL791 确认 [C33]，审查方把关 CL792 [C34]）。r4 取代 r3 [C21]：r3 绑定最终部署包，7‴ 行写的是旧看门狗（先写记录再发信号，写记录阻塞会挡住信号，Codex 终审指出），7⁗ 行把驱动判定写成“有完成记录即记完成”，不准确（完成记录里的 rc 不为 0 时记 fit_incomplete）。本表绑定最终部署包第二版 final2 [C05] 与冻结记录 r3 [C07]。底表是 05 的走查 [C02] 与 06 的增量 [C03]；本表只列 07 冻结候选 [C04] 与 final2 改动所及的行，其余行照底表。行号指 final2 的代码树 `v1_3_final2\attempt2\v1_3_final2\code\`。

| 步骤（底表行号） | 输入 | 留给下一步的状态 | 这里能失败的方式 | 失败的后果 | 演练 |
|---|---|---|---|---|---|
| 0b′ 可行性签字（06 增量 0b） | 阶段 0 真实输出 | 两项策略都“不可行”的机器可读记录 [C06] | — | 已签；第二族一切运行不做（07 第 5 节第 1 项） | 驱动的组清单全是第一族（r3 演练起） |
| 0c′ 签发解锁 | 表头与切片摘要、05 冻结版、冻结记录 r3 [C07]、可行性记录、07 冻结候选 [C04] 的摘要 | 解锁文件，`addendum07_sha256` 要等于包内副本的摘要 [C08]，`freeze_record_v1_3_sha256` 要等于冻结记录 r3 本身的摘要 [C22] | 任一键缺或与所传文件不符 | 无花费；重签。审查方附页 r6 [C09] 不进解锁 | 键齐全与不符时的拒绝：P31（241，final2 [C10]） |
| 1′ 部署 final2 到 241 | final2 包 [C05] | 解开的代码树，包摘要回执 | 摘要不符 | 无花费；重新部署 | 补充 12 的部署用同一包，已核服务器端原始输出：SSH #3259 的 stdout 里 final2 包按 4fda9784… 核对通过 [C18]，meta 记 rc 0、请求摘要等于部署脚本 [C19] |
| 3′ 派生入口的前置检查（`pre_checks` 在读任何数组之前调用 [C11]；`check_unlock` [C23]） | 真实表表头、解锁、所传三份文件、包内 07 副本 | 解锁内容进内存 | 任一核对不符即拒绝 | 拒绝在读任何标签数组之前，不花访问 | P31、P01 系列（241，final2） |
| 7′ 恒等组：05 的全部输出写完，`DONE.json` [C16] 与 `MANIFEST.json` [C24] 都以临时文件写完后改名发布 [C25]，然后才进入 07 第 3 节 [C12] | 内存里的派生表、开发集结构、对象编号表、植入面 | 05 输出已定；之后另写 `supp07_readings.json` | 第 3 节载入、计算、写出失败；进程被杀或内存不足；挂起；发布中被杀 | 已花的访问不因第 3 节失败而白用：05 输出与 `DONE.json` 已在，驱动按其中的 rc 记 complete 或 fit_incomplete，都不重跑；读数记“未算出”或文件缺失（07 第 3 节第 9 项）。发布 `DONE.json` 时被杀：目标文件不可见，驱动判工程失败，照底表的工程失败处置；不再有半截完成记录让驱动解析报错。发布 `MANIFEST.json` 时被杀：完成记录在，驱动按其中的 rc 记 complete 或 fit_incomplete，清单缺失，见 14′ | P27、P28R、P29（241，final2 [C10]）；发布中断两例 [C14] |
| 7‴ 看门狗子进程（启动 [C17]；`s07_watchdog.py`） | 组进程号、读数文件路径、时限 3600 s [C13] | 阶段自行结束：收到 `done` 或 EOF 即退出，不写任何东西。到时限：后台线程写超时记录（不覆盖已有记录）；主线程至多等余量的一半即 15 s [C26]，随后发 SIGKILL [C27]，写记录报错或阻塞都不挡发信号；之后至多等 30 s 看管道关闭，`os._exit` 退出 [C28] | 记录写失败或阻塞；组进程号已不存在；组进程处在不可中断的内核读写里，信号要等读写返回才生效 [C29]；看门狗自身失效：起线程失败（到时限时 [C35]，或启动时 [C36]）或解释器起不来，它在发信号之前退出，组进程没有时限 | 等待：至多 3600 s 加 15 s，此时访问早已花在第 3 步，05 输出不受影响；记录没写成时读数文件缺失，按“未算出”处置；超时后链照常往下。不可中断读写的情形不受看门狗约束，冻结记录 r3 已写明。看门狗自身失效时由运行监视只读发现并报告；第 3 节仍有到 3600 s 的时间，到时仍未完成才由负责人手动结束组进程（附页 r6 第 4 节 [C09]），结果同看门狗正常时 | P33 真实链启动方式下两种挂起分别在 2.24 s、3.26 s 结束；写记录报错、阻塞两种注入分别在 2.04 s、16.98 s 结束，最终包两种都不在 32 s 内结束 [C10][C14]；SSH #3294 运行结束后无残留看门狗 [C20]；看门狗自身失效未演练，由有人值守加只读监视关闭 |
| 7″ 恒等组第 3 节的时长 | 同 7′ | — | 实测（标准错误两行标记之差）：G_direct 178.2–214.5 s，P_del 24.3–33.3 s [C15] | 时限约为最大实测的 16.8 倍；B 的决定按第 1 阶段实际墙钟（05 第 3 节），多出的时长计入 E₁ | 补充 07–09 各次运行 |
| 7⁗ 驱动判定（`driver_planted.py` [C30]，final2 未改此文件） | 组目录里的 `DONE.json` 与 `stderr.log` | 组状态 | 标准错误含内存不足字样 | 有 `DONE.json` 时看其中记的 rc：为 0 记 complete，否则记 fit_incomplete，两者都不重跑；进程退出码与标准错误都不看。没有 `DONE.json` 时，标准错误含内存不足字样记 oom 并停链，否则记工程失败、新开尝试目录重跑（照底表） | P28R.oom 与它的必须失败例、P29；发布中断两例 [C14] |
| 12′ 驱动排阶段 3 | 不读读数文件 | 同底表 | 驱动或读数脚本打开读数文件 | 05 第 3 节“阶段 3 结束前都不读”被破 | P22 |
| 14′ 读数（一次） | 全部输出，含读数文件 | 07 第 3 节读数；07 第 5 节第 7 项要的 U 位置与 k̄_F | 读数脚本出错；某组 `MANIFEST.json` 缺失（7′ 的发布中断），比较工具载入清单时报错 [C31]，不会静默通过 | 不花访问；修脚本重跑分析，不重跑运行。清单缺失时由读数脚本对该组输出目录重算逐文件摘要，标为“重建”，审查方把关时判，写入运行派发 | 同 r1；清单缺失这一支未演练，它在读数步骤、不花访问 |

- 结论：final2 不新增花费点。看门狗自身失效不花访问，由有人值守加只读监视关闭。r1 的残余风险 7′(ii) 已由 r4 的次序（05 完成记录先于第 3 节）消除；r5 看门狗“写记录阻塞挡住信号”一处由 final2 消除，证据是 7‴ 行的注入演练。
- 留到运行派发的五件事，前四件在解锁或启动之前，都不花访问：0c′ 的解锁按冻结版摘要签发，冻结记录用 r3；1′ 的包摘要回执要以服务器端原始输出交审查方；14′ 清单缺失时的重建写法；外部时间戳推送在签字之后、签发解锁之前；运行期间的监视规则（附页 r6 第 4 节：恒等组排在有人值守时段；计时从执行方第一次看到 `section 3 start` 时的 `/proc/uptime` 读数算，至多晚 120 s、不会早；看门狗在而超过 3705 s 仍未收尾，或看门狗不在而超过 3600 s 仍未收尾，执行方停下报告，负责人手动结束；看门狗不在满 60 s 时先报告、不结束）。

```claims
C01 | sha | T5\cl763_gate_supp07_delivery\WALK_ADDENDUM07_DELTA_20261129.md | 600f452fa79610a1a63c4d6aef2b764a9d273a5945431bb971e7832fdcd937dd
C02 | sha | T5\cl736_planted_signal_prelaunch\WALK_PLANTED_SIGNAL_20261128.md | 99f3af483563d5dc23d94696d6a223316b893a22480877f3cb62fe767322d5e5
C03 | sha | T5\cl740_family2_construction_amendment\WALK_ADDENDUM06_DELTA_20261128.md | 26b3a3e78d1750232cdbce2727a2d5e9586e52471a96930f2bee855941ab5448
C04 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C05 | exec | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C06 | sha | T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 108 | contains "if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:"
C09 | sha | T5\cl797_cl739_gate_cl796\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 303 | contains "st = pre_checks(a)"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 462 | contains "section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock'])"
C13 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 49 | contains "S07_TIMEOUT_S = 3600"
C14 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C15 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\s3_durations_run1.out | 9837efdf4698155133b76ab6154a5aa024e6fdf0d1b6c35338483bcf904dbe94
C16 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 443 | contains "atomic_output(os.path.join(a.out, 'DONE.json'))"
C17 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 519 | contains "wd = start_watchdog("
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\stdout.txt | 48 | contains "V1_3_PACKAGE_CL739_final2.tar: OK"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\meta.json | 5 | contains "e1ce4ebe32bd9217dd4254346025675faf25333e050cd1ab272ed103dc16c036"
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3294_10.4.42.241\stdout.txt | 316cf6e134da676313dfc4911eb5575d57dc5e5ea9261435f29f059fb47dbc30
C21 | sha | T5\cl784_cl739_prelaunch_r2\WALK_ADDENDUM07_DELTA_20261130_r3.md | 05a6b70a75ec797b1ebb18cddcd4fac403b715b1eb2e48e3ca3057ee723f4c98
C22 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 100 | contains "('freeze_record_v1_3_sha256', a.freeze_record)"
C23 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 78 | contains "def check_unlock(header_bytes, header, a):"
C24 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 451 | contains "'MANIFEST.json'"
C25 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 285 | contains "os.replace(tmp, path)"
C26 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 65 | contains "published.wait(KILL_WAIT_S / 2)"
C27 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 67 | contains "os.kill(pid, signal.SIGKILL"
C28 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 129 | contains "os._exit(code)"
C29 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 16 | contains "uninterruptible kernel I/O"
C30 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 385 | contains "outcome = 'complete' if d['rc'] == 0 else 'fit_incomplete'"
C31 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\compare.py | 22 | contains "load(os.path.join(a, 'MANIFEST.json'))"
C32 | sha | T5\cl790_cl739_prelaunch_r4\WALK_ADDENDUM07_DELTA_20261130_r4.md | 8c5af594741cf7d101278a628c0b19667f7a3e924fd1cc89815b417504cafe6c
C33 | sha | T5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md | 46d234119eb499841dbe84020aaf70a53b757c92bbeb2f4517e6f3326761e60a
C34 | sha | T5\cl792_cl739_gate_cl791\GATE_CL792_CL791_CONFIRM_r2.md | d9e4c281e12900b3948b2f0d16f4b1b05c4c824b7f83d9640b5ed7dbae9cb7ac
C35 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 64 | contains "threading.Thread(target=publish, daemon=True).start()"
C36 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 43 | contains "threading.Thread(target=reader, daemon=True).start()"
C37 | sha | T5\cl792_cl739_gate_cl791\WALK_ADDENDUM07_DELTA_20261130_r5.md | f1fdc32272c84e7dd51e14b930e9d27a4d47cf4e1c47517b2da563f136c47da3
C38 | sha | T5\cl794_cl739_monitor_rule\WALK_ADDENDUM07_DELTA_20261130_r6.md | 98f3e59dd59761e58f5909e810676f0f0abcda59dd0139d6eea7c6b4735ba24e
C39 | sha | T5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md | 05f9740c0291fa4c76d4db9b987b881c10929f8eee0932e54bee07bef23fe721
C40 | sha | T5\cl795_cl739_gate_cl793\WALK_ADDENDUM07_DELTA_20261130_r7.md | a54b199de6bdf68d021e756681a30b570ff0adb947e403d19d2b92cc450ab18f
```
