# Packet, round 16: design choices for a pre-specified replication on a second dataset

This packet is self-contained. Nothing in it states which option the authors lean towards; where options are listed, their order is arbitrary.

## 1. Setting

- Task: motion forecasting for the ego vehicle. A frozen predictor (AutoBot, 6 output modes, at most 14 surrounding objects in its input) outputs trajectories; the metric is Top-1 ADE over 3 s (30 frames at 10 Hz), in mm.
- An "action" replaces one of the surrounding objects in the input with a candidate object that was truncated away, and re-runs the predictor ("swap forward"). The hindsight headroom H of a window is the largest reduction in ADE over all legal swaps, known only with the future.
- Dataset 1 (nuPlan), development split: 2,915 windows from 40 vehicle-days, three training seeds. Everything in section 2 comes from this split and was designed after seeing earlier results on it.
- Dataset 2 (WOMD): the same architecture and training configuration, trained from scratch, three seeds. No ground truth of the WOMD evaluation windows has been read, and nothing has been scored. The authors will write every WOMD analysis down, with its reading, before the first read.

## 2. What was found on dataset 1 (three-seed mean; intervals are nominal 98.75% day-level bands)

Mean Top-1 ADE of the unmodified output: 318.5 mm. Reference size Δ = 1% of that = 3.19 mm.

1. **Speed-stratified bias.** Along the direction of travel the Top-1 output lags at standstill and leads at speed. Subtracting the per-stratum median error (10 strata by current speed v0), fitted on the other development folds, reduces ADE by 13.66 [7.29, 20.02]. This needs one forward pass.
2. **Where the table is fitted.** The training set contains only objects that pass a motion filter (path length over the whole clip, future included, at least 2 m); the development set has no such filter for the ego. Of the 2,915 development windows, 2,132 pass the filter and 783 do not; of 966 windows with v0 < 0.5 m/s, 781 do not pass. Gain in mm (contribution to the all-window mean) of the table fitted on training ego records, and of the table fitted on other development folds:

| cell | fitted on training records | fitted on development folds |
|---|---|---|
| v0 < 0.5, passes filter | 0.46 | 0.63 |
| v0 < 0.5, does not pass | -32.75 | -0.42 |
| 0.5 to 5 m/s, passes | 3.02 | 2.84 |
| 0.5 to 5 m/s, does not pass | -0.07 | -0.04 |
| at least 5 m/s (all pass) | 11.00 | 10.65 |
| all windows | -18.34 [-26.03, -10.66] | 13.66 |

   The motion filter cannot be evaluated at decision time (it uses the future). On training records the model's error ratio to development is 0.93 (no sign of memorisation). The bias at speed is present on training records at 94% of its development size.
3. **Selection with a direction prior.** After the development-fold correction, a ridge regression on 36 features available from one forward pass predicts the remaining residual r̂ (fitted on other folds). Using r̂ to pick the swap whose output shift best cancels it (with a threshold for not acting; about 435 forwards per window) gains a further 7.62 [4.74, 10.50] over the corrected output. Using the same r̂ as a gated additive correction gains 1.70 [-0.45, 3.86]. Ridge strength, scale and threshold are tuned on inner folds by each method's own gain.
4. **Placebo truth.** Replacing each window's true future by that of a different, matched window still yields 78% of H.
5. A further run, not yet delivered, compares the selection in item 3 with six one-forward corrections that use the same r̂ and with selection from another window's swap menu.

## 3. Fixed facts about dataset 2

- Training: 486,484 samples from 48,379 scenarios (a 10% subset), 100 epochs. The motion filter of dataset 1 is applied to training targets in the same way. The number of training records centred on the ego has not been counted.
- Evaluation: at most 5,858 windows, one per scenario, ego-centred, no motion filter (a validity check on the scored future frames is applied at the first read and may remove some). Units are scenarios with equal weight. Intervals are percentile intervals from 2,000 bootstrap draws over scenarios, shared across seeds; they are conditional on the three trained checkpoints.
- The frozen registration for dataset 2 covers hindsight quantities only. It states no general interval level and no decision rule. The authors are now adding, before any truth is read: a correction arm, a selection arm with its one-forward comparators, the placebo-truth ratio, and two noise controls (below).
- Planned primary endpoints, each read against Δ_W = 1% of the mean Top-1 ADE on dataset 2, with five pre-written states defined by whether the interval's lower end exceeds 0, whether the point estimate reaches Δ_W, and whether the upper end is below Δ_W:
  - W1: selection minus its baseline.
  - W2: selection minus one designated one-forward comparator.
  - W3: correction minus the unmodified output.
- Selection needs a residual regression, and that regression and its tuning use the truth of other evaluation folds (nested five-fold) whatever baseline is chosen.
- The first truth read has no deadline.

Noise controls (not yet run on either dataset):
- N1: instead of swapping, rigidly shift one surrounding object's history by a distance δ in a random direction, as many times as the window has legal swaps, and take the largest gain; report it as a fraction of H. Planned on dataset 1 with δ in {0.1, 0.3, 1.0, 3.0} m.
- N2: shift every surrounding object independently by ε, recompute all swaps, and report how much of the original best swap's gain survives. Planned on dataset 1 with ε in {0.01, 0.1} m.

## 4. Open choices

**A. Baseline of the selection endpoint W1 on dataset 2** (the residual that the regression predicts is defined relative to the same baseline):
- A1: the unmodified output.
- A2: the output after the stratified median correction fitted on the other evaluation folds.
- A3: the output after the stratified median correction fitted on training ego records of dataset 2.

**B. How the correction arm treats windows of a kind the training set does not contain** (ego at or near standstill throughout):
- B1: apply the training-fitted table to every window.
- B2: apply it only where v0 is at least a threshold written down in advance (0.5 m/s is the lower boundary of the three speed strata in the table of section 2).
- B3: set the rule from a label-free property of dataset 2's training records, written down in advance.

**C. Interval level for W1 to W3:**
- C1: 95% for each.
- C2: 98.33% for each.
- C3: 95% with a fixed testing order.
- C4: something else.

**D. Magnitudes for N1 and N2 on dataset 2:**
- D1: magnitudes rescaled by a statistic of dataset 2 that needs no evaluation truth.
- D2: the same absolute magnitudes as on dataset 1.
- D3: both sets.

## 5. Questions

1. Choice A: which option, and what would the other two each make the W1 result unable to show?
2. Choice B: which option? If B2 or B3, state the exact rule you would write down.
3. Choice C: which option, given what the intervals do and do not cover?
4. Choice D: which option? If D1, name the statistic.
5. Name the one element which, if left out of the pre-specification, would most weaken dataset 2 as an independent test of items 1 to 4 of section 2.
6. Give probabilities for dataset 2 (three-seed mean, point estimates):
   (a) the training-fitted correction, applied as in your answer to question 2, reduces ADE by at least Δ_W;
   (b) selection reduces ADE by at least Δ_W beyond the baseline you chose in question 1;
   (c) the placebo-truth ratio for swaps lies between 0.6 and 0.9.
