# Research packet: a hindsight agent-selection opportunity that a pre-registered decision-time policy family did not realise

This packet is self-contained. It describes a study, its pre-registered design and its results so far. It deliberately contains no interpretation by the authors and no description of the authors' planned follow-up work. Numbers are in millimetres (mm) unless stated.

## 1. Setting

- **Predictor.** AutoBot (UniTraj implementation), trained from scratch on the full nuPlan v1.1 training split (705,832 samples; 2 s history at 10 Hz, 6 s future). It outputs 6 modes with probabilities. Three registered training seeds (20261006, 20261007, 20261008), identical code, data and configuration; 100 epochs; the last epoch is used, never selected by any evaluation metric. Each model passed a pre-registered usability gate (e.g. seed 20261006: Top-1 ADE 360.6 mm better than constant-velocity extrapolation, minADE@6 366.2 mm better than a separately trained K = 6 model, both with upper band ends well below 0).
- **Input budget.** Besides the predicted target, the predictor sees at most K = 14 surrounding agents, filled by its native rule: the 14 nearest to the target at the anchor frame. Agents beyond the 14 nearest that pass the native eligibility filter are "excluded candidates"; their number in window w is L_w.
- **Evaluation target.** The logged ego vehicle only. Loss: ego Top-1 ADE over +0.1 to +3.0 s (30 steps). Secondary metrics: probability-weighted ADE over the 6 modes; minADE@6.
- **Evaluation windows.** Development set: 2,915 windows from 146 recordings of 40 vehicle-days (anchors on a fixed 15 s grid, at most 20 per recording, no random sampling). 460 windows have L_w = 0; among the rest L_w has median 31, maximum 292. A separate confirmation set (243 vehicle-days, one recording each) and a sealed set (20 vehicle-days) have never been opened.
- **Splits.** Train / development / confirmation are disjoint at the vehicle-day level (vehicle token + date). They are not disjoint by vehicle token or by date: all 14 vehicle tokens of the development set also occur in training; 13 of its 34 dates occur in training. Of the 27 confirmation tokens, 26 occur in training.
- **Aggregation.** Window → recording → vehicle-day, each level equally weighted; all windows included, windows with no legal action count as 0 gain. Bands are nominal 98.75% city-stratified day-level studentized bootstrap bands (10,000 draws), described as descriptive only; they do not account for crossed vehicle/date dependence or for refitting.

## 2. Actions and hindsight quantities

- **Deletion D(o):** remove occupied context slot o (1–14), keep the others in native order, compact, pad at the tail.
- **Swap (o, i):** remove o as above, place excluded candidate i in the last occupied slot. A window has 14 × L_w legal swaps.
- **Gain** of an action = J(S0) − J(action), where J is ego Top-1 ADE and S0 is the native input. Every legal action of every development window was run through each frozen predictor (1,688,922 actions per seed); full outputs (trajectories and probabilities) are stored.
- **H_w** = max(0, best swap gain). **H̄** = its aggregate. **W** = worst swap loss. **Hdel** = best deletion gain (only in windows with L_w ≥ 1).

### Table 1. Hindsight layer (development, Top-1 ADE, mm)

| Quantity | Seed 20261006 | Seed 20261007 | Seed 20261008 |
|---|---|---|---|
| Native error J(S0) | 314.5 | 325.0 | 316.1 |
| H̄ (best single swap) | 57.4 | 64.0 [54.1, 73.8] | 70.3 [61.1, 79.6] |
| H̄ restricted to swaps keeping the native Top-1 mode | — | 54.6 | 56.6 |
| H̄ under probability-weighted ADE | — | 49.8 | 54.0 |
| H̄ under minADE@6 (native minADE@6 ≈ 124–125) | — | 26.5 | 25.9 |
| Best deletion | 27.7 | 32.3 | 33.3 |
| W (worst single swap, error increase) | 78.7 | 86.3 | 95.5 |
| Uniformly random swap (exact expectation) | −1.3 | −1.4 | −1.2 |
| Boundary swap (farthest context agent ↔ nearest excluded one) | 0.2 | −0.9 | −0.9 |
| Windows with H_w > 0 (of all 2,915) | 84% | 84% | 84% |

Other facts: the hindsight-best action changes the Top-1 mode in 5.6% / 7.4% of improving windows (seeds 2 / 3), carrying 20% / 28% of the headroom. Headroom grows with L_w and is small when the ego is nearly stationary (13–15 mm below 0.5 m/s vs 95–108 mm above).

### Table 2. Cross-seed agreement (three seed pairs)

