# EVIDENCE_ADDENDUM07_DELTA_20261130_r3：补充说明 07 与最终部署包各条“核对 / 记录”所需的证据（r3）

级别 3 - 写错的代价是冻结之后某条要核的事拿不到证据；恢复途径是冻结前补齐，本表不批准任何运行。
Action: none
写于 2026-11-30 01:51，审查方。skills 发布 `T5\cl635_skills_release_active`。取代 r2b [C19]（它写补充 11 的部署回执“未见服务器端原始输出”，不对：原始输出在 SSH 记录里，负责人指出，审查方已核）与 r1 [C01]（它绑定 07 草稿 v0.15）。底表是 05 的证据清单 [C02] 与 06 的增量 [C03]；本表列 07 冻结候选 [C04] 与最终部署包 [C05] 所需的行。r1 第 3 行“与覆盖文件差小于 1e-12”只对槽位与候选成立，本表改正。

| 需要它的条文 | 证据 | 写出者 | 只在何时存在 | 由谁、何时比对 | 状态 |
|---|---|---|---|---|---|
| 07 第 3 节第 1–8 项的定义 | 已知答案的合成例子 P24 (a)–(e)、第 6、7 项一例 | 测试，241 最终包上重跑 [C06] | 一直在 | 审查方已核；GPT 一侧终审 | 已有 |
| 07 第 3 节第 3 项独立随机流 | 种子表新流 `[739, 11, m, w]`；P23 | 冻结记录 [C07] | 一直在 | 冻结记录 | 已有 |
| 07 第 3 节第 7 项分界值 | 读数文件里任意两窗版的等尺度值，与无标签覆盖文件比较：槽位、候选两级差在 1e-12 以内，动作对一级差约 1.9e-12（都小于 2e-12）[C08] | 运行自身 | 运行后一直在 | 读数时 | 演练已核 |
| 07 第 3 节第 9 项“未算出”的处置与次序 | 读数文件的 `status`、`failed_stage`；超时时另有 `elapsed_s`、`timeout_s`、`watchdog_parent_gone`、`written_by`；05 的 `DONE.json` 先于第 3 节写出 | 运行自身（`run_planted.py` 第 433、452 行；`s07_watchdog.py` 第 58 行 [C09]） | 运行后一直在 | 读数时 | P27、P28R、P29、P33（241 最终包） |
| 07 第 5 节第 6 项“阶段 3 结束前不读” | 源码不引用（P22）；执行方工具记录里首次打开或取回读数文件的时间晚于阶段 3 结束 | 执行方 | 工具记录一直在 | 审查方把关真实运行交付时 | 真实运行时产生；运行派发写明 |
| 07 第 5 节第 7 项的四支 | 读数文件里对应策略的 U 位置；读数文件里的 k̄_F 与状态；L* | 运行与读数 | 读数后一直在 | 写论文句子时 | 真实运行时产生 |
| 读数依据的 07 就是签字的那份 | 真实表上读数记解锁里的 `addendum07_sha256` [C10]；派生入口在读任何数组之前核它等于包内副本的摘要 [C11]；包内副本 = 07 冻结候选，摘要 cc02811c… | 运行自身；解锁由审查方签发 | 一直在 | 解锁签发前核签字记录；读数时核读数文件 | 包内副本已核（把关 CL782）；解锁待签发 |
| 运行用的包就是最终部署包 | 241 上 `code_final.tar` 的摘要回执，等于 dc4a9af0…，服务器端原始输出 | 运行派发的部署步骤 | 部署时 | 审查方把关部署交付时 | 补充 11 的部署已核：SSH 记录 #3243 的 stdout 里 `code_final.tar` 摘要为 dc4a9af0… [C16]，meta 记 rc 0、请求摘要等于部署脚本 [C17]、stdout 摘要与 meta 一致 [C18]。真实运行时由部署脚本取得，运行派发要求同样附服务器端原始输出 |
| 冻结记录与审查方附页一起签 | 签字记录点名两份文件的摘要；解锁键 `freeze_record_v1_3_sha256` 只绑定冻结记录本身 [C12] | 负责人；审查方签发解锁 | 一直在 | 签发解锁时 | 签字时产生 |
| 外部时间戳 | 07 冻结版、冻结记录与附页的推送记录 | 审查方 | 一直在 | 签发解锁之前 | 签字之后产生 |
| 已有输出不变 | 两项策略恒等组 05 输出对 r2 逐字节相同 | 241 最终包上的比较 [C13] | 一直在 | 冻结记录 | 已有 |

- 结论：没有只在某一时刻存在、运行不保留的证据；没有“拿不到”的行。真实运行时取得的是部署回执，运行派发要求附服务器端原始输出；签字记录、推送记录与解锁都在运行之前产生。

```claims
C01 | sha | T5\cl763_gate_supp07_delivery\EVIDENCE_ADDENDUM07_DELTA_20261129.md | 261b9aaf15741dee3fa3a8d8da17f0951109d723d7253c68e66ab63eace21448
C02 | sha | T5\cl736_planted_signal_prelaunch\EVIDENCE_PLANTED_SIGNAL_20261128.md | 0e13e1f012300decdfb829db4ba32033f4309aa092b73b7e51b2d2a0ce81e17b
C03 | sha | T5\cl740_family2_construction_amendment\EVIDENCE_ADDENDUM06_DELTA_20261128.md | 5a23622698431ccbd5b37ce58ddfcd3bc2a675643b7c9245c67f67e178c2f4b9
C04 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\logs\tests_supp11.log | b2b525328e6910214481614f9500b758a91e26b938b794352749f3de8390199c
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C08 | line | T5\cl763_gate_supp07_delivery\GATE_CL739_SUPP07_DELIVERY.md | 15 | contains "0.9710450368836 对 0.9710450368855"
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 58 | contains "ours = write_new(final, rec)"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 116 | contains "'binding': 'CL739 unlock key addendum07_sha256'"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 107 | contains "if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:"
C12 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 99 | contains "('freeze_record_v1_3_sha256', a.freeze_record)"
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\logs\cmp05_s11_final_G.out | a3bc03779995e49a1ba6773df065e6dcb85a5a4d36ac7ea174af0c1523cc476a
C14 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 433 | contains "DONE.json"
C15 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 452 | contains "section3_phase("
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3243_10.4.42.241\stdout.txt | 35 | contains "dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48  /home/thsxw/cl131/planted_signal_cl739/code_final.tar"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3243_10.4.42.241\meta.json | 5 | contains "2e7d7f8a1c8b9a70315c85b438a35b716131c18ba78affc6694a19ab324e13b7"
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3243_10.4.42.241\stdout.txt | 3a851913862512b23e8c1991f07b9d1c0efd5c0164e5f3bf736ef2ecd495f456
C19 | sha | T5\cl784_cl739_prelaunch_r2\EVIDENCE_ADDENDUM07_DELTA_20261130_r2b.md | 5d6620b988ed4d8a1eac38ce2d3fda1b6eb4b5dd0ac0ee0ea537fddc70b67bcc
C20 | sha | T5\cl739_v1_3_and_stage0_dispatch\remote\s_final_deploy_01.sh | 2e7d7f8a1c8b9a70315c85b438a35b716131c18ba78affc6694a19ab324e13b7
```
