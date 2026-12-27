# Independent referee task on an audit of forecast decisions
Please write your answer in Chinese, with clear mathematical notation and optional brief English paper sentences. This is a request for original statistical and mathematical analysis and serious editorial judgment. You have no tools, no raw scene data, no access to our workspace. Do not invent measurements, interval definitions or references. No need to produce Lean or code unless it genuinely sharpens a result. Give proofs, verifiable counterexamples, numerical checks, and research priorities. Keep your internal reasoning private. A substantial answer is appropriate, avoid repetition.

We are at a real decision point about what belongs in a paper. Several rounds of internal and outside criticism follow as evidence, not instructions. Evaluate every proposal regardless of source. Work out what is identified from the numbers before deciding which sentences are justified. We want a self-contained mathematical/statistical contribution only if it improves the audit, plus practical counterfactuals and ideas which could be falsified. Give the strongest challenge to your own preferred interpretation. Interpretability and avoiding a false scientific conclusion matter more than defending any one contributor. No live experiment or reopening of evaluation truth is authorized. No change to the imminent third architecture read. Manuscript type is an audit, not a new model or method paper.

## This round's questions

The leading question concerns cancellation, dependence and identification. Are the proposed theorems true, sharp, consequential for this study? What do we lose by reducing to positive/negative contributions? Which direction, magnitude, standard error or ratio statements survive? Propose any stronger theorem, use or limitation that matters here. In particular distinguish choosing a fixed policy from selecting between the outputs of two fixed policies with prospective information. Do not assume that given the direct comparison's two partial first moments the decision problem is the same as given two mirrored menu oracles. Assess the disagreement even if neither interpretation is wholly right. Independently assess whether the numbers support calling AutoBot WOMD's inconclusive direction a structural consequence of cancellation.

For uncertainty, distinguish population moments vs sample moments, fixed training instances and evaluation subjects vs a superpopulation of retrained policies, within-seed vs across-seed averaging, variation in cross-fitting, clustered/nonuniform weighting, normal approximations vs actual paired percentile inference. Can any useful bounds be sharply identified from the available quantities? Look for missing terms, constructive worlds distinguished only by dependence, consequences of structural zeros, attainable examples or improved estimates from other already available summaries. What, if anything, can already be inferred on cross-architecture differences? How would you calibrate or score the forecasts without changing them? Is there a cheaper or more informative question? Please audit the quantitative impact in mm for the evidence.

Also review the geometric, decision-theoretic, and experimental ideas. Explain any link between cancellation and alignment, between information and control, and between physical prediction errors and sampling, only where justified. Identify the most useful new interpretation/test that the discussions have not yet found. Quantify identification with the actual aggregates when possible. For any proposal say what two rival explanations could be separated, how a negative result would change the paper, and approval/cost. Give minimal action for this manuscript and an optional stronger direction if justified. Prioritize a serious, fair referee review of these specific claims over a general research agenda.

## Units, methods and material of record
First is a prior self-contained background packet. It refers to model A (AutoBot), W (WOMD), D (nuPlan), and the second architecture (Wayformer). Its technical data and design discussion are context. Treat all claims of evidence and interpretation even there critically. The new proposals, previously derived tables, exact rounding and registration notes AFTER it supersede the older ones. Some symbols were overloaded in earlier rounds. Throughout this round use D or d for paired signed difference when not a dataset name, M for mean displacement, L for mean absolute realized ADE change. Do not assume self-contained summaries imply access to underlying draws or covariances.

## Editorial task and limits
This is an audit paper. The overarching question is which evidence from an ex post action menu translates into *incremental* value of selecting objects under a fixed input budget over a calibrated output and a reasonable single-forward counterfactual informed by the same observed history. The literature often evaluates a menu by best-of-K ADE instead. We also care about compatibility of these tasks and legitimate uses of an oracle. This is not a proposal to market a new policy. A cheap comparator matters insofar as it tests the audit. Strategy alone is not causal intervention on road users. No raw outcome access here, no reopening the held-out dataset, no extra forwards. A future development-only replay on existing ledgers and original folds would require an exception and would be post hoc. Do not condition a third architecture's first registered table on such a replay or add columns to it at this stage.

We have five architectures, eight dataset/model combinations in scope, two models so far with decision-stage figures in W, one with an opened D holdout. Some techniques here only studied on A. The two observed models have very different gain composition despite similar W2. Registered intervals and scales are for their original contrasts only. Consider dependency across seeds, non-iid data, multiple exploration and selection, failure of pooled/stratum collapsibility, proxy vs actual ADE. Do not retroactively change adjudication or treat any post hoc prediction as replication. The following is the common evidence base with supplemental material and several competing conjectures.

## Setup

Fixed budget of input objects, forecast one target. Model A evaluated on dataset D (development and a previously opened, now closed holdout) and dataset W. Other architectures on W are a scope check. Evaluation is 3 s top-1 ADE, mean of 30 Euclidean errors in mm. All "X minus Y" numbers are improvement J(Y)−J(X), positive good. Primary descriptive readout W2 = S minus N6. C denotes a fitted speed-bin median output correction (cross-fitted in development, no assumption of population optimality), applied before both arms. Let r = calibrated output minus truth. ρ(z)=mean over frames of Euclidean norm. The action gain above C of adding δ is ρ(r)−ρ(r+δ). Absence of a feasible replacement or an abstention gives exactly zero incremental gain above C. Paired comparisons average over ALL windows with original hierarchy, then equally over three trained seeds 06,07,08. Seeds are not independent evaluation samples. On D, windows equal within recording, recordings equal within vehicle-day, days equal. D-dev 2915 windows, 2455 replaceable, 40 days, original 5 outer folds, inner choice, out-of-fold evaluation. D-holdout 4817 eligible windows in 243 days, one recording each, 4081 replaceable. Parameter fits on full development precede holdout. No new access to holdout or new model forward is planned. Any post hoc D-dev experiment would need one scoped exception and must not delay the next architecture's frozen first read. We can propose analyses from existing action banks on dev. This is not a priority to roll out a new tuned method.

In A on D-dev, S and N6 start with the same F0 features and same ridge prediction of r, called rhat, with alpha=0.1 on both arms in all 15 seed-folds. On holdout alpha and fit arrays are stored separately; numerical equality not verified. The two arms use the same historical information but S consumes many model actions. S considers 14 L legal single object replacements, L outside candidates. For the top output trajectory per action let δ_a be displacement vs unmodified top output. The S score is the best predicted ADE gain g_S = max_a [ρ(λ_S rhat)−ρ(λ_S rhat+δ_a)]. The maximizing action is used if score > threshold τ_S, one frozen tie rule. Else C. λ_S and τ_S selected jointly within training data. 14 of 15 dev fits choose λ_S>=1.5, one 0.7. One fit uses threshold −infinity. Direct correction C(F0) in contrast chooses λ=.1 in 12 and 0 in 3 (checking opportunity), CG with gate mostly .2–.5. These are different objectives. The ordinary C baseline here is C-med, not C(F0).

N6 gate is |<rhat,v_k>| in flattened 60D, larger than a fitted threshold. Zero projection or no trained layer prevents action. v_k is the first right singular vector of training residuals in speed stratum k, rescaled to ρ(v_k)=1. k indexes one of ten speed strata P10, specific to fit. m_k=median training ρ(r) in k. The action is to subtract c=κ m_k sign(<rhat,v_k>) v_k from C, with κ and threshold selected jointly. κ grid .05, .1, .2, .3, .5, .75, 1.0. One dev threshold is −infinity. M1 shares the exact N6 act mask and step magnitude but subtracts κ m_k rhat/ρ(rhat) (fallback N6 if zero). N1–N4 gate on ρ(rhat), N1 uses rhat direction and fixed step, N2 clips magnitude, N3 smooth projection and N4 native subspace projection normalized; N5 is longitudinal clipped with its own gate. Separate fit choices. D speed report P3 is v0<.5, .5≤v0<5, v0≥5 m/s anchor ego speed.

## Evidence, all supplied numbers rounded

D-holdout S vs C 6.324, N6 vs C 2.530, W2 +3.794. Nominal 98.75% day [1.981,5.607], vehicle/date [1.755,5.833]. Operational Δ=3.185. Per seed W2 5.00052/4.54494/1.83703, N6-C 1.58736/2.86586/3.13580. Compared to the uniform mean over legal actions on S-active windows only (other windows both C), S gains 7.076 over all. Compared to forced choice using a predecision difficulty score with matched counts, own timing gains S 1.989, N6 3.600. Switching N6 to a stricter registered threshold moves N6 by +.331 overall. N6−M1 +.1263, day [−.305,+.557], cluster [−.327,+.580]. M1 uses no substitution. A,W: N1–N5 vs C +9.44 to +9.69, N6 +15.406, M1 +15.926, N6−M1 −.520, paired 95% [−.780,−.258], S +16.615, W2 +1.209 [−.573,+3.070]. Other model W2 +1.445 [.829,2.086], N6 only +.111 vs a different training calibration reference. Do not extrapolate A's mechanics to all models.

