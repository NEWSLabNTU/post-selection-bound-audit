# CL778 交接：植入信号对照（补充说明 07 / CL739 v1.3）这条线，交给新审查会话

级别 1 - 写错的代价是新会话带着错的前提去冻结 v1.3、签发解锁；恢复途径是本文件每条事实都绑了原件，新会话以原件为准。本文件不批准任何运行。
Action: none
写于 2026-11-29 23:33，旧主审查会话，skills 发布 `T5\cl635_skills_release_active`。收件：负责人新开的审查会话。

## 1 为什么交给你

原审查会话最后的文件是补充 08 r2 与它的建议记录 [C01][C02]（11-29 10:16），之后没有新文件，负责人找不到它。负责人 23:31 把这条线交给旧主审查会话；旧主会话上下文太长，写了补充 09 r2 [C03]（同目录无 r2 的那份被提交检查拒绝，未发出，作废） 处理当前停点，其余交给你。

## 2 现状

- 07 草稿已到 v0.17、设计页 r12 [C04][C05]（补充 08 r2 的建议记录写明 v0.16 第 3 节第 9 项要改成 v0.17）。负责人 01:06 签过 v0.14 与 r9；v0.15 起各版是否签过，先查台账原话再说，不要推断。
- 执行方交了补充 08 的本机部分 [C06] 与 241 停点记录 [C07]：三项主检查在 241 上通过；07 时限在 `nohup` 启动下不触发，P28 卡住。旧主会话的补充 09 [C03] 要求出 r5，性质是“07 阶段无论在做什么都按时结束”，包括持有 GIL 的 C 层挂起。补充 09 等负责人发出。
- 241 上 r4 卡住的三个进程（857328 等）由负责人自己结束。

## 3 你接下来的顺序

1. 把关 r5 的交付（读全文、241 原始输出、与 r4 的差异；第 1 条性质的必须失败用例是否真的会失败）。
2. 走查与证据清单的 r2（绑定最终部署包、签字的 07 与时间戳；证据清单里“差小于 1e-12”只对槽位成立，动作对约 1.9e-12，见把关 CL764 [C08]）。
3. GPT 一侧对 r3 → r5 的最终差异确认。
4. 负责人签 07（最终版）、设计页与 v1.3 冻结记录；推送；签发解锁；真实运行派发（第 3 级，走 pre-launch-gate）。

每一轮先调用 research-core；取文件夹编号前先列现有的 `cl7xx_*`（今天 cl767、cl768、cl773、cl775 都撞过号）。

```claims
C01 | sha | T5\cl768_gate_cl764_review\PROMPT_CL739_r2_SUPPLEMENT_08_R2.md | 49dc3ab54dbd01cc0de4542a23d819ddd8702783126f0a3c5481aaad62100a12
C02 | sha | T5\cl768_gate_cl764_review\RULINGS_2026-11-29_1014_supp08_order.md | e64184cf5b5bb475e648eee3e42b5e092fe40837c6d32d890ca0658782dad8ff
C03 | sha | T5\cl778_cl739_supp09_and_handoff\PROMPT_CL739_r2_SUPPLEMENT_09_R5_TIMEOUT_r2.md | a27d276bc2f958093101ae7401f76d0650fb6463221b14a29d56a351bd2666d0
C04 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_17.md | f33459d60ecb5c21a42e2f69de074a3eec212999a19de69fbc575905bce87fed
C05 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r12.md | 31975e3d12aa1218f7ae6003f1b3bf8b338fd63e50d3ec0b5095cdb331284ecb
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP08_CL739.md | 0cf2655c1c9f48614f554885c3345b6895f78148d522dbfd37f6cc1840432590
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\STOP_SUPP08_241_CL739.md | 9676cc558ececc006b5102605ac9a30fa7b23cafb168b507e89f19069993da14
C08 | sha | T5\cl768_gate_cl764_review\GATE_CL764_CODEX_REVIEW.md | e7e11e9e7ab85d9eb1060f8ef582e594672fa8cc0157455b73829bb8aa14a9df
```
