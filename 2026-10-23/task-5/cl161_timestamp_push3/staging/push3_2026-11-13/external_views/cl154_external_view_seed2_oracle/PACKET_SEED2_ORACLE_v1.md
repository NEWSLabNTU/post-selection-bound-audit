# Packet: first development-set results of an input-selection audit (one seed, oracle layer only)

You are asked for an independent reading of a set of results. Everything you need is in this packet. The authors have deliberately left out their own interpretation. Please answer the questions in section 7 directly, and say plainly where you think the results are weak, uninformative or easy to misread.

## 1. Setting

- A trajectory predictor (AutoBot, trained by us on nuPlan) forecasts the ego vehicle's next 3 s. Its input holds the ego plus K = 14 slots for surrounding objects, filled by the native rule: the 14 objects nearest to the ego at the current frame. Objects beyond the 14th are truncated.
- The study asks what a different choice of the 14 objects would do to the frozen predictor's error, and later how much of any hindsight gain a decision-time policy (using only history) can recover.
- Actions enumerated per window, each one forward pass of the frozen predictor:
  - **Swap (o, i):** remove in-set object o, compact the rest, write a truncated-out object i into the last slot. All 14 × L_w swaps are enumerated, where L_w is the number of legal truncated-out candidates in window w.
  - **Deletion (o):** remove o, compact, leave the tail slot empty.
- Loss J = Top-1 ADE of the ego over +0.1 to +3.0 s, in mm ("Top-1" = the mode with the highest predicted probability). Gain of an action a: D_w(a) = J_w(S0) − J_w(a), where S0 is the native input. Positive D means the action lowered the error. All gains are computed against the realised future (hindsight).
- Aggregation everywhere: windows → recording → vehicle-day, vehicle-days equally weighted. Windows with no legal swap (L_w = 0) contribute 0 to swap quantities.
- Data: development split, 2,915 windows, 146 recordings, 40 vehicle-days. One training seed of the predictor so far (two more are training). A separate confirmation split is sealed and untouched. No selection policy has been fitted or evaluated yet.

## 2. Definitions of the reported quantities

- **Oracle headroom** H_w = max(0, max over all swaps of D_w). H̄ is its day-equal mean.
- **Worst loss** W_w = max(0, max over all swaps of [J_w(a) − J_w(S0)]) = the largest increase in error any single swap produces. W̄ is its day-equal mean.
- **Random swap:** the exact mean of D_w over all swaps in the window (uniform over legal swaps), then day-equal mean. Also the within-window standard deviation of D_w over swaps.
- **Boundary swap:** the single swap that replaces the farthest in-set object with the nearest truncated-out object (by distance to the ego at the current frame). The two objects are adjacent in the native distance ranking. Reported for windows where this is defined (2,349).
- **Deletion references:** H̄^del = day-equal mean of max(0, best deletion gain), counted only in windows that have truncated-out candidates; H̄^del,all = the same over all windows; H̄^comb = best over swaps and deletions together.
- **Mode switching:** whether the best swap changes which mode is Top-1 relative to S0. H̄^same = headroom restricted to swaps that keep the Top-1 mode.
- **Secondary metrics:** probability-weighted ADE (sum over the 6 modes of probability × ADE) and minADE over the 6 modes; headroom and worst loss recomputed under each.
- "Band" below = a nominal city-stratified vehicle-day bootstrap band at the 98.75% level. It is descriptive: vehicle-days share vehicles and dates, and the authors do not claim calibrated coverage.

## 3. Numerical context

- The same input run twice gives bitwise identical output. Changing batch composition changes outputs by at most 0.28 mm; permuting the non-target slots by at most 0.02 mm. Filling an empty slot with arbitrary values leaves the output bitwise unchanged.
- The predictor passed a pre-registered minimum-usability check on a 795-window subset: Top-1 ADE 309.2 mm versus 660.4 mm for a constant-velocity baseline; minADE over 6 modes 121.0 mm versus 485.2 mm for a simple 6-mode kinematic baseline.
- A practical margin Δ was pre-registered as 1% of the S0 Top-1 ADE (about 3.2 mm at the value below; the exact value will be fixed when all three seeds are available).

## 4. Results (seed 2 of 3; all values in mm unless noted)

**Baseline and counts**

| Quantity | Value |
|---|---|
| S0 Top-1 ADE, day-equal | 324.95 |
| S0 minADE over 6 modes, day-equal | 123.84 |
| Windows with at least one legal swap (L_w ≥ 1) | 2,455 of 2,915 |
| Windows with H_w > 0 | 2,454 |
| L_w among windows with L_w ≥ 1: tertile cut points | 26 and 52 (median over all windows 31, maximum 292) |
| Total actions scored | 1,688,922 |
| S0 Top-1 ADE: SD across vehicle-day means / SD across windows | 67.4 / 430.6 |

**Headroom, worst loss and references**

