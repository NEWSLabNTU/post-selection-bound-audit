# Request for an independent assessment: the role of the matched-prior correction as the reference for selection methods

You are asked for an independent scientific assessment of one question of logic and design in an audit study. The materials follow this request. A is the current integrated results board. B is the previous board; it holds the full table "one prior, eleven uses" (its section 4), an interpretation of why one predictor reverses (section 5) and a prediction written before two later readings (section 8). C is a one-page research logic with the paper's two intended contributions. D is the governing analysis contract for the WOMD cells. E and F are the two code files that define every decision-time arm. G and H are the principal investigator's own words from two consecutive messages. Several materials are in Chinese.

## Background

Study. An audit of hindsight ("oracle") selection of which surrounding agents a frozen trajectory predictor is given, under a fixed input budget: a fixed number of agent slots, and a single swap of one slot for one unused agent. Five predictors (Wayformer, AutoBot, DenseTNT, NDPNet, MTR), two datasets (WOMD; nuPlan with a held-out split), three training seeds each. Metric: 3 s top-1 ADE in mm. Four WOMD cells have been read (Wayformer, AutoBot, DenseTNT, NDPNet); MTR has not.

Decision-time arms. Within one predictor every arm shares one prior: a ridge regression from a feature vector F0 (18 history-summary columns, two candidate counts, initial speed, and a 15-column summary of the native output) to the 30 x 2 residual field, fitted out of fold in nested five-fold cross-fitting. Write rhat for its prediction in a window. Calibration C subtracts a per-speed-decile median residual. Relative to C:

- C(F0) adds the predicted residual rhat itself. CG(F0) is the same with a gate on predicted size.
- N1 to N5 are step-limited variants: N1 the direction of rhat with a selected step; N2 rhat clipped to a selected step; N3 rhat projected on {t, t^2}; N4 rhat projected on the differences between the predictor's own six modes; N5 the along-track component of rhat with a cap.
- N6: per speed decile, v is the first right singular vector of the training residual matrix; the correction is a fixed step times sign(<rhat, v>) times v, with a gate. It uses one bit of the prior.
- M1 takes N6's step length along the full direction of rhat.
- S, the selection policy: among the displacements d_a = V_a - P that real single swaps produce in this window (V_a is the top-1 output after swap a, P the native top-1), it chooses the one with the highest predicted gain if the residual were lambda times rhat, acts if that score passes a gate, and outputs C + d_a. It needs one extra forward per candidate swap.
- S-donor is the same policy choosing among the swap displacements of another window (its registered donor), applied to this window.

So S uses the same prior as every direct correction. What differs is that its displacement has to be one that a real input change produces in this window.

Registered roles. On 18 November, after development work on one predictor and one dataset (AutoBot, nuPlan development split), the endpoints for all later cells were fixed in advance: primary W4 = N6 - C; key secondary W2 = S - N6; W1 = S - C. N6 was the one-forward rule chosen in that development work; the other direct corrections were carried as descriptive arms. All WOMD cells and the nuPlan held-out split were read under that registration.

Intended contribution two (Material C): the one-forward correction built on the same prior is the reference against which any selection method has to be compared. The team's working name for it is "matched-prior one-forward correction".

Numbers. Gain over C, all windows, three seeds pooled, mm. Bands are in A and B.

| arm | NDPNet | Wayformer | AutoBot | DenseTNT |
|---|---:|---:|---:|---:|
| S | 0.597 | 2.033 | 16.615 | 8.361 |
| CG(F0) | 0.31 | 1.050 | 14.305 | 52.753 |
| C(F0) | 0.28 | 0.916 | 8.846 | 48.944 |
| M1 | 0.12 | 0.786 | 15.926 | 12.936 |
| N6 | 0.094 | 0.588 | 15.406 | 12.100 |
| N1 to N5, range | 0.11 to 0.23 | 0.875 to 0.893 | 9.437 to 9.690 | 9.806 to 11.030 |
| S-donor | not tabulated | 0.533 | 9.943 | 5.735 |
| rank of N6 among the ten direct corrections | last of those listed | 9 | 2 | 4 |
| native error | 246.5 | 270.2 | 378.9 | 502.8 |
| C(F0) gain divided by native error | 0.11% | 0.34% | 2.33% | 9.73% |
| hindsight single-swap bound, per replaceable window | 65.7 | 79.7 | 88.5 | 66.1 |

