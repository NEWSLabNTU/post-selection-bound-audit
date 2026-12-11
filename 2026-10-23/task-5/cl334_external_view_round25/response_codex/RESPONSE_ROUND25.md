**Search — nuPlan and WOMD: revise both sentences identically.** Retain nominal 98.75% marginal bands and registered calculations. These are ratios of population means. Apply in order:

1. If either method has l > 0.50 for all three seeds, write: “For [qualifying methods] at 0.1 m, every seed’s translation-gain/headroom ratio has a nominal 98.75% marginal lower bound above 0.50.” Name only methods with an established all-seed qualification.
2. Otherwise, if both methods have u ≤ 0.20 for all three seeds, write: “With matched search counts, both 0.1 m translation controls have nominal 98.75% marginal upper bounds on translation-gain/headroom ratios at most 0.20 in every seed.”
3. Otherwise report numbers only. Equality at 0.50 fails the first condition; equality at 0.20 passes the second. The matched-count display has no sentence cutoff.

Reason: These statements distinguish nominal bounds from verified coverage. Calling 20% “small” adds an uncalibrated substantive judgment. All-seed agreement supplies neither generalization to new fitted seeds nor an established simultaneous confidence guarantee. Restricted search geometry, unequal joint displacement and unvalidated amplitude prevent these controls from settling the objection for arbitrary small-input searches or establishing an identity-specific effect.

**Retest — both datasets: revise branches 3–5; retain prerequisites, negative priority and numerical fallback.** Keep nominal 98.75% bands. Preserve nuPlan’s frozen calculations, changing readings through a pre-read addendum; register the same readings for WOMD before labels are read.

- Retain prerequisite 1, including all validation checks and point monotonicity. Equality R(0.01 m) = R(0.1 m) passes. Failure stops the affected run for reporting and investigation; nonmonotonicity alone does not prove an implementation error.
- Retain branch 2: any defined u < 0 takes priority, permits only the below-transfer diagnostic for the implicated seed, and requires investigation. An upper endpoint exactly zero does not qualify.
- If all three l ≥ 0.80, write: “Each seed’s normalized retention contrast S has a nominal 98.75% marginal lower bound of at least 0.80.”
- Otherwise, if all three l ≥ 0.50, use that sentence with “0.50.” Both lower-bound equalities qualify.
- Otherwise, if every band contains zero and every u ≤ 0.20, write: “Every seed’s nominal 98.75% marginal band for S includes zero and has an upper endpoint at most 0.20.” Both boundaries are inclusive.
- Otherwise report S numerically. Neither amplitude alone licenses “numerical accident”; no sufficient diagnostic is registered at 0.01 m.

Reason: R and T use different target ledgers and denominators, so S does not identify a retained additive seed-specific component. High R can coexist with substantially reduced perturbed headroom. Exactly one half does not justify “most,” and zero inclusion with a one-sided cap does not establish equivalence to perturbation effects. The replacements preserve numerical distinctions without those interpretations.

**Applicability and missingness — both decisions.** Preserve dataset-specific denominator, reconciliation, support and invalid-draw rules, including nuPlan’s observed-zero-headroom stop and WOMD’s defined-point reporting. WOMD requires all three frozen CV gates to pass; otherwise readings are inapplicable and only passing seeds’ numerical values are reported. Apply the packet’s witness logic to both datasets: a known true witness settles “any,” a known false witness settles “all.” Report missing counts; stop at the first undecidable predicate with numbers only. Missing bands cannot qualify a seed or permit skipping a priority branch.

Process note: An initial AGENTS.md filename search returned no matches before I read the dispatch restrictions; only the dispatch and packet were opened. Both hashes matched.

**Standing question 1.**

- Both Search choices, nuPlan: actual ratio-band coverage under repeated-vehicle/date dependence. Reliable coverage would support stronger inferential wording; undercoverage would require recalibration.
- Both Search choices, WOMD: eligible scenarios’ dependence structure. Material clustering would require changing the resampling unit; negligible dependence would support scenario resampling.
- Retest, both datasets: cross-seed transfer T′ on the perturbed target using its headroom denominator. Disagreement with T would reinforce rejecting component language; agreement would motivate a same-target contrast, without itself identifying a causal component.

**Standing question 2.** Missing facts needed to assess stronger interpretations or calibration: noise-ratio tail coverage under actual dependence; eligible WOMD count and clustering; anticipated ratio-band widths; empirical tracking/annotation-error calibration; substantive justification for “small,” “most” and “stable” thresholds; perturbed-target cross-seed transfer; and a validated link between S and the claimed seed-specific component. Actual noise outcomes and bands are also unavailable, so no outcome branch can yet be selected.
