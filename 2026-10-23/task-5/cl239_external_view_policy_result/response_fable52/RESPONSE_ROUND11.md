## 1. What the results establish

**Established.** For this predictor on this development set, exhaustive single-swap hindsight headroom is large (57–70 mm, about 20% of Top-1 ADE) and stable in magnitude across seeds (Spearman 0.82–0.85). It is almost perfectly additive in a removed-object and an added-object effect (R² ≈ 0.96). A pre-registered family of history-only policies realises none of it: the best U is 0.53 mm (0.8% of H̄), and every upper band end is below Δ = 3.185. The strongest supportable claim is: "hindsight headroom of about 20% coexists with zero realised gain from history-only decision-time selectors, including a geometric heuristic and learned selectors trained on the predictor's own labels."

**Not established.** The results do not show that the headroom is an opportunity at all. They also do not show that it is unrealisable in principle, that nearest-14 is optimal, or that anything holds beyond AutoBot, nuPlan and ego targets. The most tempting overclaim is in the packet's title: reading H̄ as "20% available from better agent selection" that the policies "failed to capture". The mirror overclaim is "agent selection cannot help". A third is reading additivity as "agents have a stable importance"; the cross-seed rank agreement of per-object effects (0.14–0.27) contradicts it.

## 2. Why the headroom is not realised

My reading of the mechanism (an inference from the tables, not yet shown): gain ≈ −δ(a)·ê, where δ(a) is the prediction shift an action causes and ê is the direction of the native error. The shift is computable at decision time; the error direction is known only from the future. H̄ is then a maximum over 14 + L_w roughly zero-mean projections onto an unknown direction.

| # | Explanation | P | Supports | Weakens |
|---|---|---|---|---|
| A | **Outcome-conditioned extreme value.** The sign of each effect depends on the future error direction, so there is nothing to learn at decision time. | 0.50 | See below. | Mode-switch windows carry 20–28% of headroom, which could be structured. |
| B | **The signal is in the predictor's response, not the scene.** It would be realisable only with the predictor in the loop (shifts, mode probabilities, map); history-only features cannot represent it. | 0.17 | Features exclude predictor output and map. Within-window Spearman is 0.01. Hindsight transfer across seeds is 50–58%, so responses are partly a stable function of the scene. | Still needs the error direction. V-loso and all nine transfer cells are negative. |
| C | **A small real signal (below Δ) is lost to estimation.** 40 vehicle-days, heavy tails, MSE plus argmax winner's curse. | 0.15 | Predicted +88.4 vs realised −45.7. Top 1% of windows carry 81% of positives. H_cv and G_rank are both slightly positive. | H_cv involves no fitting. P_del has only 14 actions. Spearman 0.01 is rank-based over 1.7M actions. V-add changes nothing. |
| D | **Policy-stage defect** (feature/action misalignment, aggregation). | 0.08 | See §6. | H_cv and R_swap bypass the learner and agree with Table 1. |
| E | **Hindsight layer inflated by an artefact** (off-distribution slot fill, padding). | 0.05 | Training always saw nearest-14; a far agent in slot 14 is off-distribution. | Deletions behave the same way; the zero-shot WOMD probe looks similar. |
| — | Other | 0.05 | | |

Evidence for A, in order of weight:

- **Every window with a swap has an improving swap.** "84% of windows with H_w > 0" equals the share with L_w ≥ 1 (2,455 / 2,915 = 84.2%), identically on all seeds. That is what a maximum over at least 14 sign-symmetric draws looks like.
- **W/H̄ is constant across seeds** (1.37, 1.35, 1.36), as is Hdel/H̄ (0.47–0.50). One sensitivity scale per seed sets all three quantities.
- **The centre of the distribution is zero.** Random swap is −1.3, and the forced top action is negative 49% of the time.
- **Headroom grows with the number of draws (L_w) and with output scale (speed).**
- **Additivity plus α ≈ deletion gain (0.97)** is what a small-perturbation linear response predicts.
- **The learned selector found magnitude, not sign.** G_direct's acted windows have median +0.04 and a 1% quantile of −590.
- **Back-of-envelope:** under a Gaussian assumption, per-object effects with a standard deviation of only 15–20 mm reproduce Hdel ≈ 32 and H̄ ≈ 64.

The 50–58% cross-seed transfer does not weaken A. Both seeds are scored against the same future and share much of their error, so the transfer is still conditioned on the outcome.

## 3. Discriminating experiments

Ranked by probability shift per unit cost. The first four use stored outputs only.

1. **Shift/error decomposition with a placebo-truth null.** CPU-hours; no training, no new data.
   - Compute δ(a) and the native error vector e for every action. Report the share of gain variance explained by −δ·ê and the mean cosine between δ and −e.
   - Recompute H̄ and W with e replaced by norm-matched error vectors from other windows, or by sign-flipped or rotated e.
   - Subsample candidates to obtain H(m) and compare with extreme-value scaling.
   - If placebo H̄ is at least about 85% of real H̄ and the mean cosine is about 0, A rises to about 0.75 and E falls. If real H̄ is well above placebo, B or C is favoured.
   - Also split cross-seed transfer by the cosine between e_a and e_b. If transfer vanishes where the errors disagree, that favours A.

2. **Assay sensitivity: planted signal and label shuffle.** GPU-hours for the MLPs only.
   - Add a known feature-predictable component worth U ≈ Δ and 2Δ to the real labels and run the frozen pipeline unchanged.
   - Separately permute labels within window.
   - If the planted effect is recovered and the shuffled run matches the real run, C and D collapse. If it is not recovered, the policy stage is uninformative and C and D rise sharply.
   - This also supplies the true positive control the design lacks.