The following D-holdout P3 table includes L=0, conditional means with weights recomputed WITHIN each speed bin (equal days with at least one such window, then equal matching windows each day). No joint table with J or P10, no within-day counts by band supplied. Each row is (seed, speed, n, days, rS, rN, N6-C, W2), r=day-weighted rate.
06 low 1639 240 .31028 .34980 .99650 1.58366
06 mid 1190 243 .85397 .35164 −.87268 4.87924
06 fast 1988 243 .82083 .20013 1.20070 7.25449
07 low 1639 240 .07556 .65354 −.65058 2.78748
07 mid 1190 243 .62779 .65606 6.50650 .99063
07 fast 1988 243 .62799 .58760 3.92176 6.08857
08 low 1639 240 .30405 .67868 −1.05627 −.81790
08 mid 1190 243 .85711 .66695 2.45987 1.69296
08 fast 1988 243 .81702 .56828 6.33635 2.70009

Separate J strata are seed-specific realized native ADE quintiles within replaceable windows only. Each has 816 or 817 windows. AUC is hierarchical weighted P(J_active > J_inactive)+half ties, for actual act flag, not for gain. S .920/.799/.915, N6 .510/.545/.530. Replacing J with a decision-time predicted difficulty score gives S .671/.623/.657, N6 .495/.517/.483. For 07 raw S counts by increasing J are 6,271,565,591,623, N6 609,534,564,601,663. Within-bin day-weighted W2 +.492,+16.417,+19.122,−3.000,−4.889. N6−C −.885,−28.712,−36.596,+10.715,+64.524. 06 and 08 raw S counts Q1 130 and 196. All three S and N6 incur avg losses vs C in J bins 2 and 3, gains in 4 and 5. W2 in bin 1 +.246/.492/−1.030. Raw count AUC coarsened to J bin (ties within bin), restricting to Q3–5 gives S .478/.540/.477 and N6 .583/.571/.547. N6 in Q3 conditional on acting loses 104.736/52.543/17.696 mm on avg. The physical step is constant per seed-fit-P10 when on. From a triangle inequality, if y is mean gain vs C and p act rate in a bin, |y|/p ≤ conditional mean step ≤ (2 mean J(C)−y)/p. E.g. seed 07 N6 Q1 upper 7.20, Q5 lower 77.00. No matching of P3 with J inferred.

D-dev vs C: N1–N5 +2.01 to +2.12, N6 +5.11846, M1 +5.38, N6−M1 −.27 [−.82,+.29], S +7.61996, W2 +2.50149 [.630,4.373], S_rand58 +6.81543 (subsample up to 58 replacements and redo S scoring and inner selection, 48.94 vs 566.35 mean all forwards, N6 1). A separate fixed native mixture adjustment compared gates ranking by mean substitution displacement vs native mixture displacement on eligible windows. At quotas 2/5/10/20 percent, paired differences −2.118/−2.588/+.193/+3.704 mm, last descriptive interval [1.560,5.849], no test of the change with quota. Distinguish timing, action, eligibility.

D-dev oracle single replacement gain H vs native top using true residual and allowing no-op 63.899. Matched donor residual H' 49.609: same speed tier, different day, similar actual error norm, rescale to exact native error norm of recipient, 20 donors, reoptimize and score under EACH donor pseudo-target. Sign flip retains .710, 90 degree rotation .173 (mean of seed ratios .174). At k≤5 greedy replacements H +12.883 extra vs k=1, H' +12.361 extra. S_5−S −.046 [−2.441,+2.348]. On W increases +18.645 and +16.907, actual +.351 [−1.230,+1.916]. D-holdout S_k−S for 2/3/5 −.358/−.606/−1.123 both bands include zero. D-dev S_perm (same window menu but another same-fold, same P3 window's predicted residual) −.445 [−1.214,+.324] vs C. S_donor (own predictor, another day same P3 nearest speed window's full displacement menu) +4.381 [1.814,6.949] vs C. S−S_donor +3.239 [.856,5.622]. Both redo inner fitting as separate policies. They are different constructions from H'. Prior idea was that accurate timing and menu identity are complementary. Competing views: one input is dispensable or the comparison is driven by scaling, tuning or opportunity rather than conditional complementarity.

## Supplement A. Earlier independent checks and open issues

1. In D-holdout, grouping J into quintiles with equal raw weights, the S-minus-N6 difference in coarse AUC is .3758, .2612, .3715. Contributions from pairs involving Q1 are .3528, .2076, .2642. Those from pairs both in Q3..5 are negative. Q1 W2 conditional contrast is small, so it is tempting to say the AUC and W2 come from different windows. Each active window participates in many pairs. The two statistics do not have the same support. No within-day proportions needed for combining P3 bin means are released. In fact every common nonnegative mix of the three conditional speed means must miss at least one seed's total by .278265 mm. High speed gives the largest within-stratum W2 in each seed. On D-dev P10 bins independently formed by all replaceable speeds for description (not each fit), replacing contributions outside last four bins by zero gives W2 +1.53754 of +2.50149. Distinguish descriptive weighting from prevalence or a causal effect.

2. Fitted thresholds are not invariant across seeds. Holdout N6 chosen gate grid nominally 35%,75%,75% in training, actual on eligible replaceable windows 33%,73%,74%. No evidence an intervention that changes the original gate to some other rate corrects a "failure." D-dev S acts on 1840/1451/1360 windows, N6 on 1525/1529/1668 out of 2915. N1,N2 match step and threshold and predictor hyperparameters. In 14/15 outer fits, the gate threshold is at least the step, so N1=N2 on actives by construction. Only one fit allows a step difference up to 4.791 mm. S_dir, a direction-only limiting prediction score, minus S is −5.317 [−8.737,−1.898], yet it acts 1117/417/11 times. S with extended scale grid minus S +.021 [−1.205,1.247]. Different policies redo inner tuning. D-dev N6 vs M1 −.2660511 [−.817,.285]. D-dev S minus another window's predicted residual reranking policy +8.065 [4.974,11.156]. Also a separate experiment: add a prestored displacement bank to N6, +.155 [−1.182,1.492]. Add an option for own-window menu to override that policy, another +1.363 [−.033,2.758]. The latter compares two concrete policies. Costs and baseline matter. These do not form a balanced factorial across all designs.

3. Original comparator facts. On W, A: calibration C vs native +6.53584439, training-fold calibration vs native +6.82134159, N6 above C +15.40613417, M1 +15.92610586, S +16.61475167, S above N6 +1.20861750. The 95% paired interval crosses zero and both registered upper limits are below the practical reference 3.78928. W, model B: +2.08784906, +2.56423329, +.58759276, M1 not reported here, +2.03267364, W2 +1.44508089 [.829,2.086], reference 2.70185. On D-holdout A: native to C +14.26386259, step to N6 +2.52967241, step to S +3.79416323. On W model A, aggregate difference in positive parts of S and N6 gains above C is +.198, difference in avoided negative parts +1.011. On B those are +2.924 and −1.479. The means of absolute paired S−N6 realized changes are about 54.430 and 11.235 respectively. The ex post comparator S vs best per window of C and N6 is −18.182 and −2.146. Negative does not imply only loss avoidance. No mechanism evidence may be generalized automatically. No label-free displacement D published in that W decision table. On D holdout the three multi-swap W2-like increments above N6 are 3.43653,3.18827,2.67119, all lower limits above zero, all intervals include 3.185. Their differences from S all include zero in both bands.

4. Action-menu oracle measured relative to *native* output, no-op allowed. For clarity, H+, H− are expected per-window optimized improvement with actual residual e, and with its negative, keeping menu unchanged, re-optimizing separately. In D dev single swap H+ = 63.898981, H− = 45.371021 mm. W A H+ = 75.105675, H− = 51.398496 mm. On D dev *native* six trajectories H+ = 194.369, H− = 149.110 across all windows, matched donor = 160.488. Restricting to replaceable windows and renormalizing yields H+ 191.084, H− 146.196, matched donor 158.677. Keeping original total weights with zeros for nonreplaceable windows yields H+ 165.908. Only compare supports exactly. With matched eligibility, a native-mode reranker minus swap under a speed prior is −4.715 [−10.057,.627] using median and −6.061 [−9.975,−2.146] using mean. Swap with median prior vs calibration C-med −4.758 [−9.447,−.068]. These arms precede the calibrated S(F0) policy and use another baseline. Matched donor pseudo-target norm uses the observed error size; it is not available at decision time. W A sign retention .68435 as ratio of means and .69347 as mean of ratios. At fixed label-aware optimized action across a sign change G_e(a)+G_{−e}(a)≤0. With two actions a,b the sum G_e(a)+G_{−e}(b)≤ρ(a−b). Other evidence in W A: near .98 retention for self oracle winner under small perturbation and ~.41 when transferring a winner to an independent seed. Procedure differences matter, gaps do not identify noise fractions or components. Our existing audit forbids interpreting H−H' or sign/transfer ratios as deployable headroom, fractions of noise, or causal decompositions.

