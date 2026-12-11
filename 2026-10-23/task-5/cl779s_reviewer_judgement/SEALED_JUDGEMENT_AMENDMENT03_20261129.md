# Sealed judgement before the cross-family review of Wayformer Amendment 03 (draft r1) and its design page

Written 2026-11-29 23:41 (UTC+08:00, clock) by the CL779 reviewer. Not to be shown to the review session before its answer is back.

## Outcome probabilities (Wayformer nuPlan development, three seeds, after the ledgers are built)
- A. Coordinate line passed, every Top-1 change within reach, every reading unchanged under the strict range: 0.68
- B. Coordinate line passed, at least one reading depends on packing (strict range crosses 0 or Delta): 0.12
- C. At least one strict range undefined (stop): 0.07
- D. Coordinate difference above 1 mm or a Top-1 change outside reach in some seed: 0.08
- E. Certificate leaves a substantial share uncovered while readings unchanged: 0.05
Basis: AutoBot CL715 (two within-reach Top-1 flips at exact or 3e-8 margins; tightest margin 20.7 b; strict range 4.2-5.6 b when per-day bounds are even, 10-80 b or undefined when concentrated in one day). Wayformer has K=31, more actions per window, so concentrated per-day bounds are somewhat more likely than for AutoBot.

## Review predictions
- Verdict REVISE with at least one MUST: 0.60
- Most likely MUST: section 1 item 1 (128 within window, tail batch) asserted without a binding to the Wayformer ledger tool, which does not exist yet: 0.35
- Reviewer objects to section 7 (held-out certificate) as outside the owner's ruling: 0.25
- Reviewer finds the reach condition should use the probability vector difference over all six modes (as written) vs only the two leading modes: 0.15
- Reviewer asks for WOMD clauses inside this amendment: 0.20 (I would rebut: v1.0 registers nuPlan only).
