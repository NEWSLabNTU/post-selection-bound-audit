# CL838 independent review of the rebuttal and B3 r5

Tier 1 - **CONFIRM.** B3 r5 closes the unrecorded-opening case in CL835 MUST B. I withdraw the MUST severity for A under CL838’s stated criteria for counting accesses, charging the budget and admitting results. The limits on exit-code evidence and ordinary continuation still apply. This review spent zero formal accesses. [C01][C02][C03]
Action: read-only

## 1. MUST B — closed (NOTE)

In the CL835 counterexample, A1 already has a numbered entry and A2 has opened the file, but neither controller survives long enough to publish A2’s receipt. Under r4 §3 item 6, all published receipts and all desktop transactions could be accounted for while A2 was missing. Under r5 §3 item 6 the termination ruling requires four observations for this run: the remote process is gone, a controller attach/reconciliation has taken place with a retained evidence directory, every role with an opened, draft, actual or interrupted file has a numbered formal entry after reconciliation, and every pending transaction’s bytes are complete at their recorded offset. A2’s opening marker alone is enough to fail the third check until A2 is accounted for. Triggering A2 spent one access; reconciling it spends zero further accesses. (B3 r4:62, r5:62; CL837:22–32.) [C01][C04][C05]

The controller reconciles and acknowledges the returned snapshot at attach. The remote reconciler waits for quiescence by returning without publishing if the lock, process/group or starter is active. Once quiescent, it inspects all four marker types, preserves existing envelopes and recovers missing ones. With only an opening intent, the record can carry an unknown physical-open count; the stated budget ruling charges that uncertain attempt once. Desktop append is idempotent. An evidence directory alone cannot satisfy the post-reconciliation numbered-entry check. If the remote cannot be reached or reconciliation cannot be completed, the signal stays active and the owner decides the disposition. These are termination requirements; their execution on a formal attempt is a future observation. (cl286_truth.py:342–371, 821–847; cl286_controller.py:96–108, 495, 589–590; r5:62.) [C01][C06][C07][C08]

## 2. MUST A — downgrade to NOTE

| Case | Trigger and disposition | Access and statistical consequence |
|---|---|---|
| **A1 · NOTE** | The parent verified delivery, identity and the child’s exact completed bytes, then died before replacing actual. Reconciliation publishes the child’s completed receipt; the nonzero exit code is lost. Result and product digests are checked before recovered results are used. (CL838:21; cl286_truth.py:774–775, 797–809, 1013–1021, 1027–1029, 1044–1045.) | One physical access, one numbered entry after reconciliation, one budget charge, zero reopens. I accept the downgrade. The prior requirement that exit evidence survive this window remains unmet. Its duration and frequency were not measured, and my decision does not depend on their magnitude. [C02][C03][C06][C09] |
| **A2 · NOTE** | The child finished the role, closed the access and persisted its result and completed actual; delivery then failed with EOF. The parent would publish stopped, but it died before doing so. Reconciliation publishes the child’s completed record. This establishes child completion, while pipe delivery and the parent’s stopped decision cannot be recovered from that record. (CL838:23; cl286_truth.py:745–775, 789–810, 821–825, 1016–1021.) | One access and one budget charge in either disposition. The retained, identity-matched receipt supplies the result digest in this scenario; a digest failure stops use. I found no event here that admits an unchecked result. The disagreement is about protocol status and the audit trail. CL835 was right about that disagreement; it did not demonstrate a counting or result-integrity error. Earlier N evidence supports the general reconciliation path, not a measured replay of this exact EOF sequence. [C02][C03][C06][C09][C10] |
| **A3 · NOTE** | The extra write fails before the in-memory receipt list is updated. If the failure terminal is saved, ordinary continuation is refused. The stop report can omit this role even though its original complete actual survives; after a successful replace followed by a directory-sync error, the new actual can already be visible. Attach/reconciliation and the r5 termination check still apply. (CL838:25; cl286_truth.py:29–54, 328–329, 433–445, 1027–1030, 1099–1102.) | One access already spent; it may be unusable for completing this run. A failed run does not send a result into the registered statistics. The claim that every other disk write has the same consequence is too broad: this write is an additional failure point with a completed child receipt already present. If storage prevents reconciliation, termination remains pending. I found no permitted termination that silently omits this role or authorizes a second opening. [C01][C03][C06][C11] |

The premise I revise from CL835 is the inference from loss of the parent’s evidence or disposition to a release-blocking counting or statistical failure. For A1–A3 I find no sequence, under the stated conditions and r5, that leaves a **finalized** opened role unnumbered, charges it twice or admits a result after a failed integrity check. A provisional stop report, a completed child record and the reconciled formal ledger answer different questions. A separate exit-code file would also leave an interruption window before its first durable write. The overall disposition for these two questions is **CONFIRM**. [C01][C02][C03][C06][C09][C11]

**Review record.** The dispatch digest and receipt matched the supplied identity. The review plan, input pins, r4-to-r5 diff, numbered source excerpts and raw tool-call scope are retained in this delivery. CL835 is the premise for the previously reviewed code paths; CL837 and B3 r4/r5 are the premises for the changed ruling. The revision 11 candidate and F3 rehearsal were not reopened. Scope records this chat’s outer calls and nested tool inputs through the final scan. All review work was local. [C03][C04][C05][C12]

```claims
C01 | line | cl838_cl286_rebuttal_b3r5/records/C03.txt | 62 | contains "对账之后"
C02 | line | cl838_cl286_rebuttal_b3r5/records/dispatch.txt | 19 | contains "budget is charged once"
C03 | line | cl838_cl286_rebuttal_b3r5/records/C02.txt | 18 | contains "receipts.append"
C04 | line | cl838_cl286_rebuttal_b3r5/records/C04.txt | 62 | contains "已发布回执的每个角色"
C05 | line | cl838_cl286_rebuttal_b3r5/records/C05.txt | 29 | contains "编号条目"
C06 | output | cl838_cl286_rebuttal_b3r5/records/entry_excerpts.txt | regex ^ 362 .*payload = interrupted_receipt | exactly 1
C07 | output | cl838_cl286_rebuttal_b3r5/records/ctrl_excerpts.txt | regex ^ 589 .*reconcile | exactly 1
C08 | output | cl838_cl286_rebuttal_b3r5/records/ctrl_excerpts.txt | regex ^ 495 .*idempotent=True | exactly 1
C09 | output | cl838_cl286_rebuttal_b3r5/records/entry_excerpts.txt | regex ^1020 .*resume_result_sha256 | exactly 1
C10 | output | cl838_cl286_rebuttal_b3r5/records/entry_excerpts.txt | regex ^ 774 .*atomic_record | exactly 1
C11 | output | cl838_cl286_rebuttal_b3r5/records/entry_excerpts.txt | regex ^1029 .*replace=True | exactly 1
C12 | output | cl838_cl286_rebuttal_b3r5/records/step0.txt | regex ^RESULT: PASS$ | exactly 1
```