5. Development concentration test. For each window average the three seeds' N6 vs C gains, take the original hierarchical contribution (multiply by its original weight), then among 2206 nonzero windows zero out the 67 largest signed contributions (top 3%, ceil) without changing weights. Mean +5.118462728 falls to +.264281670. Precommitted sensitivity flag if ≤0, not met. 33/40 positive day means, retaining 38 days after removing best two gives .8795 of original, largest day .0833 of total. W2: 27/40 positive, remove best two days gives .7735, largest day .1440. Only N6−C got the 3% diagnostic. No registered discount criterion fired. A skeptic: this same top share ~94.84% is possible with 2206 iid equal-weight Normal gains, mean ~6.76, sd 90 mm, plus zero windows, so cannot evidence rare special scenes. Another phrasing was “mean is difference of two large tails.” D-dev individual-seed conditional loss *rates* averaged over seeds among acting windows: N6 ~.4993, S ~.4380 by raw count. These are not full-distribution gains, nor for per-window seed average. For W2 a symmetric trim, sign-specific gross shares, absolute changes or influence diagnostic are possible. Distinguish which summaries are already known from what is identified.

## Supplement B. Measurement facts, including often overlooked aggregates

Use V_X = E[realized G_e(δ_X)] over all windows, above C, abstentions zeros; e here calibrated residual. Let D_X=Eρ(δ_X), η_X=V_X/D_X when meaningful. E represents fixed weights and equal-seed pooling (sum weights to one). Nominal changes in predictions are measured on the same 30 output frames. Floating error negligible for these aggregate magnitudes. An earlier D-dev prior-only S-PI-med WITHOUT calibration relative to native output had acted_U=8.89886709, acted_per_mm=.23177024 pooled, top displacement fifth contributes 6.37560551 at .27348809 and carries .60716395 of displacement. This comparison does not report D for current S(F0) on D-dev.

For model A on D-holdout we have ALL the following aggregates already on disk, same eligible windows and same weighting. Compute whatever is possible with them. No raw rows. A_i and B_i = original S and N6 act flags (letter A overloaded with architecture A only in this notation). On A_i=1, output of S equals calibrated baseline plus selected raw top swap trajectory minus native raw top trajectory. The same calibration is subtracted from both trajectories. Else S=C. N6=C when B_i=0. Define X,Y = signed gains of S,N6 above C. V_X=E X and V_Y=E Y, h_S=E[(-X)_+], h_N=E[(-Y)_+], D_A=E[A_i(X−Y)] (legacy label for a **gain**, not a displacement), T_off=E[(1−A_i)|Y|]. A separate preregistered table reported R1=E[A_i X]/E[A_i ρ(selected raw−native raw)] and R2=E[A_i(X−Y)]/E[A_i ρ(S output−N6 output)]. All use original total weights. The second denominator excludes windows where S abstains. No separate Euclidean displacement of N6 supplied. The following seed rows are in order V_X V_Y h_S h_N D_A T_off R1 R2
06 6.587884972 1.58736458 14.630467211 15.090660721 4.813811754 .64140189 .14418626424757 .091770060928624
07 7.410797142 2.86585532 14.81924142 25.06239691 3.808206028 7.65450319 .15769064372843 .08863801862681
08 4.972824820 3.13579733 15.22436050 14.29691666 1.773098893 .41325789 .11049895724644 .0494835328640

There is also an exact descriptive partition. On S-active windows, define high displacement as strictly exceeding seed-specific 80th percentile of raw S displacement. Original total weights, zero outside. Contributions to V_X from high group per seed 5.56963903,5.18093190,3.54037073. Contributions to D_A from same group 2.41450494,1.39048164,.35614614. Shares of S displacement .5959558924,.5116476954,.5629977233. Non-high among actives is the complement. The table is descriptive. An act flag, step, ADE gain and gain on a selected subset have distinct denominators. Also independently, for held-out S minus N6 on A_i=1, group by two changes (closest native trajectory to the selected output; original top-number switching). Neither flag changes +2.590 to all-window W2, only closest changes +.230, both change +.628, number-only small suppressed. No identity of true semantic mode is available. 


## Current numerical design and two earlier technical notes
On W, 5,858 aligned scenarios, same cases for three passing fitted seeds 06,07,08, per-seed equal-case statistics. Paired W2 positively oriented toward S. For intervals the registration uses a common n-out-of-n scenario bootstrap matrix (20,000 draws of n, PCG64, quantile by linear interpolation, fixed predictions and same sample indices for all three seeds, seed weights 1/3). Pool each contrast linearly across seeds within a scenario/draw. This is explicitly how the second model computes its point and paired interval. It is not an experiment with three disjoint evaluation sets. First model 95% W2 paired interval [-0.5734251959133233,3.0702974815678545], a second wider band [-0.9858570625917984,3.4664660766476056]. Second model 95% by seed and pool (point,low,high): (0.82139403614,0.23828533515,1.39506928090), (1.17758917981,0.52047942026,1.83015341375), (2.33625944385,0.91410562298,3.82863144765), (1.44508088660,0.82880169873,2.08576663196). These are not analytic normal intervals. Models are actually fixed in the conditional reanalysis, not retrained per bootstrap. Fitted evaluation rules use cross-fitting. No full bootstrap draws available here. AutoBot W T_off = all-scenario E[|d| 1{S off}] = 0.24846869771,0.48335033162,1.90072073567. D holdout T_off = .64140189,7.65450319,.41325789. Off-S signed means are in the tables. For Wayformer W S acts 1015/1446/965 out of 5858 respectively, no T_off reported, no guarantee that d=0 if S abstains. Do not assume marginal act rates give joint rates. Do not transfer a support condition across architectures. In particular whether no available swap forces N6 to be zero would require verification. No within-window cross-seed sign or covariance records supplied. Nominal vs stricter reference thresholds and heldout units matter.

Here are current derived aggregate tables with more digits (pair+ and pair- are both magnitudes), followed by a prior mathematical argument and an internal analysis. Sections are from different rounds, may conflict or be challenged. No data-generation facts may be inferred just from a file name or a proposed design.

