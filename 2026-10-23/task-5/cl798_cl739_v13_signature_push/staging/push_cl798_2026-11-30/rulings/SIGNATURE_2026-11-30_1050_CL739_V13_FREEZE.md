# 签字记录：植入信号对照 v1.3 冻结——07 冻结候选、设计页 r12、冻结记录 r3、审查方附页 r6（负责人 10:50）

级别 3 - 写错的代价是登记与冻结的不是负责人签字的字节，真实运行的解锁绑错文件；恢复途径是推送与签发解锁之前按下列摘要逐个核对。
Action: none
写于 2026-11-30 10:51，审查方。签字记在这里，不写进它所绑定的文件。

## 1 负责人原话

“签字：按以下确切字节签字冻结——07 冻结候选（覆盖 v0.14 以来的全部改动）、设计页 r12（覆盖 r9 以来）、冻结记录 r3、审查方附页 r6；对应部署包 final2（4fda9784…）。确认轮次到此结束。”

## 2 所绑字节（签字后在 PC 上重算，与负责人所写相同）

- 补充说明 07 冻结候选 [C01]。覆盖上次签字（11-29 01:06，v0.14 [C05]）以来 v0.15、v0.16、v0.17 的全部改动；冻结候选正文与 v0.17 [C06] 相同，只改标题、写于行、状态行与引证末行。
- 设计页 r12 [C02]。覆盖上次签字（r9 [C07]）以来 r10、r11、r12 的改动。
- 冻结记录 r3 [C03]，与审查方附页 r6 [C04] 一起签。真实运行的解锁键 `freeze_record_v1_3_sha256` 绑定冻结记录 r3 本身；附页靠本签字记录绑定。
- 对应部署包 final2 [C08]；包内 07 副本就是 07 冻结候选，解锁键 `addendum07_sha256` 要等于它的摘要。

## 3 随签字确定的事

- 确认轮次到此结束（GPT 一侧最后一次确认与把关：[C09][C10]）。
- 附页 r6 第 4 节的运行监视规则进入真实运行派发：恒等组排在有人值守的时段跑，执行方只读监视、停下报告，结束组进程由负责人手动做。
- 之后的次序：外部时间戳推送 → 签发解锁 → 真实运行派发。

```claims
C01 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C02 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r12.md | 31975e3d12aa1218f7ae6003f1b3bf8b338fd63e50d3ec0b5095cdb331284ecb
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C04 | sha | T5\cl797_cl739_gate_cl796\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C05 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_14.md | c91eac73298f768367a821152924504f3f1ef743d9e5bb143cd07c5c433f3592
C06 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_17.md | f33459d60ecb5c21a42e2f69de074a3eec212999a19de69fbc575905bce87fed
C07 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r9.md | 13906004a6463b4a47c92f51269928591c719c368983c1e790ded66cdc78e7d4
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C09 | sha | T5\cl795_cl739_gate_cl793\CONFIRM3_CL796_CODEX.md | 6fe562ff6edcef1b6135479db1da1fd418d26c54d3300ab675d953ef259ff3cd
C10 | sha | T5\cl797_cl739_gate_cl796\GATE_CL797_CL796_CONFIRM.md | e9992432c96e52cb3e5b08969291ce9e976df24157207bc7b61bcb6013536cd0
```
