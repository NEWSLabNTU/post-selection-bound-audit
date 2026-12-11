# Design advice for the NDPNet and M2I DenseTNT object-list lines on WOMD

## Recommendation in brief

- **Clock:** build both lines on the existing clock: anchor raw frame 20, history 0–20, labels 21–80, scoring 21–50.
- **Training unit:** single-center units from the 486,484 reference pairs, supervising the center only.
- **Roster:** the 31 nearest objects, built by the same constructor in training and evaluation. The budget needs an owner ruling, because the existing 31 ruling named MTR only.
- **Native definitions:** keep each model's map, scores and losses, with a few declared patches listed below.
- **Checkpoint:** the final checkpoint at a pre-registered budget, for each of the three seeds.

The strongest competing design is the native clock (anchor 10, 11 history frames, 80 future frames) with native target policy. It keeps the released loss and score code intact but gives up scene-level pairing with the existing lines.

## Code findings that drive the design

1. **NDPNet classification indices are hard-coded to the native clock.** `cls_mask` uses absolute frames `[40, 60, 90]` and the pedestrian/cyclist rule uses `inds_last >= 40`. If labels stop at frame 80, frame 90 is never valid, the classification head gets no supervision, and nothing fails visibly. Regression still trains, so Top-1 would become arbitrary while minADE looks normal.
2. **`is_match` checkpoints scale with horizon.** They are 3/8, 5/8 and 1 of `num_steps`. At 60 steps they fall at +2.2, +3.7 and +6.0 s, against thresholds tuned for 3, 5 and 8 s. They would also no longer coincide with the frames `cls_mask` validates.
3. **NDPNet's heading term has an exposure-dependent weight.** It sums over supervised vehicles but divides by `vehicle_mask.sum()`. If that mask covers all vehicle nodes, as the excerpt suggests, the effective weight depends on the supervised share of the graph, and so on roster size and target policy. The term also targets the x-scale channel, as the appendix notes, and it acts on the first `loss_steps` of vehicle predictions. If `loss_steps` is the 30-step near branch, that is exactly the scored window for the ego.
4. **NDPNet's native target policy is not the reference membership.** It supervises `target_mask | interact_mask | AV | ped_cyc_mask`.
5. **DenseTNT supervises invalid frames toward the origin.** Labels are multiplied by validity, so invalid frames become (0,0) in the agent frame. The smooth-L1 terms, including the extra ones at indices 29 and 49, have no validity mask. Training asserts validity only at `final_idx`. The goal label and the score NLL are defined at that final frame.
6. **DenseTNT's attention mask restricts rows only.** `attention_mask[i][:length][:length]` slices rows twice and never restricts columns. Real polylines attend to padded keys, and the amount of padding depends on the longest batchmate.
7. **The reference filter writes through to its input.** `future_mask[-1]=0` is a view assignment, so it zeroes last-frame validity in `trajs`. Whether downstream labels read that array is not shown. If they do, the existing lines never supervised their final frame. The filter also uses full-track `valid_ratio` and `moving_distance`.

## 1. What each study estimates

**Estimand.** Take a model m, seed s, evaluation scene i with the SDC as subject at anchor t₀, a base roster R (the K nearest eligible objects), and an action a (delete, swap, reorder). The estimand is Δᵢ(a) = ADE₃₀(f(xᵢ, a(R))) − ADE₃₀(f(xᵢ, R)). It is paired within scene and checkpoint.

Three aggregates follow:
- **Sensitivity:** the distribution of Δ, plus the label-free displacement between the two output trajectories.
- **Hindsight headroom:** the mean of ADE(base) − minₐ ADE(a). This uses the future label and grows with the size of the action set, so compare it only against a noise control with the same number of candidate actions.
- **Decision-time value:** the same quantity with a chosen by a rule that sees only frames ≤ t₀, fitted on disjoint scenes.

This is a property of a trained function. Removing an object from the input list does not remove it from the world.

