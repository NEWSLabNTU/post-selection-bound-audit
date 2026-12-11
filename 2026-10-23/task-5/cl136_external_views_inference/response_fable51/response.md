Below is my view. I have tried to separate what follows from your document from what rests on my own knowledge; the latter is flagged.

---

## 0. A preliminary problem: the estimand and the resampling unit do not match

Before answering the questions, one thing stands out. You state the target as *conditional on the registered vehicle–date composition of the confirmation split*, with no superpopulation claim. But the registered method is a vehicle-day-level bootstrap, which is the estimator of a *superpopulation* standard error (it treats vehicle-days as exchangeable draws within city). Under the literal conditional estimand:

- For estimands 1 and 4 (frozen policy vs. no action; selected insertion vs. empty slot), everything is deterministic: frozen model, frozen policy, fixed data. The "expected gain given the composition" *is* the computed number. There is nothing to put an interval on, except window-sampling noise within each fixed vehicle-day.
- For estimands 2 and 3, the only randomness is the uniform random baseline, and that can be removed by enumerating all K (or K×dropped) alternatives and taking the exact expectation rather than drawing one. I would do this regardless of anything else.
- The crossed vehicle/date dependence is then simply *not a threat*: vehicle and date effects are part of what you condition on. The relevant dependence is temporal autocorrelation of windows within a recording.

So you have two coherent packages, and you are currently straddling them:

- **Package C (conditional):** target = mean over the 243 fixed vehicle-days of each day's expected gain over its windows. Inference = within-recording block bootstrap (or per-day variance from blocks, combined across days). Crossed dependence irrelevant. Claims cannot be worded as generalising.
- **Package S (superpopulation):** target = expected gain over a population of vehicle-days exchangeable within city. Inference must handle crossed dependence. Claims can be worded as "the policy improves…" in the way readers expect.

Readers will interpret almost any sentence in a results section as Package S. If you write Package C numbers under Package S language, a careful reviewer will catch it. Decide which one you mean, write it down, and then the inference question becomes much narrower. My recommendation below assumes you want S for the headline and will state C as the literal fallback.

---

## Q1. What can be claimed with formal inference closed, and how to present it

Legitimate claims:

1. The exact point estimates of the four gains on the sealed split, with the policy, model, and data frozen before the look. This is a genuine, pre-registered, single-shot confirmatory *measurement*; what is missing is a calibrated uncertainty statement, not the measurement.
2. Comparison of each point estimate against 0 and Δ, worded as "exceeded / did not exceed" the margin, not "significantly."
3. Descriptive dispersion: the registered day-level bootstrap band, *and* the token-cluster and date-cluster whole-cluster bands, with the variance ratios. Label all of them "resampling bands (descriptive; validity under crossed dependence not established)." Do not call them confidence intervals and do not attach a coverage number. Give the widest band equal prominence to the narrowest.
4. Leave-one-cluster-out ranges (token, date, city, component), and the sign of the gain in each of the two large connected components (150 and 92) separately. Agreement across components is a qualitative replication within the sealed split and will carry weight with readers even without a p-value.
5. Finite-sample descriptive facts: fraction of vehicle-days / of tokens / of dates with positive mean gain; per-token dot plot with n.

Avoid: "significant," "95% CI," p-values, "we reject." A short box in the results section saying "formal inference was closed by protocol because [one sentence]; intervals below are descriptive" is better than scattering hedges.

---

## Q2. Should you try to open formal inference, and how

Yes, I would try, for two reasons: (a) six to seven weeks is enough for a validation study of the kind you have already run, and (b) the paper is materially stronger with a calibrated interval, provided the method is frozen and timestamped before any new-model outcome is seen. The "closed" package remains the registered primary and must be reported in full regardless.

Options, with my assessment:

**A. Conditional estimand with within-recording block bootstrap.**
Resample blocks of consecutive windows within each recording (block length pre-specified, e.g., from the window overlap), treat vehicle-days as fixed strata. Cost: low; block length is the only tuning. Risk: the estimand is narrow and readers may object that it says nothing beyond those 243 days. Benefit: it is exactly what you wrote, and the crossed dependence vanishes. I would run this in any case as the formal version of Package C.

