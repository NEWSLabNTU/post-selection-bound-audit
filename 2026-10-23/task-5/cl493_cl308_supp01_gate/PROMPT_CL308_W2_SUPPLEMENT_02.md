# CL308 第二波补充 02：对补充 01 第 6 节三件事的裁定

写于 2026-11-22 16:08（UTC+08:00）。接收方：交付 `cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_SUPPLEMENT_01.md` 的会话（CL308）。

不使用任何工作流 skill，不使用子代理，不做多代理编排。

补充 01 的交付已审阅通过，新启动器（`15cb1742…`）照现状继续等待，不做任何改动。审查方记录：`cl493_cl308_supp01_gate\GATE_CL308_W2_SUPPLEMENT_01.md`。

1. **删除 `wave1\fetched\final`：** 记为违规，不作补救。目录当时为空，随即被重新取回，权威文件在 241 上。不需要再做什么。
2. **计划第 7 行的 `d4d6a83d…`：** 审查方已查明。它是 CL436 dev27/dev28 里的 `womdr/receipts.py`（见 `cl436_womd_reader_implementation\exec\stage\dev28.tar.sha256` 第 62 行）。计划写于 11-22 00:52，当时它是现行版本；01:03 CL436 补充 06 改了该文件，现为 `458b06fa…`。所以那一行写时为真、现已过时，不是错摘要。**不要出勘误，不要改计划。** 在 `REPORT_CL308_WAVE2.md` 里写一行说明，两个摘要与该行行号都由脚本从上述文件读出。
3. **换来源重跑的摘要核对：** 按已披露接受，不重做。
4. **接下来：** 照常审阅 K 到 pin check 的回执。启动器写出 `DECISION.json` 后，第一时间回报它的全文，以及 `plan_W2B.txt` 的 SHA（START 时应为 `2474462f64843df53d889676f496056bab088b0be531642e21fb53504a257ea7`）。若写的是 NO_START，停下报告，不自行重新上膛。

核对纪律 v1 照常适用（`T5\cl486_projection_sign_v0_4\DISPATCH_CHECK_DISCIPLINE_v1.md`，`cdb9750d…`）。