1 tag VS VN W2 LS LN QS QN diff_pp amount balance Lpair Qpair pair+ pair- common_abs_eachArm betaS/betaN
Hold20261006 6.58788497 1.58736458 5.00052039 35.84881939 31.76868602 0.59188427 0.52498316 6.69011029 0.47683470 4.52368569 41.33771295 0.56048376 23.16911667 18.16859628 13.13989623 3.67784749
Hold20261007 7.41079714 2.86585532 4.54494182 37.04927998 52.99064914 0.60001270 0.52704114 7.29715594 -2.02541222 6.57035404 40.47868720 0.55613994 22.51181451 17.96687269 24.78062096 3.69853839
Hold20261008 4.97282482 3.13579733 1.83702749 35.42154582 31.72963064 0.57019492 0.54941434 2.07805783 0.44158721 1.39544028 27.47186195 0.53343471 14.65444472 12.81741723 19.83965725 1.42053743
Holdpool 6.32383564 2.52967241 3.79416323 36.10654840 38.82965527 0.58757187 0.53257397 5.49978915 -0.32716996 4.12133320 36.42942070 0.55207554 20.11179197 16.31762873 19.25339148 2.68839978
simple-mean/seed Hold 0.58736396 0.53381288 -0.36899677 4.16316000 0.55001947
Hold-omit20261006 6.19181098 3.00082632 3.19098466 36.23541290 42.36013989 0.58543867 0.53542040 5.00182686 -0.74022882 3.93121347 33.97527457 0.54696040 18.58312962 15.39214496 22.31013911 2.41213161
Hold-omit20261007 5.78035490 2.36158095 3.41877394 35.63518261 31.74915833 0.58110461 0.53719124 4.39133689 0.45970052 2.95907342 34.40478745 0.54968457 18.91178070 15.49300675 16.48977674 2.18074504
Hold-omit20261008 6.99934106 2.22660995 4.77273110 36.44904969 42.37966758 0.59601541 0.52626979 6.97456220 -0.72522681 5.49795791 40.90820007 0.55833465 22.84046559 18.06773448 18.96025860 3.65497446
WOMD20261006 15.55770101 13.58921916 1.96848185 46.26276946 47.66840839 0.66814494 0.64253905 2.56058894 -0.43670951 2.40519135 46.47712790 0.52117689 24.22280487 22.25432303 23.72702498 1.17964123
WOMD20261007 14.18877930 14.25844644 -0.06966714 46.99125388 50.24600038 0.65097255 0.64188638 0.90861725 -0.95318160 0.88351447 49.95163816 0.49930265 24.94098551 25.01065265 23.64280805 1.06403837
WOMD20261008 20.09777469 18.37073690 1.72703779 66.86738917 64.64658684 0.65028084 0.64208590 0.81949394 0.64928874 1.07774906 66.86090276 0.51291515 34.29397028 32.56693249 32.32653662 1.05767595
WOMDpool 16.61475167 15.40613417 1.20861750 53.37380417 54.18699854 0.65564519 0.64215711 1.34880795 -0.24217115 1.45078865 54.42988961 0.51110252 27.81925355 26.61063605 26.56545655 1.09488150
simple-mean/seed WOMD 0.65646611 0.64217044 -0.24686746 1.45548496 0.51113157
WOMD-omit20261006 17.14327700 16.31459167 0.82868533 56.92932153 57.44629361 0.65056632 0.64199864 0.85676763 -0.15124792 0.97993325 58.40627046 0.50709415 29.61747790 28.78879257 27.98467234 1.06033632
WOMD-omit20261007 17.82773785 15.97997803 1.84775982 56.56507932 56.15749762 0.65758608 0.64227822 1.53078528 0.12221920 1.72554062 56.66901533 0.51630309 29.25838758 27.41062776 28.02678080 1.10759098
WOMD-omit20261008 14.87324015 13.92383280 0.94940735 46.62701167 48.95720439 0.65949167 0.64220412 1.72875478 -0.70300935 1.65241671 48.21438303 0.50984569 24.58189519 23.63248784 23.68491651 1.12156854
WF20261006 1.55985320 0.73845916 0.82139404 9.93165195 8.77475597 0.57852939 0.54207862 3.64507776 0.13953092 0.68186312 8.20205521 0.55007245 4.51172462 3.69033059 5.25217635 1.86625421
WF20261007 1.67547766 0.49788848 1.17758918 11.25525632 6.86392016 0.57443090 0.53626852 3.81623753 0.48611837 0.69147081 9.85512746 0.55974500 5.51635832 4.33876914 4.13202451 2.05221753
WF20261008 2.86269006 0.52643062 2.33625944 15.33148184 7.66910483 0.59335986 0.53432152 5.90383454 0.97834286 1.35791658 15.64977521 0.57464195 8.99301733 6.65675788 3.67540573 2.72015549
WFpool 2.03267364 0.58759276 1.44508089 12.17279671 7.76926032 0.58349247 0.53781523 4.56772350 0.53418286 0.91089802 11.23565263 0.56430783 6.34036676 4.89528587 4.35320220 2.20790573
simple-mean/seed WF 0.58210672 0.53755622 0.53466405 0.91041684 0.56148647
WF-omit20261006 2.26908386 0.51215955 1.75692431 13.29336908 7.26651249 0.58534646 0.53524108 5.01053716 0.72676381 1.03016051 12.75245134 0.56888575 7.25468782 5.49776351 3.90371512 2.42178861
WF-omit20261007 2.21127163 0.63244489 1.57882674 12.63156690 8.22193040 0.58752959 0.53846085 4.90687339 0.55557203 1.02325471 11.92591521 0.56619311 6.75237097 5.17354423 4.46379104 2.27580986
WF-omit20261008 1.61766543 0.61817382 0.99949161 10.59345414 7.81933806 0.57635212 0.53952853 3.68235967 0.32146637 0.67802523 9.02859134 0.55535147 5.01404147 4.01454986 4.69210043 1.93157018
2 group mass, S,N,W2 full contributions; S,N,W2 conditional densities; M_S, V_S/M_S
Hold 20261006 Top 0.12855510 5.56963903 3.15513409 2.41450494 43.32491750 24.54304909 18.78186842 27.22928490 0.20454592
Hold 20261006 Rest 0.51746685 1.01824594 -1.38106087 2.39930681 1.96775106 -2.66888762 4.63663869 18.46081607 0.05515715
Hold 20261006 Off 0.35397805 0.00000000 -0.18670864 0.18670864 0.00000000 -0.52745823 0.52745823 0.00000000 -
Hold 20261007 Top 0.08559671 5.18093190 3.79045026 1.39048164 60.52723324 44.28266410 16.24456914 24.04529013 0.21546556
Hold 20261007 Rest 0.34167810 2.22986524 -0.18785915 2.41772439 6.52621651 -0.54981326 7.07602976 22.95050472 0.09715975
Hold 20261007 Off 0.57272519 0.00000000 -0.73673579 0.73673579 0.00000000 -1.28636875 1.28636875 0.00000000 -
Hold 20261008 Top 0.12873800 3.54037073 3.18422459 0.35614614 27.50058884 24.73414729 2.76644155 25.33679160 0.13973240
Hold 20261008 Rest 0.51632373 1.43245409 0.01550134 1.41695275 2.77433324 0.03002252 2.74431072 19.66657263 0.07283700
Hold 20261008 Off 0.35493827 0.00000000 -0.06392860 0.06392860 0.00000000 -0.18011188 0.18011188 0.00000000 -
Hold pool Top 0.11429660 4.76364722 3.37660298 1.38704424 41.67794294 29.54246185 12.13548109 25.53712221 0.18653814
Hold pool Rest 0.45848956 1.56018842 -0.51780623 2.07799465 3.40288757 -1.12937408 4.53226166 20.35929781 0.07663272
Hold pool Off 0.42721384 0.00000000 -0.32912434 0.32912434 0.00000000 -0.77039719 0.77039719 0.00000000 -
per-seed mean conditional S,N Hold 0 43.78424653 31.18662016
per-seed mean conditional S,N Hold 1 3.75610027 -1.06289279
per-seed mean conditional S,N Hold 2 0.00000000 -0.66464629
WOMD 20261006 Top 0.14441789 11.11225874 8.99599809 2.11626065 76.94516752 62.29143834 14.65372918 36.88908641 0.30123432
WOMD 20261006 Rest 0.57767156 4.44544226 4.57141630 -0.12597404 7.69544940 7.91352149 -0.21807209 21.36668405 0.20805485
WOMD 20261006 Off 0.27791055 0.00000000 0.02180476 -0.02180476 0.00000000 0.07845964 -0.07845964 0.00000000 -
WOMD 20261007 Top 0.12751792 8.50768132 7.27943595 1.22824536 66.71753302 57.08559012 9.63194290 32.19160368 0.26428262
WOMD 20261007 Rest 0.50973028 5.68109799 6.93448838 -1.25339040 11.14530208 13.60423072 -2.45892865 26.03592532 0.21820227
WOMD 20261007 Off 0.36275179 0.00000000 0.04452211 -0.04452211 0.00000000 0.12273435 -0.12273435 0.00000000 -
WOMD 20261008 Top 0.12000683 15.02811444 13.12249384 1.90562059 125.22716128 109.34789322 15.87926805 55.14468630 0.27252153
WOMD 20261008 Rest 0.47968590 5.06966025 5.51822437 -0.44856412 10.56870810 11.50382859 -0.93512049 32.30548036 0.15692880
WOMD 20261008 Off 0.40030727 0.00000000 -0.26998132 0.26998132 0.00000000 -0.67443520 0.67443520 0.00000000 -
WOMD pool Top 0.13064755 11.54935150 9.79930930 1.75004220 88.40082895 75.00568885 13.39514010 41.40845879 0.27891286
WOMD pool Rest 0.52236258 5.06540017 5.67470968 -0.60930952 9.69709614 10.86354553 -1.16644940 26.56936324 0.19064816
WOMD pool Off 0.34698987 0.00000000 -0.06788482 0.06788482 0.00000000 -0.19563919 0.19563919 0.00000000 -
per-seed mean conditional S,N WOMD 0 89.62995394 76.24164056
per-seed mean conditional S,N WOMD 1 9.80315319 11.00719360

4 On A. LS, LN_on, QS, QN_on, difference pp, amount, balance, paired L_on, Qdiff_on, Qdiff_off; L_S/M_S; min eff ratio
Hold 20261006 35.84881939 31.12728413 0.59188427 0.52849708 6.33871899 0.56838476 4.24542699 40.69631105 0.55914310 0.64554731 0.78460801 2.88566862
Hold 20261007 37.04927998 45.33614595 0.60001270 0.53973200 6.02807055 -1.15804557 4.96625160 32.82418401 0.55800915 0.54812434 0.78835309 2.91575416
Hold 20261008 35.42154582 31.31637275 0.57019492 0.55108711 1.91078059 0.49788370 1.27521519 27.05860406 0.53276405 0.57734710 0.78708662 1.11808600
Hold pool 36.10654840 35.92660094 0.58757187 0.53978663 4.77852362 0.02291784 3.44212105 33.52636638 0.55167633 0.55668587 0.78669640 2.11495443
WOMD 20261006 46.26276946 47.41993970 0.66814494 0.64305601 2.50889316 -0.36011247 2.35039908 46.22865920 0.52152654 0.45612172 0.79413196 0.93679080
WOMD 20261007 46.99125388 49.76265005 0.65097255 0.64281720 0.81553584 -0.81420779 0.78906276 49.46828783 0.49974585 0.45394427 0.80702813 0.85870890
WOMD 20261008 66.86738917 62.74586610 0.65028084 0.64854140 0.17394340 1.23160277 0.22545371 64.96018203 0.51121500 0.57102077 0.76463421 0.80873522
WOMD pool 53.37380417 53.30948528 0.65564519 0.64513382 1.05113642 0.01934577 1.12138691 53.55237635 0.51065063 0.53868022 0.78516496 0.85966259

## Earlier general oracle argument (review as a conjecture)

## 3　反号命题可以放正文，最强的一句是它不能识别什么

### 3.1　命题及其精确边界

