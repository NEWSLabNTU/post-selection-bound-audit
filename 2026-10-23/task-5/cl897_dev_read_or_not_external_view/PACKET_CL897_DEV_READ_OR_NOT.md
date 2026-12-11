# Packet CL897: after two label-free results, is a development-set truth read for "where does selection win" worth making, and which contrast should be registered

Tier 1 - a consultation packet; if a fact here is wrong the two answers rest on it and one consultation round is lost; recovered by a corrected packet under a new file name.
Action: none
Written 2026-12-04 19:36 (UTC+08:00) by the review session "模态翻转做强". Nothing in this packet is frozen or registered unless it says so. This packet follows packet CL885 of the same day; it is self-contained and does not assume you have seen that one. [N01]

## 0 What is asked

Section 7 holds six questions. Sections 1 to 6 give the setting, the two new results, the resolution estimate, the three options on the table and what is stored. We state the options without a recommendation; our own judgement is sealed in a separate file and will be compared with your answer afterwards. [N01]

## 1 Setting and notation

- Frozen trajectory predictor: AutoBot (UniTraj), trained three times on nuPlan (training seeds 20261006, 20261007, 20261008; "three systems"). The ego vehicle is the prediction target. Loss J is Top-1 ADE over the first 30 output frames (3 s), in mm. [N02]
- The predictor's input holds the 14 nearest context objects. An action is a single swap: one slot is replaced by one excluded candidate of the window. S0 is the unmodified input. Each action is one extra forward pass. Outputs of S0 and of each swap action (6 modes, mode probabilities) are stored for the three systems. [N02]
- Development set ("dev"): 2,915 windows on 40 vehicle-days and 146 recordings; 2,455 windows have at least one candidate. Aggregation is three-level (window, recording, vehicle-day; days equally weighted), with gains zero-extended over the 2,915 windows. Bands are nominal 98.75% day-level studentized bootstrap bands (10,000 replicates, five city strata). "Three-system average" is the mean of the three systems' points with the band taken on the day series averaged over systems. Delta = 3.185 mm is the registered materiality margin. [N02]
- Arms. C-med(P10): a calibration, the baseline of the corrected stage. N6: the best tested one-forward correction (a step along a principal axis with a learned sign), +5.118 [2.440, 7.797] over C-med. S(F0): selection of one swap action per window on the corrected baseline, with abstention; +7.620 [4.740, 10.500] over C-med. S(F0) − N6 = +2.501 [0.630, 4.373]; per system +2.744 [−0.051, 5.538], +3.016 [0.601, 5.432], +1.744 [−1.026, 4.515]. [N03]
- S-PI-med and S-PI-mean: two selection policies on the uncorrected baseline (an earlier stage). S-PI-med acts in nearly every replaceable window; its realised gain U is 8.899 [6.131, 11.667] mm. [N03]
- All policies are nested (five outer folds by day). Dev truth is read once per system per analysis and logged. Every number in this packet is exploratory. [N02]

## 2 Where the question comes from

The hypothesis under test (H3 in our ledger) was: the value of selection beyond correction sits in the windows where the chosen output flips to another native mode. Its evidence was one decomposition on the uncorrected baseline: among S-PI-med's acted windows 12.75% "flip", and the flip step carries 4.604 of the 8.899 mm (ratio of the averaged contributions 0.517; mean of the three per-system shares 0.479; per system 0.639, 0.551, 0.247). "Flip" there means: the native mode of S0 nearest to the chosen action's Top-1 output is another mode than S0's own top mode (definition A). A second definition exists in an older registration: the chosen action's own most probable mode index differs from S0's (definition B). An external critique had argued that definition A is geometric bookkeeping and can label a large displacement inside one mode as a flip. [N04]

## 3 New result 1 (label-free count, accepted): the two definitions disagree

