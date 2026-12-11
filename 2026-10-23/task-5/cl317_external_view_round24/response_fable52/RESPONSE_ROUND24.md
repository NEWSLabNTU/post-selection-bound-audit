## Question 1

**Choice: 98.75% for all per-seed bands of items 9 and 10** (ρ, ρ_b, R, T, S; one level, not split by quantity). The addendum should label it "nominal; set here because the frozen text states no WOMD level; aligns the frozen readings with nuPlan; not a multiplicity correction on WOMD".

**Reason.**
1. The frozen sentences were approved as thresholds plus a nominal 98.75% level, and the same sentences will stand beside nuPlan's. The item-7 companion band is also already labelled as aligning with items 9 and 10 at that level, so carrying the level over changes the frozen rule least.
2. Percentile bands from the same rows are nested, so every sentence favourable to H (N1 rule 2, N2 steps 2–3) is at least as hard to earn at 98.75% as at 95%. The only condition that gets easier is "l ≤ 0" in step 4, which is an unfavourable sentence, so the choice cannot be read as loosening.
3. The level can plausibly decide a tier: with the recorded nuPlan forecasts and T = 0.54, S = (0.90 − 0.54)/0.46 ≈ 0.78 to (0.93 − 0.54)/0.46 ≈ 0.85, which straddles 0.80. A different level on WOMD could then make step 2 versus step 3 differ between datasets by convention alone.
4. Against this: 1 − 0.05/4 has no derivation on WOMD, one round-17 answer wrote its thresholds for 95%, and an all-three-seeds rule needs no multiplicity correction. The label must therefore claim alignment only, and equal nominal level is not equal stringency (40 vehicle-days versus about 5,000 scenarios).
5. Monte Carlo resolution is adequate: 20,000 × 0.00625 = 125 rows per tail.

**Fact that would most change this.** Whether these bands use all 20,000 rows or only the "2,000 draws" named in the frozen noise registration's WOMD section. At 2,000 rows each tail rests on 2,000 × 0.00625 = 12.5 rows, and I would switch to 95% (50 rows per tail).

## Question 2

**Choice: other, one rule for both forecasts.** Mark the level "not recorded". Show each outcome at both 95% (the reported band) and 98.75% (a scoring-only band from the same rows). Enter a hit or miss only where the two agree; otherwise enter "level-dependent, not scored".

**Reason.**
1. No level was in force when the forecasts were written: v0.4 expressly confined 98.75% to the four endpoints and items 9–10. The table's precedent ("inferred level of the rule in force") therefore does not transfer, and both the 22:21 ruling and the later 95% decision postdate the forecasts.
2. 98.75% is the likelier intention, because the nuPlan bands the forecaster knew were at that level and the same author ruled 98.75% 23 minutes later. That is still inference, and both reviews asked that undocumented levels be left unscored or marked.
3. Because the bands are nested, agreement is well defined and covers every level in between:
   - P13 is a hit if the 95% band contains 0, and a miss if the 98.75% band excludes 0.
   - P14 is a hit if the 98.75% upper end is below 0, and a miss if the 95% upper end is at or above 0.
4. The stake of a level-induced flip is large: the Brier score moves by 0.70² − 0.30² = 0.40 for P13 and 0.65² − 0.35² = 0.30 for P14. That is too much to let a convention chosen afterwards decide.
5. The rule is fixed before labels are read, and the two levels pull the two forecasts in opposite directions, so it favours no one. It also keeps the information whenever the outcome is unambiguous, which plain "not scored" would discard.

**Fact that would most change this.** Whether the v0.4 forecast entries themselves cited the nuPlan 98.75% bands as the baseline for the event. If so, the level is documented by reference and I would score at 98.75%, labelled retrospective, as the table does elsewhere.

## Question 3: missing facts

- **Rows for items 9–10.** The frozen noise registration says "2,000 draws"; section 1 says 20,000 rows for every quantity. The packet does not say which governs.
- **Bands of the means.** Section 2.1 says the three-seed mean is "a point only", but question 1 mentions bands "of the item 9–10 means". If such bands exist, I would give them the same level.
- **Item-7 label.** It presupposes 98.75% for items 9 and 10. The packet does not say whether it could be edited if 95% were chosen.
- **Why the endpoints moved to 95%.** If the reason was a technical defect of 0.625% tails under scenario resampling, it would apply to question 1 too.
- **Coverage of far-tail bands.** No check is reported of scenario-level percentile bands for ratios at 0.625% tails under nuPlan-like heavy tails.
- **v0.4 forecast entries.** The packet does not say what baseline or reference numbers stood beside P13 and P14.
- **Scoring method.** It is not stated whether forecasts are scored as hit/miss only or with a proper score, nor what outcome applies if fewer than three seeds pass the gate.
- **The v0.6 review.** The "other reasons" behind "resolved in part" are not given.