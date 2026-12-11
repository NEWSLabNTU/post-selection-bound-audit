# CL791 派发：签字前 GPT 一侧差异确认——最终包 → final2、冻结记录 r3、附页 r2b、走查 r4、证据 r4b（给 Codex）

级别 3 - 写错的代价是签字冻结一份你在 CL785 指出的缺陷仍在、或改动引入新缺陷的包与记录，真实运行只有一次；恢复途径是本确认与负责人签字之前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-30 10:02，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `REVIEW_CL785_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 自你的 CL785 审阅以来改了什么

- 审查方对你各项的处置见把关记录 [C03]：看门狗发信号与写记录脱钩、两份 05 文件原子发布，交补充 12；冻结记录、走查 7‴/7⁗、证据第 9 项的措辞，交冻结记录修订与走查、证据新版。
- final2 包 [C04] 对最终包 [C05] 只差 `cl162/s07_watchdog.py` 与 `cl162/run_planted.py` 两个文件，差异见 [C06]；其余 47 个文件逐字节相同（逐文件摘要清单 [C07][C08]）。241 上的验收：交付说明 [C09]、测试日志 [C10]、故障注入日志 [C11]；审查方把关 [C12]。
- 冻结记录 r3 [C13] 是 r2 只加三块：新取代说明、90 行代码行引用对照表、“补充 09”一节 final2 证据 4 行；审查方把关 [C14]。
- 附页 r2b [C15] 取代附页 r1，内容两节不变，改绑 r3 与 final2。走查 r4 [C16]、证据 r4b [C17] 取代 r3。
- 审查方的封存判断已在送审前写定，摘要前 12 位 `e497a39971bc`；它不在本派发列出的路径里，不必找。

## 1 要读的

- 代码：差异 [C06] 读全文；final2 的 `cl162/s07_watchdog.py` 读全文；需要时读树 `v1_3_final2\attempt2\v1_3_final2\code\` 里被调用的其他函数与 `driver_planted.py`（未改）。
- 记录：r2 → r3 的差异 [C18]，新取代说明与对照表读全文；附页 r2b、走查 r4、证据 r4b 读全文（增量表，底表在各自引证里）。
- 你自己的 CL785 审阅 [C02]。
- 第 0 步核本派发旁原名回执以 `RESULT: PASS` 结尾、记的是收到的字节，并核 [C01]–[C18] 的摘要；不符就停下。不读任何真实收益或标签表，不打开名字含 `judgement` 的目录；合成表的输出与日志可读。

## 2 已知项（审查方已判，不必再报，除非你认为判断错了并给出具体触发条件）

- 组进程处在不可中断的内核读写里时，SIGKILL 要等读写返回才生效，时限不受看门狗约束：冻结记录 r3 与走查 7‴ 已写为限度。
- 发布 `MANIFEST.json` 时被杀：完成记录在、驱动判 complete、清单缺失；走查 14′ 写了读数时的处置（不花访问）。
- 冻结记录 r3 保留 r2 的取代说明与各版原文，由新取代说明覆盖；对照表里 6 处“final2 中已无此语句”给了后继行。

## 3 要回答的

1. 你在 CL785 提的每一项（截止时限的保证、05 完成记录的中断窗口与驱动解析、冻结记录与走查措辞、证据第 9 项）：RESOLVED、PARTLY 或 NOT，各给文件与行。
2. final2 的差异有没有引入新的具体触发条件，会让组进程在已用真实读取之后：写不出 `DONE.json`；超过时限加 15 s 再加 30 s 仍不退出（不可中断读写除外）；改变 05 的任何输出；或让驱动停链或错判。只报有具体触发条件的。
3. 冻结记录 r3、附页 r2b、走查 r4、证据 r4b 与 final2 是否一致；有没有一句会让读者照着做错。
4. 回答以上问题时缺了什么事实，列出来。

## 4 交付

`CONFIRM_CL791_CODEX.md`（英文，不超过约 400 词，第一行 `CONFIRMED` 或 `REVISE`），REVISE 逐条给文件与行；然后停下。不提新议题，不建议新增读数或防御性改动。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl785_cl739_final_review_gpt\REVIEW_CL785_CODEX.md | 11c44353e58f60fccb412be5aa249337446ad35ba2f2e698f8f2d70f1bb4368a
C03 | sha | T5\cl786_cl739_gate_cl785_review\GATE_CL785_CODEX_REVIEW_r2.md | 13d7480418040fee202de9cc9031774bcc80e37abd686454827e5fc4d22c7b9e
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\records\final2_vs_final.diff | 06567cc9f016fa340fe5ff8fab866794c5497581001eee62a93f8fc3741e680e
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_FINAL2_FILE_SHA.txt | 1ee6babe824118bd815d90d90a2bfdb976490634cc3d9f80409963b7aa912d2a
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_FINAL_FILE_SHA.txt | ed380362ea40206836d2080b00b7fe3f42fb86b032820463160b93cdfa015283
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP12_CL739.md | 8ad598ca7e8fd2f0f1b203ded1ce88c7dd6349a2d1ddad2629ff06098dd91ecd
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\faults.log | 3fa746d41cdf5dcf29110974ed6c1dce334e81fc68992adee5b0e07f61128418
C12 | sha | T5\cl787_cl739_gate_supp12\GATE_CL787_SUPP12_DELIVERY_r3.md | 8d31c2f58e7538434b03dfe0e281d65a97f2a9bf0c9bc75d223389e477e7244e
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C14 | sha | T5\cl789_cl739_gate_supp13\GATE_CL789_SUPP13_DELIVERY_r2.md | c5b5897e900e4c0de1e00b90562e2f77d25ad96695383ab844b9e2e72463e899
C15 | sha | T5\cl790_cl739_prelaunch_r4\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r2b.md | 5dc465457aa315865cb5c982c82fd3eb9a5a4983b42d882f4fe50274b68dc260
C16 | sha | T5\cl790_cl739_prelaunch_r4\WALK_ADDENDUM07_DELTA_20261130_r4.md | 8c5af594741cf7d101278a628c0b19667f7a3e924fd1cc89815b417504cafe6c
C17 | sha | T5\cl790_cl739_prelaunch_r4\EVIDENCE_ADDENDUM07_DELTA_20261130_r4b.md | 8d5384ce73b00ae394999945470cd26aed3abc60dbe6619b3135d106ce1fc1ff
C18 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\supp13\records\FREEZE_RECORD_v1_3_r3_vs_r2.diff | a82bfec4afef55fb78207fa375ed102e223900b1280b5ea26845bd6d000afef6
```
