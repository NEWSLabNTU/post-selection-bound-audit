# CL796 派发：CL791 的第三轮确认——监视规则与走查 7′ 行（给 Codex）

级别 3 - 写错的代价是签字冻结的监视规则丢掉本可按时得到的读数或在时限前误报；恢复途径是本确认与负责人签字之前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-30 10:39，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `D:\Codex\2026-10-23\task-5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md` [C02] 的 Codex 会话。写入目标：只新建 `T5\cl795_cl739_gate_cl793\CONFIRM3_CL796_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 处置

- 审查方把关 [C03]：你在 CL793 的三项都成立，都已改。
- 附页 r5b [C04] 第 4 节：计时改从执行方第一次看到 `section 3 start` 时的服务器时间 S 起算；看门狗不在满 60 s 时只报告、不结束，到 3600 s 仍未收尾才由负责人结束；`Popen` 报错不再算作看门狗失效。反驳 r4 [C05] 相应改写。
- 走查 r7 [C06] 的 7′ 行改为按 `DONE.json` 里的 rc 记 complete 或 fit_incomplete；证据 r7 [C07] 的监视一行改记 S。
- 包 final2 [C08] 与冻结记录 r3 [C09] 都没动。

## 1 要读的

- 附页 r4b [C10] → r5b、走查 r6 [C11] → r7、证据 r6 [C12] → r7 用 `diff`；反驳 r4 读全文。需要时读 final2 代码树里的被引行。
- 第 0 步核本派发旁原名回执以 `RESULT: PASS` 结尾、记的是收到的字节，并核 [C01]–[C12] 的摘要；不符就停下。不读任何真实收益或标签表，不打开名字含 `judgement` 的目录。

## 2 要回答的

1. 你在 CL793 的三项：RESOLVED、PARTLY 或 NOT，各给文件与行。
2. 改后的监视规则有没有具体情形会：在第 3 节 3600 s 之内让负责人结束一个本可完成的组；或让一个挂住的组在 3705 s 之后仍无人发现。只报有具体情形的。

## 3 交付

`CONFIRM3_CL796_CODEX.md`（英文，不超过约 250 词，第一行 `CONFIRMED` 或 `REVISE`），然后停下。不提新议题。措辞类问题请标 NIT；NIT 不再开新一轮，交运行派发处理。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md | 05f9740c0291fa4c76d4db9b987b881c10929f8eee0932e54bee07bef23fe721
C03 | sha | T5\cl795_cl739_gate_cl793\GATE_CL795_CL793_CONFIRM.md | 4a640d38bfb06aa05b1d01b18fa0f68e26e8dd8d1bdd27e68455ecb8bd46dc3b
C04 | sha | T5\cl795_cl739_gate_cl793\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r5b.md | 22a5b1433a672c7bf813525c27e7f0962324a5e525271c0e5fab31cdf33b685a
C05 | sha | T5\cl795_cl739_gate_cl793\REBUTTAL_CL792_WATCHDOG_START_r4.md | e94e6d2d642d443f953e9359c61d20a751233e2c558ebaf755faa80e9779d9fb
C06 | sha | T5\cl795_cl739_gate_cl793\WALK_ADDENDUM07_DELTA_20261130_r7.md | a54b199de6bdf68d021e756681a30b570ff0adb947e403d19d2b92cc450ab18f
C07 | sha | T5\cl795_cl739_gate_cl793\EVIDENCE_ADDENDUM07_DELTA_20261130_r7.md | eb05b9e6526b15befc3528555c3a37fd6843ce3c78047b53679dbccf4ec4f319
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C10 | sha | T5\cl794_cl739_monitor_rule\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r4b.md | 3e0ca246258b761e393fe4d5e83d78597f363d275270a041afda31b4db94c47f
C11 | sha | T5\cl794_cl739_monitor_rule\WALK_ADDENDUM07_DELTA_20261130_r6.md | 98f3e59dd59761e58f5909e810676f0f0abcda59dd0139d6eea7c6b4735ba24e
C12 | sha | T5\cl794_cl739_monitor_rule\EVIDENCE_ADDENDUM07_DELTA_20261130_r6.md | 92b5c192897f5a1bf036427d95aebcb3aa4f82a618664cbcef4b13c21289fff2
```
