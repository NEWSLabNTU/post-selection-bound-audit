# Consultation round 32: answers to Q-A, Q-B, Q-C

## Q-A

**Choice:** Option 3 (split), plus a gap-filling rule for θ1–θ4 when a band cannot be computed.

**Rule text**

1. *Precedence.* For θ1–θ4 on the held-out split, the frozen 13 November text governs. The 20 November 10:47 clause "largest component ≤ 0 ⇒ unavailable" applies only to the contrasts added on 19 November; its scope sentence is narrowed to match.
2. *θ1–θ4, cluster band.* If V ≤ 0 (V exactly 0 triggers the rule), V is replaced by the largest of the three terms and the occurrence is counted. If that largest term is exactly 0, the half-width is 0 and the band is [point, point], printed as "zero-width: all three variance components are 0". These cases are counted separately.
3. *New contrasts, cluster band.* When V ≤ 0 and the largest term is positive, the largest term is used and counted. When the largest term is ≤ 0, the band is unavailable; exactly 0 is unavailable, not zero-width.
4. *Exact comparison.* All zero tests are exact comparisons on the stored value, with no tolerance. A positive value, however small, is positive.
5. *Not computable (all parameters).* The cluster band is "unavailable (reason)" when min(effective IDs, effective dates) < 2, or when any term is non-finite or negative. Exactly 2 is available.
6. *Day band.* For θ1–θ4, the frozen implementation's output is used unaltered. Finite endpoints are shown, and flagged if zero-width. A non-finite, error or "degenerate" output is printed "unavailable (zero day-level standard error)". For new contrasts, a degenerate day band is unavailable, as drafted.
7. *Readings.* A four-case reading is made only when both bands are available for that parameter. A reference equal to an endpoint is inside. Otherwise the 10:47 format applies to θ1–θ4 as well: the available band's endpoints, the other band's reason, and the fixed sentence. If both are missing, only the point and both reasons are printed. The θ conclusion is then "not determined by the registered rule".

**Printed in the all-zero case**

| | θ1–θ4 | New contrast |
|---|---|---|
| Point | 0 mm | 0 mm |
| Cluster band | [0, 0], zero-width, flagged and counted | unavailable (largest variance component = 0) |
| Day band | as the frozen implementation returns; expected unavailable | unavailable (zero day-level standard error) |
| Fixed sentence | "Only the cluster band could be computed (zero day-level standard error); no two-band reading is made." | none; point and both reasons only |
| Reading vs 0 and vs Δ | none, if the day band is unavailable | none |

- **Mandatory note for θ:** "The contrast is identically zero on every window; the zero-width band reflects zero observed variation and is not a 98.75% coverage statement."
- **If the frozen day band returns [0, 0] for a θ:** the frozen four-case rule runs mechanically. Zero is inside both bands. Δ = 3.1852250056378315 mm is outside both on the same side (above). The frozen wording is used, with the note above.

**Deviation.** None from the frozen text. Two disclosures are needed:
- the precedence ruling in item 1;
- that items 5–7 fill cases the frozen text does not cover for θ1–θ4 (a band that cannot be computed).

The different treatment of θs and new contrasts in the all-zero case should be stated openly.

**Largest term positive, day band degenerate.** This can happen when values are constant within each city but differ between cities. For θs and new contrasts alike: cluster endpoints are shown, the day band is unavailable with its reason, the fixed sentence (cluster variant) is printed, and no reading is made against 0 or Δ. It is not treated as "outside the cluster band only", though the effect is the same: nothing is strengthened.

**Reasons**

- The frozen sentence is mechanically determinate at zero: V ≤ 0, the largest term is 0, so the width is 0. Calling that "unavailable" for θs replaces a defined output, which is a deviation, not a reading.
- The 19 November ruling says the frozen family is not touched, and the draft says θs keep their frozen definitions. The 10:47 ruling was adopted "for the banded contrasts of the new registration".
- The risk of a zero-width band is contained. In the all-zero case the day band is almost certainly degenerate, so no reading is made. If a reading is made, the note says what it is.

