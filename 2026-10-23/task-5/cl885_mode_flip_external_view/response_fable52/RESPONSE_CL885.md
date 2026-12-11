**Bottom line:** keep N6 as the comparator, but replace the "share of +2.501" with the contrast T = x_F − x_N on S(F0)'s acting windows, label flips by definition B, and run a stored-data resolution check before spending the truth read. My own expectation is that flips are the large-displacement tail of a window-specific menu, not a separate mechanism, and that the within-mode part is positive.

Notation: x_F, x_N, x_0 are the three zero-extended parts of S(F0) − N6, and X_act = x_F + x_N = 2.501 − x_0.

## 1. The four failing steps

1. **Uncorrected decomposition does not identify value beyond correction: partly closed.** The corrected baseline and a named comparator fix the baseline problem. Two things stay open.
   - "Correction" is one arm, selected on dev.
   - The split step fails: x_0 is probably negative (N6 gains where S abstains), so x_F and x_N can each exceed half of 2.501 and "mainly" has no fixed meaning.
   - Closing observation: inside flip windows, S(F0) beats a displacement of the same size along r_hat (S_proj, question 3). This is round 13's one-dimensional counterexample turned into a measurement.
2. **Nearest-mode reassignment is not a discrete change of the predictor's mode: open.** The candidate does not say which definition it uses. Closing observation (truth-free): the A×B cross-count, with landing ratio ρ = d(action Top-1, y0^m) / d(y0^k0, y0^m). The jump is real if most A-flips are also B-flips and land at ρ < 0.25. If ρ is spread around 0.5, these are continuous shifts crossing a nearest-mode boundary.
3. **Correction is not shown to win on within-mode windows: partly closed.** x_N is the right object, but the intended sentence never reads it. Closing observation: x_N's band not above 0, together with T's band above 0. If x_N's band lies above 0, this leg of H3 is refuted.
4. **Hindsight wrong-mode frequency is not S0-only detectability: open.** The candidate sentence does not need it, because the label uses the swap forwards. It matters in the other direction: if flips are detectable from S0, a one-forward re-ranker could reach them. Closing observation: the share of x_F recovered by a one-forward native re-rank scored with the same r_hat (question 3).

## 2. What "correction" should mean

**Definition.** A correction is a displacement of the C-med-corrected Top-1 output computed from one forward pass (F0 and the same ridge r_hat, same nested tuning), from the tested family of seven (N1 to N6 and CG). The claim is "beyond the best of seven tested one-forward corrections", never "beyond correction" unqualified.

**Primary comparator: N6.** It is the registered comparator for W2 and held-out, and it is fixed in advance there, so dev selection does not carry over.

**Best-of-six on dev.**
- Report S(F0) − N* beside it, where N* is the family member picked per outer fold from the other folds' stored gains. This needs no truth read.
- N6 leads the rest by about 3 mm, so N* will almost always be N6 and the inflation should be a few tenths of a mm, biased against S.
- The selection I cannot repair on dev is on the S side: the tuning repair moved the increment from about 1.2 to 7.6, and F0 was run beside F1 and F3. That keeps every dev sentence exploratory.

**Windows.** Aggregate zero-extended over all windows so the parts add to the registered quantity. Form the contrast on S(F0)'s acting windows. Report x_0 separately as "what correction reaches where selection abstains"; it is computable now from the stored acted flags. Flip-only is not enough: x_F > 0 alone cannot separate "flips are special" from "selection is better everywhere".

## 3. Remaining rivals and three additions

**My mechanism.** Swap responses are a window-specific sensitivity probe. r_hat is too noisy to apply directly (CG and N1 to N5 stall near +2), but it ranks well among displacements the predictor itself produces in this scene. Flips are the large items of that menu.
- The evidence: the menu must be the window's own (S − S_donor = +3.239), and size matters (S_dir loses 5.317).
- Round 13's generic-menu account predicts S_donor ≈ S, which the dev numbers contradict.
- Against H3, my account predicts x_N > 0, no step in excess at the flip boundary, and S_proj ≈ S inside F. H3 predicts the opposite on all three.

**Additions, all in the same truth pass:**

1. **S_proj (separates the most damaging rival, size bookkeeping).** Replace the chosen δ_a by its projection on r_hat. H3 predicts S − S_proj > 0 in F and about 0 in N. Bookkeeping predicts about 0 or below in both. Sentence changed: "flips to another native mode" becomes "large r_hat-aligned displacements; the mode label is incidental".
2. **R-native(F0).** Score S0's five other native modes with the same r_hat score and nested threshold, on the corrected baseline. If it recovers at least half of x_F, "that the best one-forward correction does not reach" becomes "that smooth one-forward corrections do not reach but a one-forward re-ranking does", and swaps are not needed. I expect it to fail: R-native(med) trailed S-PI-med by 4.7, and N4 sits near +2.
3. **N6's acted rate inside F, with x_F split by it.** Sentence changed: "does not reach" becomes "does not attempt" if the excess sits where N6 abstains.

**Rivals still standing:** an untested one-forward correction, S-side selection on dev, and seed dependence (the band is conditional on three seeds sharing the same windows).

## 4. Primary statistic and outcome regions

**Statistic.** T = x_F − x_N, in mm per window, zero-extended over all 2,915 windows, three-level aggregation, three-system average, nominal 98.75% day-level band. Flips carry at least half of the acting-window excess exactly when T ≥ 0. x_F and x_N are read with their own bands only to sort the middle regions.

