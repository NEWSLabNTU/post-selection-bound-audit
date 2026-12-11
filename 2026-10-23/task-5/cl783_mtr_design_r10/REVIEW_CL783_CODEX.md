REVISE

# CL783 independent review before signature

Reviewed candidate `DESIGN_MTR_THIRD_MODEL_20261130_r10_r5.md` (D below), SHA-256 `0151912ba4abf4c6dec4c3750d6a3206b849e9352852428520133a01af480125`. The claims receipt passes for these bytes. The owner should revise before signing. The principal scientific issue is that a packing-dependent change of selected query can alter headroom even when every aligned trajectory is identical.

## Packing and scientific readings

1. **MUST — Give the changed-batch test one verdict.** D:127 makes the ratified S4 text governing. C139:38 requires identical Top-1 indices as well as the coordinate tolerance, and C140:11 adopts S4. D:131 and D:298 explicitly retire its single-sample remedy. D:283 counts a changed Top-1 without failure. Two queries can exchange first place with an arbitrarily small probability change and zero aligned coordinate difference. S4 fails that pair and section 10 accepts it on those facts. Explicitly replace S4(b)'s identity condition as well as its remedy. Preserve the coordinate investigation and failure thresholds, the count of flips, the failed comparison, and the separate repeat-forward and synthetic-input checks.

2. **MUST — Withdraw the cross-model upper bound on headroom and narrow the exact-comparison claim.** D:156 and D:183 say packing cannot produce a tens-of-millimetres change. Under D:283 and D:295, let S0 ADE be 50 mm and let two replacement queries have ADEs of 0 and 100 mm. Keep all coordinates fixed and exchange the two highest scores between packings. With this one replacement, headroom including abstention changes from 50 to 0 mm. The aligned-coordinate difference is zero. The AutoBot numbers at D:183 are observations on AutoBot. At D:181, a common baseline preserves the ranking among replacements but can change the comparison with abstention. At D:156 and D:211, describe the measured difference between the two specified packings for each covered reading. D:283 expressly excludes the noise controls and non-ego arm from exact comparison, and D:297 gives neither minADE@6 nor weighted ADE an a-priori bound. Retain the signed scope and conditions for each bound.

3. **MUST — Resolve an exact tie in the model-output cross-check.** D:166 and D:294 require trajectory equality on every development original and also assign a tie to the lowest original query index. C210:783 and C211:28,46,54 show that the model sorts scores and selects in sorted order without specifying that original-index tie break. Two equally highest queries can have distinct trajectories. A returned highest trajectory can therefore disagree with the correctly stored scientific Top-1. Specify the verdict in this case. For example, require equality at a unique maximum and, on a tie, verify the returned winner is a maximizer and the ledger chose the lowest maximizing index. Keep the NMS identities and order actually returned in each packing.

4. **MUST — Correct the probability-sum argument and the compact-storage fallback.** D:167 says the six retained scores can pass the C215:27 tolerance only through renormalisation. If the omitted 58 probabilities together carry 0.0000005, the six pass unchanged. The declared mode population at D:293 and D:297 supplies the scientific reason for using all 64. Apply the finite and sum checks to that vector and use its original weights. Also retire the D:167 fallback to quantities sufficient for per-mode ADE alone. Identical ADEs can come from trajectories on opposite sides of the target, so those quantities cannot recover the aligned-coordinate difference at D:295. D:293 specifies the required 30-frame xy trajectories, original query order, probabilities and six retained identities in order.

5. **MUST — Apply the missing-state rule before assigning a comparison cell.** D:222 and D:234 place any nuPlan comparison in cell 1 whenever AutoBot's band contains zero. If MTR has an unavailable band or nonfinite point, C305:19 supplies no state and requires reporting the reason without a cell sentence. C305:25–27 would otherwise require printing an MTR state and band that do not exist. Restrict the cell-1 prediction to classifiable pairs after applicable gates.

6. **NIT — Identify where the MTR reading identifiers become binding.** D:287 fixes Delta_MTR as 1% of the mean of the three formal-ledger, day-equal development S0 Top-1 ADEs in mm, locked before either ledger's policy gains. D:210 still describes adoption as pending. D:9 identifies the seed set by reference, while D:261 schedules the MTR reading table for later. Point to the inherited identifiers and say which MTR-specific mapping the later plan supplies. D:263 records a separate pre-label signature for the second-round and noise-control result regions. This review does not close that item.

## Retained operational text and section 11

