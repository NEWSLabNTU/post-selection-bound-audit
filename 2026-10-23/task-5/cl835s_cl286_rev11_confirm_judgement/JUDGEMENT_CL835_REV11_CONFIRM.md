# CL835 sealed judgement: reviewer side before the cross-family confirm review of revision 11

Written 2026-12-01 12:46 Taipei by review session "CL286读真值审查", before the dispatch was sent. Compared with the review when it returns.

## My judgement per question

1. Revision 11 three lines. The atomic replace of actual.json with the verified receipt (plus child_exitcode) happens after verification and before the journal exchange. Any crash order leaves actual.json equal to whatever payload is later published or reconciled. Only a crash between verification and replace loses the exit code (status remains completed and consistent). The original child bytes are recoverable by dropping one field. No MUST expected.
2. Evidence. Unit test shows rev10 fails at the second-generation exchange and rev11 passes; F3 shows gen1 ack_timeout at A2, gen2 same run_id, A1 spawned once, payload digest 259817af... in both generations; 15 roles, 6 CL168. Weak point: the deadline for A2 in gen1 was shortened by the test shell; this changes timing only.
3. B3 r4 closes CL825 MUST 3 and MUST 4 as text. Residual: other lines' tools still have to implement the single predicate; procedure, not mechanism.
4. CL826 dispositions: MUST 2 rejection stands (atomic write; content equality; continuation re-verifies digests). MUST 4 as SHOULD stands.

## Probabilities

- CONFIRM with no new MUST: 0.65
- New MUST against the revision 11 diff: 0.08
- Reviewer re-raises CL825 MUST 2 as MUST: 0.30
- Reviewer finds a new hole in B3 r4: 0.25
- Reviewer objects to the shortened A2 deadline in the F3 harness: 0.20
