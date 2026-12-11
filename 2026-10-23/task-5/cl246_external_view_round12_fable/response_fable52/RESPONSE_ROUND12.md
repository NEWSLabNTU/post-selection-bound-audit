# Answers to section 4: what the hindsight agent-selection follow-ups show

## 1. What the results establish, and what they do not

**Established (development set only).**
- **Gains are first-order.** An action's gain is the projection of its shift onto the unit error direction (rank correlation about 1.0). An action's value is only which way, and how far, it pushes the Top-1 trajectory.
- **The shifts form a near-symmetric, essentially one-dimensional bank.** Mean cosine with −e is 0.02 with quartiles near ±0.8. Flipping the sign of the error keeps 71% of the headroom; rotating it 90° keeps 17%.
- **Most of the headroom is not about this window's future.** At least 78% of H̄ is reproduced with another window's error field, at every candidate count. At most about 14 mm (22%) is specific to the true future, and that is an upper bound on anything informational.
- **A swap's value follows the predictor's error, not the scene.** Cross-seed transfer tracks agreement of the two seeds' error fields and turns negative when they disagree.
- **A decision-time gain exists but is cheap to match.** S-PI realises 8–10 mm (about 3% of native error, about 15% of H̄) from ego speed plus brute-force shifts, with the band above Δ. A one-forward output correction and a three-forward ensemble match it.
- **Shifts are close to additive** across the removed and added agent (S-PI-cheap loses 0.8 mm).

**Not established.**
- That the choice of agents conveys any information about the future.
- That S-PI beats, or loses to, corrections. The −3.91 is biased against S-PI by the max-of-eight pick, and its band includes zero.
- That any gain survives on held-out data, another dataset or another architecture.
- That the speed-dependent bias is a real property of the predictor rather than of the pipeline or development sample.
- That selection and correction gains stack.

**Most tempting overclaim:** "A decision-time selector recovers 15% of a 20% headroom, so nearest-14 is suboptimal and agent selection matters." The mirror overclaim, "corrections are proven better than selection", is also unsupported.

## 2. Interpretation

**What S-PI's gain is made of.** I read it as a speed-conditional along-track bias correction delivered through a clumsy actuator.
- S-PI knows only the stratum prior and each action's shift. It picks the action whose shift points most along the prior.
- The gain sits where the prior is largest (20.4 mm at ≥ 5 m/s, 1.7 mm at standstill).
- The chosen swap equals the hindsight-best in 23–39% of acted windows out of roughly 435 candidates. That is only plausible if the bank is one-dimensional with a few dominant "lever" actions.
- Predicted 42 mm against realised 10 mm is, under a crude ± model (my arithmetic), what you get when the prior has the error's sign right about 60% of the time.
- The earlier history-only selectors failed (0.53 mm) because they lacked the shifts, not because they lacked the future.

**Selection versus correction.**
- Like for like, S-PI uses a mean prior, so its analogues are C-mean and C-shrink. C-shrink P10 gives 8.89 against S-PI's 9.75.
- S-PI beats raw C-mean only because its shifts are small (tens of mm against a prior of hundreds), so it applies a shrunken step automatically.
- C-med is better because the metric is median-seeking and the errors are heavily skewed. The 21 mm swing between C-mean and C-med at P3 shows this.
- After deflating the max-of-eight, I call S-PI and the best correction a tie in gain, with corrections winning by 435× on cost. The ensemble is a tie at 3 forwards.
- The only hint for selection is S-PI-L minus C-learn (rep) at +1.98 [−0.38, 4.35]. The "all" version is +0.40, so I weight it lightly.

**One inference of mine (not in the packet).** Under the first-order regime, the sign-flipped headroom equals the worst-action loss, so W̄ ≈ 0.71 × 63.9 ≈ 45 mm and W̄′ ≈ 50 mm ≈ H̄′.
- Against a donor error the bank is symmetric (about 50 best, 50 worst). Against the true error it is tilted (64 best, 45 worst).
- So there is a real window-specific tilt of roughly ±10–14 mm toward helpful shifts.
- I suspect this is predictor fragility rather than agent information. Mean |δ| is about 19 mm but best gains are about 64 mm, so the value sits in tail actions, which may be Top-1 mode switches. Natively wrong, near-tied modes would be both the high-error cases and the easiest to flip.
- Path geometry shared by the shifts and the window's own error would also produce a tilt.

**Ranked explanations for the dominant source of S-PI's gain.**

| Rank | Explanation | Probability |
|---|---|---|
| 1 | Generic stratum bias correction; the bias is a real property of this Top-1/ADE-trained model on this distribution (mode ≠ median, or train-to-dev shift) | 55% |
| 2 | Same mechanism, but the bias is largely a pipeline or sample artifact (time alignment, resampling, development-set shift) and shrinks when fixed | 20% |
| 3 | Bias correction plus a small selection-specific component (≥ 2 mm surviving after debiasing) | 17% |
| 4 | The 8–10 mm is mostly development-set optimism and heavy-tail luck, and disappears held-out | 5% |
| 5 | Mostly genuine information from agent choice | 3% |

**Forecasts.**
- S-PI P10 exceeds Δ on held-out: 70%.
- S-PI adds at least Δ on top of a pre-specified output correction: 12%.
- S-PI significantly beats a pre-specified correction: 7%.

## 3. What looks wrong or suspicious

