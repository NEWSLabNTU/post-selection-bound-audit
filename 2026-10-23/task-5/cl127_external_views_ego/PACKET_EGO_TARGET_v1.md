# Request for an independent research opinion: choice of evaluation target

We would like your candid, independent view on one design choice in the study described below. There is no expected answer; criticism and alternatives are welcome. Where you rely on your own knowledge rather than on this document, say so.

## 1. The study (factual description of the current design)

- **Task and models.** Multi-agent trajectory prediction for autonomous driving on nuPlan. The predictors are public architectures from the UniTraj codebase, retrained on nuPlan and then frozen: AutoBot (14 non-target agent input slots) first, Wayformer (31 slots) later. Each model natively keeps the K agents nearest to the prediction target (by distance at the current frame) and drops the rest ("truncation").
- **Training targets.** Training uses every VEHICLE track that passes UniTraj's trajectory filter, not only the ego. Each target is its own sample: the scene is re-expressed in that target's coordinate frame, the model's native nearest-K agent selection is applied around that target, and the model predicts that one target's future.
- **Interventions on the input set, per evaluation window w.**
  - *Delete* a kept agent o: remove it, keep the remaining agents' order, pad at the tail.
  - *Swap* (o, i): delete o, then insert an agent i that was beyond the truncation into the last occupied slot.
  - Per window there are K·L_w swaps (L_w = number of eligible agents beyond truncation). A policy may perform at most one swap per window, or abstain.
- **Loss.** J = Top-1 ADE of the evaluation target over the first 3 s (the Top-1 trajectory is the highest-probability mode). Secondary metrics: Top-1 FDE and minADE@6. The gain of action a is D_w(a) = J_w(native input) − J_w(a). The oracle headroom H_w = max(0, max over all swaps of D_w(a)) is computed by exhaustive enumeration with the frozen model.
- **Policies.** Pre-registered selectors that see only information available at decision time (history, map, agent types; no future), with exactly one target-model forward pass per window at deployment. They are compared with no action and with a uniformly random swap. Each swap's gain is also split into a deletion component and a fill increment.
- **Evaluation target and windows (development and confirmation).**
  - Exactly one target per window: **the logged ego vehicle**, i.e. nuPlan's data-collection vehicle.
  - Anchors lie on a 15 s grid along each recording's timeline, at most 20 windows per recording. Each nominal anchor is mapped to the nearest ego observation timestamp.
  - Scoring uses +0.1 s to +3.0 s after the anchor. The ego velocity used as history input is recomputed causally with backward differences.
  - The candidate pool, the native top-K set and all interventions are defined around the ego.
- **Splits and inference.**
  - Selectors are fit on a development split: 40 vehicle-days, 146 recordings.
  - They are evaluated once on a sealed confirmation split: 243 vehicle-days, one recording each.
  - Inference uses vehicle-day-level bootstrap intervals.
  - The confirmation windows are already defined by the ego-anchor rule above. No oracle labels from the new models have been looked at yet.

## 2. Questions

Please answer each one. Brief is fine where you have little to say.

1. Is using the logged ego vehicle as the sole evaluation target appropriate for this study? What are the strongest arguments for and against it?
2. What objections should the authors expect from reviewers on this point, and how convincing would possible answers be?
3. What alternatives exist, for example other vehicles as targets, several targets per window, or a secondary analysis on non-ego targets? For each, what does it change in the design (window definition, target-selection rules, dependence structure, candidate pools, compute), and what new problems does it introduce?
4. Given that the confirmation split is already defined and sealed with ego windows, would you keep the design, add something, or switch? Why?
5. Anything else the authors should hear on this point.
