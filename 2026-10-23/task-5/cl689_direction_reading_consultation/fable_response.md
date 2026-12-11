**Bottom line.** "Direction" most plausibly means the sign of the point estimate, but that reading gives roughly even odds of at least one "opposite" θ even for a perfect replica. I would read direction only where zero lies outside the band in at least one model, carry the cross-model statement on position relative to zero and Δ, and file this as a timestamped amendment that also prints the literal classification.

Basis key: **E** = excerpt, **T** = section 5 table, **S** = general statistics, **C** = conjecture.

## 1. Meaning from the text

- **Most plausible:** the strict sign of each θ's unrounded point estimate. [C16] names direction separately from position, and registered comparisons are point-based [C03][C05][C36]. (E + C)
- **Also defensible:** the side of zero on which the whole band lies, if "position" means the six columns of [C32] (E + C); or agreement with the paper's claim, meaning no positive gain (C).
- **Left open:** the unit, the split, and the case "same sign, different position relative to zero". [C17] requires the same position and [C18] mentions only Δ. (E)

## 2. Sensitivity

Assumptions: the new model has the same true θ, se and q as AutoBot's three-system mean, errors are normal, and estimates are independent across models (S). Independence has some support: se(mean3) ≈ se(system)/√3 (0.423 against 0.407 for θ1), so day-level gains are nearly uncorrelated between seeds and shared windows pair little (T + S).

| θ | point/se | P(same sign) | P(band excludes zero, negative side) | P(band excludes zero, positive side) |
|---|---|---|---|---|
| θ1 | −2.38 | 0.95 | 0.38 | <0.001 |
| θ2 | −1.59 | 0.87 | 0.20 | 0.001 |
| θ3 | −0.61 | 0.67 | 0.07 | 0.01 |
| θ4 | −0.53 | 0.65 | 0.06 | 0.01 |

- **Literal sign reading:** P(all four same) is about 0.36 if the θ are independent, perhaps 0.45–0.55 since they share components [C01] (C). If the true gains are zero, each sign is 50:50.
- **Seeds:** AutoBot's own systems disagree in sign on θ2 (sys3 +0.310) and θ3 (sys2 +0.055), so a per-system rule would call AutoBot opposite to itself (T). The between-seed SD of θ1 is 1.17 mm (2 df), implying an SE of about 0.67 for a three-seed mean, which lowers θ1's same-sign probability to about 0.86 (T + S).
- **Band reading:** under replication a positive-side exclusion is rare (≤1% per θ), so it is informative if it occurs (S).
- **Δ position:** all sixteen bands lie wholly below Δ, and a mean3 point would need to shift by at least 9 se to exceed it (T). This is the stable feature.
- **Caveat:** q up to 8.397 signals heavy tails, and Wayformer's se and Δ are unknown, so these figures are rough (T + C).

## 3. Rule I would fix

- **Unit:** each θ separately, on the three-system mean [C30][C43]. Print each system's value beside it [C36][C44] but do not classify it. Give no joint verdict over the four. (E + C)
- **Splits:** like with like only. Development against development uses the single registered band [C11]. Held-out against held-out uses both bands, and zero counts as "outside" only in case 1 [C07][C26]; cases 2–4 count as inside [C08]–[C10]. Held-out wording governs the paper. (E + C)
- **Direction:** the strict sign of the unrounded mean3 point, read only when zero is outside the band in at least one model.

Cells:

1. **Zero inside the band in both models:** write no direction sentence of either kind. Report positions and signed points side by side, using [C17] or [C18] only for their position content.
2. **Signs equal, zero and Δ positions equal:** [C17]/[C22].
3. **Signs equal, any position differs:** [C18]/[C23], side by side. This extends that row from Δ to zero, which fills the gap noted in question 1.
4. **Signs differ, zero outside the band in at least one model:** [C19]/[C24].

Your two cases:

- **Negative-side exclusion in one model, zero inside in the other:** cell 3 if the other point is negative, cell 4 if it is positive.
- **Positive-side exclusion in one model, zero inside in the other:** cell 3 if the other point is positive, cell 4 if it is negative. Against AutoBot's development values this is always cell 4.

Rationale (S + C): the guard is symmetric. It blocks a noise-driven "same direction" sentence as much as a noise-driven "depends on model" sentence. The outcome that would contradict the claim, a positive gain separated from zero, still triggers [C19]. It uses the band as a wording gate, as [C06]–[C10] already do, not as confirmation [C04]. Cell 1 departs from the literal reading, which would call different signs "opposite" regardless of bands.

## 4. Direction or position

Position should be primary. The sentence in [C33] is a near-null claim, and the truer it is, the closer sign agreement comes to a coin flip (S).

- **Direction alone** could support "point estimates were negative in k of five models". It could not support "holds"; [C17] already bars "verified" and "generally holds" (E).
- **Position** could support "in each model, on the same windows, no realised gain exceeded its own Δ, and zero lay inside or above the nominal bands". It could not support:
  - "established" or "equivalent" [C16];
  - "below Δ means negligible", since Δ is not a practical-effect threshold [C34];
  - any population statement [C03][C44];
  - independent replication, since the windows are shared [C13].
- **Other options** are closed: no cross-model test [C14][C35] and no equivalence claim [C16].
- **Limits on [C33] either way:**
  - θ1–θ4 cannot carry "the mechanism behind it"; the descriptive quantities are side-by-side only [C46] (E + C).
  - "Holds in five models" sits uneasily with AutoBot alone bearing confirmatory conclusions [C12].
  - With the positive control failed [C31], "does not exceed Δ" comes from a set-up where nothing yet exceeds Δ (C).

## 5. How to register it

- **Timestamped amendment (my choice):** the rule changes which sentence some outcomes receive, so it is substantive. [C42] offers the vehicle. Disclose:
  - that it was fixed after AutoBot's development θ were known (all mean3 points negative, all bands containing zero and below Δ);
  - that it was fixed before any Wayformer or MTR label, with evidence beyond project records;
  - the literal reading, with a commitment to print both classifications;
  - the term search and this consultation, packet included.
- **Explanatory paragraph:** honest only if it adopts the literal sign reading and merely fixes unit and split. Disclose its date and that it follows AutoBot's results.
- **Nothing:** worst. The choice then falls after Wayformer's results. The paper would have to report every defensible reading.
- **MTR:** write the same rule into its plan before freezing. (C throughout.)

## 6. Missing facts and lean

Missing:

- Which θ carries [C33], and what result would contradict it.
- Whether the four cells apply to the held-out round; [C35] places them under the first round.
- Whether "position" in [C17] means the point or the six columns.
- Whether the mean3 band holds seeds fixed, and why q reaches 8.397.
- Wayformer's Δ and plausible se.
- What follows if Wayformer fails [C21] before the cells apply, and what the failed control [C31] means for AutoBot.
- Whether "candidate 2" is the registered text.
- Whether the term search covered synonyms such as "sign" or "consistent".

Lean:

- Showing section 5 lets any answerer see which rule makes "opposite" unreachable. This is unavoidable, but disclose it.
- Question 3's two cases are defined by bands, which presupposes a band-based reading.
- The "half-width / Δ" column invites an equivalence reading that [C16] bars.
- The row summary in section 3 omits the prohibitions column.