令 $e$ 是当前被评分输出减未来，$a$ 是选定后的输出位移，$G_e(a)=\rho(e)-\rho(e+a)$。假定可积。$\mathcal I$ 包含选择前可用信息，包括可查到的菜单。策略选择的轨迹位移必须对该信息可测，附加随机数须在给定信息后独立于未来。允许保持原输出。由范数凸性，

$$
G_e(a)+G_{-e}(a)=2\rho(e)-\rho(e+a)-\rho(e-a)\le0.
$$

所以你的条件对称命题成立。给定 $\mathcal I$，若 $e$ 与 $-e$ 同分布，**任何这样的策略在该基准之上的条件期望收益至多为零，弃权达到零**。可能还有其他最优动作。联合中心对称是充分条件，对可加的 ADE，甚至每帧二维残差边际各自中心对称就够。不能在切换到真值后才选中的轨迹上偷偷放进同一个前提。

还有一个量化版本。记给定信息后的残差分布为 $P$，反号分布为 $P^-$，$W_{1,\rho}$ 表示按 $\rho$ 距离计算的一阶 Wasserstein 距离。对任意固定动作有

$$
E_P G_e(a)\le \tfrac12\{E_{P^-}\rho(e+a)-E_P\rho(e+a)\}
\le \tfrac12 W_{1,\rho}(P,P^-).
$$

第一步来自上述反号不等式，第二步来自任意耦合中距离函数的 1-Lipschitz 性再取下确界。每一帧可分别用自己的距离再平均，避免把帧间依赖差异也算进来。按第 4.2 节的奇偶分解，$O$ 对 $e$ 也是 1-Lipschitz，右端还能再减去 $E_PK$。 常数 $1/2$ 可由非零确定残差、可完全抵消的动作取到。此处利用的是总体条件分布。每窗一次观测不能给出这个距离，不建议把它当成新实测列。

**对 ADE，更准确的“没有可赚收益”的充要条件**是在允许任意逐帧变化时，每帧零点是条件几何中位数。令 $b_t=E[e_t/\|e_t\|\cdot1_{e_t\ne0}\mid\mathcal I]$，零残差项按零处理，$p_t=P(e_t=0\mid\mathcal I)$。沿 $a$ 的条件期望收益在原点的右方向导数为 

$$
\frac1{30}\sum_t\{-b_t^\top a_t-p_t\|a_t\|\}.
$$

若每帧 $\|b_t\|\le p_t$，任何方向都不能改善，凹性把局部结论推到全局。若某帧满足 $\|b_t\|>p_t$，只在那一帧沿 $-b_t$ 移动足够小的一步便有正期望收益。有限替换菜单未必包含那一步。对它，恰当判据是所有合法动作条件期望增益的最大值是否大于零。轨迹可行性约束会改变反方向推论。

三个不能省的限定如下。

1. **中心对称足以推出零均值和坐标中位数包含零，逆推不成立。** 残差 $+1,-9$ 以 0.9、0.1 出现，均值零，移动 −1 仍平均赚 0.8。改成各一半，均值 −4，零点已是绝对误差中位数。更贴近代码的反例是六个等权二维残差 $(1,0),(1,0),(-1,3),(-1,-3),(0,1),(0,-1)$。每个坐标的边际都对称，均值和唯一坐标中位数都为 0，向左移 0.5 仍改善 0.06338。开发集校准代码确实按逐帧逐坐标中位数构造，不能据此断言消尽 ADE 可修正项。（第 128–130 行）（第 22–25 行）
2. **正总体收益**指相对于正在讨论的对称中心。若此收益严格为正，则处处条件中心对称不可能成立。样本点值为正不能直接推出总体。$W2$ 比的是两种变化，完全可能在两者都比原点差时仍为正。C 相对原生、N6 相对 C、S 相对 N6 是三种比较。没有证明它们都在修正同一种速度偏差。
3. **事后上界也不等于散布。** 对同一种双点残差分布，菜单只给原点，改善为零。允许正反两个可完美匹配的动作，放大残差与匹配动作后改善可任意大。容量、目标和两者的几何关系共同作用。对称情形允许大的事后空间，并不要求它大。

### 3.2　即使两边的事后最优完全相同，决策价值仍可取遍整个区间

一个比单个对称世界更有力的例子如下。取三条候选，每帧坐标为 0、+100、−100，原生首选为 0。令 $Z$ 及另一份独立抽样均以 0.4、0.3、0.3 取这三个位置。先给决策者看均匀随机数 $U$ 和 $Z$。若 $U\le q$，未来取 $Z$，否则取独立抽样。$q$ 是已知世界参数。（第 138–151 行）（第 67–73 行）

对所有 $q$，输入信号的边际、未来边际、候选位置、**整组逐候选损失的边际分布**以及正反号事后上界都相同。选中真实未来可改善 60 mm。决策时无信号的部分以 0 为中位数，有信号的部分可全取，所以最优收益正好 $60q$ mm。取 $q=0$ 时，把首选和真实最优的差全归为决策失误，便会把表现最优的决策者也判错。取 $q=1$ 时，同样的差又真能全部追回。这个小例子适用于重复帧的 ADE 和终帧 FDE。它没有假定各个世界的置信度都已经按信号条件校准。

在同一基准、同一含弃权动作集、同一信息下，可以用下面的恒等式组织全文。令 $H=E\max_a G_e(a)$，$V^*=E\max_a E[G_e(a)\mid\mathcal I]$，$V_\pi$ 是被审计策略的期望收益。

$$
H-V_\pi=(H-V^*)+(V^*-V_\pi).
$$

第一项衡量知道未来多出的价值，第二项衡量该规则相对同信息最优规则的差距。两项非负。没有另行识别 $V^*$，不能拿 $H-V_\pi$ 解释其中任何一项。尤其不能把相对原生的 H 减去相对校准的 S 或直接减 W2。若另有合规同菜单策略实际胜过当前规则，那个正差才给第二项提供下界。输出修正可能不属于纯输入菜单，要先说清动作集。

#### 还可以精确匹配本项目不相等的两项上界

外审第 764–812 行分别给出非对称数值和逐帧对称的例子。我把这两件事合到一起，对本项目的实际均值做了验算。 给定 $H_+=a,H_-=b$，其中 $a/3\le b\le a$。取三帧幅度

$$
m=\tfrac32(a-b),\qquad z=\tfrac34(a+b),\qquad (m,z,z).
$$

三帧符号等概率取乘积为正的四种组合，沿同一坐标轴，整个三帧块重复十次。固定菜单为这四条残差的相反数和弃权。每一帧的边际正负完全对称，任何固定动作的期望收益不大于零。原事后赢家可消除全部误差，取到 $(m+2z)/3=a$。反号后至少错一帧，错最短那一帧可达到下界，故反号上界为 $a-2m/3=b$。这套构造还可沿用上一段的信号，让最优决策值从零连续变到 $a$。此处的逐帧对称指无额外信号的端点。

| 匹配对象 | $m$ | $z$ | $H_+$ | $H_-$ | 无信号最优 | 完整信号最优 |
|---|---:|---:|---:|---:|---:|---:|
| nuPlan 开发集替换 | 27.792 | 81.953 | 63.899 | 45.371 | 0 | 63.899 |
| WOMD 替换 | 35.561 | 94.878 | 75.106 | 51.398 | 0 | 75.106 |

这比只看公平反号后的新均值更接近审稿问题。**即使原上界和反号上界相差很大，且两项数字都精确给定，仍可能没有任何逐帧可兑现的信号。** 事后挑一整条轨迹能利用帧间联合结构，固定动作的期望 ADE 却逐帧相加。例子只匹配指定的两项均值，未拟合真实菜单和其余经验事实，当然也没有否定已测到的 S 与 N6 收益。


## Subsequent discussion of descriptive shares and transverse action tests (review as proposals)


图左标种子，右为等权合并。均为三秒首选 ADE。正负贡献是全体分母上的量，图中没有置信区间。

## 1　三种分母，三个问题

令 $J$ 为 ADE，$C$ 为本格共同校准，留出取 C-med，WOMD 取 C-eval。$X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$D=X-Y$。改善为正，单位 mm。以下的 $E$ 表示原窗口权重和通过种子的等权平均。各臂原有弃权逻辑保留，$D$ 在 S 弃权时仍可能非零。先在每个种子每个窗取正部或绝对值，再聚合。

对任意一个增量 $Z$，定义

$$
V_Z=E Z,\quad L_Z=E|Z|,\quad h_Z=E[(-Z)_+],\quad
Q_Z=\frac{E Z_+}{L_Z}=\frac{V_Z+h_Z}{V_Z+2h_Z},\quad b_Z=2Q_Z-1.
$$

改善份额写成大写 $Q$，避免与原表中名为 q_mm 的有量纲分量混淆。$L=0$ 不定义份额。$Q$ 是按绝对改变量加权的正收益份额。把它解释成改善的窗口比例、预测正确概率或场景命中率都不成立。对 $L>0$，允许回退的事后择优相对其回退基线有 $Q=1$。对以条件对称中心为基线的固定事前规则，总体 $Q\le 1/2$。若另换基准或两项动作相互比较，须另证条件。样本份额不直接证明总体条件分布。

