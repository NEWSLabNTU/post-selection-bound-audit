Three assumptions run through these answers:

- **Band width.** I treat a 98.75% band as about ±2.5 SE.
- **Held-out size.** I assume a held-out set of similar size to the development set (about 40 days).
- **Formal outcome.** The pre-written rule returned "anything else", so every reading below is descriptive.

## 1. What is and is not established

**Established:**
- S needs the window's own r̂.
- S does not need the full menu.
- S does not need the window's own menu for 57% of its gain.
- S does not need any menu for 67% of its gain.

**Not established:**
- That the remaining third needs the window's own swaps.
- Anything out of sample.

**N1–N5 versus N6**
- N1–N5 are effectively one arm. All go to s = 150 (grid end) with gates at g(r̂) > 145–320, act on about 11%, and sit +0.30 to +0.41 above CG with bands containing 0.
- K1–K5 ≈ +5.5 is therefore the earlier S − CG = +5.92 counted five times. It is not five independent wins.
- N6 rules out "the swap forward passes are needed for most of the gain": 5.12 ÷ 7.62 = 67% at one pass.
- N6 does not rule out a residual advantage for S: K6 = 2.50 = 0.78Δ, with l = 0.63 (SE ≈ 1.87 ÷ 2.5 = 0.75, so about 3.3 SE). Seeds 1 and 3 are E.
- N6 was identified as best after the fact and run once.

**S⁺ and S_dir versus S**
- S⁺ − S = +0.02, so the λ = 2.0 grid end cost nothing. The optimum is flat over roughly 2–5 and never at 10 or pure direction.
- S_dir − S = −5.32, so S needs a finite scale from r̂. "Direction only" is ruled out as a description of S.
- S_dir cannot say whether the scale matters for ranking swaps or only for gating. Its gate collapsed (action 38.3%, 14.3%, 0.4%; α = 1e7 in 5 cells). In the seed where it acted, it kept 5.73 ÷ 8.03 = 71%.
- The −29.9 "mean on acted" for S_dir is not window-weighted. It equals (10.1 + 0.5 − 100.4) ÷ 3. Pooled, it is (38.3·10.1 + 14.3·0.5 − 0.4·100.4) ÷ 53.0 = +6.7.

**S_donor and S_perm**
- S_perm = −0.45 (S − S_perm = +8.07) rules out a menu-only or best-of-435 artefact. The prediction must be the window's own.
- It does not say which content of r̂ matters.
- S_donor = +4.38 (57%) shows the output need not be a real model output for this scene.
- E7 is state A by 3.24 − 3.185 = 0.055 mm, and seed 3 is E. It is not different in kind from K6: E7 − K6 = 0.74 = N6 − S_donor.
- One crude donor is a lower bound for generic menus.

**S_rand58 and S⁺_cheap**
- S_rand58 keeps 6.82 ÷ 7.62 = 89% with 13% of the swaps, so the gain is not a rare-best-swap effect.
- An additive approximation suffices for scoring. Cost is about 28 + 31 + 0.87 ≈ 60 forwards, roughly 7× cheaper than 435.
- The ratio 1.097 is noise (+0.74 [−1.02, 2.49]). Neither arm shows the menu is needed.

**Most tempting overclaims**
- Toward selection: "S beats all six one-forward comparators with l > 0, so selecting among counterfactual outputs is what produces the gain."
- Toward correction: "N6 shows selection is a disguised one-forward correction and the swaps add nothing." K6 has l > 0 and u = 4.37 > Δ.

## 2. Mechanism for N6

**Mechanism.** The projection of r̂ on the dominant residual axis is a usable sign classifier over most windows, but its amplitude is badly calibrated. N6 is the only arm that takes one bit from r̂ and takes the amplitude from the stratum's error scale (κ·m_k). N1–N5 tie the step to g(r̂) or to a global mm constant, so tuning pushes them into the CG corner (rare, large).

**The 50.1% win rate is consistent with this.** 0.501·W − 0.499·L = 8.5 gives W − L ≈ 17 mm. Wins are near-full steps on large-residual windows. Losses include overshoot on small or orthogonal residuals even when the sign is right. A coin-flip sign cannot gain under a convex loss, so sign accuracy must exceed the win rate. I estimate 60–65%.

**What it predicts that alternatives do not:**
- The calibration curve of true projected residual against ⟨r̂, v_k⟩ saturates at about ±0.2–0.4 m_k. It is not linear.
- Gain per acted window in units of m_k is roughly constant across deciles.
- N1 or N5 given a κ·m_k step and a low gate recover most of N6 (≥ +3.5).
- N6 with a pooled, non-stratified step drops to about +3.

"Axis denoising" predicts that the third stays near +2, since N5 is already longitudinal. A tail artefact predicts sign accuracy near 50%.

**Implication for the earlier account.**
- "No usable step from r̂" survives (C, CG, N5).
- "Usable direction" shrinks to one sign on one population axis for two-thirds of the gain.
- The corollary that a menu of real outputs is needed to supply the step fails. A per-decile constant supplies it.

## 3. What S adds beyond N6

**As a forecast of S − N6 on new data, K6 is roughly unbiased.**
- N6's best-of-six selection pushes K6 down, but only by about 0.3 or less. N6 − CG = 3.42 is about 4.4 SE (1.93 ÷ 2.5 = 0.77), and N1–N5 are one arm.
- S(F0) was itself carried forward as the best of three feature sets (7.62 versus 5.24 and 3.12). That pushes K6 up by a similar amount.
- Tuning is symmetric: nested, three hyperparameters each. S's grid end is harmless (S⁺), and N6's κ is interior.
- My held-out expectation is +2.1.

