# Packet: post hoc analyses of the per-action table (one seed, oracle layer only)

You are asked for an independent reading of a set of results. Everything you need is in this packet. The authors have deliberately left out their own interpretation. Please answer the questions in section 8 directly, and say plainly where you think the results are weak, uninformative or easy to misread.

## 1. Setting

- A trajectory predictor (AutoBot, trained by us on nuPlan) forecasts the ego vehicle's next 3 s. Its input holds the ego plus K = 14 slots for surrounding objects, filled by the native rule: the 14 objects nearest to the ego at the current frame. Objects beyond the 14th are truncated.
- The study asks what a different choice of the 14 objects would do to the frozen predictor's error, and later how much of any hindsight gain a decision-time policy (using only history) can recover.
- Actions enumerated per window, each one forward pass of the frozen predictor:
  - **Swap (o, i):** remove in-set object o (slot 1–14, slot number = native distance rank), compact the rest, write a truncated-out object i into the last slot. All 14 × L_w swaps are enumerated, where L_w is the number of truncated-out candidates in window w (objects with at least one valid frame in the 2 s history).
  - **Deletion (o):** remove o, compact, leave the tail slot empty.
- Loss J = Top-1 ADE of the ego over +0.1 to +3.0 s, in mm ("Top-1" = the mode with the highest predicted probability). Gain of an action a: D_w(a) = J_w(S0) − J_w(a), where S0 is the native input. Positive D means the action lowered the error. All gains are computed against the realised future (hindsight).
- For a swap, D(o, i) = G_del(o) + G_fill(o, i), where G_del(o) is the gain of deleting o and G_fill is the further change from writing i into the emptied tail slot. This is an identity.
- Aggregation everywhere unless stated: windows → recording → vehicle-day, vehicle-days equally weighted ("day-equal").
- Data: development split, 2,915 windows, 146 recordings, 40 vehicle-days. One training seed of the predictor so far (two more are training). A separate confirmation split is sealed and untouched. No selection policy has been fitted or evaluated yet.
- Numerical context: the same input run twice gives bitwise identical output; changing batch composition changes outputs by at most 0.28 mm; filling an empty slot with arbitrary values leaves the output bitwise unchanged.

## 2. Results already reported before these analyses (registered definitions; mm)

H_w = max(0, max over all swaps of D_w); W_w = max(0, max over all swaps of [J_w(a) − J_w(S0)]). Bars denote day-equal means over all 2,915 windows, with windows that have no legal swap contributing 0.

| Quantity | Value |
|---|---|
| S0 Top-1 ADE, day-equal | 324.95 |
| Windows with at least one legal swap (L_w ≥ 1) | 2,455 of 2,915 (all of these have 14 occupied slots) |
| Oracle headroom H̄ | 63.99 |
| Worst loss W̄ | 86.32 |
| Random swap: mean of D over all swaps in the window, day-equal | −1.45 |
| Within-window SD of D over swaps, day-equal mean | 28.57 |
| Boundary swap (farthest in-set object replaced by nearest truncated-out object): mean D / mean \|D\| / median \|D\| | −0.89 / 12.31 / 1.44 |
| Best deletion, max(0, ·), windows with candidates | 32.27 |
| Windows whose best swap changes the Top-1 mode | 137 of 2,454; they carry 0.201 of H̄ |
| H̄ under probability-weighted ADE / under minADE over 6 modes | 49.76 / 26.53 |
| H̄ by L_w stratum (1–26 / 27–52 / ≥ 53) | 47.37 / 73.64 / 85.70 |
| W̄ by the same strata | 76.40 / 98.58 / 131.22 |
| H̄ and W̄ by ego speed at the current frame (< 0.5 / 0.5–5 / ≥ 5 m/s) | 13.01, 95.22, 99.62 and 18.99, 156.29, 119.02 |

A practical margin was pre-registered as 1% of the S0 Top-1 ADE. Its provisional value from this seed, m = 3.25 mm, is used below.

## 3. Status of the analyses below

- All six were specified after the section 2 numbers had been seen. They are exploratory and post hoc; none is a registered analysis.
- They are functions of the existing per-action table (1,688,922 actions); no new model runs.
- Checks: the script reproduces H̄, the secondary-metric headrooms and the per-window values of the earlier reports with zero difference; the identity mean G_del(o*) + mean G_fill(o*, i*) = H̄ holds to 7e-15 mm. A second party independently recomputed Table 5, the count of windows with H_w > m, and the tertile cut points and full-candidate values in Table 2b from a separate per-window file; all matched. Tables 1, 2a, 3, 4 and 6 have not been independently recomputed.
- "Support (i)" = only the 2,455 windows with L_w ≥ 1. "Support (ii)" = all 2,915 windows, the others contributing 0.

