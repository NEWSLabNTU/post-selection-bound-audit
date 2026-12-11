# WALK_ADDENDUM07_DELTA_20261130_r3：补充说明 07 对植入信号对照真实运行走查的改动（r3，绑定最终部署包与 07 冻结候选）

级别 3 - 写错的代价是冻结之后才发现真实运行的某一步走不通，或某一步在已用访问之后失败；恢复途径是冻结前的 GPT 一侧终审与负责人签字，本表不批准任何运行。
Action: none
写于 2026-11-30 01:51，审查方。skills 发布 `T5\cl635_skills_release_active`。取代 r2 [C21]（它的 1′ 行写部署回执“未见服务器端原始输出”，不对：原始输出在 SSH 记录里，负责人指出，审查方已核）与 r1 [C01]（它绑定 07 草稿 v0.15 与 v1.3 r3）。底表是 05 的走查 [C02] 与 06 的增量 [C03]；本表只列 07 冻结候选 [C04] 与最终部署包 [C05] 改动所及的行，其余行照底表。行号指最终部署包的代码树 `v1_3_final\code\`。

| 步骤（底表行号） | 输入 | 留给下一步的状态 | 这里能失败的方式 | 失败的后果 | 演练 |
|---|---|---|---|---|---|
| 0b′ 可行性签字（06 增量 0b） | 阶段 0 真实输出 | 两项策略都“不可行”的机器可读记录 [C06] | — | 已签；第二族一切运行不做（07 第 5 节第 1 项） | 驱动的组清单全是第一族（r3 演练起） |
| 0c′ 签发解锁 | 表头与切片摘要、05 冻结版、冻结记录 [C07]、可行性记录、07 冻结候选 [C04] 的摘要 | 解锁文件，`addendum07_sha256` 要等于包内副本的摘要，`freeze_record_v1_3_sha256` 要等于冻结记录本身的摘要 [C08] | 任一键缺或与所传文件不符 | 无花费；重签。审查方附页 [C09] 不进解锁 | 键齐全与不符时的拒绝：P31（合成的真实格式表，241 最终包上 [C10]） |
| 1′ 部署最终包到 241 | 最终包 [C05] | `code_final`，包摘要回执 | 摘要不符 | 无花费；重新部署 | 补充 11 的部署用同一包，已核服务器端原始输出：SSH 记录 #3243 的 stdout 里 `code_final.tar` 摘要为 dc4a9af0… [C18]，meta 记 rc 0、请求摘要等于部署脚本 [C19]、stdout 摘要与 meta 一致 [C20] |
| 3′ 派生入口的前置检查（`pre_checks`，第 293 行在读任何数组之前调用；`check_unlock` 第 77–108 行 [C11]） | 真实表表头、解锁、所传三份文件、包内 07 副本 | 解锁内容进内存 | 任一核对不符即拒绝 | 拒绝在读任何标签数组之前，不花访问 | P31、P01 系列（241 最终包） |
| 7′ 恒等组：05 的全部输出、`DONE.json`（第 433 行）与 `MANIFEST.json`（第 441 行）写完后，才进入 07 第 3 节（第 452 行 [C12]） | 内存里的派生表、开发集结构、对象编号表、植入面 | 05 输出已定；之后另写 `supp07_readings.json` | 第 3 节载入、计算、写出失败；进程被杀或内存不足；挂起 | 已花的访问不因第 3 节失败而白用：05 输出与 `DONE.json` 已在，驱动记完成、不重跑；读数记“未算出”或文件缺失（07 第 3 节第 9 项） | P27、P28R 七种注入、P29（241 最终包 [C10]） |
| 7‴ 看门狗子进程（第 509 行起；`s07_watchdog.py`） | 组进程号、读数文件路径、时限 3600 s（第 48 行） | 阶段自行结束：收到 `done` 或 EOF 即退出，不写任何东西；到时限：先写超时记录（不覆盖已有记录），再 SIGKILL 组进程，等管道关闭至多 30 s，`os._exit` 退出 [C13] | 记录写失败；组进程号已不存在 | 等待：至多 3600 s，此时访问早已花在第 3 步，05 输出不受影响；超时后链照常往下 | P33 真实链启动方式下两种挂起都按时结束（241 最终包）；运行结束无残留看门狗 |
| 7″ 恒等组第 3 节的时长 | 同 7′ | — | 实测（标准错误两行标记之差）：G_direct 178.2–214.5 s，P_del 24.3–33.3 s [C14] | 时限约为最大实测的 16.8 倍；B 的决定按第 1 阶段实际墙钟（05 第 3 节），多出的时长计入 E₁ | 补充 07–09 各次运行 |
| 7⁗ 驱动判定（`driver_planted.py` 第 377–398 行 [C15]） | 组目录里的 `DONE.json` 与 `stderr.log` | 组状态 | 标准错误含内存不足字样 | 有 `DONE.json` 即记完成，不看标准错误与退出码；只有没有 `DONE.json` 时内存不足才停链 | P28R.oom 与它的必须失败例、P29 |
| 12′ 驱动排阶段 3 | 不读读数文件 | 同底表 | 驱动或读数脚本打开读数文件 | 05 第 3 节“阶段 3 结束前都不读”被破 | P22 |
| 14′ 读数（一次） | 全部输出，含读数文件 | 07 第 3 节读数；07 第 5 节第 7 项要的 U 位置与 k̄_F | 读数脚本出错 | 不花访问；修脚本重跑分析，不重跑运行 | 同 r1 |

- 结论：最终包不新增花费点。r1 的残余风险 7′(ii)（写读数文件在 try 之外，失败会让恒等组在已用访问之后失败）已由 r4 的次序（05 完成记录先于第 3 节）与 r5 的看门狗消除，证据是上表 7′、7‴ 两行的演练。
- 留到运行派发的三件事，都在解锁或启动之前，不花访问：0c′ 的解锁按冻结版摘要签发；1′ 的包摘要回执要以服务器端原始输出交审查方；外部时间戳推送在签字之后、签发解锁之前。

```claims
C01 | sha | T5\cl763_gate_supp07_delivery\WALK_ADDENDUM07_DELTA_20261129.md | 600f452fa79610a1a63c4d6aef2b764a9d273a5945431bb971e7832fdcd937dd
C02 | sha | T5\cl736_planted_signal_prelaunch\WALK_PLANTED_SIGNAL_20261128.md | 99f3af483563d5dc23d94696d6a223316b893a22480877f3cb62fe767322d5e5
C03 | sha | T5\cl740_family2_construction_amendment\WALK_ADDENDUM06_DELTA_20261128.md | 26b3a3e78d1750232cdbce2727a2d5e9586e52471a96930f2bee855941ab5448
C04 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C05 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C06 | sha | T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md | 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 107 | contains "if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:"
C09 | sha | T5\cl784_cl739_prelaunch_r2\ANNEX_FREEZE_RECORD_v1_3_REVIEWER.md | 23ff90ed275f2a18cec8bc6872639f01a00961e78b660e087ec71ccb39ad30d4
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\logs\tests_supp11.log | b2b525328e6910214481614f9500b758a91e26b938b794352749f3de8390199c
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 293 | contains "st = pre_checks(a)"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 452 | contains "section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock'])"
C13 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 60 | contains "os.kill(pid, signal.SIGKILL"
C14 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\s3_durations_run1.out | 9837efdf4698155133b76ab6154a5aa024e6fdf0d1b6c35338483bcf904dbe94
C15 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\driver_planted.py | 377 | contains "done = os.path.join(tdir, 'out', 'DONE.json')"
C16 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 433 | contains "DONE.json"
C17 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 509 | contains "wd = start_watchdog("
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3243_10.4.42.241\stdout.txt | 35 | contains "dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48  /home/thsxw/cl131/planted_signal_cl739/code_final.tar"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3243_10.4.42.241\meta.json | 5 | contains "2e7d7f8a1c8b9a70315c85b438a35b716131c18ba78affc6694a19ab324e13b7"
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3243_10.4.42.241\stdout.txt | 3a851913862512b23e8c1991f07b9d1c0efd5c0164e5f3bf736ef2ecd495f456
C21 | sha | T5\cl784_cl739_prelaunch_r2\WALK_ADDENDUM07_DELTA_20261130_r2.md | 59fb80be1eee5e7eb57ead1e1e63aab4b0904b591d5810c654558b3a632b4c37
C22 | sha | T5\cl739_v1_3_and_stage0_dispatch\remote\s_final_deploy_01.sh | 2e7d7f8a1c8b9a70315c85b438a35b716131c18ba78affc6694a19ab324e13b7
```