**B. Two-way cluster-robust variance (vehicle token × date), t reference.**
Own knowledge: the multiway cluster-robust variance (Cameron, Gelbach & Miller 2011) for a mean is V_token + V_date − V_token∩date; here the intersection is essentially the vehicle-day, so the correction term is your day-level variance. Known issues: the estimate can be non-positive-definite (here, negative) in small samples; and the token dimension has only 27 clusters. Fixes: use the conservative additive version V_token + V_date (drops the subtraction; conservative when the day-level term is positive, which it is), small-sample correction (CR2/CR3), and a t reference with df = min(G) − 1 = 26 or a Satterthwaite df. Cost: a day's coding, cheap validation (analytic, no inner bootstrap). Risk: conservative, so loss of power; but in a confirmatory setting that is the right direction to err.

**C. Pigeonhole / two-way bootstrap (Owen 2007; Owen & Eckles 2012, own knowledge).**
Resample tokens and dates independently with replacement, keep the cells in the product. Known from Owen's work to be somewhat conservative and to work on sparse arrays, which is your situation. Your 46/50 screen is consistent with that. Cost: heavier compute (10,000 replicates × 2,000 simulations × scenarios); use ≤999 replicates in validation. Risk: studentized versions with 27 clusters in one margin estimate tails poorly; Bonferroni 98.75% intervals push into those tails. I would prefer B as primary and C as a cross-check, or vice versa if your screen makes C easy to reuse.

**D. Crossed random-effects model (vehicle, date, residual) with REML or Bayesian fitting.**
Gives you variance components, which is a useful *diagnostic* to report after unsealing, but as the primary inference it is fragile with 27 tokens, unverified identity, and heavy-tailed gains. I would use it only as the dependence diagnostic, not as the interval.

**E. Independent-subsample design (maximal matching: distinct tokens and distinct dates).**
Valid under an additive crossed model with plain i.i.d. inference, but n ≤ 27. Too weak to be primary; possible as a robustness footnote.

**F. Components as clusters.** Only two large components; not viable. Note also that under an additive crossed model, dependence is not transitive — two days sharing neither token nor date are independent — so the component structure overstates the problem unless you believe in a stronger network-style dependence.

**What a credible validation looks like (for B or C):**
- Use the *actual* confirmation incidence matrix (which token on which date, city labels). This is metadata, not outcome, and using it is what makes the validation specific to your design.
- Generate day-level gains as μ + a_token + b_date + e, with the token/date variance shares spanning 0 to large (e.g., 0, 0.1, 0.3, 0.5 each), heavy-tailed (t3) and skewed residuals, sparse-action zeros at the dev-split abstention rate.
- Critically, a **token misidentification** scenario: true vehicle clusters differ from token clusters (randomly merge some, split others). If tokens are coarser than physical vehicles, token clustering is conservative; if they split one vehicle into several tokens, it is anti-conservative. The date dimension is secure; the token dimension is not.
- Acceptance rule written in advance (e.g., family-wise non-coverage ≤ 0.075 across all "plausible" scenarios at nominal 0.05, with stress scenarios reported but not gating), and the consequence of failure written in advance (formal inference stays closed).
- Do not calibrate simulation parameters on new-model development outcomes. If you need realistic effect sizes, use the earlier exploratory models' outputs and say so.

**One substantive mitigating point you should check in the dev diagnostic:** your estimands are paired within-window differences. Shared vehicle/date effects on the *level* of ADE (weather, route, sensor calibration) largely cancel in the difference. Residual crossed dependence in the *gain* comes through scene-type and traffic composition, which is plausible but likely much weaker than in the level. The 0.512 stress result is about dependence injected into the gain itself. Make sure the diagnostic targets the gain, not the loss.

**Stratification:** city strata with one token in a stratum (your 4/1/4 group) give no within-stratum vehicle replication. For the formal route I would treat city as a fixed covariate or drop stratification rather than stratify the resampling.

---

## Q3. Does the missed deadline matter in substance, and how to disclose it

In substance: the deadline's purpose was to prevent the inference method from being chosen with knowledge of outcomes. Training produces no outcome labels; you state none of the new models' development results have been seen. So the substantive guarantee is still achievable. What *has* been seen is the behaviour of earlier exploratory models and the whole data structure, and you did already run a method screen on an artificial layout. That is mild information leakage into method choice (you know roughly which methods give narrow vs. wide intervals). It is not nothing, but it is the same information a statistician consulting cold would have.

What it does not change: by your own rule, formal inference is closed, so opening it is a *protocol amendment*, not a late fulfilment of the original route. Call it that.