**As an estimate of what the window's own swaps add over the best one-forward rule, K6 is biased upward.** N6 offers two candidate outputs per window on one axis with one step size, and it is a first attempt. S chooses among about 435 options. S_donor reaches +4.38 at one forward by a different route, and no arm combines the two. My estimate of the own-swap-specific part is +1.4 (range 0 to 3).

**N6 then select.** It would add, but sub-additively. Both arms spend the same signal on about the same share of windows (54% and 53%). My number is **+1.5 over N6** (total about +6.6, 80% interval 0 to +3). A jointly tuned version would reach about S's level, not N6 + S.

## 4. Decomposition

A three-way additive split is not well defined, for four reasons:
- N6 and S_donor are both one-forward arms and neither nests the other. A sequential "menu after one-forward" term would be 4.38 − 5.12 = −0.74.
- No arm combines them, so the overlap is unmeasured, and the arms are substitutes. The own-swap term is 2.50, 3.24 or 7.62 depending on what enters first.
- Each arm is a separately tuned policy acting on different windows.
- N6 and S_donor are lower bounds on their classes.

What the data support is a bound. At least 5.12 (67%) is available from one pass. At most 2.50 (band up to 4.37) needs anything S has that N6 lacks.

My forecast of what a nested experiment would show, which is a prediction and not a reading of section 4:

| Part | Increment |
|---|---|
| One forward (N6-type) | 5.1 |
| Generic stored menu on top | 1.1 |
| Own swaps | 1.4 |
| Total | 7.6 |

## 5. Artefact

**Most likely.** N6's +5.12 is a thin-margin, near-ungated bet whose mean is carried by the large-residual tail, probably the high-speed deciles where m_k is large. It is not a broad per-window improvement.

**Facts pointing to it:**
- The win rate is 50.1% at +8.5 on acted windows.
- N6 acts on 54.0 ÷ 84.2 = 64% of replaceable windows, with "act everywhere" in one cell.
- The window-weighted product is 0.540 × 8.5 = 4.6 against a day-weighted 5.12. For S it is 0.532 × 12.4 = 6.6 against 7.62.

**Consequence.** K6 would then compare gains living on different windows, and a few points of lost sign accuracy would erase N6.

**Check (stored outputs only).** Break N6's increment and K6 down by speed decile and by day. Report sign accuracy separately from overshoot losses. Recompute K6 with gains divided by m_k and with the top two deciles or top three days dropped.

## 6. Next experiment

Both experiments below should be pre-specified and run once. This is round 19 on one development set.

**Primary: nested menus.** All arms use S⁺'s score, grid and nested tuning with r̂(F0).

- **G (one forward):** the menu is {±κ·m_k·v_k,j for j = 1..3, five κ levels} plus the shifts of three label-free donors. The output is ŷ_c plus the chosen shift.
- **G+O:** the same menu plus the window's own swaps.
- **References:** N6 and S⁺.

The endpoint is P1 = (G+O) − G. It is the first contrast in which the own swaps enter as a strict superset.

| Outcome of P1 | Reading |
|---|---|
| u < Δ | Own swap passes add nothing material over one pass plus a library. The paper is about residual-sign correction. |
| State A | The selection claim stands. |
| Otherwise | Unresolved here. Carry G alongside N6 to held-out. |

Predictions: G = +6.2, G+O = +7.6, P1 = +1.4 with a band of about [−0.4, 3.2]. P(A) = 8% and P(u < Δ) = 45%.

**Second (cheap, tests the mechanism in section 2):**

| Arm | Predicted increment |
|---|---|
| N6 with r̂ permuted as in S_perm | −0.3 |
| N6 with a pooled step | +3.0 |
| N1 with a κ·m_k step and a low gate | +3.7 |

## 7. The paper and probabilities

**(a) Strongest defensible statement.** "On one development set, a rule selecting among stored swap outputs with a one-forward residual prediction gained +7.62 [4.74, 10.50] mm over a median correction (7.62 ÷ 318 = 2.4% of native error). About two-thirds of this was reproduced by a post-hoc one-forward sign-step rule. The remaining margin, +2.50 [0.63, 4.37], is positive but below the 1% materiality threshold and not resolved in two of three seeds. The gain requires the window's own prediction. It does not require the full menu, and it does not require the window's own menu for more than half. None of this is confirmed on held-out data."

**Overreach.** "Selection among counterfactual inputs extracts information unavailable to one-forward correction." Section 2 item 5 (five endpoints in D) and N6 both speak against it. The mirror claim, "N6 matches S", is also overreach.

**(b) Held-out days, everything fixed.** My expectations are S ≈ +6.3, N6 ≈ +4.2 and S − N6 ≈ +2.1.

| Event | Probability |
|---|---|
| S − C-med ≥ Δ with l > 0 | 0.85 |
| N6 − C-med ≥ Δ with l > 0 | 0.68 |
| S − N6 in state A | 0.18 |
| S − N6 with u < Δ | 0.23 |
| S_rand58 keeps ≥ 80% of S's increment | 0.78 |

**(c) Second dataset.** K6 is 0.78Δ here. With about 5,900 scenarios the half-width should be about 1.87 × √(2915 ÷ 5900) ≈ 1.3 mm-equivalent, or 0.4Δ. State A then needs a point estimate ≥ Δ, and C or D needs one below about 0.6Δ. Transfer uncertainty dominates.

| S − N6 outcome | Probability |
|---|---|
| State A | 0.20 |
| State C or D | 0.48 |
| Anything else | 0.32 |

- S − baseline in state A: 0.55.
- N6 − baseline in state A: 0.42.