## 4. Tables

### Table 1. Distribution of swap gains within a window

For each window with L_w ≥ 1, over its 14 × L_w swaps: f_pos = share with D > m; f_neg = share with D < −m; f_mid = the rest; gap = largest D minus second-largest D; q10…q99 = within-window quantiles of D. For windows with H_w > m only: f_90 (f_50) = share of swaps with D ≥ 0.9·H_w (≥ 0.5·H_w); n_90, n_50 the corresponding counts; relative gap = gap ÷ H_w.

Day-equal means, support (i), 2,455 windows / 40 days:

| f_pos | f_neg | f_mid | gap | q10 | q50 | q90 | q99 |
|---|---|---|---|---|---|---|---|
| 0.238 | 0.241 | 0.520 | 4.113 | −18.164 | −0.223 | 18.126 | 56.653 |

Day-equal means over the 1,734 windows with H_w > m (40 days):

| f_90 | f_50 | n_90 | n_50 | relative gap |
|---|---|---|---|---|
| 0.0198 | 0.0884 | 9.12 | 47.38 | 0.0743 |

Across windows (window-equal):

| Quantity | min | Q1 | median | Q3 | max |
|---|---|---|---|---|---|
| f_pos | 0 | 0 | 0.219 | 0.403 | 0.964 |
| f_neg | 0 | 0 | 0.242 | 0.407 | 1 |
| gap (mm) | 0.000006 | 0.078 | 0.525 | 2.908 | 440.012 |
| f_90 | 0.0003 | 0.0036 | 0.0094 | 0.0246 | 0.272 |
| n_90 | 1 | 2 | 4 | 11 | 648 |
| relative gap | 0.000006 | 0.0098 | 0.0339 | 0.0966 | 0.927 |

Windows with H_w > m: 1,734 (0.706 of the 2,455; day-equal 0.700). Windows with L_w ≥ 1 and no swap above m (f_pos = 0): 721.

### Table 2a. Headroom and worst loss with a random subset of n candidates

For each window and each n: draw n of its L_w candidates uniformly without replacement, keep all 14 choices of o, and compute H^(n) = max(0, max D) and W^(n) = max(0, max [J(a) − J(S0)]) over those 14 × n swaps; average over 200 draws. Day-equal means, support (i).

| n | Own support (L_w ≥ n): windows / days | H^(n) | W^(n) | Common support (L_w ≥ 32; 1,445 windows / 40 days): H^(n) | W^(n) |
|---|---|---|---|---|---|
| 1 | 2,455 / 40 | 36.707 | 57.522 | 37.263 | 57.859 |
| 2 | 2,432 / 40 | 40.837 | 62.628 | 41.735 | 63.128 |
| 4 | 2,367 / 40 | 44.663 | 68.058 | 46.064 | 68.347 |
| 8 | 2,238 / 40 | 50.437 | 72.563 | 51.024 | 74.563 |
| 16 | 1,995 / 40 | 59.196 | 80.905 | 57.548 | 82.745 |
| 32 | 1,445 / 40 | 66.328 | 92.863 | 66.328 | 92.863 |
| all candidates | | | | 78.997 | 104.445 |

### Table 2b. The same on the common support, split by tertile of the window's S0 loss

Cut points of S0 Top-1 ADE on the 1,445 windows: c1 = 54.67 mm, c2 = 366.39 mm.

| Stratum | Windows / days | H^(1), H^(2), H^(4), H^(8), H^(16), H^(32) | W^(1) … W^(32) | All candidates: H / W |
|---|---|---|---|---|
| S0 < c1 | 482 / 36 | 1.691, 1.880, 2.053, 2.198, 2.346, 2.503 | 11.125, 11.857, 12.606, 13.535, 14.791, 16.314 | 2.644 / 18.312 |
| c1 ≤ S0 < c2 | 481 / 39 | 30.925, 35.321, 39.317, 43.540, 48.564, 54.450 | 76.614, 83.359, 90.159, 98.000, 109.526, 124.404 | 61.327 / 146.050 |
| S0 ≥ c2 | 482 / 38 | 80.587, 89.243, 98.117, 108.954, 124.614, 146.546 | 96.475, 105.005, 112.975, 122.950, 135.340, 151.055 | 179.551 / 167.676 |

