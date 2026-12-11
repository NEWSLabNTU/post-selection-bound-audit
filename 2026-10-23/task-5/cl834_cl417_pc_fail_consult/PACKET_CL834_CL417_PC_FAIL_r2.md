# CL834 consultation packet r2: a failed positive control in a data-deletion ("exposure") experiment for trajectory prediction

Tier 1 - if this is wrong we lose a sound basis for the owner's ruling on whether the development-set evaluation may proceed; recovered by a further round before any development label is read.
Action: none
Written 2026-12-01 12:25. Replaces r1 (26fac90a…, not sent; pre-send review found two substantive gaps [C16]). Self-contained: every fact below is quoted or paraphrased from the files named in the claims block. Answer in English or Chinese.

## 1 The experiment

- Two AutoBot trajectory-prediction models ("arms") were trained from the same seed (20261007) on the same nuPlan training pool of 139 vehicle-days [C17][N01]. Each arm deletes the union of "all training days of the block's vehicles" and "all training days on any of the block's development dates" [C18][N01]. M_X deletes all 21 training vehicle-days of vehicles 12, 16, 17, 26, 38 (block X) plus 2021.06.14_veh-35, a Y-vehicle day (22 days) [C19][N01]. M_Y deletes all 21 training vehicle-days of vehicles 35, 47 (block Y) plus 2021.06.28_veh-26 and 2021.06.28_veh-38, two X-vehicle days (23 days) [C20][N01]. So no X or Y vehicle has a training day seen by both arms, and 97 of the 139 days were seen by both arms (all of them other vehicles) [N01]. Retained training samples: M_X 529,498, M_Y 526,206; epoch-100 checkpoints at step 413,700 (M_X) and 411,100 (M_Y); data order and update steps therefore differ between the arms [C21][C22][N01].
- The quantity is J = native Top-1 ADE per evaluation window, in mm [C01].
- Paired daily difference d = Q(M_X) − Q(M_Y) on the same windows; days are averaged with recordings weighted equally; Y-block days enter with their sign flipped, so a positive value always means "the arm that did not train on this block has the higher error" [C01][C02].
- Contrasts: e_X = mean over X days; e_Y = mean over sign-flipped Y days; e = (e_X + e_Y)/2; δ = (e_X − e_Y)/2. Interval ("D5 band"): studentised day bootstrap, 9,999 redraws, nominal 95%, at least 5 valid days per block, SE² = (s²_X/n_X + s²_Y/n_Y)/4 for e [C01][C02].
- Registered decomposition: if day difficulty is additive, pairing is by window, the model-wide difference is m and there is no further model-by-block interaction, then e_X = m + τ_X, e_Y = −m + τ_Y, δ = m + (τ_X − τ_Y)/2 [N01]; e cancels m [C03][N01]. With an extra model-by-block interaction h_X, h_Y, e retains (h_X − h_Y)/2 [C23][N01]. The registration allows e_X and e_Y to have opposite signs on the development set [C01][N01].
- Development evaluation (not yet run, no development label read): X block 16 days, Y block 10 days [C01]. Precision rule T3: if the first pair's e(J) band half-width w exceeds Δ = 3.1852250056378315 mm, one further pair with seed 20261008 is trained; only T3 can trigger that pair [C04][C05].

## 2 The positive control (signed before any label was read)

- Windows: the arms' common eligible training windows on the deleted vehicle-days themselves (X 19 days, Y 20 days; the three days deleted from both arms, 2021.06.28_veh-26, 2021.06.28_veh-38 and 2021.06.14_veh-35, are excluded). Here each arm has seen one block and not the other, so a deletion effect should appear [C06].
- Pass rule: e(J) band lower end strictly > 0 AND e_X(J) > 0 AND e_Y(J) > 0. The two point conditions were added to catch a reversed block mapping, which can let one block carry the average above 0 [C06].
- The registration names its cost: with equal block effects τ, the points are τ + m and τ − m, so when |m| ≥ τ one block is ≤ 0 even when the effect is real; on failure, audit block mapping, pairing and ledgers; if all three are clean, record the result, hold development unlocks and wait for the owner's ruling [C06][C07].
- On a pass the paper may write: for this pair of fits, on each block's common training windows, the arm that kept the block has lower mean native Top-1 ADE than the arm that deleted it, and the block-balanced band is above 0. On a failure the registered paper sentence is "none" [C06][C07]. The registration names one rival it cannot separate: with a single pair of fits, a training-path difference between the arms (different batch sequences and step counts) may align with the blocks by chance; the paper sentence is therefore limited to "this pair" [C24][N01].