| Quantity | (1,2) | (1,3) | (2,3) |
|---|---|---|---|
| Spearman of H_w between seeds (2,455 windows with L_w ≥ 1) | 0.85 | 0.83 | 0.82 |
| Mean within-window Spearman of all swap gains between seeds | 0.28 | 0.20 | 0.18 |
| Windows where both seeds have the same best swap | 214 | 164 | 193 |
| Best swap of seed a applied to seed b, as share of b's H̄ (both directions) | 0.57 / 0.58 | 0.50 / 0.53 | 0.52 / 0.52 |
| Same for best deletion | 0.54 / 0.55 | 0.50 / 0.49 | 0.52 / 0.47 |
| Mean |J_w(S0) seed a − J_w(S0) seed b| (day-equal) | 72.8 | 82.1 | 95.2 |

Within-window rank agreement of removed-object effects across seeds is 0.27 / 0.17 / 0.14 and of added-object effects 0.18 / 0.17 / 0.14 (means over windows).

### Table 3. Within-window additivity

Within each window with L_w ≥ 2, the 14 × L_w swap gains are fitted by a two-way additive model gain(o, i) ≈ μ + α_o + β_i.

| Quantity (mean over windows) | Seed 1 | Seed 2 | Seed 3 |
|---|---|---|---|
| R² of the full-table additive fit | 0.964 | 0.962 | 0.956 |
| Share of variance in the interaction residual | 0.036 | 0.038 | 0.044 |
| Spearman between α_o and the deletion gain of o | 0.966 | 0.967 | 0.959 |

For seeds 2 and 3: the argmax of the additive fit is the exact best swap in 55% / 49% of windows and recovers 91% / 89% of H_w on average. Under no structure the expected R² is about 0.10 at L = 26.

## 3. Pre-registered policy stage (frozen before any policy saw real labels)

- **Features (history only).** For each object: 16 history summaries (position, velocity, distance to ego, type, heading, valid-frame share…); a 6-dim current-state vector; an 18-dim context summary; 5 rank features (slot, candidate rank, N_w, L_w). No map, no predictor output, no future. One shared feature table for the three predictor seeds.
- **Policies.** S0 (do nothing); R_swap (uniform random swap, exact expectation); H_cv (closest-approach heuristic: drop the in-context object with the largest minimum constant-velocity distance to the ego over 3 s, add the excluded candidate with the smallest; act if the score difference exceeds a threshold); G_direct (MLP regressor on 111-dim action features predicting the swap gain; acts on the top-scoring action if its score exceeds a threshold); P_del (same learner predicting deletion gains from 43 features). Exploratory: G_rank (same as G_direct, pairwise ranking + BCE loss).
- **Training and selection.** Two-layer MLP (64, 32, SiLU), MSE on gain/100, AdamW, budgets {1,000; 3,000; 10,000} steps, rows weighted to match the day-equal target. Threshold grid of 12 points (abstain everywhere, target action rates 1%–100%, natural threshold 0). Nested by vehicle-day: 5 outer folds × 4 inner folds; budget and threshold chosen inside training folds; each development window gets one out-of-fold action. Labels are those of the same predictor seed ("system").
- **Primary quantities.** U = aggregated realised gain of the chosen actions (all windows, zero for abstention). θ1 = U of P_del; θ2 = P_del's gain over a uniformly random deletion in the windows where it acts; θ3 = G_direct's gain over a random fill for the same removed object; θ4 = G_direct's fill increment over plain deletion of that object.
- **Practical margin Δ** = 1% of the mean native error over the three seeds = 3.185 mm, fixed and externally time-stamped before labels were unlocked.
- **Positive control:** at least one of {S0, R_swap, H_cv, G_direct, P_del} must have three-system mean U > Δ. The pre-registration stated: if no policy passes the positive control, the paper's target is downgraded to a workshop / preprint, and re-framing does not rescue it.
- **Label-variant diagnostics** (development only, G_direct only): V-add trains G_direct on each window's additive-fit labels instead of raw labels; V-loso trains seed s's selector on the mean of the other two seeds' labels.

## 4. Results of the policy stage (one run each, all checks passed)

### Table 4. U and related quantities (three-system mean; mm)

