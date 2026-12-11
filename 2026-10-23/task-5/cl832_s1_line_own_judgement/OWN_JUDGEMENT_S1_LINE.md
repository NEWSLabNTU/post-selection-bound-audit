# Own judgement, kept apart before the consultation: S1 pass line for the MTR deterministic reference backward

Tier 1 - if this is wrong we pick a pass line that fails a correct reference implementation or passes a wrong one; recovered by the consultation answers compared against this file.
Action: none
Written 2026-12-01 11:57 by the reviewer session "Wayformer 装批修订审查（3）", before the consultation packet T5\cl831_s1_line_consultation was written.

## My judgement

- Preferred line: an a-priori floating-point bound per output element, computed in float64 from the same inputs: |ref - fp64| <= gamma_m * S, where S is the sum of absolute values of the products entering that element, m is the number of rounded operations along the accumulation (terms plus one for the product), and gamma_m = m*u/(1 - m*u) with u = 2^-24. It holds for any summation order, so a correct implementation passes whatever order it uses. A wrong index or a dropped term produces an error of the order of a single term, far above the bound except in degenerate cases.
- Also require the original kernel to satisfy the same bound on the same inputs (sanity check of the bound and of the comparison tool).
- The r1 line (reference error <= the maximum over 10 original repetitions) I now judge weaker: its envelope depends on how many repetitions are drawn and can fail a correct implementation whose order differs systematically.

## Probabilities (sealed)

- P(at least one of Codex / Fable proposes an order-independent a-priori bound like gamma_m * S): 0.55.
- P(both prefer an empirical envelope from repeated original runs): 0.25.
- P(a correct reference fails the r1 envelope line with 10 repetitions on real batches): 0.30.
- P(a correct reference fails the gamma_m * S line): 0.03 (through an implementation that fuses or reorders products in ways the bound's m does not count).

```claims
C01 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
```