### 1.1　相对共同校准，各自改善了多少

| 评估格 | $V_S$ | $V_N$ | $L_S$ | $L_N$ | $Q_S$ | $Q_N$ | 改变量项 | 净比例项 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AutoBot nuPlan 留出 | 6.324 | 2.530 | 36.107 | 38.830 | 58.76% | 53.26% | −0.327 | +4.121 |
| AutoBot WOMD | 16.615 | 15.406 | 53.374 | 54.187 | 65.56% | 64.22% | −0.242 | +1.451 |
| Wayformer WOMD | 2.033 | 0.588 | 12.173 | 7.769 | 58.35% | 53.78% | +0.534 | +0.911 |

上述表采用先汇总 $V,h$ 再求比的口径，恰与合并 W2 对账。若先算每颗份额再等权平均，会得到另一个量。以留出为例，N6 后一口径为 53.38%。两项对称分账为 $A_L=(L_S-L_N)(b_S+b_N)/2$ 和 $A_b=(b_S-b_N)(L_S+L_N)/2$，和为 W2。它们等价于原有正负部的另一种展示。不得把净比例项写成信息的因果效应。 第 12–36 行。

| 逐颗 $Q_S-Q_N$，百分点 | 06 | 07 | 08 |
|---|---:|---:|---:|
| AutoBot nuPlan 留出 | +6.690 | +7.297 | +2.078 |
| AutoBot WOMD | +2.561 | +0.909 | +0.819 |
| Wayformer WOMD | +3.645 | +3.816 | +5.904 |

九行同号值得披露，但同一模型训练颗共享测试场景，两架构的 WOMD 场景也有重叠，不能当作九次独立成功。AutoBot WOMD 07 的改变量项为 −0.953，净比例项为 +0.884，合成 −0.070。包含基准的差还可能受基准选择影响。

**一个反例。** 两个等权场景的 S 损失为 (3,7)，N6 为 (5,6)。共同校准由 (4,9) 换成 (8,5)，两种校准均值相同。两臂实际损失、相对校准的平均收益与 W2 一字不动。$Q_S$ 却从 100% 变为 71.43%，$Q_N$ 始终为 75%。净比例项从 +0.875 变为 −0.196 mm。这是重选记账原点的例子，不涉及重拟合策略。 第 137–139 行。

### 1.2　直接比较 S 和 N6，能把事后与实得放在同一把尺上

建议正文先给直接配对的量。$L_D=E|X-Y|$，$Q_D=E[D_+]/L_D$。因为同一窗的两项共用校准，固定两臂输出后，这里共同原点已完全抵消。$Q_D$ 高于一半与 W2 为正等价。它增加的是比较尺度，不是第二次方向检验。

| 评估格 | S 胜出的正贡献 | N6 胜出的正贡献 | $L_D$ | $Q_D$ | W2 | 原带 mm |
|---|---:|---:|---:|---:|---:|---|
| AutoBot nuPlan 留出 | 20.112 | 16.318 | 36.429 | 55.21% | +3.794 | 日 [1.981,5.607]，聚类 [1.755,5.833] |
| AutoBot WOMD | 27.819 | 26.611 | 54.430 | 51.11% | +1.209 | [−0.573,3.070]，另一带 [−0.986,3.466] |
| Wayformer WOMD | 6.340 | 4.895 | 11.236 | 56.43% | +1.445 | [0.829,2.086] |

保留原登记判读。留出两条名义带均高于零且包含操作参照 3.185 mm。AutoBot WOMD 方向未定，两带上端均低于 3.789 mm。Wayformer WOMD 区间为正，上端低于 2.702 mm。这里的带只属于 W2。新增量是描述性重算，未增加置信度。所有差额用未舍入值计算。

**为什么值得两张表。** 两窗等权，令 $X=(4,-2)$，$Y=(3,-2)$，另一个世界把 $Y$ 对调为 $(-2,3)$。两臂各自的 $L,Q$ 和 W2 完全相同，$L_D$ 却从 0.5 变成 5.5，$Q_D$ 从 100% 变成 54.55%。两张边际表不会告诉我们两条策略是否在同一批窗上赚亏。现有四项配对分量已经保留了这个有用差异。 第 98–100 行。


### 1.3　一个不用重访真值的事后对照

在每个窗口只允许从两臂**已经实际给出的输出**中择一。两臂都保留各自的门、回退和步长。取公平硬币选臂、固定用 S、知道未来后选较好的输出，三者相对共同校准的平均收益分别是

$$
V_{\rm mix}=\tfrac12(V_S+V_N),\qquad V_S,\qquad
U_{SN}=E\max(X,Y)=V_{\rm mix}+\tfrac12L_D .
$$

于是 $U_{SN}-V_S=E[(-D)_+]$。固定 S 相对公平随机选臂的优势，占事后择优相对同一随机规则优势的比例正好是 $W2/L_D=2Q_D-1$。对照不需要两种策略的成本相同才在损失上成立，但不能从中推出同成本部署效率。 第 123–136 行。

| 评估格 | 固定 S | 公平随机选臂 | 事后择 S 或 N6 | 比固定 S 多得 | 再允许回到 C 时的事后值 | $2Q_D-1$ |
|---|---:|---:|---:|---:|---:|---:|
| AutoBot nuPlan 留出 | 6.324 | 4.427 | 22.641 | 16.318 | 30.263 | 10.42% |
| AutoBot WOMD | 16.615 | 16.010 | 43.225 | 26.611 | 50.854 | 2.22% |
| Wayformer WOMD | 2.033 | 1.310 | 6.928 | 4.895 | 8.708 | 12.86% |

三选一可由原表算得 $U_{CSN}=E\max(0,X,Y)=V_N+h_N+p_{\rm old}$。它比二选一多出的恰是两臂同时受损时，回到 C 所避免的较小损失。注意原表 R 比较的是 S 与逐窗较好的 C、N6，参照不同。这两个事后量也都不同于替换菜单 H。不能把它们的余量归给可识别的场景，不能把 $2Q_D-1$ 称为最优选择能力的兑现率。

我认为这比写“事后策略的份额必为满分”更有内容。AutoBot WOMD 在 S 与 N6 之间逐窗改选的余量很大，但固定选择 S 的增量方向尚未确立。Wayformer 的逐窗改选余量小得多，固定 S 的净增反而有正区间。这是同一批已给出的预测上做的比较，不能证明两个架构在总体上存在显著差异。

### 1.4　把 S 弃权处的两臂都置零，会怎样

记 $A$ 为 S 实际出手，$D_A=E[AD]$，$T_{\rm off}=E[(1-A)|D|]$。S 弃权时 $X=0$。由此 $E[AY]=V_S-D_A$，$E[A|Y|]=L_N-T_{\rm off}$。这保留了 N6 原门，不是强制 N6 每窗出手。

| 对全体的贡献 | $L_S$ | $L_{N,A}$ | $Q_S$ | $Q_{N,A}$ | $D_A$ | 改变量项 | 净比例项 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 留出 | 36.107 | 35.927 | 58.76% | 53.98% | 3.465 | 0.023 | 3.442 |
| WOMD | 53.374 | 53.309 | 65.56% | 64.51% | 1.141 | 0.019 | 1.121 |

**有意思的是两域的合并绝对改变量都已近乎配平。** 逐颗看，留出两臂差依次为 +4.722、−8.287、+4.105 mm，WOMD 为 −1.157、−2.771、+4.122 mm。所以不能解释为每颗、每窗都已经配平。两域六行仍全部有 $Q_S>Q_{N,A}$。这些量只说明损益如何相抵，不能证明物理位移、出手次数或方向相同。AutoBot WOMD 按原规则仍须写“出手场景的超出修正净贡献尚未确立为正”。 第 76–84 行。

## 2　更正跨域表述，定位到哪一批窗

**上一轮的“反转”应限定在截断操作。** 对每颗，$G$ 为 S 出手且相对 C 的输出位移严格超过该颗出手窗第 80 百分位，$R_0=A\setminus G$，$O=A^c$。只保留 G 内原 N6 的改变量为 $-E[1_{R_0}Y]-E[1_O Y]$。它不能单独说明大位移对收益的排序方向反转。

留出大组的原权重可精确恢复。原程序中的 pi 是组内权重与出手权重之比，故逐颗取 $P_w(G)=\mathrm{pi}\cdot P_w(A)$，第二项取 action_rates 的 day_equal_rate。权重依次是车日等权、该车日内录制等权、该录制内窗口等权。分点本身按原脚本未加权取。WOMD 每颗用实际组数除以 5,858，三颗大组为 846、747、703 个场景。 第 35–41 行。 第 65–79 行。 第 104–123 行。 第 233–251 行。

表中组内均值为三颗先分别给每个种子与窗原权重、再合计组贡献除以合计组权重。它是原权重条件均值，不能换成组内重新给录制和车日等权。与三颗各自条件均值再算术平均也有区别，后者另见复算。标为 S 其余出手的一组含最低到第八十分位，不能直接叫中等误差或中速窗。 第 37–67 行。

