## Search

**nuPlan: keep both conditions and the precedence, revise both wordings.** Nominal 98.75%, frozen bands.

- **High branch.** If either method has l > 0.50 on all three seeds: *"For each of the three checkpoints, the best of 14L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits)."* Name the qualifying method and give the other method's ρ and band alongside.
- **Low branch.** Otherwise, if both methods have u ≤ 0.20 on all three seeds: *"With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits)."*
- **Otherwise,** or with any NA band: numbers only.

Reason:
1. The inequalities entail these literal statements; ρ is a ratio of means, and P and H can arise on different windows, hence "of mean H".
2. "Small" was a judgement elicited on a wrong median L (31, measured 38) and a misdescribed placebo; "at most one fifth" needs neither.
3. An all-seed conjunction needs no multiplicity correction, but tail coverage is unverified with 40 days, strata of 3–4 and 14 vehicles, so the band is "nominal".
4. If only N1b qualifies as high, its √14-larger displacement prevents attributing the contrast to direction count.
5. The low sentence answers the best-of-many objection only for 0.1 m position shifts: the placebo re-maximization recovers 78% of H, and 0.1 m as a noise scale is unvalidated, so neither sentence may be paraphrased as "H is (not) a search artefact".

**WOMD: same inequalities, precedence and wording, conditionally.** Use the 20,000-row percentile bands, and append "treating scenarios as independent". The sentences are readable only if:
- all three seeds pass the usability gate;
- the missing-data rule decides the predicate;
- the row-key stop is resolved, predictions are sealed and the addendum is frozen before any label is read.

Reason: The entailment is the same as on nuPlan. With thousands of scenarios the bands will probably be narrow, so the unestablished independence assumption is the main threat to the nominal level. The level ruling supplies no familywise guarantee, so it must not be described as confirmatory.

## Retest

**Both datasets: one rule.** WOMD applies it under its gate, NA and missing-data rules, and freezes it before labels.

- **Step 1:** unchanged.
- **New step 1a:** compute T′ and S′ on the perturbed ledger.
  - T′_B scores the two incoming original winners on B's 0.1 m ledger; divide each mean by H̄′_B, then average.
  - S′_B = (R_B − T′_B)/(1 − T′_B), with bands from the same draws.
  - No new forward passes are needed, because the perturbed ledger already contains every legal swap.
- **Branch 2:** unchanged, firing if any seed has u < 0 on S or S′.
- **Branch 3:** if all three have l ≥ 0.80 on both S and S′: *"At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation."*
- **Branch 4:** otherwise, if all three have l ≥ 0.50 (inclusive) on both: the same sentence with "at least half", not "most".
- **Branch 5:** otherwise, if all three bands of both contain zero with u ≤ 0.20 (inclusive): *"Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale."*
- **Branch 6:** otherwise numbers only.
- **NA bands:** branch 2 fires only on a defined witness; otherwise numbers only.
- **0.01 m:** report numbers only (R, same-winner share, maximum changed-batch coordinate difference). Use no "numerical accident" wording in either direction.

Reason:
1. S subtracts an original-ledger transfer ratio (÷H̄) from a perturbed-ledger retest ratio (÷H̄′), so alone it does not isolate a "seed-specific part"; S′ makes the comparison like-for-like.
2. With T ≈ 0.51–0.56, S magnifies error in R about 2.1–2.25 times, so l ≥ 0.80 needs R's lower limit near 0.90–0.91 and l ≥ 0.50 near 0.76–0.78; branch 3 is demanding but literal when met.
3. An inclusive one-half cutoff supports "at least half", not "most".
4. Branch 5's zero-plus-cap condition is a bounded-equivalence reading, acceptable only with the cap stated.
5. No registered cutoff exists at 0.01 m, and the changed-batch tolerance (1 mm, investigated above 0.1 mm) exceeds the lower-quartile runner-up gap (0.057 mm), so determinism rests on the replay checks, not on N2.

## Standing question 1

- **Search, nuPlan:** the actual coverage of the 0.625% percentile tails for these ratios under day, vehicle and date dependence. Material undercoverage would move me to numbers only.
- **Search, WOMD:** the clustering of eligible scenarios by source log or location. Clustering would require cluster resampling, or numbers only.
- **Retest, nuPlan:** the size of T′ − T. If negligible, frozen S alone would suffice; if large, S′ should replace S.
- **Retest, WOMD:** the cause of the row-key stop. If the mapping of action keys between original and perturbed ledgers is unreliable, R is unscorable and no sentence stands.

## Standing question 2

Facts I needed and did not find:

- Expected or realized band widths for ρ, ρ_b, R, T and S on 40 vehicle-days.
- Coverage of the 98.75% percentile ratio bands, including with strata of 3–6 days.
- The dependence among vehicle-days that share vehicle IDs or dates.
- The WOMD eligible scenario count and the count supporting constant-velocity extrapolation.
- The WOMD scenario dependence structure.
- The cause and status of the WOMD row-key failure.
- Any validation of 0.1 m as a tracking or annotation noise scale on either dataset.
- Any measurement of cross-seed transfer on the perturbed target (T′), or of H̄′ against H̄.
- Whether perturbation preserves slot order, candidate membership and action keys.
- The observed maximum changed-batch coordinate and mode-probability differences from the completed nuPlan checks.
- Any sufficiency criterion at 0.01 m for "numerical accident".
- Whether the three checkpoints differ only by training seed.