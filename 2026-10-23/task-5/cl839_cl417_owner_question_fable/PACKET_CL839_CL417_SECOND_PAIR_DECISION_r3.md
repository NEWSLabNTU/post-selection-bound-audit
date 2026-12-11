# CL839 consultation packet: after a failed positive control, should the second exposure pair be trained now, and should the development evaluation wait for it?

Tier 1 - if this is wrong we lose about two GPU-days and up to three calendar days, or we spend a one-shot development read on a weak basis; recovered by the owner's ruling, since nothing here reads a development label.
Action: none
Written 2026-12-01 13:15 by the coordinating reviewer session, at the owner's request [N01]. Replaces the same-named files without suffix and with _r2, both refused by the commit gate and never sent [N01]. Self-contained [N01]. The owner wants an independent recommendation grounded in the research as a whole rather than in this one experiment [N01]. Answer in English or Chinese [N01].

## 0 What is asked

The owner must choose what to do next with one side experiment (called CL417, the "exposure test") after its pre-registered positive control failed. The choice is mainly whether to train a second pair of models now. Section 6 lists the options without order; section 7 holds the questions. Please weigh the value of each option for the paper against its cost in time and compute, given the state of the whole project in section 1. [N01]

## 1 The research and where this experiment sits

- **The paper.** An audit of "oracle agent-selection headroom" in trajectory prediction. A predictor such as AutoBot or Wayformer takes a fixed number K of surrounding agents. Swapping or deleting input agents with hindsight of the true future can lower the error a lot ("oracle headroom"). The paper asks how far that headroom indicates gains a decision-time policy can realise, and explains where the hindsight gains come from. Target venues: ICML or NeurIPS. The owner describes time as tight. [N02]
- **Results that already exist (nuPlan, AutoBot, development split, three seeds)** [N02]. A sign theorem plus measurement: every positive-gain deletion has a positive projection by construction (D ≤ g), and about 92% of harmful deletions are flagged by the window's own realised error direction (L ≈ 0.918) [N02]. A placebo-truth control: ratios about 0.78 for swaps and deletions [N02]. Pre-registered history-only policies have been fitted and scored on the development split [N02].
- **Lines still running or pending, all competing for the same people and cards.** Noise controls on AutoBot nuPlan (truth read not yet done); a planted-signal sensitivity control; Wayformer development scoring; MTR training on nuPlan and WOMD; DenseTNT and NDPNet on WOMD not started; the confirmation (held-out) read is a separate, later, one-time step. [N02]
- **Servers.** 241 (two RTX 5090, shared with other lab users) trained the CL417 pair. 142 (A100) runs Wayformer seed 3 and MTR work. 118 (two RTX 4090) is planned for MTR on WOMD. Whether a 241 card is free for two more 100-epoch runs has not been checked for this packet. [N02]
- **What CL417 asks** (frozen design section 0): on nuPlan AutoBot, when a group of vehicle IDs and their development dates are jointly deleted from training, how do native Top-1 ADE and the post-hoc improvement room change on the same development windows? It exists because all 14 development vehicle IDs also appear in training, and 13 shared dates touch 14 development vehicle-days, so a referee can ask whether train–development overlap shapes the development findings. [C01]
- **What the paper may write from CL417's development read** (frozen rule T2) [C02]: point values and nominal bands in mm [C02]; a direction only when the band strictly excludes 0 [C02]; never "negligible", "no exposure effect", equivalence or an overall finding [C02]. Δ is only the precision target [C02].

## 2 The design facts that matter here

