# Research packet (round 12): what follow-up experiments on a hindsight agent-selection opportunity show

This packet is self-contained and reports results only. It contains no interpretation by the authors and no description of planned work. Units are millimetres (mm) unless stated. All results are on a development set; nothing here has been confirmed on held-out data.

## 1. Setting (unchanged from earlier work)

- **Predictor:** AutoBot (UniTraj), trained from scratch on the nuPlan training split; three training seeds (identical code and data). Frozen at evaluation. Six output modes; the loss is ego Top-1 ADE over +0.1 to +3.0 s (30 steps at 10 Hz). Predictions are in an ego-centred frame at the anchor time: x along the ego's heading, y to its left.
- **Input budget:** at most K = 14 surrounding agents, filled with the 14 nearest. Excluded candidates: L_w per window (median 31).
- **Actions:** delete one included agent (14), or swap one included agent for one excluded candidate (14 × L_w). Every legal action of every development window was run through each frozen predictor; full outputs are stored.
- **Development set:** 2,915 windows from 40 vehicle-days; 2,455 windows have L_w ≥ 1. Aggregation: window → recording → vehicle-day, equally weighted; windows without a legal action count as 0. Bands: nominal 98.75% day-level studentized bootstrap, descriptive only.
- **Notation:** ŷ_0 is the native (no-action) Top-1 trajectory, ŷ_a the Top-1 trajectory under action a, δ_a = ŷ_a − ŷ_0 the shift caused by a, e = ŷ_0 − y the native error field (30 × 2), J(S0) = mean_t |e_t|. Gain of an action D(a) = J(S0) − mean_t |e_t + δ_{a,t}|.
- **Hindsight headroom:** H̄ (aggregate of each window's best swap gain, floored at 0) = 57.4 / 64.0 / 70.3 for the three seeds; mean native error 314.5 / 325.0 / 316.1. Δ = 3.185 mm is the pre-registered practical margin (1% of mean native error).
- **Earlier result:** a pre-registered family of history-only selectors (MLP on agent history summaries, no predictor outputs, no map; plus a closest-approach heuristic) realised no gain above Δ (best 0.53 mm).

## 2. Placebo-truth analysis (stored outputs, true future read once)

The true error field e was replaced by placebo error fields e′ and every action's gain recomputed as D′(a) = mean|e′| − mean|e′ + δ_a|.

| Quantity (three-seed mean) | Value |
|---|---|
| H̄ under the true future | 63.9 |
| H̄′, donor placebo (error field of a window from another day, same speed stratum, nearest in native error, rescaled to the window's own J(S0)) | 49.6 → ratio 0.776 (per seed 0.790 / 0.786 / 0.757) |
| H̄ − H̄′ (donor) | 14.3 [10.3, 18.3] |
| ratio with sign-flipped error (e′ = −e) | 0.710 |
| ratio with error rotated by 90° | 0.173 |
| worst-action loss W̄′ ÷ W̄ (donor) | 1.10 |

- Within each window, the rank correlation between D(a) and the linear projection g(a) = −mean_t δ_{a,t} · (e_t / |e_t|) has median 0.9999 / 1.0000 / 0.9999 and mean 0.956 / 0.960 / 0.941 across windows.
- The mean cosine between δ_a and −e over all actions is 0.022 (quartiles −0.78, 0.82). Mean |δ_a| per seed: 17.2 / 18.9 / 21.8.
- Ratio H̄′/H̄ is 0.78–0.79 at every candidate-subsample size from 1 to all.
- Cross-seed transfer (applying one seed's best swap to another seed, as a share of the target's H̄) split into tertiles of the cosine between the two seeds' native error fields: lowest tertile −0.07 to −0.32, middle 0.35 to 0.48, highest 0.67 to 0.73.

## 3. Using a speed-stratum error prior at decision time (nested five-fold by vehicle-day)

For each held-out fold, a prior error field ē was computed from training-fold windows of the same ego-speed stratum (P3: three strata < 0.5, 0.5–5, ≥ 5 m/s; P10: speed deciles). Ego speed is known at decision time. The prior's along-track (x) component at +3.0 s, averaged over all windows of a stratum (seed 1, P3): −255 mm (< 0.5 m/s), +43 mm (0.5–5 m/s), +477 mm (≥ 5 m/s); lateral components are small.

Uses of the prior (all evaluated against the true future):
- **S-PI (plug-in selection):** score every legal swap by D̂(a) = mean|ē| − mean|ē + δ_a| and take the best; act if above a threshold chosen inside training folds.
- **D-PI:** the same over the 14 deletions only.
- **Direct corrections (no change of input):** replace the prediction by ŷ_0 − c for a correction c; gain = J(S0) − mean|e − c|. Variants: C-mean (c = stratum mean error), C-med (c = stratum element-wise median error), C-shrink (c = λ·mean, λ chosen in inner folds), C-learn (c = λ·ê(x), ê from ridge regression on decision-time features including the native prediction's mode probabilities and shape; "all" = all windows with a reduced feature set, "rep" = windows with L_w ≥ 1 with the full feature set).
- **S-PI-L:** S-PI with ê(x) from C-learn as the prior.
- **S-PI-cheap:** S-PI where shifts are not computed for every swap but predicted additively from one row and one column of the swap table: δ(o, i) ≈ δ(o, i₀) + δ(o₀, i) − δ(o₀, i₀) (about 28 + L_w forwards per window instead of 1 + 14 + 14 L_w).
- **Three-seed ensemble:** average the three seeds' native Top-1 trajectories (3 forwards).

### Table: realised gain U (three-system mean; mm; nominal band) and forward passes per window

| Method | U | Forwards per window (median) |
|---|---|---|
| S-PI, P3 prior | 8.43 [5.80, 11.06] | 435 |
| S-PI, P10 prior | 9.75 [6.16, 13.34] | 435 |
| D-PI, P3 / P10 | 4.85 / 5.53 | 15 |
| S-PI-L (rep / all) | 8.48 / 9.51 | 435 |
| S-PI-cheap (P10 / L-rep / L-all) | 8.97 / 8.38 / 9.36 | 59 |
| C-mean, P3 / P10 | −9.14 / 4.18 | 1 |
| C-med, P3 / P10 | 12.01 / 13.66 [7.29, 20.02] | 1 |
| C-shrink, P3 / P10 | 1.77 / 8.89 | 1 |
| C-learn (all / rep) | 9.10 / 6.50 | 1 |
| Three-seed ensemble | 9.01 [7.62, 10.39] | 3 |

Per seed, S-PI P10: 10.9 / 13.1 / 5.2. S-PI's chosen swap equals the hindsight-best swap in 23–39% of acted windows (P3). Predicted gain on acted windows ≈ 42 mm on average vs realised ≈ 10 mm. By speed stratum (S-PI P10, three-seed mean, stratum-internal U): < 0.5 m/s 1.7 (966 windows), 0.5–5 m/s 8.2 (698), ≥ 5 m/s 20.4 (1,251). Deletion component 4.4, fill component 5.4. The top 5% of windows carry 50% of the positive contributions.

### Paired differences (computed day by day, three-system mean; nominal band)

| Difference | Value |
|---|---|
| S-PI (P10) − best correction (C-med P10) | −3.91 [−8.64, 0.83] |
| S-PI-L (rep) − C-learn (rep) | 1.98 [−0.38, 4.35] |
| S-PI-L (all) − C-learn (all) | 0.40 [−3.12, 3.93] |
| S-PI-L (rep) − S-PI (P10) | −1.27 [−3.95, 1.42] |
| S-PI-cheap (P10) − S-PI (P10) | −0.78 [−2.32, 0.75] |
| S-PI (P10) − three-seed ensemble | 0.74 [−3.33, 4.81] |

The best correction was picked as the maximum over eight correction variants on the same development data.

## 4. What we ask

Answer only from this packet; do not use tools. Give your own judgement, commit to rankings, and say where you are uncertain. Do not balance every point evenly.

1. **What do these results establish, and what do they not?** One short paragraph each, including the most tempting overclaim.
2. **Interpretation.** What, in your view, is the decision-time gain of S-PI actually made of? How do you read the comparison between the selection methods and the direct corrections? Rank the explanations you consider live, with probabilities.
3. **Anything that looks wrong or suspicious** in these numbers (including the size and speed dependence of the prior's along-track error), and how to check it.
4. **The most informative next experiments**, at most five, ranked by information per unit cost, with the outcome that would change your view in each case. Resources: stored per-action outputs on the development set for three seeds; CPU; two shared GPUs; an unopened held-out confirmation set; a second dataset (WOMD) with the same architecture being trained; a second architecture not yet trained.
5. **The paper.** Given everything here, what is the strongest contribution a main-track ICML or NeurIPS paper could make, and what single result would most change its strength?

Keep the answer under about 2,500 words.
