# Review request: step-2 formal chain, package 1 (code review, round 1)

> 中文摘要：请复审正式执行链的第一批代码。
> - **包含**：
>   - 训练器 v7、产物校验 v7；
>   - 批次 E 的判定工具（U 批准、门槛与分类、Q 网格锁定、E-det）；
>   - 学习率选择；
>   - boundary v16、run v16、E 专用入口；
>   - 调度器 v18（失败后核验并暂停）。
> - **不包含**：暂停状态的端到端路径（supervisor、accept、common），这部分在第 2 包；调度器 v18 在它完成之前不部署。
> - **测试**：全部在实验室服务器上运行，并隐藏 GPU。在最终文件上统一重跑了两次：`fin0440`，以及 stage18 连跑 5 次的 `st0540`。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), written 2026-11-10 overnight under the user's delegation (`POST_20261109_STEP2_PREP_V1/USER_OVERNIGHT_DELEGATION_20261110_V1.md`), relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only code review. Do not run training, connect to the server, or modify any file, the contract, the preregistration or any policy. Nothing in this package has been deployed.

**Design basis.** The implementation follows `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V5.md` (`64c923b4…72d3`) and `DELEGATED_DECISIONS_V5.md` (`ea07d1aa…5158`), which closed with your round 8 PASS. Where the code departs from the design text, the spec says so and gives the reason (see "Decisions" below).

All paths are relative to `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/`.

## What to read

1. `PACKAGE1_SPEC_V1.md` (overview), `C2_TRAINER7_SPEC_V1.md` (trainer v7), `STAGE18_SPEC_V1.md` (stage v18).
2. `SELF_CHECK_PACKAGE1_V1.md`: the case tables, and the eight problems found and fixed before this request.
3. The code:

| File | SHA-256 | Derived from |
|---|---|---|
| `formal_s6_train_v7.py` | `2709a294b249c58a5cbb21eed3a6cc3a790a59dc4b15a22b64e3f72a0af0a950` | trainer v6 (imports its unchanged parts) |
| `stabilization_artifacts_v7.py` | `6d063e3f859b160eb846878ce65525261ca002e8e3f710f4822c93f5f876d0d0` | artifacts v6 |
| `u_approval_check_v1.py` | `68730e6e0e7d7f4fe295edb6c72ddf0cac88aed5db9b21c662cdb5d91428d3dd` | new |
| `eng_gates_v1.py` | `49f5735a867e55f3211fa9557fd014a63a1862bfd8abe261c3bb31c6ffb5a350` | new; same input checks as section 3.4's `diagnostic_gates` |
| `lock_q_grid_v1.py` | `4f5e1c85fedd30d43a4901e80e9c086c320f8b1e4f84016f7ca411bbc744d0b9` | new |
| `edet_report_v1.py` | `88896925b513ec0a2875580e182809756410ec551274dea59286de8b9e569fb8` | new |
| `select_lr_v1.py` | `39ceeaa10f3fc5b7c6098ca074c0db36bdb425de0e8a0f69babb9ff3b9b9c6b4` | new |
| `formal_training_boundary_v16.py` | `c6a497521fb00c6674ac3d46dcf3101e2bdd214fb08447b6a51420c3bc36ad3e` | boundary v15 |
| `formal_training_run_v16.py` | `36ed91f35d2aad5b08e5045cc62a9550c8cb12519c6d9878f4dad89da27d30d7` | run v15 |
| `formal_eng_coverage_run_v1.py` | `156c93814379ba43bda180c5d0cf088da3539dae291f1127474d82fec4049696` | diagnostic entry v1 |
| `a4_remote_stage_v18.py` | `66f9468c6cc555e6332f5966413190d0d507ea34baa638bf7c28d01aba6ac397` | stage v17 |

