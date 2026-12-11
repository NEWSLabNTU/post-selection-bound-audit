1. **My probability of exclusion is 0.30:** 0.29 for a band wholly above zero, 0.01 for one wholly below, and 0.70 for a band containing zero. **I would not spend the dev read.**

   Let \(T\) be the all-window contribution of the S(F0)-acted set, \(g\) the contribution of its top displacement fifth, and \(\pi\) the fifth's *weighted* fraction of the acted set. Then
   \[
   E=g-\pi T,\qquad M=2g-T,\qquad E-M/2=(1/2-\pi)T.
   \]
   These identities apply within system, before averaging. Approximating all the \(\pi\)'s by 0.2, the magnitude-biased draws imply \(T\simeq(0.679+0.015/2)/0.3=2.29\) mm and \(g\simeq1.14\) mm for the average fake group. This would leave about \(2.501-2.29=0.21\) mm outside the acted set. Neither that residual nor \(T\) is a measured point in the packet.

   Transferring the 71.65% share literally gives \(E\simeq(0.7165-0.2)2.29=1.18\) mm. For comparison, beating half-widths of 0.772 and 1.277 would require shares of about 54% and 76%, respectively. My probability is a judgment, not power estimated from the fake draws. I expect displacement to select some high-magnitude differences, making the uniform width optimistic. I also discount the 71.65% transfer: if N6 helps in the same windows as selection, subtracting its gain removes precisely some of the signal being extrapolated. The fake draws do not measure that cancellation or reproduce the cross-system clustering of the real fifths.

   With positive exclusion the paper could say, “Among windows where S(F0) acted, the largest displacement fifth contributed more than its weight-proportional allocation of the S(F0) − N6 difference on dev.” With negative exclusion, substitute “less.” With coverage of zero: “The dev split did not resolve a departure from weight-proportional contribution.” That is not evidence of no concentration. Even positive exclusion alone would not distinguish a directional advantage from selection of large absolute differences.

2. **Use magnitude matching, not magnitude-proportional sampling, as the mechanical null.** There is a geometric reason to expect magnitude dependence. For the trajectories actually scored, the reverse triangle inequality gives
   \[
   |x|=|J_{\rm N6}-J_{\rm S}|\ \leq\ {\rm ADE}(\hat y_{\rm N6},\hat y_{\rm S}).
   \]
   The right side is not, in general, the grouping displacement from S0. Nor does the inequality imply that the probability of membership in the fifth is proportional to \(|x|\). A large move creates room for a large loss difference in **either** direction.

   My null keeps the actual fifth, each window's \(m=|x|\), and its weight fixed. Within acted windows it posits that the probability of \(x>0\), conditional on \(m\), system and whether N6 acts, does not further depend on fifth membership. If that conditional probability is \(p\), the null predicts \(E\) by replacing \(x\) with \(m(2p-1)\) in its weighted contrast. Estimate the sign rate using comparable magnitudes without the displacement flag; calibrate uncertainty at the day or scenario level, keeping the systems together. If the fifth has no comparable magnitudes outside it, do not claim to have separated the explanations. This null predicts the signed enrichment for the fifth's **actual magnitude mix**, including any tendency of large differences generally to favor S. The packet's fake group instead imposes its own magnitude mix.

   I would require both resolved positive \(E\) and an observed \(E\) above the upper 95th percentile of its magnitude-matched null reference for the stronger concentration wording. That would mean the fifth does better than expected even given the size of the differences it collects; it would not identify a causal effect of moving farther. For scale, 1.190 mm, not the mean 0.679 mm, is the upper-5%-tail benchmark of the packet's cruder reference. It is not a portable confirmatory cutoff.

3. **Register \(E\), in all-window mm, as the one descriptive statistic.** If \(w_A\) is the total acted weight and \(\mu_G,\mu_R\) are weighted mean \(x\)'s in the fifth and the remaining acted windows, then
   \[
   E=w_A\pi(1-\pi)(\mu_G-\mu_R).
   \]
   Thus its sign answers a comparison between two sets of windows, without dividing by a noisy net gain. \(M=2E+(2\pi-1)T\) spends resolution on whether the fifth beats *half*, not whether it is enriched. A plain share can explode or reverse interpretation when \(T\) approaches or crosses zero.

   Form the fifth by count within acted windows per system, use its actual hierarchical \(\pi\), then average the system contrasts and band them jointly on the planned sampling units. Compute the reference distributions for **that same statistic** in each read. My wording regions are:

   * Band above zero, above the matched-null cutoff: “Large-displacement acted windows were enriched in incremental performance beyond what their absolute differences predict.”
   * Band above zero, not above that cutoff: “The fifth was enriched relative to weight; this did not distinguish it from a magnitude effect.”
   * Band containing zero: “Relative enrichment was unresolved.”
   * Band below zero: “The fifth was depleted relative to weight.”

   Use “gain” rather than “relative performance” only when the relevant net contribution is positive: being less bad is not a win. None of these regions establishes a majority of the *overall* S − N6 gain; N6-only windows are outside the comparison. This is a descriptive secondary, not another materiality test.

4. **One candidate: a within-mode-status displacement rank trend on the paired \(x\).** Rank displacement continuously within each system's acted windows separately for B-changed and B-unchanged windows. Use the weighted covariance of \(x\) with within-stratum fractional rank, centered within stratum. A graded size advantage predicts a positive trend even without between-status differences. An advantage attributable only to changing top index predicts a difference between the two status means but zero within-status trend. This retains N6 in every loss comparison.

   The resolution argument is conditional but quantifiable. For a uniform fractional rank \(r\), a linear gain trend and constant independent residual variance, the signal-to-noise of the top-fifth indicator relative to the rank score is \(\operatorname{corr}(1_{r>0.8},r)=0.08/\sqrt{0.16/12}=0.693\). The continuous score has about 1.44 times the signal-to-noise for that gradient. There is no demonstrated resolution improvement for the actual day series: a sharp threshold rather than a gradient could favor the fifth. I would not add this as a second registered statistic.

5. **Option B.** Keep the planned magnitude-proportional reference as a scale check in the confirmatory reads, with the matched reference for interpreting \(E\). A dev read has a substantial chance of yielding an unresolved split, and even a resolved split needs a mechanical reference. C buys a larger total by giving up the comparison to the best tested correction. Neither justifies changing the plan.

6. **Sentence the paper can state without the read:** “On uncorrected nuPlan dev, the largest displacement fifth of S-PI-med's acted windows accounted for 71.65% of its net gain; nearest-native-mode crossings without a top-index change accounted for 46.93%, whereas all top-index changes together accounted for −0.98% (point decompositions); no corresponding localization of S(F0) − N6 has been established.”

   Those are marginal decompositions, not a gain estimate for the intersection of the fifth and the crossings. A positive, reference-exceeding paired \(E\) in the corrected confirmatory reads would widen the statement to incremental performance on those evaluations. Index agreement or disagreement by itself does not establish physical mode identity.

   **Numerical checks:** \(7.620-5.118=2.502\), not 2.501 at displayed precision; the per-system differences average to 2.5013, consistent with rounding. More importantly, the net share on A-flip windows is \(46.93-1.26=45.67\%\), **not** the older \(4.604/8.899=51.74\%\). The latter is attributed to a *step* in a decomposition; it must not be described as the net gain of a window group. The 10.97% A-alone count share versus 11.45% weight share is not an error, nor need ratios of averaged contributions equal means of system shares. The listed top-fifth counts leave about five B-alone windows. I see no other clear arithmetic contradiction. Section 4 is free of a **new** truth read, not free of truth-derived quantities.