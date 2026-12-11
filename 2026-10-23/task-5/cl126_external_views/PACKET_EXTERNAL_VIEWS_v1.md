# Request for an independent research opinion

We would like your candid, independent view on the research situation described below. Please read everything, then answer the questions in Section 5. There is no expected answer; disagreement, criticism and alternative directions are welcome. Where you rely on your own knowledge of the literature rather than on this document, say so.

## 1. Setting (factual description of the study as currently designed)

- **Task.** Multi-agent trajectory prediction for autonomous driving on nuPlan. The predictors are public architectures from the UniTraj codebase, retrained on nuPlan and then frozen: AutoBot (14 non-target agent input slots) first, Wayformer (31 slots) later. Each model natively keeps the K nearest agents (by distance at the current frame) and drops the rest ("truncation").
- **Interventions on the input set, per evaluation window w.**
  - *Delete* a kept agent o: remove it, keep the remaining agents' order, pad at the tail.
  - *Swap* (o, i): delete o, then insert an agent i that was beyond the truncation into the last occupied slot.
  - Per window there are K·L_w swaps (L_w = number of eligible agents beyond truncation) and K deletions. A policy may perform at most one swap per window, or abstain.
- **Loss.** J = ego Top-1 ADE over the first 3 s, where the Top-1 trajectory is the highest-probability mode. Secondary metrics: Top-1 FDE and minADE@6. The gain of action a is D_w(a) = J_w(native input) − J_w(a).
- **Oracle headroom.** H_w = max(0, max over all swaps of D_w(a)), computed by exhaustive enumeration with the frozen model. Also recorded: the worst achievable loss in each window.
- **Policies.** Pre-registered selectors that see only information available at decision time (history, map, agent types; no future), with exactly one target-model forward pass per window at deployment. Candidates include a direct gain regressor, an error-response regressor and a constant-velocity proximity heuristic, compared with no action and with a uniformly random swap.
- **Further quantities.** The gain of a swap is decomposed into a deletion component and a fill increment. The fill increment is also compared with filling the same slot with a uniformly random beyond-truncation agent.
- **Evaluation.**
  - Selectors are fit on a development split: 40 vehicle-days, 146 recordings, up to 20 evaluation windows per recording.
  - They are evaluated once on a sealed confirmation split: 243 vehicle-days, one recording each, up to 20 windows each.
  - Inference uses vehicle-day-level bootstrap intervals and simultaneous intervals over a small pre-registered family.
- **Status.** AutoBot training seed 1 of 3 is running; seeds 2 and 3 are being started on other servers. No oracle labels from the new models have been looked at yet.

## 2. Context for the questions

A lab member commented that the problem is "partly a statistical problem", that similar work exists, and that one could look for ways to avoid exhaustively evaluating every swap in order to save compute.

We then ran two literature searches. Their findings are summarized in Section 3. The numbers come from the cited pages; items marked "not re-checked" were extracted by a sub-agent and not independently verified.

## 3. Literature findings (summary)

**3.1 Surrogate plus small exact subset, with valid inference for means.**
- Prediction-powered inference (Angelopoulos et al., arXiv 2301.09633; its appendix covers a finite population where every unit has a prediction and a uniform subset has exact values), PPI++, active statistical inference, stratified PPI.
- Classical two-phase sampling, difference/regression estimators and control variates.
- These give valid intervals for population means, quantiles and regression coefficients.

**3.2 Finding the best (or worst) discrete action with few evaluations.**
- Fixed-budget and fixed-confidence best-arm identification (e.g. Sequential Halving; Garivier & Kaufmann 2016), max-k / extreme bandits, Bayesian optimization over combinatorial spaces, branch and bound.
- Their sample-complexity results assume noisy evaluations. Within one window the frozen model is deterministic, so each action needs exactly one forward pass.

**3.3 Removal-based attribution and interactions.**
- Shapley/Banzhaf estimators (KernelSHAP and improvements, Leverage SHAP), amortized explainers (FastSHAP), datamodels and ContextCite (random ablations plus a sparse linear surrogate), interaction indices and sparse interaction recovery (Shapley-Taylor, Faith-Shap, SPEX/ProxySPEX).
- These estimate average marginal contributions or interactions, not the value of the single best action.