**What would change my answer**

- If the frozen implementation already behaves differently at zero (for example it raises an error), that behaviour is the frozen one.
- If any θ's confirmatory claim would be supported by Δ lying outside a zero-width band, I would move to Option 2 for the θs as a disclosed deviation.
- If the lead explicitly intended the 10:47 scope sentence to amend the θs, that is Option 2 and must be labelled a deviation.

## Q-B

**Choice:** The gatekeeper's timing, with one addition from the reviewer's concern. Tables are computed after the scientific freeze and before the final code freeze. A value-blind feasibility check, reporting counts only, runs before the freeze.

**Rule text**

- *Step 1 (reworded).* "The per-record training-side arrays are sealed (SHA-256 recorded in this addendum). No training-side error or displacement value, and no statistic derived from one, is reported or read before the freeze. Only record counts, the v0 distribution and hashes are reported. Exception disclosed below."
- *Step 1, feasibility (before freeze).* "A fixed-schema job reports only integers: records per v0 stratum, records per item-12b cell, and non-finite entries per array and seed. Any stratum with fewer than 5 records (exactly 5 suffices), or any non-finite count above 0, is resolved before the freeze without anyone reading values."
- *Step 4 addition.* "After step 2, a separate dispatch computes C-train and the item-12b training table once, from the file matching the recorded SHA-256, using only definitions in the frozen addendum (the nine cut points are stated numerically there). Their digests are bound at step 4."
- *Boundaries.* "v0 exactly 0.5 m/s is included. A v0 equal to a cut point goes to the upper stratum, unless the addendum already states otherwise."
- *Stop.* "If a stratum then has fewer than 5 records or a non-finite value: stop; report seed, stratum, count and reason; apply no zero correction; reader release is blocked for all seeds until a dated amendment by the lead."
- *Disclosure.* "On 20 November 11:52, before freeze, two yes/no flags per seed were reported under the forward-pass spec, outside the 18 November 12:02 list. One was 'Top-1 mean ADE on training records is lower than constant-velocity extrapolation': yes for all three seeds. [State the second flag, and who saw them.] The means remain sealed. P3 is unchanged."

**Reasons**

- The embargo protects P3 from knowledge of the training-side bias. Unopened hashed arrays achieve that. The tables are a deterministic function of those arrays and the frozen definitions, so they are fixed in effect once both are fixed.
- The reviewed and dispatched forward-pass spec already places the table computation at the frozen addendum.
- Computing before the freeze means computing against draft v0.12. A late definition change then forces a recompute and leaves two sealed tables. "Validate" also has no value-blind meaning.
- The reviewer's valid point is that feasibility is unknown at freeze. Stratum counts depend only on v0, and non-finite entries are counts; both are already reportable categories.

**What could go wrong**

- *Reviewer's timing.* A stop before the freeze shows the authors which seed, stratum and timestep failed while P3 and the stratification are still editable. Debugging a non-finite value invites opening the values, and the sealed file is opened earlier than necessary.
- *Gatekeeper's timing without the check.* A stop after the freeze forces an amendment to a frozen addendum, written when training values are already readable. P3 is unaffected, since it is timestamped. The read is delayed, which is fail-safe.
- *With the check.* The remaining stop risk is a defect in the table code itself.

**Rewording step 1.** It is compatible with "keep the five-step order": the sequence is unchanged and the parenthetical "(existing embargo)" supports the reading. But it changes the wording of text the lead adopted and reaffirmed, and item 3 names the tables. So it needs an explicit lead ruling, with item 3 harmonised. It should not be a silent edit.

**The flag**

- Disclose it as above, and record it as an exception to the 12:02 ruling. Do not relabel it as compliant.
- It carries little information for P3. A trained model beating constant velocity on its own training set is expected, and it says nothing about the sign of e_x in the high-speed tier.
- Keep P3 at 0.70. If P3's text is edited after 20 November 11:52, state that it was written with the flag known.
- No further derived flags before the freeze. Treat the second flag the same way.

