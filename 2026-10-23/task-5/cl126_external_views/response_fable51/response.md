# Independent research opinion

A note on sources: everything below about the study itself is taken from your document. Where I draw on my own knowledge of the literature I say so explicitly. I have no independent knowledge of the NeurIPS 2026 paper in §3.7 and treat it only as you describe it.

---

## 1. Most valuable questions / findings

I think the study can deliver three things of genuine value, in this order of importance:

**(a) A calibrated answer to "is K-nearest truncation an exploitable lever at decision time?"** The oracle headroom H_w by itself is not that answer (see §3 below on winner's curse). The answer is the gap between the oracle and the best pre-registered policy on the sealed split. Either outcome is informative:
- If a policy using only decision-time information recovers a substantial fraction of H_w with a reliable positive gain, you have a cheap test-time improvement for frozen predictors *and* evidence that nearest-K is a systematically bad selection rule.
- If policies cannot beat "no action" while H_w is large, you have shown that the large per-scene removal/insertion effects seen in this class of models are **not predictable from the scene** — i.e., they are model-idiosyncratic. That is the stronger and, I suspect, more likely result, and it is directly consistent with the §3.7 report of near-zero cross-model rank agreement. Nobody has yet made that case with pre-registration, a sealed split and clustered intervals. Please decide now, in writing, that the negative result is publishable and plan the paper for both outcomes.

**(b) The structural finding that swap effects are nearly additive in (deleted agent, inserted agent).** If it survives the checks in §3 below and holds for the new swap definition and new models, it says: (i) interactions between a dropped and an inserted agent are weak, so the selection problem decomposes into "whom to drop" and "whom to add"; (ii) the value of a beyond-truncation agent is roughly independent of which slot it enters. That is a non-obvious property of attention-based set encoders and it has direct methodological consequences (it is what makes any sub-exhaustive search for multi-swaps credible). It also connects to the datamodels/ContextCite linear-surrogate line in §3.3 — you would be showing the linear surrogate is nearly exact for this input space.

**(c) The deletion-vs-fill decomposition.** Whether headroom comes mainly from "the model misuses an agent it sees" (deletion component; a robustness/reliance story) or from "a relevant agent was cut off" (fill increment; an information story) changes the practical conclusion completely — retrain with larger K vs. harden the model. This is cheap to report and I would make it a headline table.

A fourth, smaller contribution: a methodological template (pre-registration, sealed confirmation, vehicle-day bootstrap, simultaneous intervals) for an area where, as you note for §3.7, point estimates without intervals are the norm.

---

## 2. Weakest points / likely reviewer attacks

Roughly in order of how much damage they can do:

1. **The oracle headroom is a maximum over K·L_w deterministic evaluations and has no null calibration.** Even if every D_w(a) were "noise" (small, sign-random perturbations caused by changing a few input tokens), max over 50–200 actions would be positive and could look like meters of headroom. A reviewer will ask: how big is H_w for interventions that *should* do nothing (re-ordering kept agents, 1 cm jitter of one agent's history, swapping an agent for a beyond-truncation agent at essentially the same distance)? And how big is it relative to the seed-to-seed ADE difference of the model itself? Without those references, "oracle headroom of X m" is uninterpretable. You have three seeds coming — use them for exactly this.

2. **Top-1 ADE over 3 s is a non-standard, discontinuous metric.** The argmax over modes means a tiny change in mode probability can produce a large D. Reviewers will suspect that (i) most headroom comes from mode flips, (ii) the 3 s horizon and the *ego* target make the prediction depend only weakly on neighbors (the ego's own kinematics dominate 3 s), (iii) batching/float differences can flip near-tied modes (you already noted this). I would add a continuous metric (probability-weighted ADE or Brier-style) and report the fraction of headroom attributable to mode flips. Also: you call the task multi-agent prediction but J is ego-only. Expect "why is a neighbor's prediction quality not part of the loss? Deleting agent o removes its prediction entirely — that is not a free action for a planner."

3. **Deployment story.** "At decision time you already have all agents, so why not give the model all of them, or retrain with more slots?" Wayformer with 31 slots probably rarely truncates in nuPlan — please report the distribution of L_w per model; if L_w = 0 in most windows the swap question is moot for that model. For AutoBot, the obvious baseline is *retrain with K+Δ* (or with random/learned neighbor selection at training time). Since you are retraining anyway, one such variant is cheap and pre-empts the attack. Also address permutation invariance explicitly: if the encoder is permutation-invariant over agent slots, "pad at tail" vs "in place" is a non-issue; if not, your delete operation shifts other agents and is itself an intervention.

4. **Effect sizes vs. noise.** Report gains in metres *and* as a multiple of (a) the seed-to-seed std of J on the same windows and (b) the ego-ADE std across windows. A 2 cm mean gain with a tight CI is statistically fine and practically irrelevant; say which one you got.

5. **Interventions create inputs that are off the training manifold** (a close car that is physically present but invisible to the model). Some of the "gain" may be the model behaving arbitrarily under an unfamiliar input rather than using information better. The fill-vs-random-fill comparison helps; a "swap with a distance-matched agent" control would help more.

6. **Generality.** Two architectures, one dataset that is primarily a planning benchmark, one target type. Reviewers at CVPR/CoRL will ask for AV2 or WOMD; UniTraj makes this cheap for the deletion part at least.

7. **Policy evaluation details.** "One target-model forward pass per window" is a fair constraint, but the direct gain regressor is trained on exhaustive labels from the frozen model; a reviewer will ask whether it transfers across seeds (if not, it has learned the seed, not the scene). The abstention rule needs to be pre-registered with its threshold.

---

## 3. Interpreting the §4 numbers, and what to check first

What I read from the table:

- The in-sample R² (median 0.99) is **inflated**: μ + α_o + β_i has K + L − 1 free parameters for K·L cells; with K = 14 and L ≈ 3–6 that is 16–19 parameters for 42–84 cells. The convincing number is not the R² but the **hit rate from one row + one column (67% / 62%)** — that fit is exactly determined (no residual degrees of freedom), so the hit rate is genuinely out-of-sample for the remaining ~88% of cells and is nearly as good as the full-table additive fit. That is good evidence for additivity.
- Random-cells baseline (~17%) ≈ 11.5% + something, so the additive search is ~4× better than random, but still misses the best cell a third of the time; the median ratio of 1.00 and mean 0.93 imply the misses recover ≈ 0.8 of the best gain on average. For search purposes that is probably fine; for an oracle-headroom estimate it means a 7% downward bias on average, more in tail scenes.
- The minima (R² 0.10 for SF, 0.64 for Wayformer) and the Wayformer scene-share with R² > 0.9 (80%) say that a sizeable minority of scenes are non-additive. My prior is that these are exactly the scenes with mode flips (Wayformer) or with one agent whose deletion changes the ego's inferred maneuver; those are also likely the scenes with the largest headroom, so the "additive structure" may hold where it matters least.
- The variance shares (deletion-dominated for SF, insertion-dominated for Wayformer) are interesting but with 90–96 scenes and a different swap operator I would not interpret them yet.
- Everything was computed with in-place replacement + re-sort, on weaker models, on 100 validation scenes. It is a pilot, not a result.

Checks before relying on them:

1. **Cross-validated R²** (leave-one-cell-out, or row/column holdout), weighted by the within-scene variance of D so that low-variance scenes with spurious low R² do not dominate.
2. **Additivity vs. headroom magnitude**: scatter residual norm against H_w. Flag the scenes where the additive argmax misses and look at whether a mode flip is involved.
3. **Re-run under the new swap definition** (delete + insert into last occupied slot) and on the new AutoBot seeds; also check whether the structure survives when D is computed with the continuous metric.
4. **Is the "additive" structure really just "deletion effect + fill effect"**, i.e., does D(o,i) ≈ D_del(o) + [J(delete o) − J(delete o, insert i)] with the fill term independent of o? That is a stronger, more interpretable statement and directly tests your decomposition.
5. **Permutation-invariance test** of the encoders (shuffle kept agents, compare outputs to float tolerance), since additivity across slots presupposes it.
6. **Stability across seeds**: correlation of D(o,i) across seeds within a window. If this is low, the additive fit may be describing a seed-specific function very well, which does not help a decision-time policy.
7. Report how many of the "argmax" ties or near-ties there are (gains within, say, 1 cm of each other); a hit-rate metric is fragile under ties.

---

## 4. Is "avoid exhaustive enumeration" worthwhile?

For **single swaps on your current scale: no.** ~10⁶ forwards is hours of GPU time, the exhaustive table is exactly what gives you (i) an unbiased oracle, (ii) regression labels, (iii) the additivity analysis, and (iv) protection against the "you only looked at a biased subset" critique. Any surrogate you substitute here would cost more in reviewer trust than it saves in compute. The lab member is right that there is a statistical problem, but it is **selection bias and signal-vs-noise, not compute**.

For **double/triple swaps: yes, but only in service of a specific question**, e.g., "is single-swap headroom close to multi-swap headroom?" or "how many beyond-truncation agents would need to enter before the model stops improving?" Here the additive structure gives a principled approach, and §3.1 gives valid inference:

- Predict the best k-swap from the single-swap table under additivity (top-k disjoint deletions and insertions), **evaluate that candidate exactly** with one forward. The result is an exact *lower bound* on multi-swap headroom per window, with no approximation error at all — the surrogate only guides the search.
- On a uniform random subset of windows, run the exhaustive double-swap enumeration and compute the true max. Use the difference (true max − guided lower bound) in a two-phase / PPI-style estimator to get a valid interval for mean true double-swap headroom. This is a clean, honest use of the §3.1 machinery and sidesteps the §3.2 mismatch (your evaluations are noiseless; bandit theory does not apply).
- Report the fraction of windows in which the exact search found something better than the guided candidate; that number is also a direct test of how far additivity extends to pairs.

For exactness-preserving speed-ups (§3.5): caching helps only up to the first cross-agent attention layer in these encoders, so the gain is modest; batching is fine as long as you batch deterministically (fixed order, fixed batch composition) and record the probability margin between the top two modes so near-ties can be flagged or re-run in float64. In my view the real compute question is upstream: if L_w is small for Wayformer, the exhaustive table is already tiny.

---

## 5. Positioning relative to the §3.7 paper

Taking your description at face value (I have not seen the paper):

**What overlaps.** Their per-agent in-place masking after truncation is essentially your deletion component, on a different metric (full-horizon minADE₆ vs. your 3 s Top-1 ADE), different datasets, more architectures, no intervals. If your paper's main message were "deleting a kept agent can change the prediction a lot, and attention does not tell you which," that part would be redundant and they have it on five models and two standard benchmarks.

**What they do not do, and you do.** Insertion of beyond-truncation agents; the swap table and its structure; a per-scene best-action statistic and its calibration; decision-time policies with a sealed test; valid inference. Their framing is attribution/auditing ("which agents does the model rely on?"); yours is decision-theoretic ("is there a better input set, and can you find it without the future?"). Those are different questions and the second is, in my view, the one with practical consequences.

**What their numbers imply for you.** A cross-model Spearman of ≈ 0.02 on removal rankings and only 49% top-1 agreement between exact removal and MC-Shapley are, if accurate, a warning: removal effects may be dominated by model-specific idiosyncrasy (or by many near-zero effects with unstable ranks). If that is also true across your three seeds, then a scene-based policy cannot predict them and your main result will be the negative one from §1(a). Pre-registering a **cross-seed rank-stability analysis of D** is the cleanest way to adjudicate this and to turn their point estimate into an inferential claim.

So: cite it prominently, frame your deletion results as a replication/extension with intervals on a new dataset, and put the weight of the paper on insertion, swap structure, policies and the oracle–policy gap. It makes none of those redundant.

---

## 6. Missing literature, methods, experiments

Literature (from my own knowledge; please verify details):

- **Agent prioritization for planning**: Refaat et al., "Agent Prioritization for Autonomous Navigation" (Waymo, 2019) learns which agents matter and is the closest "which agents to keep" precedent in driving. Also the WOMD "interactive"/important-agent labels, and CausalAgents (Roelofs et al., 2022), which you list under causal-agent benchmarks — it directly studies predictor sensitivity to removing non-causal agents and is a natural comparator for your deletion component.
- **Robustness of predictors to perception errors / spurious or missing agents** (e.g., Zhang et al., CVPR 2022 adversarial trajectory robustness; work on prediction under detection/tracking noise). Your deletion is a perception dropout; this literature argues whether the resulting behavior is a bug.
- **Policy learning / empirical welfare maximization** (Manski; Kitagawa & Tetenov; Athey & Wager). You observe *all* counterfactual outcomes per window (deterministic model), so your policy problem is supervised policy learning with full-information outcomes; regret and its inference are standard there, and "abstain" is a treatment arm. This framing also makes "uniform random swap" the standard randomized-policy baseline.
- **Winner's curse / post-selection optimism** for the max of many estimated effects (Efron's bootstrap bias correction; selective inference). Even though your evaluations are noiseless, the *interpretation* of H_w as "achievable with a sensible policy" has exactly this optimism problem.
- **Linear datamodeling score** (datamodels/ContextCite) as the established way to report how well a linear surrogate predicts held-out ablation outcomes — directly applicable to your additive fit.
- **Test-time context selection for frozen models** (retrieval/context pruning for LLMs) as the analogous problem in another domain; useful for motivation.

Experiments I would add, roughly in priority order:

1. Null-calibrated headroom (benign perturbations; distance-matched swaps) and seed-to-seed J differences on the same windows.
2. Distribution of L_w per model; fraction of windows with L_w = 0.
3. Cross-seed correlation of D and of H_w; policy trained on seed 1 evaluated on seeds 2/3.
4. The "feed all agents" and/or "retrain with K+Δ" reference for AutoBot.
5. Collateral loss: ADE of the remaining non-ego agents under the chosen swap (and loss of o's prediction).
6. Headroom under a continuous metric and the share of H_w due to mode flips.
7. Power analysis from the dev split: with ~4,900 confirmation windows in 243 clusters, what mean policy gain is detectable at your pre-registered α after the simultaneous-interval correction? Pre-register a minimum effect of interest in metres.
8. The simplest heuristic of all — insert the (K+1)-th nearest agent and drop the agent with the largest predicted distance at 3 s — as a baseline alongside the constant-velocity proximity policy, if that is not already what it is.

---

## 7. Other things the authors should hear

- Your discipline about not looking at oracle labels is excellent. Extend it: write down now (a) the null-calibration procedure, (b) the effect-size threshold you will call practically relevant, (c) the cross-seed stability analysis, and (d) the paper's conclusion under both the positive and negative outcome. Otherwise the inevitable post-hoc interpretation of a mixed result will undo the pre-registration.
- The "ego" target deserves a sentence of justification or a change. If UniTraj's nuPlan conversion predicts the ego, fine, but say why neighbor sensitivity of a 3 s ego forecast is the interesting quantity; many readers will expect the targets to be the other agents.
- Be careful with the word "headroom". For the deterministic frozen model it is achievable in hindsight; for a policy it is an upper bound inflated by selection. Consider reporting the policy-regret framing (oracle − policy) as the primary quantity and H_w only as its denominator.
- The three AutoBot seeds are your most valuable asset. They let you separate "property of the architecture/data" from "property of this checkpoint". An ensemble of the three is also a legitimate comparator: if swapping gains less than ensembling, the practical conclusion is clear.
- Finally, the honest version of this project is a well-powered audit, not a method. Written that way — "we measured, with pre-registration and intervals, how much the nearest-K input rule costs frozen predictors and how much of that cost is recoverable without the future" — it is a solid robotics/ML-evaluation paper regardless of the sign of the result. Written as "we improve trajectory prediction by swapping agents", it is hostage to an effect size you have not seen yet.