| Quantity | Value | Band |
|---|---|---|
| Oracle headroom H̄ | 63.99 | [54.14, 73.85] |
| Worst loss W̄ | 86.32 | [74.23, 98.41] |
| Random swap, mean D | −1.45 | [−2.43, −0.47] |
| Within-window SD of D over swaps, day-equal mean | 28.57 | — |
| Boundary swap, mean D | −0.89 | [−3.74, 1.95] |
| Boundary swap, mean \|D\| | 12.31 | [9.15, 15.47] |
| Boundary swap \|D\| across windows: min / Q1 / median / Q3 / max | 0.0001 / 0.18 / 1.44 / 7.79 / 945.1 | — |
| H̄^del (deletion, windows with candidates) | 32.27 | [27.49, 37.05] |
| H̄^del,all (deletion, all windows) | 36.88 | [32.13, 41.62] |
| H̄^comb (swaps and deletions) | 64.02 | [54.18, 73.86] |

Boundary swap by distance gap between the two objects:

| Gap | Windows | Mean D | Mean \|D\| |
|---|---|---|---|
| ≤ 1 m | 1,327 | −1.08 | 13.63 |
| 1–5 m | 871 | −1.14 | 10.78 |
| > 5 m | 151 | −1.70 | 9.78 |

**Mode switching**

| Quantity | Value |
|---|---|
| Windows (of the 2,454 with H_w > 0) whose best swap changes the Top-1 mode | 137 (5.6%) |
| Share of H̄ coming from those windows | 0.201 |
| H̄^same (best swap that keeps the Top-1 mode) | 54.59, band [46.56, 62.62] |
| In those 137 windows, S0's gap between the highest and second-highest mode probability: min / Q1 / median / Q3 / max | 0.00004 / 0.0025 / 0.0060 / 0.0164 / 0.136 |
| Windows where the maximal swap gain is tied between actions | 0 |

**Secondary metrics**

| Quantity | Probability-weighted ADE | minADE over 6 modes |
|---|---|---|
| H̄ | 49.76 [43.22, 56.29] | 26.53 [22.68, 30.38] |
| W̄ | 82.47 [72.90, 92.05] | 36.93 [31.19, 42.66] |
| H̄^del | 25.01 [21.89, 28.12] | 15.03 [12.60, 17.46] |
| H̄^del,all | 28.04 [25.08, 31.01] | 17.02 [14.52, 19.52] |
| H̄^comb | 49.81 [43.28, 56.34] | 26.56 [22.72, 30.40] |

**Strata (point values; Top-1 ADE)**

| Stratum | Windows | Vehicle-days | S0 loss | H̄ | W̄ |
|---|---|---|---|---|---|
| L_w = 0 | 460 | 25 | 399.16 | 0 | 0 |
| L_w 1–26 | 837 | 40 | 334.34 | 47.37 | 76.40 |
| L_w 27–52 | 818 | 39 | 327.50 | 73.64 | 98.58 |
| L_w ≥ 53 | 800 | 35 | 311.08 | 85.70 | 131.22 |
| Ego speed at the current frame < 0.5 m/s | 966 | 40 | 95.50 | 13.01 | 18.99 |
| 0.5–5 m/s | 698 | 40 | 473.22 | 95.22 | 156.29 |
| ≥ 5 m/s | 1,251 | 40 | 453.30 | 99.62 | 119.02 |
| Ego moves < 2 m over the 8 s window (uses the future; descriptive only) | 783 | 40 | 14.26 | 4.55 | 5.62 |
| The remaining windows | 2,132 | 40 | 457.52 | 93.27 | 126.95 |

## 5. What exists but has not been analysed

- A per-action table for this seed: for each of the 1,688,922 actions, the loss under the three metrics, the Top-1 mode, the gain, and for swaps the split into "gain of deleting o" plus "increment from filling with i". Any function of this table can be computed without new model runs.
- For each window, history-only features of every in-set and truncated-out object (positions over the past 2 s, distance, validity).
- Two more training seeds of the same architecture will be available within days; the same enumeration can be run on each.

## 6. Constraints the authors are under

- The definitions above were registered before any outcome was seen and cannot be changed in response to results. Additional analyses are possible but must be labelled as specified after seeing these numbers.
- The next planned stage is to fit decision-time policies on this development split (a uniform random swap, a constant-velocity closest-approach heuristic, a learned predictor of swap gain, and a deletion policy) and report how much each recovers, then run a single sealed confirmation.

## 7. Questions

1. What do these results show, and what do they not show? Please give your own reading before considering any particular hypothesis.
2. What is the most plausible account of where the headroom comes from, and what alternative accounts fit the same numbers? Which of the reported quantities discriminate between them, and which do not?
3. Which further analyses of the existing per-action table would be most informative, and what would each possible outcome tell the authors? Please separate analyses that could change the conclusion from those that would only add detail.
4. Given these numbers, what would you expect from the planned policy stage, and does anything here suggest changing how that stage is designed or what it should report? What would make a policy result convincing in either direction?
5. If the eventual finding is that policies recover little, what would the paper be able to claim, and what would it not? If they recover a lot, same question.
6. Is anything in the design, the definitions or the tables misleading, or likely to be attacked by a careful reviewer?
7. Anything else you think the authors are missing.