**What would change my answer**

- If any definition needed for the tables would remain discretionary after the freeze.
- If the addendum itself must cite the table digests.
- If any step-3 gate or positive seal consumes C-train.
- If the count job cannot run without a person seeing values.

## Q-C

**Choice:** The assignments below. I assume the gate spec's "formal pre-read freeze" is M3.

| Row | Required by | What is compromised if it slips |
|---|---|---|
| (a) rule content: final window-ordering rule, the 20,000 rows with frozen 2,000 prefix, current missing-input predicates, and a sentence superseding the stale spec clauses | M1 | The frozen addendum would not fix the resampling prefix, and two reviewed documents would conflict at freeze. |
| (a) amended, reviewed and pushed specs | M2 | Positive predictions would be generated under superseded predicates and budget, and regenerating sealed sets is a fork. |
| (b) seed-3 ledger and feature table, hashes bound | M3, and before seed 3's own positive predictions | Seed 3's window set and features would be fixable after the code freeze, so unbound inputs would reach the truth read. |
| (c) item-12 code | M3 | Descriptives coded after the freeze are not prospective; past M4 they could be shaped by truth. |
| (d) single entry point and full stand-in dry run | M3 | An unwired item would need a second truth read, and failures would first appear on real truth. |
| (e) step 1a wiring and constructed-case validation (the lookup rule itself in the addendum at M1) | M3 | Later seeds' reads would depend on an unvalidated lookup that could only be fixed after the first truth is known. |
| (f) `WOMD_PREDICTIONS` frozen, timestamped, hash cited in the addendum | M1 | After M1 the training values are readable and gate outputs accumulate, so the forecasts stop being priors. |
| (g) sealed arrays, SHA and feasibility counts | M1 | The freeze would rest on an unverified table definition. |
| (g) tables and digests (depends on Q-B) | M3, and not before M1 | The correction applied at the read would not be provably fixed before truth. |

**Rule text.** "Section 9 gains a 'required by' column as above. Step 2 waives only Gate K, seed three's production and the positive seals; it waives no other prerequisite."

**Reasons.** Each row sits at the last point before something irreversible depends on it: the freeze for content and forecasts, the producer pin for generated predictions, and the code freeze for anything bound by digest.

**What would change my answer**

- (a): if the earlier text makes the pushed wrapper-port spec an M1 prerequisite in so many words, the lead must meet it or supersede it explicitly.
- (b): if the addendum cites seed-3 counts, it moves to M1.
- (g): under the reviewer's timing in Q-B, it moves to M1.

## Missing facts

**Q-A**
- What the frozen day-band implementation returns on all-equal input. This can be tested on synthetic constants before the read.
- How the frozen day band handles resamples with zero standard error.
- Whether frozen code or text already handles a non-computable band, or df < 1, for θ1–θ4.
- The direction of each θ's claim relative to Δ, and which θs are read against Δ.
- Whether the new contrasts have any reference other than 0.
- Whether the 11:36 endpoint ruling was meant to cover θ1–θ4.
- The exact scope wording of the 10:47 ruling itself, as opposed to its source text.

**Q-B**
- The second yes/no flag.
- Who saw the flags.
- P3's date relative to 20 November 11:52, and its exact wording.
- Whether the forward task already logged non-finite counts.
- The addendum's rule for v0 equal to a cut point.
- Whether the table definitions are fully determined in v0.12.
- Whether the scope of "stop" is per seed or global.
- Whether any gate or seal consumes C-train.
- The original consultation text behind step 1.

**Q-C**
- The earlier text the reviewer relies on for (a).
- What the wrapper-port spec governs, and whether the producer consumes the missing-input predicates.
- Whether "seed three's production" includes its ledger.
- Whether the "formal pre-read freeze" is M3.
- What `WOMD_PREDICTIONS` authors have already seen.
- What the feature-table columns feed.