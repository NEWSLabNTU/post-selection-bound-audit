# C2: trainer v7 (implementation spec, v1)

> 中文摘要：这是正式执行链的第一步，训练器 v7。
> - **改动**：
>   - 非诊断请求必须显式写明 attention，学习率必须属于 gate 给出的登记列表；
>   - 失败记录新增三个字段，说明失败类型（数值失败分 5 种，其他失败分 8 种）和证据；
>   - 成功结果新增训练起止的墙钟时间，供 E-det 计算吞吐。
> - **不变**：训练的数值计算与 v6 完全相同，同配置逐位一致。诊断请求的处理也和 v6 一样。
> - **顺序调整**：run v16 推迟到与 boundary v16（C1）一起做，因为正式请求要先通过新的 gate 才能跑通。
> - 测试全部在服务器 CPU 上运行，不占用 GPU。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5, 2026-11-10 overnight, under the user's overnight delegation (`POST_20261109_STEP2_PREP_V1/USER_OVERNIGHT_DELEGATION_20261110_V1.md`). Design source: `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V5.md` (Codex review rounds 1–8; the package closed with round 8 PASS). This step covers:
- design section 3, C2 (trainer part);
- the trainer part of C3 (failure classes);
- the E-det timing fields (section 2, item 4).

## Files

| File | Role |
|---|---|
| `formal_s6_train_v7.py` | trainer v7 |
| `test_trainer7_v1.py` | server CPU tests, suite `trainer7` |
| `run_server_tests_v2.py` | the reviewed uploader v1, imported unchanged, with this folder and suite added |

## What changes from trainer v6

1. **Request resolution (`resolve_request`).**
   - Diagnostic requests resolve exactly as in v6. Two new refusals: an `attention` that conflicts with the variant, and a `registered_learning_rates` field.
   - Every other request must:
     - name `attention` (`standard` or `qk_rms`) explicitly;
     - not claim `diagnostic_observation`;
     - carry `registered_learning_rates`, the list the gate admitted for this run: the frozen grid, or the approved E plan.
   - `learning_rate` must be in that list, and the list must lie inside the union of all step-2 branch grids: {1e-5, 3e-5, 1e-4, 3e-4, 1e-3}.
   - The hard-coded v6 grid (`[1e-4, 3e-4, 1e-3]`, joint `[3e-4]`) is gone. The L branch needs 1e-5 and 3e-5, and the joint arm's rate depends on the branch.
   - This closes the round-4 point that v6 silently fell back to standard attention when no variant was given.
2. **Failure classes.** The failure report has v6's keys plus `failure_class`, `failure_kind` and `failure_evidence`.
   - **NUMERIC** comes only from the five registered fail-stops, as `NumericFailure`, a `BoundaryError`. Exit codes and messages are unchanged.
   - **OTHER** comes from everything else, with an exact kind:
     - time or authorization limit;
     - interrupted;
     - GPU OOM;
     - host OOM;
     - I/O;
     - impossible norm value;
     - configuration or contract;
     - other exception.
   - **Evidence** always holds `update`, `phase`, `check` and `tensors`.
     - Gradient and post-update failures name every non-finite tensor, with its counts.
     - V0 failures give the non-finite record count.
   - If classification itself raises, the report says `OTHER` / `other_exception` / `classification_failed`, and the original exception is still the one raised.
3. **V0 evaluation.** The arithmetic is the same as `formal_s6_train_v2.evaluate` (tested bitwise). It also counts records with a non-finite prediction.
   - Either a non-finite prediction or an overflowing ADE gives `nonfinite_v0_prediction`.
   - At step 0, no step-0 row is written. This matches design C7's missing-file table: a step-0 failure with no step-0 row can still be `FAILED_ACCEPTED`.
4. **Timing.** Success adds `training_started_at_utc` and `training_finished_at_utc`, wall-clock UTC times bracketing the training loop. They start after the step-0 evaluation and end before finalization. E-det computes throughput from them on one shared wall-clock window.

## Decisions taken under the delegation

- **The FP32-NaN and FP64-not-positive norm states are `OTHER/invalid_total_norm`, not NUMERIC.**
  - With every gradient element finite, these states cannot arise from correct arithmetic. They would point to a kernel or memory fault, not a training instability.
  - Under design D3 rule 5 and section 2, item 3, an OTHER failure without OOM or disconnect evidence stops the batch and is reported. A numeric stability failure would instead switch the Q grid.
  - Counting a hardware or kernel fault as evidence against a learning rate would be wrong for the science, so it is kept out of the numeric class.
- **Run v16 moves from C2 to land together with boundary v16 (C1).**
  - The design's run-v16 test ("a formal request with a recorder and no diagnostic variant runs through") needs a gate that accepts `attention` and `registered_learning_rates`, and that gate is boundary v16.
  - Building run v16 against boundary v15 would produce a version that cannot pass its own test.
  - This changes the order only. No obligation is dropped.
- **Server tests run with CUDA hidden.**
  - The diagnostic batch is waiting for GPU memory and its post-load check is sensitive to every MiB. Test runs must not take GPU memory.
  - CUDA-path behaviour (AdamW `step` on the CPU) is v6 code, already tested on the GPU, and unchanged here.

## Tests (`test_trainer7_v1.py`, server CPU)

| Test | What it shows |
|---|---|
| `test_request_resolution_table` | 23 accepted or refused requests (attention, registered list, universe, duplicates, types, head, diagnostic rules). Refused requests stop before `build` and before any failure record. |
| `test_formal_standard_equals_v6_without_variant` | A formal standard request is bitwise equal to v6 without a variant: state, result, recorder rows and rolling snapshots, with and without a recorder. |
| `test_formal_qk_rms_equals_v6_diagnostic_Q` | Explicit `qk_rms` trains exactly like v6's Q variant and differs from standard. |
| `test_diagnostic_variant_L_equals_v6` | The diagnostic path is unchanged. |
| `test_rescale_path_equals_v6` | The FP64 fallback (FP32 norm overflow, finite elements) is bitwise v6's. |
| `test_key_set_is_v6_plus_three_and_messages_kept` | The failure-report key set is v6's plus the three new keys. Values and messages are equal to v6's. |
| `test_numeric_kinds` | Loss; gradient element, by tensor name and count; FP64 norm; post-update parameter, by name. |
| `test_v0_prediction_kind_at_validation_and_step0` | A scheduled validation with 1 of 6 records non-finite, and a step-0 failure with no step-0 row. |
| `test_other_kinds` | Every OTHER kind, including the caller's check, a callback raising a budget message, OOM (GPU and host), disk full, an impossible norm, a configuration error, and a generic exception during the FLOPs measurement. |
| `test_classification_failure_never_masks` | A classifier error is reported as OTHER, and the original error is raised. |
| `test_evaluate_equals_v2_and_counts_nonfinite` | Bitwise v2 V0 ADE; an ADE overflow with finite predictions is still the V0 kind. |
| `test_training_timestamps` | Both timestamps are UTC, lie within the call, start after the step-0 evaluation and stay within `training_seconds`. |

## Not in this step

- `stabilization_artifacts_v7`: validation of the new keys in returned failure records (C3).
- Run v16 and boundary v16 (C1).
- The stage, supervisor and accept versions (C4 and C4b).
- The engineering entry and the E gates.

Each follows the design order and is tested on the server before it goes to review.