7. **MUST — Bring the WOMD host and input descriptions up to date.** D:143 still offers copying converted scenes to another host for a WOMD build without restricting this to training inputs. C406:3 requires evaluation shards to stay on 241. D:125 can also be read as describing an evaluation cache containing zero-filled futures, whereas D:310 and C417:10,26 describe 5,858 MTR windows with 14 history, map and identity fields and zero future fields. Identify any predecessor cache explicitly and mark the evaluation-host choice as settled. At the evaluation adapter, supply the five required synthetic inputs in memory. Keep D:124's synthetic-content independence test and D:131's changed-packing test distinct. An output dependent on a future input may reproduce exactly across packings. D:310 places the checks before ledger construction.

8. **MUST — Correct checkpoint evidence timing.** D:243 places the scored checkpoint's per-tensor digests and two copies before launch, while D:130 requires them at checkpoint publication. A checkpoint produced by training has no bytes to hash at launch. Before launch designate the scored run and arrange retention. At publication hash and replicate the actual checkpoint.

9. **MUST — Qualify the effective batch size at the accumulation tail.** D:306 registers 256 samples at every update. Four complete 64-sample micro-batches yield 256. C409:51 gives the UniTraj default and C411 records a trial with 246 micro-batches. Since 246 = 61 × 4 + 2, flushing the final group in such an epoch would update on 128 samples. Dropping an incomplete loader micro-batch (C412:37–39) does not settle this. State 256 per full accumulation group and specify the intended tail treatment if exact equality at every update is part of the registration. C410:36 shows BatchNorm in the polyline encoder. Its statistics use valid encoder rows within each micro-batch, and accumulation does not pool them across four forward passes. C411:36 labels the estimated effect as a judgment. Disclosure suffices for the configuration; a claim of measured equivalence would require evidence.

10. **MUST — Limit crosswalk provenance to the implementation checked.** D:309 permits the Methods to attribute singleton retention to the original MTR implementation. C416:9,23 accepts retaining the code and explicitly leaves equivalence to the official MTR repository unverified. Write “the UniTraj MTR preprocessing rule” now. This preserves the decision and needs no additional measurement.

## Supported decisions

D:279–302 binds the insert to signed Wayformer Amendment 03 r10 and resolves its internal reference to section 10.2. The separate ledgers, each ledger's own selected Top-1 for e(a), same-query coordinate and e6 comparisons, minADE@6 on each actual retained set, and full-vector probability-weighted ADE are coherent. The old candidate table is expressly retired at D:190. Coordinate failure retains the comparison for investigation and gives the owner authority over any change to formal packing. The certificate ledger cannot become the formal ledger through that failure.

D:306's scheme 乙 is supported by C406:3 and C407:25–37. The reported 0.432 MB per sample and 2.80 ms per sample with eight workers are compression and warmed-cache decoding measurements under that gate. They support the specified choice of 768 polylines, LZF and the trial configuration. They do not measure a scientific endpoint or cold-storage throughput. D:307's 21 history and 60 future frames are supported by C414:40, C419:12 and the owner's C406:3 ruling. The Wayformer WOMD module remains a draft. D:308's adapter removes the unsupported LambdaLR logging keyword within the fit path (C412:14,51 and C413). Its equivalence claim applies to that keyword change at a fixed training configuration. No additional label access or pre-signature performance measurement is needed for those disclosures.

## Read record

Read the dispatch, candidate D, signed Wayformer amendment text and MTR insert r5 in full, and compared D with the r9 design. Checked the dispatch and candidate claims receipts. The additional evidence files opened are listed below by candidate claim ID and workspace-relative path. C408, C415 and C418 refer to paths already listed.

- C139 — `cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md`
- C140 — `cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md`
- C210 — `cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py`
- C211 — `cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\motion_utils.py`
- C215 — `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_01.md`
- C305 — `cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r2.md`
- C307 — `cl692_rulings_direction_reading\RULINGS_2026-11-28_1051_direction_reading.md`
- C405 — `cl779_wayformer_amendment_03_packing\SIGNATURE_2026-11-30_0129_WAYFORMER_AMENDMENT03_r10.md`
- C406 — `cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md`
- C407 — `cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md`
- C409 — `cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml`
- C410 — `cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR_utils.py`
- C411 — `cl722_mtr_trial_dispatch\GATE_CL722_PHASE_C_AND_RECOMMENDATION.md`
- C412 — `cl722_mtr_trial_dispatch\GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md`
- C413 — `cl447_wayformer_train_h5_build\remote\ssh142_log\0073_10.2.15.142\stdout.txt`
- C414 — `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md`
- C416 — `cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md`
- C417 — `cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md`
- C419 — `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md`
- C420 — `cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md`
