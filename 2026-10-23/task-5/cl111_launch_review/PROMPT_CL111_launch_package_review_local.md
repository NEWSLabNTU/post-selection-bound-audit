# CL111：正式 v3 启动材料的跨家族复审（组包 + 一次 API 调用）

工作目录 `D:\Codex\2026-10-23\task-5\`。新建 `cl111_launch_review\`，所有新文件只写在这里。只做本地工作，外加一次 OpenAI API 调用；不连服务器，不修改任何现有文件。

## 0. 前置核对（任何一项不一致就停下报告）
- `cl107_formal_v3\FINAL_SHA_CL107.txt` 的 SHA 为 `8727d8b50d2022ddd4d260ef05c2622a1679efe46bc1cbffa509c03e618fdc40`，清单里列出的文件逐个复算，必须全部一致。
- `cl107_formal_v3\LAUNCH_CHECK_VS_PRERUN_S02.json` 的 SHA 为 `a9ca005b…`；`FORMAL_RUN_APPLICATION_v3.md` 为 `1fae13df…`；`GATE3_SIGNOFF_RECORD_v3_DRAFT.md` 为 `00048604…`；`T8_ROOTS_V3.json` 为 `243a50ae…`；`run_formal_v3.py` 为 `4699149a…`。

## 1. 组包：`LAUNCH_REVIEW_PACKET_v1.md`（英文）
全文附件要原样贴入，标题行写 SHA。摘录要在每行前加 `NNNNN| ` 行号前缀，并在包里说明这是对摘录所做的唯一改动。

**A. 背景与范围说明（自写，不超过 25 行）**
- 这是 AutoBot 正式训练（单卡，100 epoch，预计 3 天以上）启动前的最后一次复审。它审的是**最终启动材料内部是否一致**，以及是否存在会让训练事后作废的缺陷。
- 以下事项用户已经裁定，**不在本轮范围内**，只能指出它们在实现上的不一致：
  - 顺序 A：`plan_2026-10-31_first_training\RULINGS_2026-11-08_1100_order_D1.md`；
  - workers 4：`RULINGS_2026-11-08_1104_workers4.md`；
  - 诊断口径 D-b 与 P-a；
  - 等价补充的内容：已签字，见 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`。
- 这些已经经过跨家族复审：等价补充、预跑工具、配置 diff（`cl108_cross_review\cross_review_06`、`cross_review_07`）；训练顺序（`cl110_order_review`）。
- 执行方报告过两件事，原样写进包里：
  1. 启动核对第一次运行时，`inputs.workers-ruling.sha256` 被记成了 `"d"`。判定本身没受影响；改了一行后重跑，第一次的输出保留为 `LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json`。
  2. 把 stdin SHA 写进 runner 的辅助脚本放在 scratchpad，不在交付目录里。如果重新运行 `make_run_formal_v3.py`，`EXPECTED_STDIN_SHA` 会回到 `PENDING`。

**B. 全文附件（都在 `cl107_formal_v3\` 下，除非另行注明）**
1. `FORMAL_RUN_APPLICATION_v3.md`
2. `GATE3_SIGNOFF_RECORD_v3_DRAFT.md`
3. `DEVIATION_TRAINING_ORDER_A.md`
4. `LAUNCH_CHECK_VS_PRERUN_S02.json`
5. `LAUNCH_CHECK_VS_PRERUN_S02_run1_SUPERSEDED.json`
6. `check_launch_vs_prerun.py`
7. `WORKERS4_RULING_BINDING.json`
8. `run_formal_v3.py`
9. `T8_ROOTS_V3.json`
10. `FORMAL_CONFIG_v3_DRAFT.json`
11. `CONFIG_DIFF_v2_TO_v3.json`
12. `DIFF_CL107_r8_part2.diff`
13. `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md`：只贴正文和第 6 节，附录 A 等价表不贴，注明它的 SHA，并注明已与 `EQUIVALENCE_TABLE.md` 逐字节核对一致
14. `plan_2026-10-31_first_training\RULINGS_2026-11-08_1100_order_D1.md`、`RULINGS_2026-11-08_1104_workers4.md`
15. `cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md`
16. 摘录：`cl98_server_test_d0_tools\cl99_formal\job_formal.py` 中受控停止、checkpoint 保存与 lineage、预算核对、身份与曝光验收（`acceptance` 及其调用的 `*_problems` 函数）的相关段落。每段写明行号，总长不超过 400 行；放不下就写明删去了哪些行。

**C. 问题（原样写入包中）**
> You are an independent reviewer from a different model family. Cite file + line for every finding; label [BLOCKER] (must fix before launch), [MAJOR], [MINOR]. Out of scope: re-arguing the user's rulings listed in section A; only implementation inconsistencies with them are in scope.
> L1. Consistency: does every value and every SHA agree across the application v3, the gate-3 record, the runner, the roots table, the entry config, the config diff and the launch-check output? List any mismatch.
> L2. Launch check: can the workers-ruling path accept anything it should not (a different prerun, a stale verdict, a changed ruling, a changed config/root/source binding)? Is the run1 superseded output and its one-field bug fully explained by the diff?
> L3. Reproducibility of the launch material: given that the stdin-writing helper is outside the delivered folder, is the binding of runner ↔ stdin still verifiable and sufficient? What minimal fix, if any, before launch?
> L4. Anything that could invalidate a multi-day run after the fact: checkpoint/lineage/budget handling, primary-checkpoint rule, controlled stop and resume rules, the pre-specified order-A diagnostics (timing, population, no post-hoc choice), and the acceptance checks the job will run at the end.
> L5. Is the signed addendum's signature record adequate (the signer's time field was a placeholder "HH:MM"; the reviewer recorded the message send time with a note)?
> End with: BLOCKERs (or "none"), then one paragraph: may the user sign gate 3 and approve the launch?

## 2. 发送与存档
发送方式与 `cl108_cross_review\cross_review_06\request_meta.json` 相同：模型 `gpt-6-astra`，Responses API，`reasoning.effort = xhigh`；只发一条 user 消息，内容就是包的全文。API key 只从环境变量读取，不打印、不写入任何文件。只调用一次，失败就停下，不重试。
存档放在 `cl111_launch_review\response_01\`，文件为 `request_meta.json`、`response_raw.json`、`response.md`、`SHA.txt`。

## 3. 交回
- 包的 SHA 和附件清单；
- `request_meta.json` 原文；
- `response.md` 原文，不总结、不筛选。
