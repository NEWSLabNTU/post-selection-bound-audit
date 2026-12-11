# Amendment v5.4 (2026-11-12): certified completion of the original batch's readback

中文摘要：
- **起因：** 原批次 a4_diagb_task_1109 在服务器端已正常结束：监督进程终态为 COMPLETE，批次终态为 BATCH_TERMINAL，批次结果文件已写出，18 条证据都已取回。但 readback 判为 UNRESOLVED，原因有两点：
  - 旧版 v14 看门狗在 term 截止时没能写出 watchdog.json，它的写入时限已过；
  - readback 自己的进程清点中有 2 个无法归类的进程。

  远端规则要求 watchdog.json 存在，所以以后任何 readback 都不可能得到 COMPLETE。
- **修订：** 新增"认证验收"。验收器 COMPLETE 路径上的其余检查原样执行，包括监督进程自己的清理清点；只把两项证明换成 readback 之后新做的一次只读探测：
  - 看门狗记录 → 探测中已没有看门狗进程；
  - 清点为空 → 探测中没有该任务的任何进程。
- **影响范围：** 分类器只在认证记录存在、且全部检查通过时，才把原批次 readback 当作 COMPLETE。amended_state 和启动前提相应接受"已认证"。用户已授权（"1"，2026-11-12 约 08:05 台北时间；认证记录写于 08:08:53；随后用户说"要，请你自主推进，不用问我"）。fable-5.2 复审第 1 轮 PASS（API_REVIEW_ATTEMPT3），非阻断第 1、2、4、5 条已改，见 original_certification_v1 与 amended_state_v1。
- **实测：** 认证通过。分类结果：L 出局（lraw1003 非有限梯度；lout1003 超出输出预算），Q 待定（qraw1001 PASS），下一步为 NEXT_ATTEMPT(qraw1002, 1)。
- **一个先前的错误：** 第一版认证没有补上验收器生成的逐条核验行，分类器因此对每条 run 报证据错误，曾一度得出 STOP_3_4_3。已修正，原错误结果保留为 STATE1_BEFORE_FIX.json。

## Change

- `original_certification_v1.py` (new; RERUN_V1, copied byte-equal into RERUN_V1_241):
  - `full_check(ctx)`: the conditions listed in its docstring;
  - `light_check(policy)`;
  - `certified_acceptance(ctx)`: the v14 acceptor's COMPLETE path with the two proofs replaced;
  - `create <probe>`: writes `POST_20261108_DIAG_BATCH_V1/ORIGINAL_READBACK_CERTIFICATION_V1.json` once.
- `classify_attempt_v1.py`, for the original readback only: if the outcome is not COMPLETE and a record exists, `certified_acceptance` must pass. The classifier then uses its verified rows and per-run files, and reports outcome COMPLETE with `certified_completion`. Otherwise the code path is unchanged.
- `amended_state_v1.py`: the original-readback prerequisite also accepts `light_check(policy)`. The full check then runs inside the classification, before any decision.
- `a4_action_common_v24.py`, `dependencies` (launch prerequisite): "original readback COMPLETE and task RELEASED" or `light_check(policy)`. The inventory lists the new module in both namespaces.

## Not changed

Run classes, gates, selection rule, §3.4, the preregistration, the contract, every other acceptance check, and the policy entries. The original readback entry stays as recorded (UNRESOLVED) and the original task's occupancy stays as recorded. The certification is a separate pinned record checked at each use.

## Evidence

- `POST_20261108_DIAG_BATCH_V1/ORIGINAL_READBACK_CERTIFICATION_V1.json`: `a84c8379…1d47`; post-readback probe `s243p_cert1` (no `a4_diagb` process).
- `RERUN_V1/BATCH_CLASSIFY_ORIGINAL_20261112.json`: the original-site classification.
- `RERUN_V1_241/BATCH_LIVE/STATE1.json`: the live mixed-site amended_state, NEXT_ATTEMPT(qraw1002, 1). The earlier wrong output is `STATE1_BEFORE_FIX.json`.
