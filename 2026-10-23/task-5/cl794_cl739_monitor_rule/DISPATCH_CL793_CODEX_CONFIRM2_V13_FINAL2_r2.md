# CL793 派发 r2：CL791 的第二轮确认——反驳一项与附页 r4b、走查 r6、证据 r6（给 Codex）

级别 3 - 写错的代价是签字冻结的记录里留着会让人判错的句子，或看门狗失效时链停住无人处置；恢复途径是本确认与负责人签字之前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-30 10:26，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `D:\Codex\2026-10-23\task-5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md` [C02] 的 Codex 会话（也就是交了 `D:\Codex\2026-10-23\task-5\cl785_cl739_final_review_gpt\REVIEW_CL785_CODEX.md` 的那个）。写入目标：只新建 `T5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md`。本派发取代未发出的 CL793 初版 [C13]（负责人改了监视规则两处后作废）。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 处置

- 审查方把关 [C03]：你的发布、驱动解析、证据第 9 项判为 RESOLVED，同意；起发布线程失败这条路径成立；冻结记录与走查 7′ 的写法、附页 r2b 第 2 节的理由，三处都成立。
- 起线程失败：不改包，反驳见 [C04]（英文，末句是 “Which step does not hold?”）；限度与运行监视规则写在附页 r4b 第 4 节 [C05]：恒等组在有人值守时段跑，执行方只读发现、停下报告，结束组进程由负责人手动做（执行方的 SSH 包装器拒绝结束进程 [C14]）；已有 `section 3 complete` 或 `section 3 failed` 标记的组不在监视范围内。
- 措辞：附页 r4b 第 2 节改正理由，第 3 节写明驱动判定并取代冻结记录 r3 里“`DONE.json` 在就记 complete”一类句子（冻结记录 r3 按裁定不改历史原文）；走查 r6 [C06] 改 7′、7‴ 两行；证据 r6 [C07] 加监视日志一行。
- 包 final2 [C08] 与冻结记录 r3 [C09] 都没动。
- 审查方的封存判断已在送审前写定，摘要前 12 位 `7a0d15d5974c`；它不在本派发列出的路径里，不必找。

## 1 要读的

- 反驳 [C04]、附页 r4b、走查 r6、证据 r6 读全文；附页 r2b [C10] → r4b、走查 r4 [C11] → r6、证据 r4b [C12] → r6 可以用 `diff`。
- 需要时读 final2 代码树 `v1_3_final2\attempt2\v1_3_final2\code\` 里的被引行。
- 第 0 步核本派发旁原名回执以 `RESULT: PASS` 结尾、记的是收到的字节，并核 [C01]–[C14] 的摘要；不符就停下。不读任何真实收益或标签表，不打开名字含 `judgement` 的目录。

## 2 要回答的

1. 反驳 [C04] 哪一步不成立？若都成立，写 ACCEPTED；若不成立，给出具体触发条件与文件、行。
2. 你在 CL791 的“冻结记录与走查措辞”一项与附页理由一项：RESOLVED、PARTLY 或 NOT。
3. 附页 r4b 第 3、4 节（含监视规则的两个触发条件能否漏掉或误报）、走查 r6、证据 r6 有没有新的错，或与 final2 不符。只报有具体依据的。

## 3 交付

`CONFIRM2_CL793_CODEX.md`（英文，不超过约 300 词，第一行 `CONFIRMED` 或 `REVISE`），然后停下。不提新议题，不建议防御性改动。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md | 46d234119eb499841dbe84020aaf70a53b757c92bbeb2f4517e6f3326761e60a
C03 | sha | T5\cl792_cl739_gate_cl791\GATE_CL792_CL791_CONFIRM_r2.md | d9e4c281e12900b3948b2f0d16f4b1b05c4c824b7f83d9640b5ed7dbae9cb7ac
C04 | sha | T5\cl794_cl739_monitor_rule\REBUTTAL_CL792_WATCHDOG_START_r3b.md | c749d5ecab5df1ccd8623980956aa24bbbe577889a361f2acf27c4bda973832d
C05 | sha | T5\cl794_cl739_monitor_rule\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r4b.md | 3e0ca246258b761e393fe4d5e83d78597f363d275270a041afda31b4db94c47f
C06 | sha | T5\cl794_cl739_monitor_rule\WALK_ADDENDUM07_DELTA_20261130_r6.md | 98f3e59dd59761e58f5909e810676f0f0abcda59dd0139d6eea7c6b4735ba24e
C07 | sha | T5\cl794_cl739_monitor_rule\EVIDENCE_ADDENDUM07_DELTA_20261130_r6.md | 92b5c192897f5a1bf036427d95aebcb3aa4f82a618664cbcef4b13c21289fff2
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C10 | sha | T5\cl790_cl739_prelaunch_r4\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r2b.md | 5dc465457aa315865cb5c982c82fd3eb9a5a4983b42d882f4fe50274b68dc260
C11 | sha | T5\cl790_cl739_prelaunch_r4\WALK_ADDENDUM07_DELTA_20261130_r4.md | 8c5af594741cf7d101278a628c0b19667f7a3e924fd1cc89815b417504cafe6c
C12 | sha | T5\cl790_cl739_prelaunch_r4\EVIDENCE_ADDENDUM07_DELTA_20261130_r4b.md | 8d5384ce73b00ae394999945470cd26aed3abc60dbe6619b3135d106ce1fc1ff
C13 | sha | T5\cl792_cl739_gate_cl791\DISPATCH_CL793_CODEX_CONFIRM2_V13_FINAL2.md | 08ae4658eeda8265e0b064dcb4c4411e98b0205c4b3649e0c2d54252614dd9b3
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 10 | contains "DENY = re.compile"
```
