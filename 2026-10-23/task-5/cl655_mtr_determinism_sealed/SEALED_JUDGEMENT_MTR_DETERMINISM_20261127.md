# Sealed judgement: MTR determinism deviation (main reviewer session, written 2026-11-27 20:3x before any consultation packet exists)

Not to be shown to whoever writes the consultation packet until the answers are back. Basis: the gate record GATE_CL649_REPORT_r2.md section 7 item 1 (read in full); I have NOT read the 565-line report body or MTR's operator code myself. All runtime statements below are inferences from code reading by others; nothing was measured.

## My judgement per question
1. Direction: do not rewrite the attention backward now; measure first inside the pre-training acceptance; if checkpoints differ, ask the owner for an explicit registered deviation for MTR. Confidence in the direction: about 0.7.
2. Substitutes I proposed: (a) initial parameters, sample identity and order bitwise equal across two launches; (b) evaluation forward on a frozen checkpoint bitwise repeatable; (c) each seed runs uninterrupted, an interruption means a fresh identity.
3. Weakest step in my own reasoning: I assumed the custom attention is the single place where strict determinism fails. I have not checked whether other operators on the MTR-in-UniTraj path raise under torch.use_deterministic_algorithms(True) or are silently non-deterministic (scatter-type ops, kNN/ball-query selection with ties, index_put with accumulate). If one of them raises, the deviation is wider than one operator (warn_only or operator changes), and the owner's 10-30 sentence is touched more directly.
4. Second weak step: "all MTR readings are taken on frozen-checkpoint forwards, so the bitwise rule protects auditability and not a paper sentence". True for baseline/delete/swap/reorder readings. Not true if MTR later enters an exposure-retraining pair (two arms compared across trainings) - there run-to-run noise is confounded with the arm difference unless measured by repeated same-seed runs.
5. Third: substitute (c) forbids resume. On a shared server this may cost reruns; acceptable at 40 epochs, but I have no measured epoch time.
6. A deterministic backward that leaves the forward untouched (e.g. accumulate gradients with a sorted/segment reduction on CPU-ordered indices) may be cheaper than the 2-4 workdays quoted; I do not know. If reviewers show it is under one day and keeps forward bytes identical, I would switch to rewriting the backward and keep the bitwise rule.

## Sealed probabilities
- Two independent short launches give non-bitwise-equal checkpoints: 0.85.
- Evaluation forward on a frozen checkpoint is bitwise repeatable on the target card: 0.85.
- Some other operator on the MTR path raises or is non-deterministic under strict mode: 0.40.
- At least one of the two reviewers recommends rewriting the backward instead of a deviation: 0.30.
- Reviewers name a protection I missed that changes my decision: 0.25.

## What would change my decision
Evaluation forward not bitwise repeatable; MTR entering a two-arm retraining comparison; a cheap deterministic backward with identical forward bytes; strict mode failing on further operators.