## 3 Result (training labels only [C09]; the reviewer recomputed every number independently and matched to the last bit; bands rounded outward) [C09]

| contrast (J, mm) | point | band |
|---|---|---|
| e_X | 14.372 | 8.424 to 19.597 |
| e_Y | −7.478 | −10.810 to −4.622 |
| e | 3.447 | 0.238 to 6.451 |
| δ | 10.925 | 7.709 to 13.952 |

The registration also prints two descriptive quantities on the same windows, not used for the verdict [C25][N01]: H and Hdel, in mm, extracted by the registered code from the same scored outputs.

| contrast | H point | H band | Hdel point | Hdel band |
|---|---|---|---|---|
| e_X | 8.267 | 5.092 to 11.510 | 2.946 | 0.935 to 5.600 |
| e_Y | −6.357 | −9.187 to −3.001 | −1.321 | −3.426 to 0.702 |
| e | 0.955 | −1.207 to 3.233 | 0.812 | −0.611 to 2.389 |
| δ | 7.312 | 5.122 to 9.405 | 2.133 | 0.739 to 3.748 |

- Common valid days X 19, Y 20; 12,940 windows; 12,190,177 scored actions per arm [C08][C09].
- Window-weighted mean J: X block M_X 427.26 vs M_Y 412.00; Y block M_X 428.17 vs M_Y 420.78. M_X is worse on 16 of 19 X days and 18 of 20 Y days [C09].
- Omitting any one vehicle or any one date: e(J) stays within 1.56 to 4.47 mm, e_Y(J) within −8.07 to −6.69 mm [C10].
- Day standard deviations of the J day table: X 11.67 mm, Y 6.41 mm; training-window half-width w_train = 3.106 mm [C11].
- Verdict under the signed rule: FAIL (e_Y ≤ 0).

## 4 Audits done

- Block mapping: a script checked every window by sample key against the two frozen training manifests bound to the arms' launch records: X-block windows absent from M_X's manifest and present in M_Y's, Y the reverse [N01]; a window relabelled from Y to X was refused [C12][N01].
- Pairing [C08]: training targets were read through the bound reader only after a bit-wise comparison of 10 history fields for all 12,940 windows through the same open file handle; the target hand-off was verified per window by digest and H5 group [C08].
- Ledgers: both ledger headers bound to the arms' checkpoint digests; a swapped-arm input was refused; action counts equal the frozen ledger build [C08].
- Rehearsal before labels: synthetic inputs with per-day noise through the same code gave PASS for (+2,+2), FAIL for arms swapped and for (+3,−1); a copy of the day-table code without the Y sign flip turned (+3,−1) into PASS and (+2,+2) into FAIL [C08].

## 5 Options under discussion (listed without order of preference)

- **A.** Record FAIL; take the registered "audit clean" branch; attribute the failure to the named |m| ≥ τ case (an inference: τ_X and τ_Y are not measured); do not measure m; proceed to the release walk-through for the development evaluation, labelled a concession. Cost: no further compute. Risk: the release rests on e(J) alone plus the direct audits; per-block effects stay unmeasured, and the paper departs from the registered "none" for a failed control if it writes the e(J) sentence [C07][N01].
- **B.** Record FAIL; estimate m on days seen by both arms (necessarily other vehicles, up to 97 days) and report bands for τ_Y = e_Y + c (coefficients 0, 1, 1 on the X, Y and shared-day tables) and τ_X = e_X − c (1, 0, −1), with the day-selection rule and both contrasts fixed before any label and disclosed as added after the failure; either in parallel with the release walk-through or before it. Cost: about 14 h of ledger building plus scoring for a build of the size used here, 39 vehicle-days (the last ran 13 h 48 min) [C13][N01]. Risk: m on other vehicles may differ from m on the X and Y vehicles; with τ about 3.4 mm the τ_Y band may still contain 0 [N01].
- **C.** Anything else you think is better.

Draft disclosure text (written for the case that the e(J) sentence is used; assess it under any option):

> On the deleted vehicle-days' own training windows, the block-balanced contrast e(J) between the two arms was 3.45 mm (nominal D5 band 0.23 to 6.46 mm), in the direction of higher error for the arm that did not train on the block. The pre-registered positive-control criterion also required both per-block contrasts to be positive, and it was not met: e_X(J) = 14.37 mm and e_Y(J) = −7.48 mm. The two arms differed by a model-wide margin (δ = 10.93 mm, band 7.70 to 13.96 mm); under the design's additive decomposition, a model-wide difference larger than the exposure effect makes one per-block contrast negative even when the effect is real, a case named in the registration. Block membership, window pairing and ledgers were audited directly and found consistent. We report the positive control as not met and proceed to the development evaluation as a disclosed deviation. The result concerns this single pair of fits; the band covers day-to-day variation, not retraining variation.