| Region | Condition | Paper sentence | Next step |
|---|---|---|---|
| R1 | T band above 0 | "Mainly flip windows" allowed, with "in the mode sense" only if S − S_proj > 0 in F | Register T as directional secondary on WOMD and held-out |
| R2 | T band below 0 | "The excess is carried mainly by within-mode windows"; H3 refuted on dev | Drop the flip sentence; register the split as descriptive |
| R3 | T straddles 0; x_F and x_N bands both above 0 | "Both parts contribute; neither dominates" | H3's "minority carries it" is not supported; descriptive split |
| R4 | T straddles 0; exactly one part above 0 | "The [flip / within-mode] part is positive; the share is unresolved" | Same registration, no direction |
| R5 | T straddles 0; neither part above 0 | "Dev does not resolve where the excess sits" | See below |

**What R5 licenses.** The share interval (X_act + T band)/(2·X_act), and H3 marked "unresolved on dev", not refuted. It does not license a second read with another definition or comparator.

**Reducing R5 before the read:**
- Compute x_0 and X_act from stored files.
- Run the resolution calculation twice on S-acted windows, at flip rates 10%, 20% and 30%: once with random labels (optimistic), once with labels drawn in proportion to |gain| (pessimistic, since flips are likely the high-variance windows). Read only band widths, never the point.
- Go rule: spend the read if the pessimistic half-width of T is at most X_act/2, so that a true share of 75% or 25% would resolve. My rough guess is a half-width of 1.8 to 2.0 against X_act/2 near 1.75, so this is borderline.
- If no-go, skip the dev read and put T straight into the held-out registration. With 243 days the band shrinks to roughly 0.4 of its dev width.

## 5. Flip definition

**Use B.** It is already frozen in Stage 2, it is the predictor's own discrete event (which answers step 2), and it needs no distance, horizon or mode-spacing assumption that may not transfer to WOMD. Report A within B descriptively.

**What dev overlap would change this** (counted truth-free on legal actions and on each window's largest-displacement action):
- P(A | B) below 0.6: many index changes land nearest k0 (near-duplicate modes) and dilute F. I would switch to A-and-B, not to A alone.
- B rate above about three times the A rate, with B-only displacements no larger than ordinary within-mode shifts: the index is not a persistent mode. Then use A with the ρ < 0.25 landing condition.
- Low P(B | A) strengthens B; it shows A alone is boundary bookkeeping.

## 6. Probabilities

These rest on rough guesses: x_0 near −1, standard error of T near 0.7, true T centred slightly below 0.

| Region on dev | Probability |
|---|---|
| R1 | 0.08 |
| R2 | 0.17 |
| R3 | 0.27 |
| R4 | 0.31 (flip part only 0.10; within-mode part only 0.21) |
| R5 | 0.17 |

**WOMD.** "At least half of S(F0) − N6 is carried by flip windows", read as a point estimate with W2 > 0: **0.33** (about 0.68 for W2 > 0, times about 0.5). As worded, the denominator is net of x_0, so the sentence can hold while within-mode windows also carry more than half. For the stricter T band above 0 at the registered level: 0.14.

## 7. Missing facts and inconsistent numbers

**Numbers that look wrong or need a definition:**
- **Dsw share 0.479.** 4.604 / 8.899 = 0.517. The 0.479 is the mean of the three per-system ratios. By ratio of averages the share leg of the CL247 reading (at least 50%) is met; the conjunction still fails on the 12.75%. The spec should say which aggregate it meant, and the same applies to the 0.605.
- **Acting rate 0.842.** This equals 2,455 / 2,915. S-PI-med apparently acted in every replaceable window, so its threshold was not binding and "flips among acting windows" means "among replaceable windows".
- **Acted counts against increments.** Acted count × mean gain on acted ÷ 2,915 undershoots the increments: 6.62 against 7.620 for S(F0), 4.61 against 5.118 for N6, 1.23 against 1.703 for CG. Day weighting may explain it, but the aggregation of the "acted" column is not stated, and a flip share will move with it the same way.
- **Materiality.** +2.501 is below Δ = 3.185, its band straddles Δ, and two of three per-system bands contain 0. The quantity being split is not shown to be material.
- **Band shape.** Every band is exactly symmetric about its point, which is unusual for a studentized bootstrap; which variant is it?
- **Band level.** Dev and held-out use 98.75%, WOMD 95%. The split text needs its own stated level per dataset.
- **Family size.** "Best of six" omits CG; the tested one-forward family has seven members.

**Weak but relevant.** Across systems, the uncorrected flip rate (0.074, 0.133, 0.176) orders the same way as S − N6 (1.744, 2.744, 3.016). That is n = 3 with wide bands. System 20261008 still shows +1.7 with few flips, which is why I expect x_N > 0.

**Not found in the packet:**
- The flip rate of S(F0)'s chosen actions, and flip windows per day.
- The S × N6 acting overlap and x_0.
- Whether F0 was the best of F0, F1 and F3.
- Whether CG(F0) is round 13's B.
- Per-system arm increments, and a band for S_donor − N6 (−0.737).
- Whether CL247 stored S-PI-med's chosen actions.
- Near-duplicate rate of native modes and persistence of the mode index across forwards.
- Whether Δ applies to S − N6 on dev.