### Table 3. The best swap (o*, i*), split into deletion and fill

Defined on the 2,454 windows with H_w > 0. R_w = max(0, max over o of the mean of D(o, i) over all i); C_w = max(0, max over i of the mean of D(o, i) over the 14 o).

| Quantity | Value |
|---|---|
| H̄, support (ii) | 63.994 |
| Mean G_del(o*) / mean G_fill(o*, i*), support (ii) | 27.411 / 36.583 |
| R̄: support (ii) / (i) | 31.627 / 35.502 |
| C̄: support (ii) / (i) | 35.168 / 37.772 |
| R̄ ÷ H̄ / C̄ ÷ H̄, support (ii) | 0.494 / 0.550 |
| Mean of D over the row of o* / over the column of i* (not floored at 0; 2,454 windows) | 30.489 / 32.354 |

By the signs of (G_del(o*), G_fill(o*, i*)):

| Class | Windows | Contribution to H̄ | Share of H̄ |
|---|---|---|---|
| (+, +) | 2,200 | 55.338 | 0.865 |
| (+, ≤ 0) | 64 | 0.648 | 0.010 |
| (≤ 0, +) | 190 | 8.007 | 0.125 |
| (≤ 0, ≤ 0) | 0 | 0 | 0 |

o* is also the slot with the largest deletion gain in 1,958 of 2,454 windows (0.798; day-equal 0.805).

### Table 4. Gains of one metric's best action under the other metrics