Pooled over the three systems, S-PI-med, 7,363 acted windows: both definitions 131 (1.78%); A alone 808 (10.97%); B alone 23 (0.31%); neither 6,401. So P(B given A) = 13.95% and P(A given B) = 85.06%. Median displacement of the chosen Top-1 from S0's Top-1 (ADE over 30 frames), per system: A-alone 150, 92, 135 mm; both 91, 96, 172 mm; neither about 21 to 24 mm. [C01][N05]

## 4 New result 2 (stored gains split by cell and by displacement, accepted; points, no bands)

Share of S-PI-med's realised gain carried by each group of acted windows, three-system average, with S-PI-mean in brackets; weight share is the group's share of acted-window weight: [C02][N05]

| group | weight share | share of realised gain | per system (S-PI-med) |
|---|---|---|---|
| both definitions flip | 1.78% (4.48%) | −1.26% (4.35%) | −3.05%, −0.97%, +1.20% |
| A alone | 11.45% (16.74%) | 46.93% (54.39%) | 57.71%, 50.27%, 22.25% |
| B alone | 0.31% (0.23%) | 0.28% (−0.54%) | |
| neither | 86.45% (78.55%) | 54.05% (41.81%) | 45.07%, 50.84%, 75.43% |
| top fifth by displacement | 20% of acted windows | 71.65% (72.45%) | 73.26%, 76.95%, 58.82% |
| top two fifths by displacement | 40% of acted windows | 91.09% (89.17%) | |

Displacement fifths are taken per system and policy on the acted windows. In the top fifth of S-PI-med (three-system average counts) 199 of 491 windows are A-alone, 30 are both, 257 are neither. Our reading: on the uncorrected baseline the half of the gain that the old sentence gave to "mode flips" is carried by windows with a large displacement that crosses a nearest-mode boundary; the windows in which the predictor changes its own top mode carry about nothing. [C02][N05]

This split has not been made for S(F0) on the corrected baseline. The stored per-window files of that stage hold each arm's total gain and acted flag, not the chosen action; making the split needs a re-run of the selection and one logged dev truth read per system. [N06]

## 5 Resolution estimate before any such read (label-free with respect to the real grouping, accepted)

Per window x = gain of S(F0) minus gain of N6 (stored). A = the windows where S(F0) acts (1,840, 1,451 and 1,360 windows in the three systems; x is non-zero in each of them; x is also non-zero in 342, 489 and 641 windows outside A, where N6 acts and S(F0) abstains). For a group G inside A with weight share pi inside A: [C03][N07]

- enrichment E = contribution of G to mean x, minus pi times the contribution of A;
- majority M = twice the contribution of G minus the contribution of A.

Fake groups were drawn 200 times per setting, independently per system, at 20% of A (also 12% and 2%), two ways: uniformly at random, and with probability proportional to |x|. The registered band path was used; it reproduces the stored S(F0) − N6 point and band to the last digit. Three-system average, half-widths in mm, median with 5th and 95th percentiles: [C03][N07]

| fake grouping, 20% of A | E half-width | M half-width |
|---|---|---|
| uniform | 0.772 (0.596 to 1.039) | 1.916 (1.524 to 2.389) |
| proportional to abs(x) | 1.277 (0.943 to 1.718) | 2.127 (1.652 to 3.080) |

Other readings of the same run: half-width of the A part of x is 1.842 and of the part outside A 0.520 (their points were deliberately not reported). Under uniform groups the E band excluded zero in 1.5% of draws (nominal 1.25%). Under |x|-proportional groups the point of E averaged 0.679 (5th to 95th percentile 0.232 to 1.190) and the point of M averaged −0.015 (−0.919 to 1.028). [C03][N07]

Our inference from those two averages, not a measurement: M near zero means a |x|-proportional fifth carries about half of A's contribution; with E = 0.679 and pi near 0.2 this puts A's contribution near 2.3 mm. If the real top displacement fifth carried 72% of A's contribution, as it does for S-PI-med in section 4, E would be about 1.2 mm. That is about one half-width, and it lies at the upper end of what a grouping related to |x| alone produces. [N08]

## 6 Options and the confirmatory reads

