# Sealed reviewer judgement before the GPT-side review of positive-control design r2 (written 2026-11-30 23:12, before the dispatch is sent)

Object: T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md (832c0e1d...).

Q1. Rival explanations for e_X(J) > 0 and e_Y(J) > 0 other than exposure.
My judgement: the two arms share seed, config and every other training day; the only block-aligned difference is which block each arm saw. Trajectory divergence from the different deletion lists is not aligned with block identity. No negative control on training windows is needed. P(reviewer insists on a training-window negative control) = 0.35.

Q2. Pipeline faults that would still pass the criterion (band lower end > 0 and both block points > 0).
- Both blocks' mapping reversed (arms swapped): both points negative, fails. Blocked.
- One block reversed or Y-block sign not negated: that block's point negative, fails. Blocked by the point condition.
- Window pairing misaligned within a day (rows of M_X matched to other windows of M_Y): day means of J are unchanged because each arm's day mean is computed over the same window set, so the point is unbiased; the band is computed from day differences, also unchanged. Passes, but harmless for J. Not harmless for a future per-window analysis.
- Windows from the wrong block placed in a block table: dilutes the point toward zero; can still pass if the effect is large. Blocked only by CL799 P2 (membership against the frozen manifests), not by the criterion.
P(reviewer names a fault the design does not block) = 0.30.

Q3. c and c - delta as NA on training windows: correct; the dev-specific day set has no training analogue without a new choice. P(reviewer objects) = 0.15.

Q4. Is the criterion too easy (in-sample memorisation large), so passing says little about the dev path?
Yes in part; r2 already scopes the sentence to in-sample detection and states that the dev reading path is covered by the A1->A2 walk. I would not raise the bar. P(reviewer asks for a stronger criterion, e.g. a minimum effect size) = 0.30.

Overall P(first line REVISE) = 0.45.
