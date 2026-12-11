# CL785 派发：签字前 GPT 一侧终审——v1.3 r3 → 最终部署包、冻结记录加审查方附页、07 冻结候选、走查与证据 r3、设计页 r10 → r12（给 Codex）

级别 3 - 写错的代价是签字冻结一份在真实运行时走不通、或与 07 不符的包与条文，真实运行只有一次；恢复途径是本审阅与负责人签字之前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-30 01:53，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `REVIEW_CL764_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl785_cl739_final_review_gpt\REVIEW_CL785_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 背景（自你的 CL764 审阅 [C02] 以来）

- 你在 CL764 提的各项，审查方的处理见把关记录 [C03]：恒等组失败处置、丢掉单位的分母、等尺度要求为正、(d) 支写法、07 摘要不手写、走查与证据绑定部署包、证据清单的 1e-12 写法。
- 之后的代码版本：r4（补充 08 r2：05 的完成记录与清单先于 07 第 3 节写出；分母相对全体；07 摘要来自解锁）[C04]；r5（补充 09 r3：07 第 3 节的时限改由独立看门狗进程执行，先写超时记录再 SIGKILL 组进程）[C05]；最终部署包（补充 11：只改 `run_planted.py` 时限注释一行，语法树相等；`inputs/addendum07_bound.md` 换成 07 冻结候选的确切字节）[C06]。
- 07：v0.15 之后 v0.16、v0.17 只改第 3 节第 9 项（次序）；冻结候选 [C07] 正文与 v0.17 [C08] 逐字节相同，只改标题、写于行开头、“状态”一行与引证末尾一行。
- 审查方的封存判断已在送审前写定，摘要前 12 位 `128a7b4f19ab`；它不在本派发列出的路径里，不必找。

## 1 要读的

- 代码：两棵树 `v1_3_r3\code\` 与 `v1_3_final\code\`（各自对应包的逐文件摘要清单 [C09][C10]，与包 [C11][C12] 相同）用 `diff -r`；改动所在的 `cl162/run_planted.py`、`cl162/supp07.py` 读差异，新模块 `cl162/s07_watchdog.py` [C13] 读全文；需要时读树里被调用的其他函数与 `driver_planted.py`（r3 至今未改）。
- 条文：07 v0.15 [C14] → 冻结候选 [C07] 用 `diff`，并读冻结候选第 3 节与第 5 节第 7 项全文；05 冻结版 [C15]。设计页 r10 [C16] → r12 [C17] 用 `diff`。
- 记录：冻结记录候选 r3 [C18] → `FREEZE_RECORD_v1_3.md` [C19] 用 `diff`，开头取代说明读全文；审查方附页 [C20] 读全文；走查 r3 [C21] 与证据清单 r3 [C22] 读全文（它们是增量表，底表在各自的引证里）；241 上最终包的测试日志 [C23]。
- 第 0 步核本派发旁原名回执以 `RESULT: PASS` 结尾、记的是收到的字节，并核 [C01]–[C23] 的摘要；不符就停下。不读任何真实收益或标签表；合成表的输出与日志可读。

## 2 已知项（审查方已判，不必再报，除非你认为判断错了并给出具体触发条件）

- 合成表读数的 `binding` 字段仍写 “test value…”，包内 P34 按设计会失败、由包外 P34F 取代：见附页 [C20]。
- 241 上 P28R.hang 的墙钟曾比 sigblock 多出约 30–42 s：测试用 `stderr=PIPE` 等看门狗退出，看门狗等管道 EOF 有 30 s 上限；组进程本身在时限处结束（P33 直接量）。审查方判为不影响任何性质，没有派诊断 [C24]。
- 冻结记录在取代说明之下保留 r5 及更早各版原文，旧句子由取代说明取代。

## 3 要回答的

1. 最终包的代码是否逐项实现 07 冻结候选第 3 节第 1–9 项，包括 05 输出、`DONE.json` 与 `MANIFEST.json` 先于第 3 节写出，以及读数记录的 07 摘要来自解锁。指出任何不符，给文件与行。
2. 恒等运行这条路径上，有没有具体触发条件会让组进程在已用真实读取之后：失败而写不出 `DONE.json`；超过时限加余量仍不退出；改变 05 的任何输出；或让驱动停链或重跑。只报有具体触发条件的；不建议没有触发条件的防御性改动。
3. 07 冻结候选相对 v0.15 有没有新的错，与 05 或最终包有没有矛盾。
4. 冻结记录加附页与最终包是否一致；有没有一句会让读者照着做错的旧文字没有被取代说明覆盖。
5. 走查与证据 r3 有没有漏掉真实运行会用到、而最终包或 07 带来的行。
6. 设计页 r10 → r12 的改动有没有错，与 07 冻结候选是否一致（设计页绑定的是 v0.17，正文与冻结候选相同）。
7. 回答以上问题时缺了什么事实，列出来。

## 4 交付

`REVIEW_CL785_CODEX.md`（英文，不超过约 500 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 逐条给文件与行；然后停下。不提新议题，不建议新增读数（负责人已定“此后不再加读数”）。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl764_final_diff_review\REVIEW_CL764_CODEX.md | 0eaf5403f046ae0d9afcd3a20642b77d8de5c670162d8445ef179a2fa012d17f
C03 | sha | T5\cl768_gate_cl764_review\GATE_CL764_CODEX_REVIEW.md | e7e11e9e7ab85d9eb1060f8ef582e594672fa8cc0157455b73829bb8aa14a9df
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP08_CL739.md | 0cf2655c1c9f48614f554885c3345b6895f78148d522dbfd37f6cc1840432590
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | e43fe618971124cf9a621f32ea6e346701a54cd62a2b97a330dc11e52906722f
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP11_CL739.md | 8a274c062d6e6b743cada95c807db1cc0ce2b84d19de328fcbc0a8d4b08e505c
C07 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C08 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_17.md | f33459d60ecb5c21a42e2f69de074a3eec212999a19de69fbc575905bce87fed
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_R3_FILE_SHA.txt | 6bbc860ef396ac03b1ac18c1a8753cb56d081ceeee853c3b5fd1d36544ca7470
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_FINAL_FILE_SHA.txt | ed380362ea40206836d2080b00b7fe3f42fb86b032820463160b93cdfa015283
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r3.tar | 637fcb96c34933c14bccadd53ac05782d99a1ea4f25ce4402d2c4cb642438fe4
C12 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | deeaf577279bd11a9c0b5bf9b1f7ddb0417b1d2a2065613ea583f1ba36c30b13
C14 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_15.md | b35d9ee7decf14fa56dac929271632339d8ba18f392a5de42fa4b94db9b74438
C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C16 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r10.md | 5a2e928dea990b84ff6791d23f0c075c95184cd309cf49e939506c8d9a8e919c
C17 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r12.md | 31975e3d12aa1218f7ae6003f1b3bf8b338fd63e50d3ec0b5095cdb331284ecb
C18 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE_r3.md | 828f02c6a39a1bccdac51e466cae53177356f04ecf7c081b585faf2f449d3692
C19 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C20 | sha | T5\cl784_cl739_prelaunch_r2\ANNEX_FREEZE_RECORD_v1_3_REVIEWER.md | 23ff90ed275f2a18cec8bc6872639f01a00961e78b660e087ec71ccb39ad30d4
C21 | sha | T5\cl784_cl739_prelaunch_r2\WALK_ADDENDUM07_DELTA_20261130_r3.md | 05a6b70a75ec797b1ebb18cddcd4fac403b715b1eb2e48e3ca3057ee723f4c98
C22 | sha | T5\cl784_cl739_prelaunch_r2\EVIDENCE_ADDENDUM07_DELTA_20261130_r3.md | 322b8fe5540e48372f5dd57c87f155ebb6ff27ed9887b990addb008674b552fa
C23 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\logs\tests_supp11.log | b2b525328e6910214481614f9500b758a91e26b938b794352749f3de8390199c
C24 | sha | T5\cl781_cl739_supp09_gate_review\GATE_CL781_SUPP09_DELIVERY_r2.md | a711e253f848882ed9d584ab4d5c1f2f0181f2caea0ea9765cb2a416b3470a4e
```