A prediction was written on 22 December from the last three predictors, before NDPNet was read: where C(F0) gain divided by native error is below 4.8%, W2 is positive; above it, negative. NDPNet then gave 0.11% and W2 = +0.503 [0.092, 0.909]. MTR is the remaining test.

A previous external assessment of this study said that its weakest point was that the tested selection policy might be weak, and proposed training a learned action-value selector on stored per-action records. The principal investigator objected (Material G): there is no reference for when a selector counts as strong. He then reasoned further (Material H). In translation:

(1) On a frozen predictor, selector strength has no reference standard.
(2) Contribution two, "every selection method has to beat N6", already contains a standard: a selection method is useful if it beats N6. So N6 is the yardstick, and "strong" means strong relative to N6.
(3) For an audit paper, putting the weight on building a selector that beats N6 would be a deviation. If "selector strength" means the strength of S, pursuing it is unnecessary.
(4) If it means the strength of N6, N6 should not be made very strong: a very strong baseline would defeat most methods and, by the paper's own logic, declare most of them useless.
(5) What should be done instead is to show by experiment why N6 can stand as the comparison baseline for a frozen predictor under a fixed input budget, and to explain the predictor mechanism behind it.

He adds that he is not sure this reasoning is right and asks for an independent derivation.

## What we ask

Answer each part separately and give your confidence. Where you disagree with a step of the reasoning, say which step fails and why. Where a claim is not yet supportable, name the measurement that would make it supportable, in preference to a softer sentence. Target: a top machine-learning venue.

1. The logic. Assess steps (1) to (5) one by one. What is the correct logical role of the matched-prior correction in an audit of this kind: a yardstick of selector strength, a control for attribution, a lower bound on what is attainable without changing inputs, or something else? Does the level of such a reference have to be chosen, and if so by what principle? What follows, and what does not follow, when a selection method fails to exceed it?

2. Which comparator. Given the table, should the standard in contribution two name N6, the whole family of same-prior corrections, a member selected in advance by an inner rule, or a specific matched pair? For each of these contrasts say what it identifies and what it confounds: S - N6, S - M1, S - CG(F0), S - (best direct correction), S - S-donor, C(F0) - S. Which of them, if any, measures the value added by actually changing the input objects? Is N6's status as the pre-specified primary a sufficient answer to "why N6", given that it was chosen on one predictor?

3. Justifying the reference by experiment. What experiments or analyses would establish that the reference is valid for its role across predictors? Consider, among others: planted-signal controls on each predictor's own prediction ledger with made-up truths (a signal that a same-prior output correction can reach, a signal that a real swap displacement can reach, both, neither); negative controls; robustness across the family. Say which are necessary, which would be sufficient, and which would be over-engineering.

4. Mechanism. Assess the account that the sign of S minus a direct correction is governed by the strength of the predictor's predictable residual (the last-but-one row of the table): a constrained actuator helps when the prior is weak and costs when it is strong. Which alternative explanations fit the same four points? What within-predictor test, using decision-time variables and stored per-window records, would be decisive? What would you measure to say what the predictable residual is in each predictor?

5. The selector question. In the light of 1 to 4: is a stronger selection policy needed for the paper's claims, and for which claim? If something on the selection side is needed, what is the least that suffices?

6. Wording. Write contribution two as you would defend it before a demanding reviewer, in at most three sentences, and list the two attacks you would expect, with the response to each.

7. Facts that you find missing from the materials for these questions, and anything else you would do.
