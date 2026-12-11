# CL764 派发：冻结前 GPT 一侧最终差异审阅——v1.3 r2 → r3（补充说明 07 第 3 节的实现）、07 v0.14 → v0.15、设计页 r9 → r10、走查与证据增量（给 Codex）

级别 3 - 写错的代价是冻结一份与 07 不符的读数代码或一条不能核的条文，真实运行只有一次；恢复途径是本审阅与负责人签字之前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-29 09:46，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL761_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl764_final_diff_review\REVIEW_CL764_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 要读的

- 代码：r3 新模块 `supp07.py` 全文 [C03]；r2 [C04] 与 r3 [C05] 的 `run_planted.py` 只看差异；新测试 [C06]；需要时可读 r3 树里被调用的 `stage0.py`、`planted.py`、`report.py`、`core.py` 相关函数。
- 条文：07 v0.14 [C07] → v0.15 [C08] 用 `diff`；v0.15 第 3 节与第 5 节第 7 项读全文；05 冻结版 [C09]。设计页 r9 [C10] → r10 [C11] 用 `diff`。
- 记录：冻结记录候选 r2 [C12] → r3 [C13] 用 `diff`；执行方交付 [C14] 与演练摘要 [C15]；审查方把关记录 [C16]；走查与证据增量 [C17][C18]。
- 第 0 步核回执与 [C01]–[C18] 的摘要；不符就停下。不读任何收益或标签表；`rehearsal_r3_fetch` 里的合成读数文件可读。

## 要回答的

1. `supp07.py` 是否逐项实现 07 v0.15 第 3 节第 1–9 项：表与级别、窗内中心化、成对、两种聚合、三系统算术平均、999 个独立流参照与登记抽次、g/h 与分位（第 7 型）、第 6 项、第 7 项（任意两窗版身份、窗口尺度）、第 8 项（先平均带符号 β 再分支、参照同规则、各无定义分支）、第 9 项。指出任何不符，给文件与行。
2. 恒等运行这条路径上有没有会在已用真实读取之后让恒等组失败、且有具体触发条件的路径（审查方已知一条：写新文件在 try 之外，见把关记录）。只报有具体触发条件的；不建议没有触发条件的防御性改动。
3. 07 v0.15 与设计页 r10 的改动有没有新的错、与 05 或 v1.3 r3 的矛盾；第 5 节第 7 项四支与设计页结果表是否互斥且覆盖。
4. 走查与证据增量有没有漏掉 07 或 r3 带来的、真实运行里会用到的行。

## 交付

`REVIEW_CL764_CODEX.md`（英文，不超过约 400 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 指出文件与行；然后停下。不提新议题，不建议新增读数（负责人已定“此后不再加读数”）。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl761_supp07_v0_13_confirm\CONFIRM_CL761_CODEX.md | 264a38d70caf8d023ae16ba56c692c6f26d4a951da3a1f10c3de3b597b66afd6
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\supp07.py | 954526070faebf0b8ec706847e0e6c18ef17606157d5c93fc2c45ce4ad408277
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r2\code\cl162\run_planted.py | 4284b00de341d3b4c036205d7d67557d815d1620f11391726d7c2d60ea4db4bb
C05 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\cl162\run_planted.py | b330a086ec807632f392aa6005ccc6ec4ba987d473f6a9bf44c9098818c2693b
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r3\code\tests\test_cl739_supp07.py | 7e6c5fc19069ef42f1553567ff6c1e19aa7c923839eba92ae956e12c002b064d
C07 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_14.md | c91eac73298f768367a821152924504f3f1ef743d9e5bb143cd07c5c433f3592
C08 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_15.md | b35d9ee7decf14fa56dac929271632339d8ba18f392a5de42fa4b94db9b74438
C09 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C10 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r9.md | 13906004a6463b4a47c92f51269928591c719c368983c1e790ded66cdc78e7d4
C11 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r10.md | 5a2e928dea990b84ff6791d23f0c075c95184cd309cf49e939506c8d9a8e919c
C12 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE_r2.md | 7dc698925f59a51107d6f227d0860f9f2379472195845523732e4f8b5a72076d
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE_r3.md | 828f02c6a39a1bccdac51e466cae53177356f04ecf7c081b585faf2f449d3692
C14 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP07_CL739.md | 62ec50343ff9f4ad65d2c75e26476d4c06cf190073f98b378fcacbca06783b37
C15 | sha | T5\cl739_v1_3_and_stage0_dispatch\REHEARSAL_SUMMARY_CL739_SUPP07.md | 7b9432e6fdb3c742d32f549755ea89dc0132add96d979f4322d16b23fec1650d
C16 | sha | T5\cl763_gate_supp07_delivery\GATE_CL739_SUPP07_DELIVERY.md | 6c9fb23488139de9a4d848d65672c087cb62d1dff72c0a0f09744cd61f9ded4a
C17 | sha | T5\cl763_gate_supp07_delivery\WALK_ADDENDUM07_DELTA_20261129.md | 600f452fa79610a1a63c4d6aef2b764a9d273a5945431bb971e7832fdcd937dd
C18 | sha | T5\cl763_gate_supp07_delivery\EVIDENCE_ADDENDUM07_DELTA_20261129.md | 261b9aaf15741dee3fa3a8d8da17f0951109d723d7253c68e66ab63eace21448
```
