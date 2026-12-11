# Consultation round 35: registering a post-hoc mechanism finding as a confirmatory replication

Please answer Q-A to Q-F. This packet is self-contained. It states no preference of the authors. Whatever is ruled will be written down and time-stamped before any of the reads described below.

## Common background

**The study.** It measures how an ego-trajectory predictor's error changes when one object in its fixed-size input is deleted or swapped for an object that did not fit (an "action"), and how much of the gain found in hindsight can be realised by decision-time policies. Predictors are frozen. The primary model is AutoBot on nuPlan with three training seeds; a seed is called a "system". Each prediction has six modes with probabilities. Errors are in mm over 30 scoring frames (3 s).

**A related published paper** (deletion only, six-mode minimum error, other datasets) reported two things. The size of a deletion's effect is predictable from how far the predicted trajectory set moves (rank correlations 0.82–0.89). The sign of the effect is not (0.006–0.033). Its authors left "what determines the sign" open.

**The post-hoc finding (CL474).** On the nuPlan development set (2,915 windows, 38,011 deletion actions per system), the authors computed, for every action a in a window with baseline prediction S0 and truth y:

- **D(a)**, the gain: the baseline's minimum-over-modes ADE minus the action's minimum-over-modes ADE.
- **g(a)**, the projection: minus the mean over frames of the dot product between the displacement and the unit error direction. The displacement is the action's best-mode trajectory minus the baseline's best-mode trajectory. The unit direction is that of the baseline's best-mode error (baseline minus truth) in the same window. g is the first-order term of D, so some agreement is algebraically expected.
- **Primary statistic p_seed:** among deletion actions with |D| > 1 mm, the fraction with sign(D) = sign(g), pooled over actions. **p** is the mean of p_seed over the three systems.
- **Reading tiers, written before the results:** p ≥ 0.90: "the sign is given by the projection"; 0.75–0.90: report the proportion only; < 0.75: the mechanism does not hold in this setting.

The analysis was designed after related development results had been seen: the same projection on swap actions with the top-probability mode had rank correlation near 1 with the gain. It is therefore exploratory.

**Results (mean of three systems; the systems differ by about 0.004 on the primary statistic):**

| Quantity (deletion, minimum over six modes) | Value |
|---|---|
| p: sign agreement, \|D\| > 1 mm | 0.959 (0.961, 0.959, 0.957) |
| Actions passing the 1 mm dead zone, per system | about 23,000 of 38,011 |
| Majority-class rate (always guess the commoner sign) | 0.506 |
| Donor-direction agreement: the same statistic with the window's own error direction replaced by another window's (20 donors per window, averaged) | 0.515 (0.517, 0.511, 0.517) |
| Agreement among actions whose best mode differs from the baseline's (about 6% of the denominator) | 0.594 |
| Agreement among the others | 0.982 |
| Rank correlation of \|D\| with trajectory-set movement | 0.645 |
| Rank correlation of sign(D) with trajectory-set movement | −0.052 |
| p restricted to windows that have at least one swap candidate (L ≥ 1); about 20,500 actions | 0.960 |
| p at the 0 mm dead zone (all 38,011 actions) | 0.954 |
| The same statistic for swap actions (about 1.0 million actions per system) | 0.947 |

Typical top-mode baseline error on this set is about 0.3 m.

**The plan.** Register the identical analysis, before any read, at sites whose truth has not been read for it, and report those as confirmatory:

| Site | What is fixed already |
|---|---|
| S1: AutoBot on WOMD (another dataset), three systems | Truth is read exactly once per system by a reader not yet frozen. The truth exists only in memory during that read, so the analysis must run inside it. Error magnitudes on WOMD are not known to the authors. WOMD has no vehicle-days. |
| S2: AutoBot on nuPlan held-out recordings, three systems | The registration is frozen. There is one label join. Changes must be a new version with a revision log. |
| S3: a second architecture (Wayformer) on the same held-out recordings, three systems | The plan is frozen. No Wayformer model is trained yet. |
| S4: Wayformer on the nuPlan development set | Same windows and truth as the discovery, different model. To be labelled a "same-sample cross-architecture replication". |

Rules already in the draft:
- Sites are read separately and are not pooled.
- Every site is reported, whatever its tier.
- The tiers are point-value reading lines, with no significance test, interval or error-rate family.
- The result sits in its own "mechanism" block after each registration's original report.
- The result is not used to choose which other result is shown.

**Donor rule in CL474.** For each window, the pool is the windows of the same speed tier and a different vehicle-day, ranked by baseline top-mode error; the 20 nearest in rank form the pool. Twenty draws are made with replacement from a fixed random stream. If a pool is empty, the CL474 program stops; no pool was empty on the development set.

**Donor rule on WOMD.** The WOMD reader already has a registered donor draw of the same form for another analysis. It excludes only the window itself, uses its own fixed stream, and treats an empty pool as "missing, continue".

**Failure handling.** A run that stops inside a single-read site consumes that site's only read.

## Questions

Commit to one option per question, with at most five sentences of reasoning each.

**Q-A. A criterion for "window-specific".** The intended paper statement has two parts. (i) The sign is given by the projection on the window's own error direction. (ii) This information is specific to the window: another window's direction does no better than guessing. Part (i) has the registered tiers. For part (ii):
- A1. Register no criterion. Report the donor-direction agreement and the majority-class rate side by side, and let the text describe them.
- A2. Register a criterion on the difference between donor-direction agreement and majority-class rate, for example "at most 0.05 at every system". If you choose A2, give the form and the number.
- A3. Register a criterion on the gap between own-direction and donor-direction agreement, for example "p minus donor agreement at least 0.30". If you choose A3, give the form and the number.

**Q-B. Dead zone at other sites.**
- B1. Keep |D| > 1 mm at every site and also report 0 mm.
- B2. Scale the dead zone at each site to that site's baseline error by a rule fixed now. Give the rule.
- B3. Make 0 mm the primary at the new sites.

**Q-C. Seeds.**
- C1. The site statistic is the mean of the three p_seed, as in CL474.
- C2. Every system must individually reach the tier; the site's tier is the lowest of the three.
- C3. The mean decides the tier, and the report must state whether every system reached it.

**Q-D. Deletion population.**
- D1. All actual deletions in all eligible windows, as in CL474's primary.
- D2. Only windows with L ≥ 1, the windows where the study's policies may act.

**Q-E. Donor details at single-read sites.**
- First part, empty pool: E1, missing-and-continue with the count reported; or E2, stop as the CL474 program does.
- Second part, WOMD only: E3, reuse the reader's already registered draw (same form, different exclusion rule and stream), so that one donor set serves both analyses and can be cross-checked; or E4, implement a CL474-style stream for this analysis alone.

**Q-F. Status and placement.** The authors want to show confirmed sites in the paper's main results table.
- F1. Defensible as drafted: a separate, clearly labelled mechanism block within the main table or beside it, with pre-specified point-value tiers and no multiplicity adjustment, because it tests no policy endpoint.
- F2. Defensible only if moved out of the main results table into its own table or section.
- F3. Not defensible without an inferential criterion, such as an interval or a test against a stated null. If you choose F3, say which.

Also state whether S4 may be called "confirmatory" in any sense, and whether S3 adds evidential weight beyond S2 given that the recordings are shared.

## Answer format

For each question: the chosen option, then the reasoning. Then a section **Risks not asked about**, of at most five items: anything in this plan that a top-venue reviewer would attack and that the questions miss. Then **Missing facts**: every fact you needed and did not find.