- Two arms, same seed 20261007, same 139-day training pool [C01]. M_X deletes all 21 training days of the X vehicles (12, 16, 17, 26, 38) plus one Y-vehicle day [C03]; M_Y deletes all 21 training days of the Y vehicles (35, 47) plus two X-vehicle days [C01]. 97 days are seen by both arms, all on other vehicles [N03]. Retained samples 529,498 and 526,206 [N03]; data order and step counts differ [N03].
- Paired daily difference d = J(M_X) − J(M_Y) on the same windows, J = native Top-1 ADE in mm; Y days enter with sign flipped. e_X, e_Y are the block means, e = (e_X + e_Y)/2, δ = (e_X − e_Y)/2; studentised day bootstrap band ("D5"). Development blocks: X 16 days, Y 10 days. [C01][N03]
- Precision rule T3: if the first pair's development e(J) band half-width w exceeds Δ = 3.1852 mm, one more pair with seed 20261008 and the same deletion lists is trained [C04]. Under the frozen design T3 is the sole trigger for it [C04]. If the second pair is available, the two pairs are combined on common windows with equal seed weight per day [C01]; they share the same development days, so day count does not double [C01]. If the combined half-width still exceeds Δ, the result is written as "precision target not reached with 16/10 design days and two seed pairs", and no third pair is trained [C05].

## 3 The positive control and its result

- Signed before any label was read: on the deleted vehicle-days' own training windows (X 19 days, Y 20 days, 12,940 windows), each arm has seen one block and not the other. Pass required the e(J) band lower end > 0 and both e_X(J) > 0 and e_Y(J) > 0. On failure: audit block mapping, pairing and ledgers; if clean, record, hold development unlocks, owner rules. Registered paper sentence on failure: none. [C06]
- Result, from training labels, recomputed independently by two reviewer sessions [C07][C08]:

| J, mm | point | nominal band |
|---|---|---|
| e_X | 14.372 | 8.424 to 19.597 |
| e_Y | −7.478 | −10.810 to −4.622 |
| e | 3.447 | 0.238 to 6.451 |
| δ | 10.925 | 7.709 to 13.952 |

- Verdict: FAIL (e_Y ≤ 0). M_X has higher error on 16 of 19 X days and 18 of 20 Y days. Leaving out any one vehicle or date keeps e between 1.56 and 4.47 mm and e_Y between −8.07 and −6.69 mm. The descriptive H and Hdel versions of e have bands that include 0. [C07][C09][N03]
- Clustering: a leave-one-vehicle-out jackknife over the 7 vehicles gives SE(e) ≈ 2.09 mm (e/SE ≈ 1.65), against 1.52 mm from the day formula [C08][N04]; the Y block has two vehicles in total, so this is coarse [N04].
- Audits found no defect [C10]: every window checked by sample key against the two frozen training manifests bound to the arms' launch records, with a relabelled-window counter-example refused [C10]; targets read after a bit-wise history check through the same file handle had passed [C10]; ledger headers bound to checkpoint digests [C10]; step counts 413,700 and 411,100 equal 100 × ⌈retained/128⌉ for each arm [N03].

## 4 Arithmetic that holds whatever is done next

- Under the registered additive decomposition, e_X = m + τ_X and e_Y = −m + τ_Y, so δ = m + (τ_X − τ_Y)/2 and e cancels m. m (a model-wide difference) has not been measured; δ is not m. [C01][N04]
- τ̂_X + τ̂_Y = e_X + e_Y = 6.894 mm for any estimate of m [C07][N04], while the lower-side distances of the two block bands already sum to 9.279 mm [C07][N04], so no measurement of m can make both per-block effects exclude 0 [N04].
- A second pair on the same windows can show whether a positive e recurs under a different training path (the rival the registration names: a training-path difference that happens to align with the blocks). It cannot remove vehicle clustering, because the vehicles and days are the same. [C06][N04]

## 5 Costs and probabilities