Rows: how the action is chosen in each window (abstain, gain 0, if the row's own best gain is ≤ 0). Columns: the day-equal mean gain of that action under each metric, support (ii); in parentheses the number of windows where that gain is negative.

| Action chosen as | Top-1 ADE | Probability-weighted ADE | minADE over 6 modes | Windows not abstaining |
|---|---|---|---|---|
| Best swap under Top-1 ADE | 63.994 (0) | 26.938 (787) | 11.536 (734) | 2,454 |
| Best swap under probability-weighted ADE | 50.057 (725) | 49.755 (0) | 11.500 (933) | 2,453 |
| Best swap under minADE | 14.868 (812) | 11.045 (1,015) | 26.532 (0) | 2,455 |
| Best swap that keeps the Top-1 mode (by Top-1 ADE) | 54.588 (0) | 26.015 (770) | 11.455 (755) | 2,454 |
| Best deletion (by Top-1 ADE; windows with L_w ≥ 1) | 32.268 (0) | 10.122 (763) | 6.188 (790) | 2,414 |

### Table 5. Concentration

c_w = window w's contribution to the day-equal mean. Windows ranked by c_w.

| Quantity | H | W |
|---|---|---|
| Share from the top 1% / 5% / 10% / 25% of the 2,915 windows | 0.166 / 0.446 / 0.632 / 0.873 | 0.202 / 0.463 / 0.644 / 0.876 |
| Windows needed to reach 50% | 181 | 171 |
| Vehicle-day means: min / Q1 / median / Q3 / max | 10.33 / 46.19 / 63.27 / 82.48 / 126.20 | 14.50 / 52.72 / 90.57 / 114.03 / 187.70 |
| Share from the 5 largest vehicle-days | 0.229 | 0.219 |
| Leave-one-day-out mean: min / max | 62.40 / 65.37 | 83.72 / 88.16 |

### Table 6. Extreme cases (raw rows)

Three groups of 20: the windows with the largest H_w (their best swap), the largest W_w (their worst swap), and the largest |D| of the boundary swap. All 60 pass three legality checks (i not in S0; i in the candidate list; slot o occupied). Columns: L_w; ego speed at the current frame (m/s); slot of o; J under S0 and under the action; D; whether the Top-1 mode changed (1/0); G_del(o); G_fill(o, i); distance to the ego at the current frame of o and of i (m; blank = not valid at the current frame); number of valid history frames (of 21) of o and of i.

**Largest H_w (best swap)**

| Rank | L_w | Ego speed | Slot of o | J(S0) | J(action) | D | Mode changed | G_del | G_fill | Dist. o | Dist. i | Valid frames o | Valid frames i |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 156 | 5.33 | 12 | 1691.3 | 110.6 | 1580.7 | 1 | -1.6 | 1582.3 | 9.9 | 14.5 | 21 | 21 |
| 2 | 96 | 11.05 | 12 | 1493.3 | 139.8 | 1353.5 | 1 | -431.6 | 1785.1 | 16.7 | 30.4 | 21 | 21 |
| 3 | 15 | 1.15 | 12 | 3302.8 | 2080.2 | 1222.6 | 1 | 1169.7 | 52.9 | 31.2 | 74.7 | 21 | 21 |
| 4 | 146 | 4.10 | 1 | 1669.2 | 487.8 | 1181.4 | 1 | 5.3 | 1176.0 | 4.6 | 15.2 | 21 | 21 |
| 5 | 46 | 0.44 | 5 | 1141.7 | 76.3 | 1065.3 | 0 | -1247.0 | 2312.4 | 8.8 | 17.9 | 21 | 21 |
| 6 | 101 | 0.01 | 2 | 1314.2 | 272.3 | 1041.9 | 1 | 0.2 | 1041.7 | 4.3 | 10.4 | 21 | 21 |
| 7 | 160 | 6.12 | 10 | 1142.7 | 104.7 | 1037.9 | 0 | 5.2 | 1032.7 | 8.8 | 18.2 | 21 | 21 |
| 8 | 2 | 3.42 | 1 | 1749.6 | 778.7 | 970.9 | 1 | 973.4 | -2.5 | 10.3 |  | 21 | 12 |
| 9 | 94 | 0.80 | 5 | 923.0 | 41.6 | 881.5 | 1 | -6.8 | 888.3 | 7.0 | 10.6 | 21 | 21 |
| 10 | 164 | 10.51 | 2 | 2511.2 | 1642.0 | 869.1 | 0 | 11.6 | 857.5 | 7.0 | 25.4 | 21 | 21 |
| 11 | 41 | 12.60 | 14 | 1013.2 | 147.4 | 865.8 | 0 | 5.4 | 860.4 | 20.7 | 28.6 | 21 | 21 |
| 12 | 34 | 10.17 | 11 | 1593.0 | 761.6 | 831.4 | 0 | 653.5 | 177.9 | 26.2 | 71.1 | 21 | 8 |
| 13 | 74 | 1.88 | 14 | 1790.2 | 963.5 | 826.7 | 1 | 15.9 | 810.8 | 12.2 | 16.6 | 21 | 21 |
| 14 | 75 | 7.35 | 1 | 1013.4 | 189.0 | 824.4 | 0 | 809.6 | 14.8 | 11.6 | 28.8 | 21 | 21 |
| 15 | 123 | 11.06 | 1 | 1670.7 | 861.7 | 809.0 | 0 | 85.5 | 723.5 | 5.8 | 35.8 | 21 | 21 |
| 16 | 151 | 9.73 | 4 | 1505.9 | 736.4 | 769.6 | 0 | 52.8 | 716.8 | 11.7 | 42.3 | 21 | 21 |
| 17 | 37 | 8.45 | 3 | 821.2 | 64.1 | 757.1 | 0 | 20.8 | 736.2 | 14.8 | 40.4 | 21 | 21 |
| 18 | 55 | 6.72 | 7 | 1334.2 | 605.6 | 728.6 | 0 | 25.7 | 702.9 | 7.7 | 22.5 | 21 | 21 |
| 19 | 25 | 6.61 | 11 | 784.6 | 57.5 | 727.0 | 0 | 701.0 | 26.0 | 27.4 | 54.1 | 21 | 21 |
| 20 | 53 | 5.74 | 8 | 800.0 | 79.6 | 720.3 | 1 | 625.3 | 95.1 | 16.1 | 51.7 | 21 | 21 |

**Largest W_w (worst swap)**

| Rank | L_w | Ego speed | Slot of o | J(S0) | J(action) | D | Mode changed | G_del | G_fill | Dist. o | Dist. i | Valid frames o | Valid frames i |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 20 | 0.26 | 8 | 773.1 | 3074.5 | -2301.4 | 1 | -2281.1 | -20.4 | 11.2 | 64.6 | 21 | 13 |
| 2 | 58 | 10.72 | 9 | 943.4 | 3190.5 | -2247.1 | 1 | -2235.3 | -11.8 | 26.5 | 59.0 | 21 | 21 |
| 3 | 35 | 1.55 | 2 | 75.8 | 1887.0 | -1811.2 | 1 | -1793.3 | -17.9 | 9.7 | 68.1 | 21 | 21 |
| 4 | 34 | 5.92 | 5 | 611.9 | 2351.5 | -1739.6 | 0 | -1548.8 | -190.8 | 18.1 | 63.2 | 21 | 21 |
| 5 | 68 | 4.89 | 9 | 848.7 | 2477.2 | -1628.5 | 1 | 15.4 | -1643.9 | 9.1 | 26.7 | 21 | 21 |
| 6 | 11 | 9.10 | 8 | 722.6 | 2081.0 | -1358.4 | 1 | -1282.1 | -76.3 | 22.0 | 59.7 | 21 | 21 |
| 7 | 46 | 0.44 | 5 | 1141.7 | 2433.9 | -1292.3 | 1 | -1247.0 | -45.2 | 8.8 | 70.9 | 21 | 14 |
| 8 | 46 | 0.58 | 3 | 50.5 | 1314.4 | -1263.9 | 1 | -1260.8 | -3.1 | 8.6 | 61.9 | 21 | 2 |
| 9 | 148 | 2.02 | 5 | 376.5 | 1619.0 | -1242.6 | 0 | -1159.1 | -83.5 | 10.0 | 23.3 | 21 | 21 |
| 10 | 28 | 2.96 | 3 | 44.4 | 1280.5 | -1236.1 | 0 | -1208.0 | -28.1 | 9.3 | 60.8 | 21 | 21 |
| 11 | 95 | 1.58 | 4 | 533.4 | 1696.3 | -1162.9 | 1 | -1133.7 | -29.2 | 9.7 | 41.6 | 21 | 21 |
| 12 | 33 | 3.26 | 3 | 384.7 | 1547.3 | -1162.5 | 1 | -1133.3 | -29.3 | 9.9 | 45.1 | 21 | 21 |
| 13 | 24 | 5.23 | 4 | 739.4 | 1812.2 | -1072.8 | 0 | -906.1 | -166.7 | 18.9 | 44.5 | 21 | 21 |
| 14 | 13 | 4.71 | 4 | 472.8 | 1537.2 | -1064.4 | 1 | -1042.8 | -21.6 | 10.0 | 44.3 | 21 | 21 |
| 15 | 28 | 7.21 | 11 | 599.6 | 1658.6 | -1059.1 | 0 | -625.0 | -434.1 | 24.0 | 37.0 | 21 | 21 |
| 16 | 54 | 6.13 | 14 | 561.9 | 1575.7 | -1013.8 | 1 | -923.3 | -90.5 | 18.8 | 73.0 | 21 | 21 |
| 17 | 53 | 5.64 | 13 | 449.3 | 1437.5 | -988.2 | 0 | -801.8 | -186.4 | 30.5 | 53.3 | 21 | 21 |
| 18 | 22 | 2.44 | 4 | 643.7 | 1620.8 | -977.1 | 1 | -965.0 | -12.1 | 15.3 | 55.3 | 21 | 21 |
| 19 | 14 | 5.80 | 11 | 141.9 | 1076.7 | -934.8 | 0 | -723.9 | -210.9 | 23.9 | 38.1 | 21 | 21 |
| 20 | 25 | 8.10 | 9 | 594.6 | 1520.4 | -925.8 | 0 | -908.7 | -17.1 | 34.1 | 72.9 | 21 | 7 |

**Largest \|D\| of the boundary swap**

| Rank | L_w | Ego speed | Slot of o | J(S0) | J(action) | D | Mode changed | G_del | G_fill | Dist. o | Dist. i | Valid frames o | Valid frames i |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 54 | 6.13 | 14 | 561.9 | 1507.0 | -945.1 | 1 | -923.3 | -21.8 | 18.8 | 19.5 | 21 | 21 |
| 2 | 43 | 4.71 | 14 | 298.9 | 957.7 | -658.8 | 0 | -657.6 | -1.2 | 17.3 | 18.0 | 21 | 21 |
| 3 | 19 | 2.16 | 14 | 1296.1 | 653.0 | 643.1 | 0 | -2.3 | 645.5 | 19.8 | 20.6 | 21 | 21 |
| 4 | 46 | 0.44 | 14 | 1141.7 | 520.5 | 621.2 | 0 | -7.8 | 628.9 | 16.0 | 17.9 | 21 | 21 |
| 5 | 50 | 9.42 | 14 | 379.8 | 969.4 | -589.6 | 0 | -3.1 | -586.6 | 24.5 | 27.8 | 8 | 21 |
| 6 | 101 | 6.23 | 14 | 1011.4 | 546.4 | 465.0 | 0 | -10.3 | 475.2 | 14.5 | 15.1 | 21 | 21 |
| 7 | 94 | 0.80 | 14 | 923.0 | 483.4 | 439.7 | 1 | -1.6 | 441.2 | 9.1 | 9.2 | 21 | 21 |
| 8 | 64 | 0.00 | 14 | 431.1 | 5.1 | 426.0 | 1 | 426.1 | -0.1 | 10.5 | 10.8 | 21 | 21 |
| 9 | 16 | 1.18 | 14 | 980.3 | 568.3 | 412.0 | 1 | 2.3 | 409.7 | 23.9 | 24.4 | 21 | 21 |
| 10 | 37 | 0.46 | 14 | 339.8 | 740.8 | -401.1 | 1 | -403.9 | 2.8 | 22.2 | 24.7 | 21 | 21 |
| 11 | 133 | 8.57 | 14 | 633.8 | 235.6 | 398.2 | 0 | 387.0 | 11.2 | 19.2 | 22.9 | 21 | 21 |
| 12 | 26 | 1.66 | 14 | 123.1 | 462.9 | -339.8 | 1 | -340.6 | 0.7 | 39.3 | 39.4 | 21 | 21 |
| 13 | 20 | 12.88 | 14 | 160.5 | 485.0 | -324.5 | 0 | 0.1 | -324.6 | 46.5 | 46.6 | 5 | 21 |
| 14 | 36 | 4.96 | 14 | 754.8 | 1069.8 | -315.0 | 0 | -2.6 | -312.3 | 26.5 | 27.5 | 21 | 21 |
| 15 | 39 | 12.53 | 14 | 740.0 | 1046.4 | -306.4 | 0 | 4.5 | -310.9 | 41.4 | 42.2 | 9 | 21 |
| 16 | 111 | 6.68 | 14 | 1304.8 | 998.6 | 306.2 | 0 | -6.1 | 312.3 | 17.0 | 17.7 | 21 | 21 |
| 17 | 71 | 6.72 | 14 | 651.6 | 348.7 | 302.9 | 0 | 17.2 | 285.7 | 28.1 | 28.4 | 21 | 21 |
| 18 | 42 | 1.88 | 14 | 421.4 | 683.3 | -261.9 | 0 | -277.7 | 15.8 | 36.5 | 38.5 | 21 | 21 |
| 19 | 65 | 8.06 | 14 | 495.0 | 243.3 | 251.7 | 0 | -0.2 | 252.0 | 18.0 | 19.0 | 21 | 21 |
| 20 | 42 | 6.59 | 14 | 867.7 | 1116.4 | -248.7 | 0 | -259.9 | 11.2 | 30.9 | 31.0 | 21 | 21 |

## 5. What exists but has not been analysed

- The per-action table (loss under three metrics, Top-1 mode, gain, G_del, G_fill for every action).
- For each window, history-only inputs of every in-set and truncated-out object (positions over the past 2 s, validity, type, size).
- Two more training seeds of the same architecture will be available within days; the same enumeration can be run on each.

## 6. Constraints the authors are under

- The registered definitions (section 2) cannot be changed in response to results. Additional analyses are possible but must be labelled as specified after seeing these numbers.
- The next planned stage is to fit decision-time policies on this development split (a uniform random swap, a constant-velocity closest-approach heuristic, a learned predictor of swap gain, and a deletion policy), with selection by vehicle-day-grouped cross-fitting, and report how much each recovers; then a single sealed confirmation. A policy may read only decision-time history and gets one forward pass of the predictor per window. The design of that stage is not yet frozen.

## 7. What this packet does not contain

The authors' own reading of these tables, and their current plans for the policy stage, are withheld on purpose.

## 8. Questions

1. What do these six analyses show, and what do they not show? Please give your own reading before considering any particular hypothesis.
2. Taken together with section 2, what is now the most plausible account of where the headroom and the worst loss come from? Which accounts do these tables weaken, and which can they not distinguish?
3. Is any of the six analyses, as defined, likely to mislead (through its definition, its support, or the way it aggregates)? Is any number here one you would not rely on?
4. What, if anything, do these results imply for how the policy stage should be designed and what it should report? Please be concrete about what you would do and what you would avoid.
5. Which further analyses of the existing table, if any, could still change the conclusions, as opposed to adding detail?
6. Given that these analyses are post hoc and from one seed, what could a paper responsibly say on their basis?
7. Anything else you think the authors are missing.
