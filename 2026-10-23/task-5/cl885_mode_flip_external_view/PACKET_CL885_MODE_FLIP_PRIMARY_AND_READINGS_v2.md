# Packet CL885: which comparison answers "value beyond correction" for mode-flip windows, and how to pre-write its readings

Tier 1 - a consultation packet; if a fact here is wrong the two answers rest on it and one consultation round is lost; recovered by a corrected packet under a new file name.
Action: none
Written 2026-12-04 17:06 (UTC+08:00) by the review session "模态翻转做强". Nothing in this packet is frozen or registered unless it says so. [N01]

## 0 What is asked

Section 9 holds seven questions. Sections 1 to 8 give the setting, the definitions, every number we think the questions need, the earlier critique, and what is stored. The packet states a candidate analysis (section 7) because two of the questions are about it; it is a candidate, not a position we are defending. [N01]

## 1 Setting and notation

- Frozen trajectory predictor: AutoBot (UniTraj), trained three times on nuPlan (training seeds 20261006, 20261007, 20261008; "three systems"). The ego vehicle is the prediction target. Loss J is Top-1 ADE over the first 30 output frames (3 s), in mm. [N02]
- The predictor's input holds the 14 nearest context objects. An action a is a single swap: one of the 14 slots is replaced by one of the L_w excluded candidates of window w (14 times L_w actions). S0 is the unmodified input. Each action is one extra forward pass; outputs of S0 and of each swap action (6 modes, 60 frames, mode probabilities) are stored in a ledger for all three systems. [N02]
- Development set ("dev"): 2,915 windows on 40 vehicle-days; 2,455 windows have at least one candidate ("replaceable"). Aggregation is three-level (window, recording, vehicle-day; days equally weighted), gains zero-extended over all 2,915 windows. Bands are nominal 98.75% day-level studentized bootstrap bands. "Three-system average" is the mean of the three systems' points, with the band from the day series averaged over systems. Delta = 3.185 mm is the registered materiality margin. [N02]
- e = S0 Top-1 minus truth (30 by 2). delta_a = Top-1 output under action a minus S0 Top-1. D(a) = J(S0) - J(a). k0 = S0's Top-1 mode index; y0^k = S0's k-th native mode. [N02]
- All policies are nested: five outer folds by day, inner folds for every tuned parameter. Dev truth is read once per system per analysis and logged. [N02]

## 2 Arms (all on dev; exploratory unless stated)

- C-med(P10): a calibration. For each window, the per-frame, per-component median of e over training-day windows in the same speed decile is subtracted from S0 Top-1. Corrected baseline y_c = y0 - e_tilde; residual r = e - e_tilde. One forward. [N03]
- S-PI-med (uncorrected baseline): score each swap by mean|e_tilde| - mean|e_tilde + delta_a| with the same median prior, take the best, act above a nested threshold. [N03]
- R-native: the same prior and score applied to S0's five other native modes instead of swap outputs (one forward). [N03]
- S(F0) (corrected baseline): a ridge regression predicts r from one-forward features F0 (history and S0-output summaries), giving r_hat. Each swap is scored by mean|lambda r_hat| - mean|lambda r_hat + delta_a|; the best is executed above a threshold; alpha, lambda (grid up to 2.0) and the threshold are chosen jointly on inner folds. Its total gain is the C-med gain plus the gain of the chosen action measured on the corrected baseline. [N03]
- CG(F0): one-forward gated correction with the same r_hat: subtract lambda r_hat when a gate score exceeds a threshold. [N03]
- N1 to N6 (F0): six one-forward corrections built from the same r_hat (fixed step along r_hat; clipping; smooth basis; projection on native-mode differences; longitudinal clipping; N6). N6: per speed decile k, v_k is the first right singular vector of the training residual matrix, m_k the median residual size; the correction is (kappa m_k) sign(<r_hat, v_k>) v_k, executed when |<r_hat, v_k>| exceeds a threshold; alpha, kappa and the threshold are tuned on inner folds. N5 and N6 were proposed by outside reviewers before any CL259 result existed. [N03]
- S_perm(F0): S(F0) with another window's r_hat (same fold and speed stratum). S_donor(F0): S(F0) choosing from another window's swap menu. S_dir(F0): S(F0) using the direction of r_hat only. [N03]

## 3 Numbers already in hand

Uncorrected baseline, decomposition of S-PI-med (report CL247 table A4). For the chosen action a, m(a) = argmin_k ADE(output of a, y0^k); Dsw = J(S0) - J(y0^m(a)); Din = J(y0^m(a)) - J(a); Dsw + Din = D(a). "Flip" here means m(a) differs from k0. [C01]