- One arm: M_X ran about 52 h (187,436 s), M_Y about 38.5 h, both with other users sharing the card. A pair in parallel on two free cards: about 2 days. [C11][C12]
- Training-window ledger for one pair: 13 h 48 min last time; scoring about 40 min. [C13][N03]
- Chance that T3 triggers the second pair anyway (planning simulation from the training-window day variances, development 16/10 days, 300 draws each): 0.32, 0.64, 0.82, 0.93 for a development-to-training variance ratio of 0.6, 0.8, 1.0, 1.2. Training-window variance includes memorisation that development windows lack, so the ratio is unknown. Not a calibrated forecast. [C14]
- The training-window effect itself (e ≈ 3.4 mm) is about the size of Δ; on development windows neither arm saw the samples, so the effect there is plausibly smaller. [C07][N04]

## 6 Options (no order of preference)

- **A. Development now; the second pair if and when T3 triggers** [N04]. Record FAIL with full disclosure [N04]; release walk-through and the development read proceed under the frozen rules [N04]; the second pair is trained after the first pair's recorded half-width triggers it [N04]. Cost: no extra compute now [N04]. Consequence: if T3 triggers, the final result waits for the second pair's training after the trigger [N04].
- **B. Train the second pair now, repeat the positive control on its training windows, and let the development read wait for that result** [N04]. Needs a signed amendment: frozen recipe, first completed run used, development scoring of the second pair still conditional on T3, and the reading of the repeated control (with the next step for each outcome) fixed before its labels [N04]. Cost: about 2 days of two cards plus about 15 h [N04]; development read delayed accordingly [N04].
- **C. Train the second pair now, but do not gate the development read on it** [N04]. Same amendment conditions for training [N04]; development proceeds as in A [N04]; the repeated control on the second pair's training windows is optional and descriptive [N04]. Cost: two cards for about 2 days, spent even if T3 never triggers [N04].
- **D. Do not read development for CL417** [N04]. Report the training-window positive control and its failure as a limitation of the exposure analysis [N04]; spend no more compute on CL417 [N04].
- **E. Anything else you judge better.** [N04]

## 7 Questions

1. Given the whole project in section 1, how important is CL417's development read to the paper, and what is the cost of each option measured against the main lines it competes with?
2. Which option do you recommend, and why? Name the main risk of your choice and the evidence that would change your mind.
3. If you recommend training the second pair now (B or C), what specifically does that information buy for the paper that A does not, given T2's limits on what the development read may say?
4. If you recommend B, what should the repeated control's decision rule be, and what does each outcome lead to?

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 171 | contains "没有暴露效应"
C03 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 111 | contains "X 的全部 21 个训练车日"
C04 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 173 | contains "3.1852250056378315 mm"
C05 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 198 | contains "未达精度目标"
C06 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C07 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\READOUT.json | c6de4fbc8c73c6690286fbbc13a36b0b92374ad57399e62cf8c52239b1b3b545
C08 | sha | T5\cl826_cl417_pc_train_scoring\run_02\terminal_products\241\score\J_daily_tables.json | 36ed15623a97197ddc5667d59d915e9f76b8b452ebc43efe0477f995c6f41f70
C09 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C10 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C11 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\terminal.json | 93ff114e4ec731db44c1f4c8ae07762eb1945202e931aa1c222d23096f85ffd0
C12 | sha | T5\cl834_cl417_pc_fail_consult\REVIEW_CL834_ANSWERS.md | e933104d1ec6f52832b9e170994e74d4ce2e4509addaa9007a3cc136ed0fba0c
C13 | sha | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md | 0e6f6b1f5fb765e1470b4eecdd451b30b4db7c9f9422d9faaabff896458b447f
C14 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate.stdout.txt | 0ca1008c3316601099383f6c0b6a25af3713453508a963ff9d201c547c49c275
N01 | nocode | framing of the question put to the consultant; no statement about code
N02 | nocode | summary of the project's state from the owner's research records and the coordinating session's notes; not re-verified line by line in this packet
N03 | nocode | facts quoted from the gate records and reports bound above; no new claim about code
N04 | nocode | arithmetic derived from the bound numbers, option descriptions and cost estimates; no statement about code
```
