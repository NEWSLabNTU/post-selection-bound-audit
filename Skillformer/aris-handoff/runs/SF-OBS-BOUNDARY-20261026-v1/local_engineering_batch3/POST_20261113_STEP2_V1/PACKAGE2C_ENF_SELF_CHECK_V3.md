# Package 2c (E-nf) design: self-check v3, after review round 2 (2026-11-14)

中文摘要：
- 第 2 轮复审（CODEX_REVIEW_ATTEMPT25）的 2 项阻断，我都对照冻结代码核实过，成立。
  - B1：enf_count_v1.UNEVALUABLE 里没有新状态，aggregate 遇到它会抛出 CountError。
  - B2：eng_gates_v3 的 _apply_low_end 在参照行未决时，会给低端行 LOW_END_AWAITING_REFERENCE；自查 V2 第 2 节说这种情形不会出现，说错了。
- 设计 V3 的修法：
  - B1：改用计数核心已有的 UNEVALUABLE_ERROR，原因写明，并保留该行的证据类别。
  - B2：改成一张覆盖全部 12 个类别的总表，分类只看验收状态，不看类别。
- 推广时又补了一处：截止时间在冻结的计数循环里没有挂钩。现在由预测函数和目标循环检查截止时间，抛出单独的 BaseException 子类；逐目标的错误处理只捕获列明的普通错误，所以截止时间一到，整个动作失败，不出报告。
- 自查 V2 第 2 节关于 LOW_END_AWAITING_REFERENCE 的说法，以 V3 第 1 节为准。

## 1. Findings verified
| finding | verified in | fix (design V3) |
|---|---|---|
| B1 | enf_count_v1.UNEVALUABLE = (PIN_MISMATCH, INCOMPLETE_PASS, ERROR, NO_CHECKPOINT, NOT_STARTED); aggregate raises CountError("unknown target status") otherwise | UNEVALUABLE_ERROR + reason EVIDENCE_INCOMPLETE_AFTER_REREAD; the evidence class is kept in the report row; the frozen core is unchanged |
| B2 | eng_gates_v2/_apply_low_end: a low-end row passing its own gates whose reference is pending (e.g. INFRA_RETRY_ONCE, NOT_STARTED) is LOW_END_AWAITING_REFERENCE (PENDING) | section 1 table: the row needs its own EVALUATE_AS_IS record, and its reference needs one too when the reference's class requires it; the category comes from the settled evidence status (COMPLETE_ACCEPTED gives PRODUCT); the comparison and the reference obligation stay open |

## 2. Generalization (all twelve classes)
| class | V3 handling | reachable at E-nf time? |
|---|---|---|
| ACCEPTED_PASS | final | yes |
| ACCEPTED_STABILITY_FAILURE | final (PRODUCT if COMPLETE_ACCEPTED, PREFIX or NO_CHECKPOINT if FAILED_ACCEPTED) | yes |
| NOT_STARTED | record | yes (paused or deadline rows not requeued) |
| UNKNOWN_CONFIRM_FIRST | refuse | yes |
| INFRA_RETRY_ONCE | record | yes |
| OTHER_STOP_REPORT | final, except MEMORY_LIKE_USER_RULING (record) | yes |
| TRANSPORT_REREAD | refuse | yes |
| AWAITING_EVIDENCE_READBACK | refuse | yes |
| EVIDENCE_INCOMPLETE | refuse before the reread, final after it | yes |
| LOW_END_NOT_LEARNING | final | yes (Q2b) |
| LOW_END_AWAITING_REFERENCE | record (and the reference's record when required) | yes (Q2b) |
| LOW_END_UNEVALUABLE | final | yes (Q2b) |

Each row of the table is covered by a preparation test case (design test 6).

## 3. Also fixed while generalizing
- **Deadline mechanism.** It is now explicit: EnfDeadline(BaseException), raised by the predict wrapper and the target loop, and never caught by the per-target handler.
- **Error categories the per-target handler catches:** RuntimeError, ValueError, KeyError, OSError, pickle.UnpicklingError, CountError.

## 4. New adversarial cases
| # | case | expected |
|---|---|---|
| 24 | exhausted reread on a COMPLETE stage-1 row | UNEVALUABLE_ERROR / EVIDENCE_INCOMPLETE_AFTER_REREAD; not in any denominator; aggregate accepts |
| 25 | the same as the only target (all unevaluable) | ALL_UNEVALUABLE; the reason is preserved through receipt and accept v18 |
| 26 | LOW_END_AWAITING_REFERENCE with only the reference's record | refused |
| 27 | the same with both records | eligible; low-end PRODUCT, reference PREFIX; classes unchanged |
| 28 | a deadline inside a batch | action failed, no receipt |
| 29 | a CountError inside one target (malformed prediction shape) | that target UNEVALUABLE_ERROR; the others continue |