| AutoBot | 组别 | 原权重占比 | S 组内收益 | N6 组内收益 | 组内 W2 | 对全体 W2 的贡献 |
|---|---|---:|---:|---:|---:|---:|
| 留出 | 大位移 | 11.43% | 41.678 | 29.542 | 12.135 | +1.387 |
| 留出 | 其余出手 | 45.85% | 3.403 | −1.129 | 4.532 | +2.078 |
| 留出 | S 弃权 | 42.72% | 0 | −0.770 | 0.770 | +0.329 |
| WOMD | 大位移 | 13.06% | 88.401 | 75.006 | 13.395 | +1.750 |
| WOMD | 其余出手 | 52.24% | 9.697 | 10.864 | −1.166 | −0.609 |
| WOMD | S 弃权 | 34.70% | 0 | −0.196 | 0.196 | +0.068 |

两域每颗都是大位移组的 N6 组内均值最高。只保留该组对 N6 的效果在留出为 +0.847，在 WOMD 为 −5.607。这里 S 与 N6 的组内均值都把本组内 N6 的弃权保留在分母中。留出 08 的其余出手组 N6 仍有 +0.030 mm，不能说三颗都亏。

### 2.1　差别是否主要来自 N6

留出减 WOMD 的 W2 差为 **+2.586 mm**，由大组 −0.363、其余出手 **+2.687**、弃权 +0.261 组成。只看其余出手，S 的全体贡献低了 3.505，N6 低了 6.193。该块是两臂同时下降，N6 下降更多。对称拆分组质量与条件均值变化，合计 +2.687 中有 −0.107 来自权重变化，+2.795 来自组内差值变化。后一项又分成 S 的 −3.087 和减去 N6 的 +5.882。各项独立四舍五入。 第 68–75 行。

跨域没有将同一批窗口随机分配，数据和权重、拟合、菜单、分点都可能不同。前述分解定位到了描述性差额，无法单独把差额归于 N6 的设计缺陷。即使 S 位移只是速度代理，也可能出现上述结果。开发集已有最高四个速度十分位的 N6 贡献约 3.996 mm，原总量约 5.118 mm。要写菜单位移有超出速度的择窗价值，至少要固定 N6 的拟议动作和资格，再在同折、同速度层配平原加权配额，比较位移排序与同信息残差模长或组内随机排序的净差。仅比较全体速度排序可能还混入层内差异。若稿件只描述上表，暂不增加这一实验。

留出和 WOMD 原位移表的超比例量仍按各自登记。这里不把大组每窗收益较高写成“每毫米必然更有价值”。留出原 S 对 C 的超比例量日带排零而聚类带含零，原双带判断保持。


## 3　改善份额能否量出信息

我同意把 $L,Q$ 放到跨模型解释的前排。它们能从已有正负部统一派生，对于主表所用的每个共同校准便于比较。**但要保留位移 $M$，尤其不能让 $Q$ 单独承担关于信息或几何的结论。**

### 3.1　两种效率分开讨论

在输出位移 $M=E\rho(a)>0$ 时，令 $u=L/M$。每窗反三角不等式保证 $0\le u\le1$。所以

$$
\eta=V/M=(2Q-1)u,\qquad
\eta_S/\eta_N=(b_S/b_N)\,u_S/u_N .
$$

留出 S 的 $u_S=0.786696$，AutoBot WOMD 为 0.785165。两域相对差约千分之二，合并 S 位移效率差异几乎全随净比例变化。留出 $b_S/b_N=2.6884$，乘 $u_S$ 后得到 2.11495，这是用 $u_N\le1$ 得到的**下界**。真实比值还要除以未知的 $u_N$。不应从下界倒推真正效率差异的来源。WOMD 同法下界为 0.860，不能定效率赢家。Wayformer 缺原位移，不外推。

同意随机保留与配平频率应作为现有数据的变换。对 $V_S,V_N,M_S,M_N>0$ 及 $0<t\le1$，存在 $tV_S>V_N,\ tM_S<M_N$，恰需 **$V_S>V_N$ 且 $\eta_S>\eta_N$**。若 S 收益只有 1、位移 1，N6 收益 2、位移 4，S 效率更高却不能靠少出手赢过 N6。原留出三颗均满足第一个条件，逐颗等价的简写在那里成立。一个共同的 t 还需多个可行区间相交。原共同例子可作直观说明，宜移附录。频率配平后的条件均值差仍涉及不同窗口。 第 145–147 行。

### 3.2　为什么同样的改善份额可以对应相差很大的不对称程度

取 $P_I$ 为给定事前信息的残差分布，$P_I^-$ 为其镜像。把策略使用的独立随机数纳入信息，给定信息后动作固定。对条件对称部分，固定动作平均收益非正。对其余部分，每次至多赚取动作位移。由此得到总体上界

$$
V\le E\big[\rho(a)\,\mathrm{TV}(P_I,P_I^-)\big].
$$

证明用两分布的共同子测度，其关于反号对称，剩余质量正好是总变差距离。除以 $M$ 得到的是位移加权的不对称程度下界。对 ADE 可逐帧用同一证明，再以帧位移加权。此界不能由观测的反号事后比代入，也不能把样本效率直接当成总体分布距离的置信下限。这是沿用上轮外审共同部分论证后的推导。 第 733–743 行。

一个专门检验 $Q$ 的反例。取两帧一维，固定动作 $(-d,-d)$，残差 $(d,d)$ 与 $(-d,-d)$ 的概率为 $0.6/d$、$0.4/d$，剩余概率均分给 $(d,-d)$ 和 $(-d,d)$，其中 $d\ge1$。前两类分别得 $d,-d$，后两类逐帧抵消后收益为零。每个世界都满足 $V=0.2,L=1,Q=60\%$。但 $M=d$，效率与总变差距离都等于 $0.2/d$，可任意小。可把两帧重复十五次得到三十帧的例子。这个构造不拟合交通样本。 第 140–142 行。

因此 $Q$ 能讲清损益平衡，不能量出信息有多少。原生或校准输出分别是哪一个对称中心必须写明。非识别构造继续保留。共同历史经额外前向可以产生原特征没有直接提供的决策输入；是否有超出可部署修正的价值，仍要做相应的同信息比较。

## 4　DenseTNT 首读不变，如何兑现两条预测

以本轮用户提供的两条读前预测为准。两项主观概率均为 0.7，第二项附带 W2 为正的条件。我没有把本机较早台账快照当作今天 19:27 的时间戳，也不以此次复算改动预测口径。建议主看原合同允许的联合行，同时列每颗和实际通过数。若原台账明确为逐颗事件，应照原文计，不能见结果后更换。

1. **两个改善份额均在 50%–70% 之间。** 对每臂 $L>0$，等价于 $V\ge0$ 且 $h\ge0.75V$。下端检验净收益方向，上端检验有无足量反向损失。若 $L=0$，份额缺失，不能填入 50%。
2. **若 W2 为正，净比例项至少占一半。** 对 $L_S,L_N>0$，无需除以小 W2。直接检验 $V_SL_N^2\ge V_NL_S^2$，因为 $A_b-A_L=V_SL_N/L_S-V_NL_S/L_N$。当 $V_S>V_N\ge0$ 且 $L_S\le L_N$，此项必成立。若 $V_S>0>V_N$ 也必成立。最有辨识力的是两臂为正且 $L_S>L_N$ 的情形。若 W2 非正，按条件不触发。联合行出现较大变化时，保留逐颗的抵消情况。

历史三格的联合点值都满足两个条件。AutoBot 两格在第二项的自动成立区，Wayformer 才是上述需要辨别的情形。不能把这三格当成事先预测的独立验证，或把预测二和 W2 的方向算作两份独立成果。 第 85–97 行。

**逐列核对后的最短做法。** 取原主表相同成员的 W1、W4、W2。按 $L_S=W1+2h_S$、$L_N=W4+2h_N$ 和 $L_D=2(p_{\rm old}+q_{\rm old})-W2$ 计算。原补表 p_mm、q_mm 均是以 mm 计的成分。尤其注意，原代码 paper24 里的 N6_abs_mm 按 $2(p_{\rm old}+q_{\rm old})-W2$ 生成，实际是 **S 相对 N6** 的绝对改变量 $L_D$，不能拿来当 N6 相对 C 的 $L_N$。同理 N6_positive_mm 为 $E[D_+]$。这在导出后的论文制表说明里明确即可。 第 7 项。 第 6–14 行。 第 7–29 行。

我核了逐窗量进入 T1 汇总的代码、按门合并、制表和最终投影。补表若缺或未获准提取，对应派生项留空。主表按原规则交付，保留原通过种子和区间。**不改首读、不增加列、不要求额外真值，不将新分析变成开跑条件。** MTR 和 NDPNet 等其余模型仅在有同义字段和合格输出来时纳入，这次未核准其生产链。


## 5　开发集先看动作距离，有些问题可以直接得到界

### 5.1　先决定要回答的差值

对两个在同一支持上定义的动作 $a,a'$，记 $\rho$ 为逐帧欧氏距离的平均。两臂在 A 外相同，则