Disclosure, concretely: a deviations table in the appendix with the dates (rule set 1 Nov; training began 8 Nov with no route frozen; amendment proposed on [date]; method and validation plan frozen and hash-registered on [date]; development look on [date]; unsealing on [date]), a statement of exactly what information was available to the authors at the time of the amendment, and the registered descriptive analysis reported in full alongside the amended formal one. Register the amendment externally with a timestamp (OSF, or a signed git tag whose hash appears in the paper).

---

## Q4. How reviewers at robotics/ML venues will see each option

Own knowledge, and a generalisation: at CVPR/ICRA/IROS/CoRL/RA-L/T-RO/T-ITS, pre-registration is rare, crossed-dependence awareness is rarer, and the norm is mean ± bootstrap CI or ± std over seeds with no discussion of dependence at all. Consequences:

- **Closed with descriptive bands:** most reviewers will not object, provided there are error bars of some kind and the effect size is clear. The main risk is a comment like "no statistical test is reported" or "the authors admit their intervals are not valid." Mitigate by the component-wise replication and the cluster-level dot plots, which make robustness visible without a p-value.
- **Opened with a method validated after training started:** the median reviewer will see "two-way cluster-robust inference with simulation validation" as unusually rigorous and will not notice the governance subtlety. A statistically literate reviewer (more likely at an IEEE journal than a conference) may ask about the amendment; a clear deviations table answers that. I think the probability of being penalised for the amendment is low; the probability of being penalised for *hiding* it, if discovered, is high.

Either way, keep the governance narrative in an appendix and lead with the measurement. Reviewers will reward clarity about what was frozen when; they will not reward self-flagellation in the main text.

---

## Q5. What to pre-specify now

1. The estimand decision (C vs. S), in writing, with the wording template for the results.
2. Exact enumeration of the random baselines for estimands 2 and 3 (removes one noise source entirely).
3. Denominators and conditioning for estimands 2–4 (only windows where the gate fires? for the same deleted agent?), tie handling, and how abstentions enter estimand 1.
4. Seed handling: three predictor seeds — is the estimand per seed, averaged across seeds, or is one seed primary? Are policies refit per seed? This is a classic place for post-hoc choice.
5. Window weighting within recording and the treatment of the singleton component and the unverified-city days.
6. The dependence diagnostic: quantity (variance share of day-level *gain* by token and by date, from a crossed random-effects fit or from the variance ratios), the pre-set thresholds, and what each outcome triggers.
7. The descriptive sensitivity analysis parameters: block lengths, cluster definitions, seeds, number of replicates.
8. If pursuing formal inference: the method (B or C), the conservative variant, df/reference distribution, the Bonferroni family, decision rules against 0 and Δ, the validation scenarios and acceptance criterion, and the fallback if validation fails.
9. A pre-specified descriptive subgroup split of confirmation vehicle-days by whether their token/date appears in the predictor's training split (26 tokens / 44 dates overlap) — not for inference, but you will be asked about leakage and it is better to have decided the cut in advance.
10. Per-component and per-city reporting commitments.
11. The reporting template with blank tables and figures, and the lock of Δ.
12. External timestamped registration of all of the above before the first development look.

---

## Q6. Other things worth hearing

- **The vehicle-token question is partly resolvable.** Own knowledge, with uncertainty: nuPlan log names contain a `veh-NN` token, and the nuPlan database stores per-log metadata (vehicle name, map, and I believe calibration/extrinsics). If sensor extrinsics are available per log, matching them across days would verify physical identity. I am not confident the needed fields are exposed; it is worth an afternoon to check because it converts the weakest dimension of the design into a verified one.
- **Within-recording autocorrelation is the larger blind spot.** Overlapping or adjacent windows in one recording are strongly dependent. Your day-level unit handles this for Package S, but Package C depends on it entirely, and the dev-side window count (~20 per recording) means the within-day SE estimates will be noisy.
- **Δ is small.** One percent of baseline ADE is a demanding margin for a single-agent perturbation; be prepared for "clearly above zero, not clearly above Δ" and decide now how that would be worded.
- **Report the variance components after unsealing** regardless of route. Readers of later work on nuPlan will want to know how much day-level gain variance sits with vehicle and with date; it is a contribution in itself.
- **Compute budget for validation:** use the analytic cluster-robust variance in the inner loop and reserve the bootstrap for the final interval; 2,000 simulations × a 10,000-replicate bootstrap is unnecessary to establish coverage.
- **Keep the closed package as primary even if the amendment is approved.** Reporting both is the single most convincing thing you can do about the governance issue, because it shows the amendment did not change what was measured, only how the uncertainty was summarised.