The v15→v16 boundary and run diffs and the v17→v18 stage diff are small. Trainer v7 and artifacts v7 are best read against v6 (`POST_20261108_RAW_STAB_DIAG_V1/formal_s6_train_v6.py`, `POST_20261108_DIAG_BATCH_V1/DRAFTS_V1/bundle/stabilization_artifacts_v6.py`).

## Decisions taken under the delegation (please check each)

1. **Impossible norm values.** An FP32 total norm that is NaN or -inf, or an FP64 norm that is not positive, while every gradient element is finite, is classed OTHER (`invalid_total_norm`), not NUMERIC. It cannot come from correct arithmetic, so it stops and is reported rather than counted as learning-rate instability.
2. **Order of work.**
   - Run v16 lands together with boundary v16.
   - The formal gate stays closed in boundary v16 and becomes boundary v17, written against the step-2 registration's format. Batch E needs only `common_gate` and the new closure.
3. **E alarm.** The E alarm follows D3's text, "from the 4th scheduled evaluation (update U/5) on": a pair whose first point is the 4th evaluation counts. Section 3.4's "after update 3,840" stays the diagnostic rule.
4. **Authorization key.** Batch E uses the `calibration_pilot` key with purpose `engineering_coverage_E`, as the diagnostic batch did.
5. **C7 recorder table, corrected to the code.**
   - Trainer v7 writes a step row only after the update has passed every check, and the recorder buffers rows until a flush. So the design's "one more failing-step row" cannot occur.
   - What can occur is fewer rows after an I/O failure. That is accepted only when the record is OTHER and shows the loss (an `io_error` kind, or a flush recording error).
6. **Run-written records.** worker_finalization and parent_acceptance records carry class OTHER with a kind from the same mapping as trainer v7.

## Server evidence

Two consolidated runs on the laboratory server. CUDA was hidden, and suites ran one at a time.

| Run | Suites | Result | METHOD_RECORD.json | MANIFEST.sha256 |
|---|---|---|---|---|
| `fin0440` | rules 5, select 1, engentry 5, stage18c 1, trainer7f 6, artifacts7 5, trainer7b 6 | all OK | `221ea137…5f22` | `af4a61ce…2da3` |
| `fin0440` | stage18 | 8 of 9: the timing race below | same | same |
| `st0540` | stage18 ×5, on the final test file | 5 × 9 OK | `c0195906…8312` | `f8646262…9a4e` |

- **Manifest scope.** The `st0540` manifest pins every submitted file exactly. The `fin0440` manifest pins the same bytes except `test_stage18_scheduler_v1.py`, which was fixed after `fin0440`.
- **The stage18 failure in `fin0440`.** It was a test race, not a scheduler fault.
  - The test assumed that r1 would be admitted before r0's 0.5 s failure.
  - On the busy server, the scheduler's state write, which is fsynced after each admission, took longer than that. r0 had already failed when the next admission came, so the scheduler correctly paused and kept r1 out.
- **The fix.** The fake child now fails only after r1's directory exists, which the scheduler creates at admission. Where the order of failures matters, the other failure comes 2 s later. The stubborn-leader case now accepts the correct pause of an unadmitted r1.
- Final test file SHA: `032d438812c75761c085c1dbf80542ec41d0e7ac57851aeaf2c96165d98872fe`.

Earlier runs passed the same suites on the same code under test; only test-infrastructure files differed. Their records stay in `SERVER_TESTS/` and are listed in `WORK_LOG_V1.md`. During the night several SSH sessions dropped while the VPN was half down. Suites that were cut off were rerun, and none failed on the code.

## Please review

1. Do trainer v7, artifacts v7 and the rule tools implement the design and the D3/D4 text correctly, with no check weakened against v6, v15 or v17?
2. Are the six decisions above acceptable? For any you reject, which reading should apply?
3. Does stage v18's failure classification and pause match C4? It is not deployed before C4b.
4. Anything else blocking in the listed files.

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the file, the line or section, the reason and the fix.