$$
|V(a)-V(a')|\le C(a,a')=E[1_A\rho(a-a')].
$$

界来自反三角不等式。在不约束未来轨迹的情形，令每窗未来恰落在其中一臂上便能取到任一端点。界小可以排除大的净差；界大不能证明有用。把它叫作收益差上界比叫容量更准确，避免与事后菜单空间混淆。

**可以在不接新真值前回答一部分问题。** 开发集 CL259 的 $W2=2.501494$ mm。只要逐帧同长径向对照 $f$ 的距离界 $C_f$ 可按同一基底和支持得到，就有
$V_f-V_N\in[W2-C_f,W2+C_f]$。若 $C_f\le1.25$ mm，$V_f-V_N\ge1.251494$ mm，超过该样本原 W2 的一半。这里的 1.25 只沿用讨论中的关心量级，精确半值约为 1.250747。它既非登记 Δ，也不替代等效检验。若换支持、回退或配额，要重做同口径的锚点，不能沿用这个差。

### 5.2　横向符号、横向成本和径向差可以联合约束

固定实际 S 门和逐帧步长。令 $s=\ell+b$，其中 $\ell$ 是向预测残差轴的投影，$b$ 垂直于它。反射动作 $s^R=\ell-b$。$f$ 在原长度下指向负预测残差。记 $\theta$ 为 $s$ 与该径向的夹角。所有界在原全体分母上求，先逐帧算几何再平均。

- $B=E[1_A\rho(b)]$。比较 S 与反射本身的收益差要用 $2B$。比较其半差 $T=(V_s-V_{s^R})/2$ 或 S 与去横向投影的差才用 $B$。
- $C_f=E[1_A\rho(s-f)]$。单帧距离为 $2d\sin(\theta/2)$，$d$ 为 S 当帧步长。
- $U=E[1_A\rho(\ell-f)]$。单帧距离为 $d(1-\cos\theta)$。对应的横向距离是 $d\sin\theta$。

令 $K=V_\ell-(V_s+V_{s^R})/2\ge0$。一个可额外利用的约束为

$$
|T|+K\le B,\qquad
\left|(V_s-V_f)-(T-K)\right|\le U .
$$

第一式因为 $K+|T|=V_\ell-\min(V_s,V_{s^R})$，两个端点距投影都只有 $B$ 的平均距离。第二式因为 $T-K=V_s-V_\ell$。**如果将来 S 胜过逐帧同长径向的数值超过 $U$，便能断定横向符号的净价值在这个样本上足以抵偿横向损失。** 只看一个正差没有这个保证。反过来，若横向上界很小，径向上界仍可很大，例如动作恰好沿反方向。不能仅因反射无法拉开就删掉径向问题。27,225 个二维合成组合核对成立，证明如上。 第 143–144 行。

当预测向量恰为零时，各对照保留原 S 当帧动作，相互差为零。若把小向量也判为不可用，须提前按量纲和数值分辨率定规则，不能看收益选阈值。令 $M_\epsilon$ 为这些帧原 S 步长对全体的贡献。只在这些帧改变方向且不伸长，任何一个对照相对 S 的差值偏移至多 $2M_\epsilon$。先看这项上限，再决定是否需要设额外阈值。旋转的是评估残差，反射用的是事前预测轴。前者的事后比例不能给出后者的上限。

### 5.3　对实验顺序的意见

1. 维持 DenseTNT 主线和留出关闭。把本报告的直接配对和共同校准两张表用已有汇总离线生成即可。
2. 若获准做开发集新用途，先核 CL259 旧表可用性。代码保存了每臂总收益和出手位，旧汇总只见胜率等，不足以恢复收益正负金额。以前生成的逐窗收益属于含真值信息的派生量，仍须保留用途边界。可优先做双方同时出手、仅 S、仅 N6 的贡献。当前没有打开这些文件。 第 532–536、645–656 行。
3. 若能恢复原动作、同折预测残差与合法支持，再算 $B,C_f,U$。仅有收益和出手位无法生成这三个界。重建时如需标签或重新拟合，明确更改成本口径。若只问能否保留原增量的一半且界已回答，就停止这一问题。若仍要区分符号、代价或真实方向，才考虑原开发集同次评分例外。正式留出不重开。
4. 只有要主张菜单提供额外择窗信息时，再加入同速度层、同配额的廉价对照。该问题不能由反射或 $Q$ 替代。没有把它列为全模型准入条件。

## Latest discussant's arguments to arbitrate (none is a settled conclusion)
1. Accept L,Q as descriptive, not information. The TV inequality for conditional mirror residuals is accepted as a population bound weighted by displacement, not a confidence statement. 2.115 is only a lower bound on the S vs N6 efficiency ratio in the pooled D holdout because u_N=L_N/M_N unknown. S has u about .79 in both domains. The S-active but not top-20%-by-displacement group contains a relative between-domain difference but its cause cannot be attributed without a common counterfactual trend; that group must not be called middle. Previous predictions that the net-share part of W2 will exceed half given W2 positive follow algebraically in some sign regions, so the odds of success alone would have limited evidential value.
2. Main disagreement. One side presented a descriptive example comparing two fixed outputs on W. Switching ex post from S to the better of S and N6 allows +26.611 vs +4.895, yet W2 +1.209 vs +1.445 ranks the opposite way. No test of reversal was claimed. Is this a good cross-architecture example of the central gap between oracle opportunity and usable decisions? The opposing view says no: with P=E(d+) and N=E((-d)+), d=J(N6)-J(S), W2=P-N, L_D=P+N. With one side N known only, W can be anything ≥−N; with two sides and fixed rules W is identified. With menu-dependent decisions, even two oracle scores do not identify achievable gains (see prior construction). L_D ≤ E rho(S-N6) captures a lower bound on scale, not information. The 'reversal' is said to be a restatement of b=2Q_D-1 changing between models, 2.2% vs 12.9%. Should there be one central example, one boundary case or no such story?
3. Proposed theorem. Under iid equal-weight cases, Var(d)≥L_D²−W² by Jensen, SE of mean≥sqrt(L_D²−W²)/sqrt(n); z≤b sqrt(n)/sqrt(1−b²), equality iff every absolute d identical. Positive correlation across cases allegedly preserves this. Proposed table uses n=5858, pooled (before seed mixing, average the marginal positive parts) Q_D=51.11% vs 56.43%, b=.022 vs .129; SE 'lower ranges' .42–.71 vs .087–.146, z 'upper ranges' 2.91–1.70 vs 16.6–9.9. The endpoints assume either three independent seeds or identical seeds. Approx measured SE is half width of original interval divided by 1.96, ~.93 vs .32, z~1.30 vs 4.5. AutoBot W single-seed stated z ceilings 3.24,−.11,1.98. Claim: AutoBot inconclusive direction is essentially structural, even constant |d| and independent seeds would keep z below 3. Ratio of empirical SE to lower limit about 2.2–3.7, maybe transferable to other models. Proposed headline across models would be Q_D or b and its precision ceiling rather than mm or arm-specific shares. No window-level inference for D holdout. Can one use these quantities to learn anything sharp about the actual interval? How would you make, or refute, the strongest version?
4. Proposed four theory claims: fixed rule incremental gain identifiable, menu selection nonidentified, cancellation limits precision, eta gives lower bound on information. Critically refine or replace this organization, preserving an audit question and distinguishing confidence/identification. Observe the missing dependence between the oracle and the observed policies. Could there be a much stronger bridge from existing evidence (e.g., with two outputs, information-constrained switching or optimal transport)? Prioritize what advances this data analysis, not mathematical novelty alone.
5. D-dev geometric precheck: identities C_f=2d sin(angle/2), B=C_f cos(angle/2), U=C_f sin(angle/2) per frame, d is length here. C_f≤1.25mm would certify retaining half the *point* W2 on D-dev. If M_S about 45.9 mm like holdout (not verified for dev), is this equivalent to displacement-weighted mean angle ≤1.6 degrees? Proponent gives 85% probability shortcut fails. U/C_f roughly 9–17% at 10–20 degrees, but how to use aggregates? Proposed most valuable follow-up is V_s−V_f, then infer transverse net value T−K up to U. Is it sufficient? Is an even simpler or more discriminating no-new-forward analysis available? We have no B,C_f,U yet. Do not assume per-frame stored values.
6. New forecasts already recorded for upcoming DenseTNT W before unblinding per author (do not score or change them here): Q_D in [.50,.60] with .65 probability, below .50 .20, above .60 .15; approximate actual SE / 'three independent' lower limit in [1.5,4.5] with .70; D-dev C_f>1.25mm with .85. Existing main and supplementary exports may report W2, percentile band, p+q=E[d+], L_D, V_X and h_X, no new fields planned. Define failure, unscoreable cases, ambiguity and evidentiary value. Use no observations beyond this packet.
Please give a rigorous prioritized independent assessment. An explicit counterexample using the observed scale or a new identification result that can change our next decision is more valuable than generic suggestions. Explain if a seemingly novel result is tautological or unsuitable for the paper. Reply in Chinese.