1. **The along-track prior (−255 / +43 / +477 mm at 3 s).**
   - The sign pattern has an innocent reading: a median-seeking loss with skewed outcomes. Stopped vehicles sometimes pull away, so the prediction lags. Fast vehicles can brake harder than they can accelerate, so the prediction leads. C-mean hurting fits this.
   - But C-med should then gain about zero, and it gains 12–14 mm. The model is off its own conditional median on this data.
   - 477 mm at ≥ 5 m/s is about 50 ms of travel at about 10 m/s. That is one tick at nuPlan's native 20 Hz, so an anchor or resampling offset is plausible.
   - Check: regress the median along-track error on speed at every horizon. Flat across horizons and proportional to speed means a time offset. Growing with t or t² means a speed or acceleration bias. Repeat on training-split windows; present there too means a model property, development-only means a shift.

2. **Sensitivity to stratification.** C-mean moves from −9.1 to +4.2 and C-shrink from 1.8 to 8.9 between P3 and P10. This implies the bias is roughly proportional to speed within strata, which fits either a time offset or a speed-scale error. The check in item 1 covers it.

3. **S-PI uses the wrong statistic.** A mean prior was used although the median is clearly better. S-PI with a median prior is the fair comparison and was not run.

4. **The donor placebo is not a null.** A donor from the same speed stratum shares the stratum bias, so the 14.3 mm gap already excludes what S-PI exploits. The constant 0.78 ratio at every candidate count looks like a geometric alignment factor, not "more candidates find the informative agent". Check with donors additionally matched on path curvature and Top-1 mode.

5. **Tail domination.** The top 5% of windows carry 50% of the positive contributions, with 40 days. Studentized bands under-cover here. Check with leave-one-day-out and trimmed aggregates.

6. **Seed 3.** It has the largest headroom (70.3) and largest shifts but the smallest S-PI gain (5.2) and lowest placebo ratio. Larger shifts are not more useful shifts. Check its stratum bias and mode-switch rate.

7. **C-learn (rep) < C-learn (all)** (6.50 against 9.10) despite richer features. This is either overfitting or the zeroing of the 460 windows with L_w = 0. The +1.98 for S-PI-L is measured against this weakened baseline.

8. **Multiplicity.** There are about 20 method variants, and the best correction was chosen on the same data.

## 4. Next experiments, ranked by information per cost

1. **Bias audit (CPU, hours).** Run the horizon-by-speed profile of median error on training and development windows, check the 20-to-10 Hz anchor alignment, and compare with a constant-velocity baseline.
   - Changes my view: a constant-time-offset signature. Then explanation 2 becomes dominant and everything in section 3 of the packet must be redone after the fix. I would expect both S-PI and the corrections to collapse.

2. **Selection on the debiased predictor (CPU, stored outputs).** Subtract a pre-specified nested correction (C-med P10) from every action's output. Then measure S-PI's incremental gain with a residual prior, the residual hindsight headroom and its placebo ratio. Also run S-PI with a median prior, and with a wrong-stratum prior as a negative control.
   - Changes my view: an increment of at least Δ with a band excluding zero means selection carries something corrections do not (explanation 3 or 5). I expect under 1.5 mm.

3. **Mode-switch decomposition and zero-extra-forward re-ranking (CPU).** Measure the share of H̄, of the 14 mm specific part and of S-PI's gain that comes from actions changing the Top-1 mode index. Re-rank the six native modes with the same prior (one forward), and compute the oracle best-of-six.
   - Changes my view: if the gain is mostly within-mode continuous shifts and native re-ranking gets nothing, the input actuator does something output post-processing cannot. If re-ranking matches S-PI, the selection story reduces entirely to output-side post-processing.

4. **One-shot held-out confirmation, pre-registered, only after 1–3.** Use S-PI-cheap to save GPU. Arms are one pre-named correction (no max-of-eight), S-PI, the ensemble, and the increment from experiment 2 as primary endpoint.
   - Changes my view: the correction's gain vanishes while S-PI's persists, or the increment is at least Δ.

5. **WOMD replication at the cheap budget (about 59 forwards per window), then the second architecture.** Report the placebo, sign-flip and rotation ratios, the median bias, C-med, S-PI-cheap and the increment.
   - Changes my view: a placebo ratio below about 0.5, or an increment at least Δ on a predictor with no stratum bias. Agent choice would then matter where the predictor is calibrated.

## 5. The paper

**Strongest contribution.** There is no positive selection method here. The strongest paper is a diagnostic and negative-result one, built on three points:
- Hindsight headroom for input selection (about 20% of error here) is mostly a best-of-N property of a symmetric perturbation bank. A placebo-truth protocol (donor, sign-flip, rotation) exposes this: 78% is not specific to the true future.
- The decision-time residue (about 3%) is matched by a one-forward speed-conditional median correction and by a three-seed ensemble.
- Therefore placebo truth and a matched output-correction baseline should be mandatory controls for any "oracle headroom" or input-selection claim.

On one dataset, one architecture and development data only, this is workshop-level. It becomes a credible main-track paper only with held-out confirmation plus WOMD and the second architecture.

**The single result that would most change its strength** is the increment of selection over a pre-specified output correction (experiment 2), confirmed held-out and on WOMD.
- If it is about zero in both settings, the negative claim is clean and general.
- If it is at least Δ (I give about 12%), the paper flips to a positive one: a cheap additive selector (59 forwards) that adds information beyond calibration.