| System | flips among acting windows | U (mm) | Dsw part (mm) | Din part (mm) | Dsw share |
|---|---|---|---|---|---|
| three-system average | 0.1275 | 8.899 [6.131, 11.667] | 4.604 [2.333, 6.875] | 4.295 [2.490, 6.100] | 0.479 |
| 20261006 | 0.1328 | 9.881 [6.452, 13.310] | 6.310 [2.991, 9.629] | 3.571 [1.322, 5.821] | 0.639 |
| 20261007 | 0.1760 | 11.013 [7.990, 14.037] | 6.069 [2.752, 9.385] | 4.945 [2.567, 7.322] | 0.551 |
| 20261008 | 0.0738 | 5.802 [2.880, 8.724] | 1.434 [-0.751, 3.619] | 4.369 [1.820, 6.918] | 0.247 |

The three-system row and the 20261008 row are bound by claims [C02][C03]. S-PI-med acted in 0.842 of all windows. With a mean prior instead of a median prior the three-system figures are 0.2056 flips and a Dsw share of 0.605. The reading written into the CL247 spec before the run was: a flip fraction of at least 50% together with a Dsw share of at least 50% would mean the policy works mainly by promoting another native mode; the observed pair (12.75%, 0.479) does not meet it. [N04]

Same report: C-med(P10) gains 13.656 [7.291, 20.022] over S0; S-PI-med minus C-med is -4.758 [-9.447, -0.068]; R-native(med) gains 4.184 [-3.217, 11.585]; R-native(med) minus S-PI-med is -4.715 [-10.057, 0.627]; R-native(mean) minus S-PI-mean is -6.061 [-9.975, -2.146]. The hindsight-best native mode differs from k0 in 0.644 of windows; native hindsight headroom is 194.369 [176.046, 212.692] against 63.899 [55.390, 72.408] for swaps. [N04]

Corrected baseline, three-system average increments over C-med (report CL259, which reproduces the CL253 arms bit for bit): [C04]

| Arm | increment over C-med (mm) | windows acted (20261006 / 07 / 08) | mean gain on acted windows; win rate |
|---|---|---|---|
| S(F0) | +7.620 [+4.740, +10.500] | 1840 / 1451 / 1360 | +12.446; 56.2% |
| N6(F0) | +5.118 [+2.440, +7.797] | 1525 / 1529 / 1668 | +8.546; 50.1% |
| CG(F0) | +1.703 [-0.454, +3.861] | 370 / 564 / 366 | +8.303; 57.1% |
| N1 to N5 (F0) | +2.008 to +2.115 | 230 to 423 | +14.931 to +18.387; 55.4% to 57.7% |
| S_donor(F0) | +4.381 [+1.814, +6.949] | not listed here | +7.544; 56.1% |
| S_perm(F0) | -0.445 [-1.214, +0.324] | not listed here | -1.176; 48.5% |

The S(F0) and N6 rows are bound by claims [C05][C06]. Paired differences, three-system average: S(F0) - N6 = +2.501 [+0.630, +4.373] [C07] (per system +2.744 [-0.051, +5.538], +3.016 [+0.601, +5.432], +1.744 [-1.026, +4.515]); S(F0) - CG(F0) = +5.916 [+3.452, +8.381] [C08]; S(F0) - S_donor = +3.239 [+0.856, +5.622]; S(F0) - S_perm = +8.065 [+4.974, +11.156]; S_dir - S(F0) = -5.317 [-8.737, -1.898]. [N04]

Selection on both sides, as recorded: N6 is the best of six one-forward corrections seen on dev; S(F0) was run alongside feature sets F1 and F3 after a tuning repair, and with an earlier coupled tuning the selection increment over C-med was +1.04 to +1.30. An earlier design with weaker tuning gave S(F0) - CG(F0) = +0.05. [N04]

## 4 The hypothesis and the earlier critique

H3 as written in our ledger on 2026-11-17: the value of selection beyond correction sits in a minority of windows where the swap makes the Top-1 output jump to (near) another native mode, a discrete change; the many small within-mode shifts are done as well or better by a correction. Its status is "untested". The check written then was: on the corrected baseline, the excess of selection over "correction plus gated correction" inside flip windows; whether the jump is real (does the Top-1 index change, distance to the new mode); S0 probability margin in flip versus other windows; native re-ranking with a probability-margin gate. None of these has been run. [N05]