3. **Predictability of the signed native error.** CPU only. Regress the longitudinal and lateral components of e on the registered feature table with the same nested folds, and also on the other seeds' predictions. By the decomposition, realisable gain is bounded by the predictable part of e. Out-of-fold R² ≈ 0 favours A, with a structural reason. Material R² favours C, and suggests direct residual correction would beat selection.

4. **Three fixed predictor-in-the-loop rules, run once with no tuning, labelled exploratory.** CPU only.
   - (i) The action moving seed s's Top-1 closest to the other seeds' native mean.
   - (ii) The action maximising Top-1 mode probability.
   - (iii) The plain three-seed ensemble with no action.
   - If (ii) exceeds Δ, B is favoured. If (i) exceeds Δ but not (iii), the realisable part is seed variance that ensembling already delivers. If all are about 0, A is favoured.

5. **In-distribution swaps.** Needs new training (about 2.5 days per seed, at least two seeds, plus re-enumeration); no new data. Retrain AutoBot with random context subsampling so that non-nearest fills are in-distribution, then recompute Table 1. If H̄ and W shrink by more than half, E and the "sensitivity artefact" reading are favoured. If they persist with additivity intact, the headroom is intrinsic to the predictor's response.

Do not open the confirmation set for any of these.

## 4. Generality: minimum evidence, ranked by necessity

1. **An in-domain second dataset.** WOMD-trained AutoBot, three seeds, with the full hindsight layer, the frozen policy family and the experiment-1 null. The zero-shot probe does not count.
2. **A demonstrated-sensitive assay.** Either the planted-signal result or a setting where the same pipeline does realise gain (for example a very small K where the nearest rule plausibly drops relevant agents). Without it, a null across more settings is still read as "weak selector".
3. **A second architecture on nuPlan, at least two seeds.** Wayformer at K = 31 confounds architecture with budget. Add either AutoBot at a second K or Wayformer at K = 14.
4. **Non-ego targets.** WOMD's tracks-to-predict would do. Ego-only with 14 of 14 vehicle tokens seen in training is a narrow case.
5. **A one-shot confirmation-set run** of the frozen pipeline and the null, with a subset disjoint by token and date. This is necessary for rigour rather than breadth.
6. **A K sweep** (for example 6, 14, 31) of H̄ relative to J and of U. Useful but not strictly necessary.

## 5. The paper

**Strongest defensible contribution.** "Oracle input-selection headroom is not evidence of realisable gain." The paper would contain an exhaustive census (5M actions, three seeds), the additive law, a pre-registered null with a tight bound (under 1% of H̄, bands below Δ), and a mechanism: headroom equals the extreme of shift projections on an unknowable error direction, quantitatively reproduced by a placebo oracle. It would end with a reporting recommendation that hindsight headroom be reported against a matched placebo.

Without the mechanism this is "we tried selectors and they failed". That is the workshop paper the pre-registration itself described, and I would not submit it to the main track in its current state.

**What a strong reviewer attacks first.**
- The policy family is weak by construction: no map, no predictor outputs, a 64–32 MLP and 40 vehicle-days. The null is then about the selectors, not the opportunity.
- The pre-registered control failed and the authors overrode their own downgrade rule. The "positive control" also includes S0 and R_swap, which cannot pass, so it never tested assay sensitivity.
- A maximum over hundreds of noisy actions is trivially positive.

**Single most strengthening result.** A calibrated null that reproduces H̄, W/H̄, the growth with L_w and the cross-seed transfer from shift geometry alone, and that predicts H̄ on in-domain WOMD or Wayformer before it is measured. That turns a failed policy stage into an explained phenomenon and answers the first and third attacks at once. Experiment 2 answers the second.

## 6. Things that look wrong

1. **The 84% figure is degenerate.** It equals the share of windows with L_w ≥ 1, on all seeds. Count the windows with L_w ≥ 1 and H_w = 0 (apparently about none) and report that instead.
2. **G_direct arithmetic.** 10.8% × −45.7 ≈ −4.9, but U = −1.58. Day-equal weighting may explain it. If so, the acted windows are concentrated in a few recordings or days, which matters for the bands. Reconcile both numbers under one weighting.
3. **Acted actions are far worse than random** (−45.7 vs −1.3), and predicted is +88.4. This is probably magnitude selection plus curvature and a heavy left tail. Verify by correlating the score with |gain| as well as with signed gain. Also check the gain/100 rescaling, the join keys (window, o, i), and that in-sample Spearman is high.
4. **H_cv per system** is −0.02 / 1.62 / −0.01 for a predictor-independent heuristic. Check per-system thresholds and action rates; two systems may be near-abstaining while the reported rate is 67%.
5. **Usability gate.** A K = 6 model that is 366 mm worse on minADE@6 implies about 490 against a native 125. That is hard to square with single deletions and boundary swaps changing almost nothing. Either the comparator is broken or under-trained, or "K = 6" means something else. If the gate is uninformative, say so.
6. **Seed spread.** H̄ is 57.4 / 64.0 / 70.3 while native errors differ by only 3%. Run a paired test. The constant W/H̄ suggests seed 3 is simply more input-sensitive; confirm with the mean ‖δ‖ per seed.
7. **Slot effects.** Deletion compacts the slots and swaps always fill the last one. Run a pure permutation of the native set. A nonzero effect means identity and position are confounded in α and β.
8. **Action count.** Confirm that 1,688,922 = 14·ΣL_w + Σ(occupied slots). Also fill the "—" cells for seed 1 and the missing "< −Δ" columns; asymmetric reporting invites suspicion.