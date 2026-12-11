# Reviewer's own judgement on the Wayformer permutation-control question (written before the packet)

Written 2026-11-30, CL779 reviewer session, before PACKET_CL802 was drafted. Not to be shown to the packet reviewer or the answerers until both answers are back.

## Q1 Is the embedding-synchronised permutation equivalence control sufficient to replace the registered fixed-permutation control for Wayformer?

My judgement: yes as a pipeline-integrity check, on three conditions.
1. The unsynchronised fixed permutation is still run beside it and must fail (show a large change). Without that, a pipeline in which the permutation is never applied to either the inputs or the embedding would also pass the synchronised check. The unsynchronised run is the positive control that the reordering really happened.
2. Run on every final checkpoint and on the same registered window set and orders as the original control, with the same criterion (at most 1e-3 m, identical Top-1).
3. It certifies the absence of field-mapping faults (a slot field left unpermuted), not order-invariance of the model; the paper says so.

Probabilities: Codex answers "sufficient" (possibly with conditions) 0.80; Fable 0.80. At least one of them names the "no-op permutation passes" fault or asks to keep the unsynchronised run as a positive control 0.50.

## Q2 Does the "reorder-only" null control still carry interpretive value?

My judgement: as a gate or a registered reading, no; as a descriptive appendix number, modest value.
- The count objection in option 2 is weak: one could draw 31L random reorderings per window, matching the N1/N1b search count (31L per window).
- The out-of-distribution objection holds: training inputs are always distance-ranked, so a reordering measures the model's response to unfamiliar inputs, a different construct from the registered noise floor (N1/N1b/N2 perturb positions but keep the ranked layout).
- Our actions keep the rank order (I3: 0 violations in 4 windows), so the rival "the gain is reordering" does not apply to the ledger's actions; what remains is the reviewer question "how sensitive is Wayformer to slot order", which an appendix number answers.
- Preferred registration: option 2, plus at most a point-only appendix row for reorder sensitivity if it costs no new label read beyond the registered access.

Probabilities: Codex says the null control retains interpretive value 0.55; Fable 0.50. At least one recommends option 1 as stated 0.35. At least one points out that the count can be matched 0.40.