| Policy | U [98.75% band] | Per system | Action rate | Share of acted actions with gain < 0 / < −Δ / > Δ |
|---|---|---|---|---|
| H_cv (tuned) | 0.53 [−1.64, 2.70] | −0.02 / 1.62 / −0.01 | 67% | 49% / — / 27% |
| H_cv (threshold 0, untuned) | 0.27 [−2.00, 2.55] | | 60% | 49% / — / 30% |
| G_rank (exploratory) | 0.39 [−0.70, 1.48] | 0.05 / 0.97 / 0.15 | 48% | 39% / — / 22% |
| S0 | 0 | | 0% | |
| P_del | −1.01 [−2.19, 0.18] | −2.32 / −0.60 / −0.10 | 7.7% | 52% / — / 32% |
| R_swap | −1.33 [−2.05, −0.61] | | all windows with L_w ≥ 1 | |
| G_direct | −1.58 [−4.06, 0.91] | −1.97 / −1.18 / −1.58 | 10.8% | 48% / 35% / 32% |
| Forced diagnostic (G_direct's top action in every window) | −2.07 [−5.82, 1.68] | | 84% | 49% / — / 29% |

- Positive control: maximum 0.53 (H_cv) < Δ → **fail**.
- θ1 −1.01 [−2.19, 0.18]; θ2 −0.67 [−1.84, 0.50]; θ3 −0.17 [−0.90, 0.56]; θ4 −0.17 [−1.03, 0.69].
- Replacement-oracle mean H̄ (three systems) 63.9; best realised share 0.8% (H_cv); G_direct −2.5%.
- G_direct on acted windows: mean predicted gain +88.4, mean realised gain −45.7. Quantiles of realised gain on acted windows: 1% −590, 5% −230, 10% −110, 50% +0.04, 90% +57. Top 1% of windows carry 81% of its positive contributions. Selected (T*, τ*) evaluated on the selection folds without nesting: U = +0.83.
- G_direct's raw scores against realised gains over all legal actions of a window (outer-fold models): mean within-window Spearman 0.010 / 0.025 / 0.007; its top-scored action is the exact best swap in 1.1% / 1.8% / 1.6% of windows.
- Selector transfer (selector trained on system s, evaluated on predictor s′): all nine G_direct cells between −1.97 and −0.34; all nine P_del cells negative; H_cv cells between −0.02 and 1.62.
- Day-level Spearman between H_d and G_direct's U_d: −0.08.
- Label-variant diagnostics: V-add U −1.36 [−3.02, 0.31], paired difference vs G_direct +0.22 [−1.48, 1.92]; V-loso U −2.37 [−5.49, 0.75], paired difference −0.79 [−3.22, 1.64].

## 5. Other resources and status

- **Second architecture:** Wayformer (K = 31) on the same data is planned but not trained.
- **Second dataset:** AutoBot is being trained on WOMD (three seeds, ~2.5 days each; evaluation on 20 held-out validation shards). A zero-shot probe with nuPlan-trained AutoBot on 5,949 WOMD windows gave H̄ of 14–15% of native error and additive-fit R² 0.96 (exploratory).
- **Compute:** two shared lab hosts with RTX 5090 (32 GB) cards, typically co-used; one AutoBot training run takes about 2.5 days. Per-action predictor outputs for all three seeds on the development set are stored.
- **Unopened data:** confirmation (243 vehicle-days) and sealed (20 vehicle-days).
- **Target:** a main-track paper at ICML or NeurIPS. The authors have decided to keep this target despite the pre-registered downgrade rule and will disclose that decision as a deviation.

## 6. What we ask

Answer only from this packet. Do not use tools or read other files. Give your own judgement; do not hedge every statement or survey all possibilities evenly — commit to rankings and say where you are uncertain.

1. **What do these results establish, and what do they not?** One short paragraph each. State the strongest claim the evidence supports and the most tempting overclaim.
2. **Why is the hindsight opportunity not realised?** List the candidate explanations you consider live, rank them, and give each a probability (summing to about 1). For each, cite the rows above that support or weaken it.
3. **Experiments that discriminate between those explanations.** At most five, ranked by how much they would change your probabilities per unit of cost. For each: what exactly to run, which explanation each possible outcome would favour, rough cost given the resources in §5, and whether it needs new training or new data.
4. **Generality.** What minimum set of additional evidence (models, datasets, targets, budgets K) would make a reviewer at a top ML venue accept that the finding is not specific to this predictor and dataset? Rank by necessity.
5. **The paper.** What is the strongest defensible contribution for an ICML / NeurIPS main-track paper given these results? What would a strong reviewer attack first, and what single result would most strengthen the paper? Be concrete.
6. **Anything that looks wrong.** Any number above that suggests an implementation or analysis problem rather than a scientific finding, and how to check it.

Keep the answer under about 2,500 words. Do not propose re-running the registered policies with new hyperparameters until one passes.