Round 13 (2026-11-17, GPT side, answer file bound below) was asked about H3 with the uncorrected decomposition only. Its answer, in our paraphrase: H3 does not follow, with four failing steps [C09][C10]: (1) a decomposition against uncorrected S0 does not identify value beyond correction; (2) nearest-mode reassignment does not establish a discontinuous change of the predictor's own mode; (3) the aggregate advantage of C-med does not show that correction wins specifically on within-mode windows; (4) hindsight wrong-mode frequency does not establish S0-only detectability. It gave a one-dimensional example [N05] in which a swap labelled a flip is reproduced exactly by a direct correction of the same size, and said that no output displacement is impossible for an unrestricted correction, so the comparison needs a specified correction family. Its preferred account (80%) was prior-aligned calibration through a discrete menu of displacements, with flips as geometric bookkeeping. It proposed one measurement: V_F = E[1_F {L(B) - L(S0 - p + delta_a)}], where a is the residual-prior selector's action, F its flip indicator, and B is C-med plus an S0-gated residual-prior correction using the same information. At that time the selection increment beyond C-med was +1.04 to +1.30; the CL253 and CL259 numbers of section 3 came later. [N05]

## 5 Two definitions of a flip now in the project

- Definition A (CL247 spec): the chosen action's Top-1 trajectory is nearest (30-frame ADE) to a native mode of S0 other than k0. The 12.75% and 0.479 of section 3 use A. [C11]
- Definition B (frozen Stage 2 registration, item B4): the index of the highest-probability mode in the action's own forward differs from that of S0. [C12][C13]
- How far A and B select the same windows has not been counted. Both are label-free given the chosen action; the count over legal actions can be made on dev without truth. [N06]

## 6 What is stored and what a dev test costs

- Per window, system and arm, the CL259 run stored total gains and an acted flag for every arm of section 3 (three files, 2,915 rows each). It did not store which action S(F0) chose. [N07]
- So the partition of section 7 on dev needs S(F0)'s selection to be re-run, which re-reads dev truth once per system (logged, single pass, readings written beforehand). The swap outputs are in the ledger; no new forward passes or training are needed. [N07]
- A calculation that uses only the stored per-window gains and labels drawn at random (not the real flip labels) [N07] would not need truth.

## 7 The candidate analysis (under consideration, not frozen)

On the corrected baseline, per window: x = total(S(F0)) - total(N6). Windows are split by S(F0)'s action: F (acted, chosen action is a flip), N (acted, not a flip), 0 (did not act; there x = -increment of N6). The three zero-extended parts add up to the +2.501 of section 3. The same split of total(S(F0)) - total(C-med), which adds up to +7.620, would be reported beside it. The intended sentence is of the form "the part of selection's gain that the best tested one-forward correction does not reach is carried mainly by the minority of windows where the Top-1 output flips to another native mode". [N08]

The concern raised inside the project: +2.501 split into parts may leave every part with a band that contains 0, and then the run would have cost a dev truth read without a readable result. [N08]

## 8 Confirmatory reads still ahead (none has been read)

- WOMD, AutoBot, three seeds, one formal read: registered endpoints W4 = N6 - C-eval (primary) and W2 = S(F0) - N6 (key secondary), each read against 0 and a margin with a 95% scenario-bootstrap band; all tuned parameters are re-fitted on WOMD folds. [C14][C15] The coordinator has put a column "ledger row of the chosen action" into the pre-read revision of the reader (pending a disclosure-class confirmation), so a flip split of W2 can be computed after the read. A registration supplement defining that split is to be written and time-stamped before the read. [N09]
- nuPlan held-out set (243 vehicle-days): frozen design reports N6 - C-med as main and S - N6 as key secondary with nominal 98.75% day-level bands; its registration is not drafted yet and the flip split would go into it. [C16][N09]
- The dev result is exploratory. Whatever is written for WOMD and held-out must not assume the dev structure (unit, number of days, flip rate). [N09]

## 9 Questions

Answer each; commit to a ranking or a number where asked; if you think a step of ours fails, say which step. Do not list safeguards or tests beyond what a question asks for. [N10]

1. Take the four failing steps of section 4 one by one. For each: does the candidate analysis of section 7 close it, partly close it, or leave it open, and what single observation would close it? [N10]
2. What should "correction" mean in "value beyond correction" so that the claim is both true to what was run and hard to dismiss? Name the comparator or comparators B you would make primary (N6, CG(F0), C-med, a family maximum, or something else that can be built from stored outputs), say how you would treat the fact that N6 is the best of six on dev, and say whether the comparison should be made on all windows, on S(F0)'s acting windows, or on flip windows only. [N10]
3. Which rival explanations of a positive flip-window excess would remain after your design, and what is the one added arm or statistic, if any, that separates the most damaging one? At most three additions in total, each with the paper sentence it would change. [N10]
4. Write the outcome regions for your primary statistic so that every possible outcome falls into a region with its own paper sentence and next step. Give the statistic, its unit, the aggregation and the level. Say what the "nothing resolved" region should license and how its probability can be reduced before spending the truth read (for example a resolution calculation of the kind in section 6, a different primary statistic, pooling). [N10]
5. Which flip definition, A or B, should the WOMD and held-out registration text use, and what overlap between A and B on dev would change your answer? [N10]
6. Give your probabilities for each outcome region of question 4 on dev, and for the sentence "at least half of S(F0) - N6 is carried by flip windows" holding on WOMD. [N10]
7. List any fact you needed and did not find in this packet, and any number here that looks inconsistent with another. [N10]