- Option A: make the dev read now (re-run S(F0), one logged truth read per system), with displacement fifths as the grouping and the four cells as a descriptive table. [N09]
- Option B: no dev read for this line. Register the displacement grouping as a descriptive secondary quantity in the two confirmatory reads, with the |x|-proportional reference computed in the same read, and let the paper's dev statement rest on section 4 (uncorrected baseline). [N09]
- Option C: a dev read with a different contrast that has a larger effect, for instance S(F0) − C-med (7.620 mm, half-width 2.88) split by displacement; it answers "where does selection win" and no longer "beyond correction". [N09]

Confirmatory reads, both planned and not yet made: WOMD evaluation (same predictor family trained on WOMD; primary endpoint N6 minus the calibration arm, key secondary S(F0) − N6; 95% scenario bootstrap) and a held-out nuPlan set (main N6 − C-med, key secondary S − N6). For WOMD the stored quantities after the read will include the chosen action's ledger row, so displacement of the chosen action can be rebuilt afterwards; the registration supplement text for this line is not yet written. The number of WOMD evaluation scenes is not stated in this packet. [N09]

## 7 Questions

1. Given sections 4 and 5, give your probability that a dev read under option A returns a three-system E band that excludes zero for the top displacement fifth, and say what the paper could write in each of the two outcomes. Is option A worth one logged truth read per system? [N10]
2. Is the |x|-proportional fake grouping the right mechanical reference for a displacement grouping? If a better null exists, define it and say what it predicts that this one does not. What should a real displacement grouping have to exceed before the sentence "selection's gain beyond correction concentrates in large-displacement windows" says more than "gains are heavy-tailed"? [N10]
3. For the confirmatory reads, which quantity should be the registered descriptive statistic for this line: enrichment E, majority M, the plain share with the weight share beside it, or something else? One choice, with the outcome regions and the sentence each region allows. [N10]
4. Name at most two constructions with better resolution than E on S(F0) − N6 that still answer "where does selection win beyond correction", each with what it predicts under "large displacement is what matters" against "a real change of mode is what matters". [N10]
5. Choose among options A, B and C, or state a fourth. [N10]
6. Write the narrowest sentence the paper can already state from sections 3 and 4, and say what evidence would widen it. Flag any number in this packet that looks wrong or inconsistent with another. [N10]

```claims
C01 | sha | T5\cl887_flip_definition_overlap_count\exec\REPORT_CL887.md | 233dc4887032e92c9c41d5ab8c15716261c7a6d36de69721f346af3d6b5a8436
C02 | sha | T5\cl891_gain_by_flip_cell\exec\REPORT_CL891.md | 3be557a05f1127c151876696b9e1e661cfc6fdf0fe6b01ac094795cbd8fe2d63
C03 | sha | T5\cl894_preread_resolution_check\exec\REPORT_CL894.md | cc9718b84b3760587ef60a834b36146ec9374cafc88758ed2d7928756bbf21fb
N01 | nocode | purpose, status and scope of this consultation packet; no statement about code behaviour
N02 | nocode | setting and notation restated from packet CL885 sections 1 and 2 and from the CL894 report header; definitions, not assertions about unread code
N03 | nocode | arm definitions and numbers restated from packet CL885 and from the CL259 summary file key for S(F0) minus N6
N04 | nocode | hypothesis H3 and its evidence as recorded in the hypothesis ledger, with the corrections of 2026-12-04
N05 | nocode | numbers transcribed from the two accepted reports bound by C01 and C02, and the reviewer's reading of them
N06 | nocode | header of the three CL259 per-window result files as listed on 2026-12-04, and the reviewer's inference about what a re-run requires
N07 | nocode | definitions and numbers transcribed from the accepted report bound by C03
N08 | nocode | the reviewer's inference from two reported averages, labelled as inference
N09 | nocode | options under consideration and the status of the confirmatory reads as recorded in the ledger on 2026-12-04; proposals and plans, not statements about existing code
N10 | nocode | the questions put to the reviewers
```
