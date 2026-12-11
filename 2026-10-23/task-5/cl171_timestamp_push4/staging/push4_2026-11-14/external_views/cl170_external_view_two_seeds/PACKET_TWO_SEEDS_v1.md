# Packet: two training seeds of the same predictor, oracle layer and cross-seed results

Everything you need is in this file. The authors' own reading is deliberately withheld. Section 6 says exactly what kind of answer is wanted.

## 1. Setting

- A trajectory predictor (AutoBot) forecasts the ego vehicle's next 3 s on nuPlan. Its input holds the ego plus K = 14 slots, filled by the native rule with the 14 objects nearest the ego at the current frame. Farther objects are truncated.
- Two predictors were trained from scratch with the same code, data and budget and different random seeds ("seed 2", "seed 3"). A third is still training. Each is frozen and evaluated on the same 2,915 development windows (146 recordings, 40 vehicle-days), with identical inputs and an identical action list.
- Actions per window, each one forward pass: **swap (o, i)** removes in-set object o (slot 1–14), compacts the rest, and writes truncated-out object i into the last slot; all 14 × L_w swaps are enumerated (L_w = number of truncated-out candidates). **Deletion (o)** removes o and leaves the tail slot empty.
- Loss J = Top-1 ADE of the ego over +0.1 to +3.0 s, mm. Gain D(a) = J(S0) − J(a), S0 = native input; positive = lower error. Gains use the realised future (hindsight). For a swap, D(o, i) = G_del(o) + G_fill(o, i) (deletion gain plus the further change from filling), an identity along the delete-then-fill path.
- H_w = max(0, best swap gain); W_w = max(0, largest loss any swap causes). "Replaceable windows" = the 2,455 windows with L_w ≥ 1. Means are day-equal (windows → recording → vehicle-day, days equally weighted) over all 2,915 windows with non-replaceable windows contributing 0, unless a row says otherwise.
- m = 3.25 mm is a reference margin (1% of seed 2's baseline error).
- Numerical context: the same input run twice is bitwise identical; permuting the non-target slots changes outputs by at most 0.02 mm; batch composition by at most 0.28 mm; filling an empty slot with arbitrary values changes nothing bitwise.
- No decision-time selection policy has been fitted or evaluated on any seed. A separate confirmation split is sealed.

Status of the numbers: section 2 and section 3 rows 1–3 follow definitions registered before any outcome was seen. Sections 4 and 5 were specified after seed 2's results; for seed 3 they were run with unchanged definitions fixed before seed 3 was scored. All tables passed exact reconciliation against the scoring outputs.

## 2. Registered oracle-layer quantities (mm)

| Quantity | Seed 2 | Seed 3 |
|---|---|---|
| S0 Top-1 ADE | 324.95 | 316.06 |
| H̄ (best swap) | 63.99 | 70.35 |
| W̄ (worst swap) | 86.32 | 95.51 |
| Mean gain of a uniformly random swap | −1.45 | −1.20 |
| Best deletion, max(0, ·), deletion allowed in replaceable windows | 32.27 | 33.32 |
| Best swap that keeps the Top-1 mode index | 54.59 | 56.63 |
| H̄ under probability-weighted ADE | 49.76 | 54.03 |
| H̄ under minADE over 6 modes | 26.53 | 25.95 |
| Boundary swap (farthest in-set object ↔ nearest truncated-out object), mean \|D\| | 12.31 | 14.26 |

Nominal bootstrap bands (descriptive only) for H̄: seed 2 [54.14, 73.85], seed 3 [61.12, 79.58].

## 3. Cross-seed results (seed 2 vs seed 3, same windows, same actions)

| # | Quantity | Value |
|---|---|---|
| 1 | Spearman of H_w across the two seeds, replaceable windows | 0.823 |
| 2 | Within-window Spearman of D over all 14 × L_w swaps, between the two seeds: day-equal mean; window min / Q1 / median / Q3 / max | 0.177; −0.89 / −0.11 / 0.25 / 0.52 / 0.95 |
| 3a | Oracle-action transfer 2 → 3: mean gain under seed 3 of seed 2's best swap; ratio to seed 3's H̄ | 36.88 (band [29.40, 44.36]); 0.524 |
| 3b | Oracle-action transfer 3 → 2 | 33.18 (band [24.31, 42.05]); 0.518 |
| 4 | Windows where both seeds have the same best swap | 193 of 2,455 |
| 5 | Transferred gain of seed 2's best swap under seed 3: windows with gain > m / within ±m / < −m | 1,108 / 916 / 430 |
| 5′ | Same, 3 → 2 | 1,117 / 939 / 399 |
| 6 | Transferred gain across windows, 2 → 3: min / Q1 / median / Q3 / max | −984.9 / −1.0 / 1.1 / 35.8 / 1,599.6 |
| 7 | Best-deletion-slot transfer: mean under the other seed; ratio to that seed's best-deletion mean | 2 → 3: 17.43, 0.523; 3 → 2: 15.11, 0.468 |
| 8 | \|J_w(S0, seed 2) − J_w(S0, seed 3)\| per window: day-equal mean / window mean / window median | 95.20 / 96.30 / 46.44 |
| 9 | Spearman of J_w(S0) across seeds, replaceable windows (quick computation by a second party, not from the reconciled run) | 0.900 |

Rows 4–9 are supplementary and were specified after seeing per-seed results.

## 4. Within-seed structure, same definitions on both seeds

| Quantity | Seed 2 | Seed 3 |
|---|---|---|
| Per window, share of swaps with D > m / with D < −m (day-equal mean of within-window shares, replaceable windows) | 0.238 / 0.241 | 0.249 / 0.245 |
| Windows with H_w > m | 1,734 | 1,711 |
| In those windows: median number of swaps with D ≥ 0.9·H_w; median share | 4; 0.0094 | 4; 0.0097 |
| Best swap split: mean G_del(o*) + mean G_fill(o*, i*) | 27.41 + 36.58 | 27.95 + 42.40 |
| Share of H̄ from windows where both parts are positive | 0.865 | 0.836 |
| Worst swap split: deletion step + fill step (losses) | 49.36 + 36.96 | 48.85 + 46.66 |
| Best row-mean oracle (choose o, average over i) ÷ H̄; best column-mean oracle (choose i, average over o) ÷ H̄ | 0.494; 0.550 | 0.459; 0.586 |
| Best swap vs best deletion per replaceable window: swap better by > m / deletion better by > m / within m with at least one > m / both ≤ m | 1,465 / 10 / 267 / 713 | 1,454 / 9 / 250 / 742 |
| After deleting the most harmful object (windows where that loss > m): mean loss; mean G_fill of a random candidate; share of candidates recovering at least half | 89.15; +3.20; 0.153 | 94.51; +4.08; 0.162 |
| After deleting the most helpful object (gain > m): mean gain; mean G_fill of a random candidate; share of candidates losing at least half | 57.45; −2.27; 0.145 | 61.86; −3.49; 0.156 |
| Top-1 best swap evaluated under probability-weighted ADE / minADE: mean gain (windows with negative gain) | 26.94 (787) / 11.54 (734) | 39.68 (499) / 11.27 (518) |
| Top-1 headroom when neither secondary metric may get worse (tolerance 0 … m): value; share of H̄ | 50.16–52.39; 0.78–0.82 | 56.21–57.81; 0.80–0.82 |
| Share of H̄ from the top 1% / 5% / 10% of windows by contribution | 0.166 / 0.446 / 0.632 | 0.149 / 0.431 / 0.619 |
| Windows needed for half of H̄ | 181 | 192 |
| Leave-one-day-out range of H̄ | 62.40–65.37 | 68.96–71.83 |

## 5. Candidate count and baseline error (windows with L_w ≥ 32; 1,445 windows)

H^(n) = expected best-swap gain when only n randomly drawn candidates are available (all 14 choices of o kept, max(0, ·), 200 draws).

| n | Seed 2 H^(n) | Seed 3 H^(n) |
|---|---|---|
| 1 | 37.26 | 34.88 |
| 4 | 46.06 | 45.08 |
| 16 | 57.55 | 58.83 |
| 32 | 66.33 | 69.08 |
| all | 79.00 | 83.54 |

Same windows split by tertile of the window's own realised S0 error (each seed's own tertiles), all candidates, H / W:

| Tertile | Seed 2 | Seed 3 |
|---|---|---|
| Low error | 2.64 / 18.31 | 1.94 / 16.92 |
| Middle | 61.33 / 146.05 | 67.12 / 164.28 |
| High error | 179.55 / 167.68 | 196.23 / 150.55 |

## 6. What is asked

The planned next stage fits decision-time policies that see only the 2 s history (no future, one forward pass per window): a constant-velocity closest-approach heuristic, a learned regressor of swap gain, and a learned deletion policy, each with an abstention threshold chosen inside training folds, evaluated out-of-fold by vehicle-day and then once on the sealed split. One policy is fitted per seed on that seed's labels. That design is frozen and is not under review here.

Answer these four questions. Commit to positions.

1. **What generates the headroom?** State the single account you find most probable, then at most two alternatives, ranked, each with a rough probability. For every account name the specific rows above that support it and the rows that count against it.
2. **What do the cross-seed rows establish?** In particular reconcile row 2 (0.18), row 3 (0.52), row 4 (193 of 2,455) and row 1 (0.82) into one coherent picture of what is shared between two independently trained predictors and what is not.
3. **Your quantitative expectation for the policy stage.** Give a point estimate and a range for the share of H̄ that the learned swap policy will recover out-of-fold on one seed, and say which rows drive the estimate. Say which of the three policies you expect to do best and why. A number is required; "cannot be predicted" is not an acceptable answer, though you may state how wide your range is.
4. **The paper.** Given only what is in this packet, what is the strongest single claim these two seeds already support, in one or two sentences, and what is the one claim a reader would most want that they do not support?

Rules for the answer:
- Reason from the numbers. Every judgement cites the row it rests on.
- Where the evidence favours one side, say which side and by how much. Do not balance for the sake of balance, and do not list possibilities without ranking them.
- Do not restate caveats that the packet already states (hindsight, one model, development split, post hoc status). Add a caveat only if it changes one of your four answers, and say which.
- No additional analyses, tests, reporting items or controls are wanted. If you believe exactly one missing analysis would change your answer to question 1 or 3, name that one and state which outcome would move you and in which direction. Otherwise write "none".
- Length: whatever the reasoning needs, no padding.
