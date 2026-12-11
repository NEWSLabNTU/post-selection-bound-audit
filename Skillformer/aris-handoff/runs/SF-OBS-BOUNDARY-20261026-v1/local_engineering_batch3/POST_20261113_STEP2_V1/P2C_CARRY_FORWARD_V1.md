# Package 2c (E-nf): carry-forward after code review round-2 PASS (2026-11-14, Taipei)

中文摘要：
- 第 2c 包代码复审第 2 轮 PASS（CODEX_REVIEW_ATTEMPT28，输入 5e029402…）。冻结清单 P2C_FROZEN_SHAS_20261114.txt（21 个 .py 文件）：
  - 入口、准备工具、stage v21；
  - 执行链 v27 九个文件，生成脚本；
  - 测试、夹具、走查、运行器。
- 这次通过只批准代码，不批准任何服务器动作。每次 E-nf 动作都要单独批准、单独复审；按设计，正常情况下要等批次 E 全部结束才做。
- 下面几条要带到后续工作。

1. **Runner wire fixture before the first real E-nf readback** (round-1 NB5, round-2 NB6). Extend a local fixture through runner v27 `validate` and accept v18 for an E-nf terminal envelope: the stage-1 readback wire, not only accept_runs. This must be done and reviewed before the first real E-nf readback action.
2. **Deadline wording** (round-2 NB2). Self-check V2 section 2 says that on an EnfDeadline the references are gone. That is stronger than Python guarantees: while the uncaught deadline propagates, its traceback can keep the helper frame, and with it the model, alive until the exception is released or the bounded child exits. B1 is not affected, because no later target is evaluated. The reviewed file is kept as sent; this note is the correction.
3. **Disclosed limits stand** (self-check V1 section 5): the tests do not demonstrate the GPU path, the scheduler's run-one for E-nf, or the full readback route. The first real E-nf action is that demonstration.
4. **When E-nf runs.** E-nf needs, in this order:
   - batch E to finish;
   - the registered Q lock;
   - settled evidence on every row of the locked path, or a pinned EVALUATE_AS_IS record for each row with an outstanding obligation.
   It also needs the plan folder's upload PASS from chain s2e.