## 10 Sources (full paths and digests in the claims block)

Report and spec CL247; report CL245; report CL253; report and spec v1.2 CL259; round 13 packet and answer; frozen Stage 2 registration; WOMD addendum 04 (frozen); exposure design v1.0 (frozen); reader candidate dev34 (two files). [C01][C04][C09][C11][C12][C13][C14][C16][C17][C18][C19][C20]

```claims
C01 | sha | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | feed2fe898243aed02b3c451ed1ba806debdae454c333e0a35fa9b4fc3acbce4
C02 | line | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | 50 | contains "4.604 [2.333, 6.875]"
C03 | line | T5\cl247_bias_audit_native_rerank\REPORT_CL247.md | 53 | contains "1.434 [-0.751, 3.619]"
C04 | sha | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37
C05 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 43 | contains "+7.620 [+4.740, +10.500]"
C06 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 49 | contains "+5.118 [+2.440, +7.797]"
C07 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 188 | contains "+2.501 [+0.630, +4.373]"
C08 | line | T5\cl259_direction_prior_selection_controls\REPORT_CL259.md | 209 | contains "+5.916 [+3.452, +8.381]"
C09 | sha | T5\cl249_external_view_round13_codex\response_codex\RESPONSE_ROUND13.md | eb5db14c35c9a493b8b2ceb7f1f7d2548075a0e648b0e165256985cfd7fe378e
C10 | line | T5\cl249_external_view_round13_codex\response_codex\RESPONSE_ROUND13.md | 3 | contains "decomposition against uncorrected S0 does not identify value beyond correction"
C11 | sha | T5\cl247_bias_audit_native_rerank\SPEC_CL247_v1_0.md | 310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f
C12 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\frozen\cl172_analysis.py | 171 | contains "mode[0]"
C14 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 430 | contains "S(F0) − N6"
C16 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C17 | sha | T5\cl245_selection_after_correction\REPORT_CL245.md | 6d51d5d4cb3ec2529e9e29cda3a70dea1442947b8ee1f785d48c55c19d0398c1
C18 | sha | T5\cl253_swap_information_final_and_cg_f1\REPORT_CL253.md | 45a7877da5dd5fcc331547c113f956865200e2e4a8fe45e67590c86a08f28540
C19 | sha | T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md | bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254
C20 | sha | T5\cl249_external_view_round13_codex\PACKET_ROUND13_v1.md | aad88bcafad816f816856a120227c071fdb06022710b33f19c8e444ad5db7441
N01 | nocode | purpose, status and scope of this consultation packet; no statement about code behaviour
N02 | nocode | setting and notation restated from the CL247 report header, the CL259 report header and the CL247 spec, read on 2026-12-04; definitions of quantities, not assertions about unread code
N03 | nocode | arm definitions restated from SPEC_CL245_v1_0, SPEC_CL247_v1_0 and SPEC_CL259_v1_2 sections 0 to 3, read in full on 2026-12-04
N04 | nocode | numbers transcribed from REPORT_CL247 tables A1, A2, A4, A5 and REPORT_CL259 tables 1.3, 1.4, 2.2, 2.3, 2.5 and REPORT_CL245 summary table, and the ledger entries for H2 and H6 on the tuning history; the reading rule is SPEC_CL247 section 6
N05 | nocode | hypothesis H3 as recorded in the hypothesis ledger, and a paraphrase of RESPONSE_ROUND13 lines 1 to 57
N06 | nocode | the two flip definitions as written in SPEC_CL247 line 21 and Stage 2 registration line 309; the overlap is stated as not yet counted
N07 | nocode | header of the three CL259 per-window result files as listed on 2026-12-04 (totals and acted flags per arm, no chosen-action column), and the reviewer's inference about what a re-run requires
N08 | nocode | description of a candidate analysis and of a concern; a proposal, not a statement about existing code
N09 | nocode | status and plans of the confirmatory reads as recorded in the ledger entries of 2026-12-04 and in the frozen texts bound by C14 to C16; the coordinator's reply was relayed by the owner on 2026-12-04
N10 | nocode | the questions put to the reviewers
```