**What must match within a line:** scene, anchor, subject, decision-time observations, action definition, checkpoint and scoring frames.

**What must match across lines:** scene IDs, raw anchor, roster rule, object IDs and scored frames.

**Training exposure:** it must use the same roster constructor as the evaluation base condition. Otherwise every evaluated list is out of distribution and the effect mixes intervention with shift. Interventions should not be used as training augmentation, because that changes what is being estimated.

**What need not match:** native representation, loss and score conventions.

**Claims the design supports:**
- **Implementation:** supported. The claim is about the released code with the stated switches and declared patches, under roster-K exposure, on these 100 shards.
- **Data path:** partly supported. Encoding and vectorization are independent of UniTraj. Membership, eligibility and roster logic are shared by design, so an artifact there would replicate.
- **Architecture family:** not supported. There is one modified implementation per family on one dataset.

**What remains unidentified:**
- The cause of any cross-line difference, since architecture, parser, recipe and patches change together. Agreement across lines is informative; disagreement cannot be diagnosed.
- Effects under native unbounded context.
- Transfer from non-SDC training targets to the SDC subject. SDC-centered rosters are sensor-centric, and the membership excludes vehicles moving under 2 m.
- The split of seed variance between initialization and order. Three seeds give only a crude spread, so report each seed.

## 2. Anchor, history, horizon

**Preferred raw coordinates for both models:**

| Item | Raw frames |
|---|---|
| Anchor | 20 |
| History | 0–20 (21 frames) |
| Labels | 21–80 (60 frames) |
| Scored | 21–50 |

**Why the same clock.** The new lines exist to test whether the earlier observations survive a change of implementation. That needs the same decision time, roster and scored frames per scene. Native 11/80 cannot be anchored at 20, because only 70 future frames exist. The native clock therefore means anchor 10, different rosters and scored frames 11–40.

**Why 60 label frames.** This matches the label exposure of the existing lines. Top-1 then means the same thing everywhere: the first 3 s of the trajectory the model ranks first over 6 s. Training on 30 frames would make Top-1 a 3-s judgment instead. For DenseTNT it would move the goal to +3 s and switch off the `> 30` short-term term.

**NDPNet patches (declared):**
- Set the history length to 21.
- Remap the classification frames to absolute `[50, 70, 80]` (+3, +5, +6 s).
- Remap the pedestrian/cyclist rule to `>= 50`.
- Set `is_match` indices explicitly to `[29, 49, 59]`.

The +6 s miss threshold has no official value. Keeping the 8-s box is looser, and interpolating (about 4.4 × 2.2 m) is my suggestion. Either choice changes which modes are ignored, and so changes π and Top-1. Fix it before training. Masked regression already handles partial tracks. Log the share of targets that receive classification supervision.

**DenseTNT patches (declared):**
- Set history to 21 frames and future to 60, with `final_idx` at raw frame 80.
- Mask all regression terms by `labels_is_valid`. The native zero-label behavior is wrong supervision, not a design choice.
- Require anchor and frame-80 validity for training targets.

The last requirement selects training targets on future validity and may shrink the "same records" set. The loss is unmeasured. This selection applies to training targets only. Evaluation scenes and roster eligibility must use only frames ≤ 20 and the SDC's own validity.

**Scores and Top-1.** Retain both native score definitions and use only each model's own rank. NDPNet's Top-1 is the argmax of π. π is trained by winner-take-all with matched-mode ignoring, on fully checkpoint-valid tracks only. DenseTNT's Top-1 is the trajectory completed toward the highest-density goal. Under greedy suppression that should be the density argmax, independent of the other five; please verify. Its log-scores come from the larger distribution and are not comparable to π.

Top-1 changes can come from rank flips, not trajectory movement. I would report output displacement and minADE₆ alongside to separate the two.

**What would reverse this:** either of two findings would move me to the native clock.
- A native-clock control on the same membership trains to materially better 3-s accuracy than the adapted model. That would suggest the adaptation is degraded.
- The owner wants claims about the released implementations as such.