**3.4 First-order approximations against exact interventions.**
- Taylor pruning criterion vs. exact one-by-one removal (Molchanov et al., ICLR 2017): Spearman 0.58–0.81 within layer and 0.02–0.37 across layers without normalization.
- Edge attribution patching vs. exact patching: R² ≈ 0.27. EAP-IG: Pearson > 0.8 (not re-checked).
- AtP* (Kramár et al. 2024) documents false negatives from attention saturation and from cancellation between direct and indirect effects.
- Influence functions are fragile in deep networks (Basu et al., ICLR 2021).
- No work was found that studies first-order estimates when the metric involves an argmax over output modes, as Top-1 ADE does.

**3.5 Exactness-preserving speed-ups.**
- Incremental inference for occlusion analysis, caching of sub-computations unaffected by a single-agent change, batching many counterfactuals into one forward.
- Batching changes floating-point results, which matters when two modes have nearly equal probability.

**3.6 Trajectory prediction and driving.**
- Agent attribution with Monte Carlo Shapley values, attention-based agent importance validated by removal (weak correlation with removal effects), learned neighbor selection with reinforcement-learning hard attention, causal-agent benchmarks.
- Adversarial and safety-critical scenario search (AdvSim, KING, STRIVE, adversarial trajectory perturbation with PGD and particle swarm).

**3.7 One closely related recent work (paper body not public).** "Right Results, Wrong Reasons: Auditing Behavioral Reliance in Motion Forecasting" (NeurIPS 2026; project page "Beyond Accuracy"). We read its public code, project page and dataset card:
- AV2 and WOMD validation sets; 5 models in UniTraj (AutoBot, Wayformer, MTR, DeMo, ForecastMAE).
- Each kept agent is masked in place, one at a time: the slot is zeroed, its mask cleared, and the other slots are unchanged. Masking happens after the native distance truncation, so no beyond-truncation agent enters.
- Score: change in minADE₆ over the full horizon. Group removals: top-5, random-5 and bottom-5 only.
- Reported (project page or data card, not re-checked):
  - attention rank vs. removal rank: Spearman 0.003–0.033;
  - mean pairwise cross-model Spearman of removal rankings ≈ 0.02;
  - top-1 agreement between removal and Monte Carlo Shapley ≈ 49%.
- No confidence intervals; no replacement or insertion; no per-scene best-action statistic.

## 4. Exploratory numbers from an earlier, smaller setting

These come from earlier work: older, weaker predictors (one single-trajectory model "SF" and a Wayformer), 100 nuPlan validation scenes, and swap = in-place replacement followed by re-sorting by the original distance rank. They are not results of the current study.

- **Additive structure of the swap table.** Within each scene, the K×L table of swap gains D(o, i) was fit by D ≈ μ + α_o + β_i (equal-weight OLS on the full table).

| | SF (96 scenes) | Wayformer (90 scenes) |
|---|---|---|
| Median R² | 0.9912 | 0.9838 |
| Minimum R² | 0.096 | 0.639 |
| Share of scenes with R² > 0.9 | 87.5% | 80% |
| Median variance share of the o / i terms | 0.53 / 0.40 | 0.30 / 0.56 |

- **Does the argmax of the additive fit equal the exact best swap?**

| | SF | Wayformer |
|---|---|---|
| Hit rate | 68.8% | 66.7% |
| Exact gain at the additive argmax ÷ best gain (median / mean) | 1.00 / 0.93 | 1.00 / 0.92 |
| Hit rate when fitting from one full row plus one full column (K+L−1 cells, about 11.5% of the table), 200 random draws per scene | 67.4% | 61.8% |
| Hit probability of the best of the same number of uniformly random cells | 17.1% | 16.6% |

- **Compute (estimate, GPU forward only, input construction not included).** Exhaustive single swaps on the development split take on the order of 10⁶ forward passes for AutoBot: tens of minutes to a few hours at 250–4,000 forwards/s. Exhaustive double swaps take on the order of 10⁸ forward passes: days. Triple swaps take months or more.

## 5. Questions

Please answer each one. Brief is fine where you have little to say.

1. Given Sections 1–4, what do you see as the most valuable research question(s) or finding(s) this study could deliver, and why?
2. What are the weakest points, or the ones most likely to be attacked by reviewers at a strong ML or robotics venue?
3. How would you interpret the exploratory numbers in Section 4? What would you check before relying on them?
4. Is "avoid exhaustive enumeration" a worthwhile direction here? If so, in what form?
5. How should this study position itself relative to the NeurIPS 2026 work in Section 3.7? Does that work make any part of this study redundant?
6. What important literature, method or experiment is missing from Sections 3–4?
7. Anything else you think the authors should hear.