## 6 Development precision (inference, no development data)

Using the training-window J day tables as the variance source, normal day values, block day counts 16 and 10, variances drawn from their posterior and the same band code, the share of simulated half-widths above Δ was 0.32, 0.64, 0.82 and 0.93 for a development/training variance ratio of 0.6, 0.8, 1.0 and 1.2 (300 draws each); plug-in half-width at ratio 1 is 3.63 mm [C14]. If w > Δ triggers the second pair, the first pair's result is labelled provisional, even when its band lies entirely on one side of 0, and the two pairs are combined on their common windows with equal seed weights per day [C05][C26][N01]. Training one pair is two 100-epoch runs of about 411,000 to 414,000 steps each; their wall-clock time is not in the files listed here [N01]. Training-window variance includes the arms' memorisation of seen samples, which development windows lack; development days also hold different numbers of windows.

## 7 Questions

1. Is there any pipeline fault, or any explanation other than a model-wide difference with |m| ≥ τ, that would produce this pattern (e_X 14.4, e_Y −7.5, e band above 0, δ 10.9) and that the audits in section 4 do not exclude? If so, name the check that separates it.
2. Which of A, B or C would you choose, and why? For B, how likely is the τ_Y band to exclude 0, and what would each outcome let the paper say?
3. Is the draft disclosure text accurate and complete? Does it overstate anything, or omit something a careful referee would require?
4. Given section 6, is the precision estimate sound? The frozen design lets only T3 trigger the 20261008 pair [C04], so it cannot start before the first pair's development half-width is computed and sealed. Would training that pair earlier under a signed amendment (its development scoring still only if T3 triggers [C05]) change the design's inference in any way, and would you recommend it?

```claims
C01 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C02 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\d5.py | 99 | contains "signed[block][day] = float(-mean if block =="
C03 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "δ = m + (τ_X − τ_Y)/2"
C04 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 54 | contains "只有 T3 可触发 20261008 一对"
C05 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 188 | contains "追加 20261008 一对"
C06 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C07 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 47 | contains "审计无缺陷：结果照记，dev 解锁暂停，等负责人裁定"
C08 | sha | T5\cl826_cl417_pc_train_scoring\GATE_CL826_TRAIN_POSITIVE_CONTROL.md | 723206dc7cca5a872e4435417f6e55e5d7b6e1ad04ef7d1223021b2613d0da27
C09 | sha | T5\cl826_cl417_pc_train_scoring\gate_recompute\recompute.stdout.txt | d6e806908485c4296534c40181fb8d7c92c603cc43118dd7072c89932f23cdb7
C10 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C11 | output | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate.stdout.txt | regex ^TRAIN .*"sd": \[11.66 | exactly 1
C12 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 49 | contains "expected = {block: False, other: True}"
C13 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md | 15 | contains "于台北时间 2026-11-30 16:18:13 启动，于 2026-12-01 06:06:40 退出"
C14 | output | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate.stdout.txt | regex ^SIM .*"p_w_over_delta": 0.82 | exactly 1
C16 | sha | T5\cl834_cl417_pc_fail_consult\fable\PRESEND_REVIEW.md | 06db5e41d9f263ce0ee93f8894635bcb06b0893544b9e13fc5c983db84f254cb
C17 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 17 | contains "139"
C18 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 107 | contains "该块任一 dev 日期的全部训练车日"
C19 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 111 | contains "2021.06.14_veh-35"
C20 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 112 | contains "2021.06.28_veh-26、2021.06.28_veh-38"
C21 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\check_membership_241.py | 14 | contains "529498"
C22 | line | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\REPORT_CL799_TRAIN_WINDOW_LEDGERS.md | 23 | contains "M_X 步 413,700，M_Y 步 411,100"
C23 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 135 | contains "额外原向交互 h_X、h_Y 会给 e 留下 (h_X − h_Y)/2"
C24 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 20 | contains "单对拟合的训练路径差异"
C25 | line | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | 28 | contains "H、Hdel 用同一套"
C26 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 159 | contains "追加成功后的两对"
N01 | nocode | design facts and audit descriptions quoted from the registered documents and the reviewer gate record; not new claims about code
C15 | exec | T5\cl826_cl417_pc_train_scoring\gate_recompute\estimate_dev_halfwidth.py | 05cabaffc42e87600b908d49d7e46c17c6e1fbb272370ed3fbd81502d64b68a0
```