In that case, compare distributions only, not paired scenes.

## 3. Roster, budget, interventions

**Unit and targets.** A roster is defined relative to a center, so NDPNet cannot keep its scene-with-many-targets unit under the brief. I recommend one graph per (scenario, center) pair, supervising the center only. This means disabling the AV and pedestrian/cyclist auto-supervision. Otherwise nodes are trained under context truncated around someone else. Use the 486,484 reference pairs and do not import the 507 MTR-only rows.

**Eligibility and ranking.** Keep the legacy rule: visible at least once in frames 0–20, with anchor-invalid tracks sorted last. Make the key explicit: (anchor-valid, distance, object ID). The explicit key matters because all anchor-invalid tracks tie at the large distance. With the native argsort, roster membership at the boundary is arbitrary whenever the anchor-valid count is below K and the eligible count is above it. With the explicit key, the K=14 roster is a prefix of the K=31 roster.

**Consequences of the eligibility window:**
- It admits stale tracks.
- It sets the size of the outside-candidate pool.
- It can exceed what a native vectorizer encodes.

Log encoder-seen IDs per scene. Deleting an object that was selected but not encoded is a null action and should be reported separately. The two eligibility rules differ only in scenes with fewer than K anchor-valid objects.

**Budget.** I prefer K=31 for both lines. It truncates native context less and matches Wayformer and MTR. The competitor is K=14, which matches the primary AutoBot action set and has the widest swap availability.

**Reading the counts.** Of the 5,858 audited windows:

| Budget | Windows with at least one outside candidate |
|---|---|
| 14 | 4,972 (84.9%) |
| 31 | 3,247 (55.4%) |
| 63 | 1,084 (18.5%) |

- The complement, 15% / 45% / 81%, has no swap available.
- At K=63 the budget rarely binds and the design approaches native context.
- These counts come from that audit's population and visibility rule. Stricter native-path eligibility could only lower them. Rates in the 48,379 training scenes or the evaluation set are unmeasured.
- The counts do not say how many outside candidates exist per scene.
- Swap results describe denser scenes than deletion results. Report deletions on the swap-eligible subset as well.

**Deletion versus replacement:**
- **Deletion** keeps the survivors fixed and gives K−1 objects with no backfill. It isolates removal but changes the count.
- **Replacement** holds the count at K but combines removal, addition and their interaction. It is what a real nearest-K selector would do after removal.

Apply every action to raw inputs before vectorization. Assert that the center, the map polylines and DenseTNT's goal candidates are identical across arms. Recompute `av_index` for NDPNet. Keep the SDC at index 0 for DenseTNT.

**Comparable action and readout.** A comparable action is (scene, anchor, operation, object IDs), with the objects in both models' base rosters and encoded by both.
- Swaps are comparable only between lines with equal budgets.
- Deletions of rank-1–14 objects are comparable across all lines, with the caveat that the surrounding context differs.
- The readout is paired ΔADE of each model's own first-ranked trajectory over raw frames 21–50. Compare lines by sign and rank agreement and against each model's own noise floor, not by raw magnitude.

**Order arm.** Both models should be permutation-invariant by construction. For these lines the order arm is a unit test, checkable at random initialization. A non-zero result indicates a pipeline bug.

## 4. Recipe and checkpoint

**Shared rules:**
- The seeds 20261006–08 set the physical order and the initialization.
- Membership is a fixed set. Order is seed-specific. Batches are consecutive chunks of that order. Node order is the roster order.
- No run is replaced on the basis of its outcome.
- The budget is fixed in target presentations and is identical across seeds. I cannot size it from this evidence; it needs a qualified pilot.

**NDPNet:**
- Keep the native optimizer and schedule shape, six modes, no heading head, and both consistency terms at 0.5 and 0.1.
- The 32-epoch README budget assumed multi-target scenes. Under single-center units an epoch is roughly ten times more graphs (486,484 / 48,379), each with one target. Re-express the budget in presentations.
- Leave the denominators as released, but measure per-term loss and gradient share under native and roster exposure. If the consistency share shifts by an order of magnitude, the weights are preserved only nominally and the owner should rule.
- Describe the heading term as it is implemented, not as the paper describes it.
- Confirm that v1.1 Scenario protos supply every map and traffic-light field the graph builder reads, since the README used v1.3.

**DenseTNT:**
- No published recipe exists for the vector-only configuration. 30 epochs at batch 64 is borrowed from the raster-plus-vector setup and should be declared as ours.
- I would correct the attention mask to `[i, :length, :length]` in both training and evaluation, and label the line "mask-corrected". With the native mask, deletion becomes "replace with a pad" whenever a batchmate is longer, and paired arms pick up batch-dependent noise.
- The competitor is the native mask with batch-1 or fixed-pad evaluation. It is more faithful to the release, but only the longest scene in each training batch ever saw zero padding.
- The Scenario-to-M2I converter must preserve map geometry, traffic lights and center identity. Test it for tensor parity against the native Example path at the native clock, on scenes available in both formats, before shifting the anchor.

**Checkpoint.** Use the final checkpoint at the fixed budget. It gives every seed the same exposure and involves no selection on anything correlated with the readout. The competitor is the best-validation checkpoint. I would switch only if curves show late instability. Validation would then have to be disjoint from the evaluation scenes and use the base roster only.

**Decidable now:**
- Anchor 20 and the scored frames
- Single-center units and exclusion of the 507 rows
- The explicit tie key
- DenseTNT label masking
- Batch-independent evaluation
- The NDPNet index remap
- Rank-only use of scores
- The final-checkpoint rule

**Measurements that would change a decision:**
- Label coverage of the membership at frames 50 and 80. This decides the horizon and DenseTNT eligibility.
- Roster statistics on the real populations: share above K, boundary ties, and encoded versus selected IDs.
- DenseTNT pad sensitivity relative to intervention effect size.
- NDPNet loss-term shares.
- Throughput and curve stability.

**Droppable without changing the paper:**
- A native-clock control arm
- A consistency-term ablation
- A K=63 arm
- The order arm beyond the invariance test
- Benchmark-number reproduction, provided a plausibility check on trained accuracy remains

## Decision table

| Decision | Preferred | Strongest alternative | What would reverse it | Evidentiary limit |
|---|---|---|---|---|
| Clock | Anchor 20; history 0–20; labels 21–80; score 21–50 | Native: anchor 10, 11/80 | Adapted model clearly degraded vs native control; owner wants released-implementation claims | No training evidence for either model at 21/60 |
| Training unit | Single center, center-only supervision, 486,484 pairs | NDPNet native scene and target policy | Brief changed to native context | Exposure and denominators differ from release |
| Budget | K=31, both lines | K=14, common with AutoBot | Owner ruling; native-path counts show few swaps at 31 | 55.4% is an upper bound from a different population |
| Eligibility and ties | Legacy window; key (anchor-valid, distance, ID) | Anchor-valid only | Native vectorizers cannot encode stale tracks | Boundary-tie frequency unmeasured |
| DenseTNT labels | Masked regression; frame-80-valid targets | Last-valid `final_idx`; 30-frame horizon | Large membership loss at frame 80 | Coverage unmeasured |
| DenseTNT mask | Corrected, train and eval | Native mask, batch-1 or fixed-pad eval | Pad sensitivity far below effect size; fidelity prioritized | Code-level mechanism only, no effect size |
| NDPNet classification | Frames [50, 70, 80]; explicit match indices | Native clock, untouched | As for clock | +6 s threshold is a judgment call |
| NDPNet consistency terms | As released; measure effective share | Renormalize by supervised vehicles | Share shifts by about an order of magnitude | Accuracy effect unmeasured |
| Checkpoint | Final, fixed budget | Best validation | Late instability | No curves yet |
| Budget size | Presentations, set after pilot | Published epoch counts | — | No timing or throughput for either model |