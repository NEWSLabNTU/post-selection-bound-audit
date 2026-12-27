# Registration supplement (candidate for owner signature): NDPNet WOMD first read. Five endpoint-error aggregates (descriptive)

Tier 3 - if this text is wrong, the five aggregates of the NDPNet WOMD first read are written under a wrong definition or are lost, and the main read per seed is not repeatable; recovered by an owner ruling.
Action: none
Kind: supplement

Written 2026-12-23 11:22 by the mainline session (Claude chat), at the coordinator's request, for the owner's signature before the NDPNet WOMD first read [N01]. It follows Part B of the MTR WOMD registration supplement [C02].

This page registers. It releases nothing: implementation acceptance, the first-read release and label access keep their separate approvals [N01].

## 1 What is added, and what is unchanged

- On 2026-12-23 the owner agreed to add endpoint-error aggregates to the NDPNet WOMD first read; his words were "终点误差：要加" [C01].
- Why before the read: the NDPNet reader and entry compute no endpoint error and keep no future trajectory, so these values cannot be formed afterwards [C47][C03].
- The fields and their definitions are those of section 1 of the AutoBot WOMD reader amendment 02 r5 [C04][C05], as in Part B of the MTR page [C02]. The 3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error, in mm [C06].
- Unchanged: every element of contract R3 [C07]. W4 stays the primary endpoint and W2 the key secondary endpoint, both on ADE, with their states and the scale Delta_W [C08][C09][C10].
- On this page the letter L is the registered number of outside candidates of a scene. It is not the projection statistic L [N02].

| Field | Scene-level quantity, reduced with equal scene weights within a seed |
|---|---|
| E_FDE | The FDE of S0 for every final scene, scenes with L = 0 included [C11] |
| H_FDE | max(0, FDE(S0) − the lowest FDE) over the legal replacement set; zero where there is no positive legal opportunity, L = 0 included [C12] |
| Hdel_FDE | The nonnegative best FDE gain over the policy-legal deletion set at L ≥ 1; zero at L = 0, where no deletion is evaluated [C13] |
| W4_FDE | FDE(C-eval) − FDE(N6), with the N6 already selected on ADE [C14] |
| W2_FDE | FDE(N6) − FDE(S(F0)), with the S(F0) already selected on ADE [C15] |

- H_FDE and Hdel_FDE select their winners afresh in FDE and never reuse the ADE winner [C16].
- W4_FDE and W2_FDE use the scene roster, arm decisions, fold and fallback choices, passing seeds and weights of their ADE comparisons [C17]. Nothing is refitted and nothing is reselected for them [N02].

## 2 NDPNet substitutions and scope

1. Top-1 is the first maximum of each input's stored scores, as contract R3 defines it for this model [C18].
2. Frame 30 is the last of the 30 scored frames, raw frame 50 [C19].
3. W4_FDE and W2_FDE are the companions of W4 and W2 on the main prior view F0-29, the view on which the contract fits all dependent arms [C20]. No endpoint companion is computed for the weight-six sensitivity view [N02].
4. The fields are computed on the seed's main ledger, inside its first truth read [C21]. Contract R3 holds no certificate ledger [N03], so each field has one value per seed.
5. E_FDE, H_FDE and Hdel_FDE are computed for every seed of the three registered seeds [C45][N02]. For a seed that fails the usability gate they are archived in the private record under that disposition; they are not interpreted, not pooled and not printed among the readings [C22][C23][N02]. W4_FDE and W2_FDE exist for passing seeds alone [C17].
6. Pooled value of a field: the equal-weight mean over the passing seeds when at least two pass, with the two-of-three label when two pass [C44][N02]. With fewer than two passers there is no pooled value [N02]. The AutoBot amendment pools W4_FDE and W2_FDE alone [C24]; pooling E_FDE, H_FDE and Hdel_FDE is an addition of this page, as at MTR [C02][N02].

## 3 Uncertainty

- Per seed and field: point, mm, count of supporting scenes, and the cross-scene standard error the amendment defines [C25].
- One addition, absent from the AutoBot amendment and the same as at MTR: each seed stores, for each field, the 2,000 replicate means given by the first 2,000 rows of the shared scene-draw matrix [C26][C02][N02].
- The pooled 95% band is the 0.025 and 0.975 quantiles of the passing seeds' average of those replicate means [N02][N04]. The passing seeds share the draw rows and the ordered scene roster, so this average is the replicate mean of the within-scene seed average, the order the contract prescribes [C27][N05].
- One ordered roster is required. If the passing seeds and the joint step do not all hold the same ordered scene list, the field has no pooled point and no pooled band, and the reason is written [C28][C29]. Each seed's own values stay [N02].
- The pooled rows carry point, mm, support and the band, and no standard error [N02]. The AutoBot amendment computes no resampling for these fields, and its pooled rows carry no standard error [C30][C31].

## 4 Reading

- The five fields have no A to E state, no threshold, no comparison with Delta_W and no scored forecast entry [C32][N02]. W1 to W4 and their states are unchanged [N02].
- They are printed as a descriptive table beside the ADE rows [N02].

| Pooled band of W4_FDE or W2_FDE | Wording the paper may use |
|---|---|
| Wholly above zero | "the endpoint companion is positive (descriptive)" [N02] |
| Contains zero | "the endpoint companion is unresolved (descriptive)" [N02] |
| Wholly below zero | "the endpoint companion is negative (descriptive)" [N02] |
| Unavailable | Reported as unavailable, with the reason [N02] |

None of these wordings replaces or qualifies a registered ADE state [N02].

## 5 Retention and failure

- No FDE of a single scene or of a single action, and no endpoint residual, is written to any record [C33][C34].
- The replicate means stay in the seed's private record. They do not enter the joint product and are not exported [N02].
- For a field whose non-zero scene values number 2,000 or fewer on known scenes, the replicate means determine those scene values [N06]. They are therefore kept under the protection of the labels, in the private record alone [N02].
- A cell supported by four or fewer scenes has its point, standard error and replicate means suppressed [C35][N02].
- A failure of this computation changes no other product and asks for no second read [C36].

## 6 Implementation

- The executor writes the programme under section five of the coordinator's dispatch [C37][C46]. It is an added module of the entry; the reader is not changed [C38]. For point, support, standard error, pooling and the band it calls the registered functions the MTR programme uses [C39].
- When this page was written no NDPNet programme for these fields had been delivered, and the writer has read none [N07]. Acceptance of the programme is the coordinator's and is not given by this page [N01].
- If the delivered programme departs from this page, this page governs, and the departure is reported to the owner before the read [N02].

## 7 Known at registration

- The AutoBot WOMD pooled points of W4_FDE and W2_FDE and the Wayformer WOMD Top-1 FDE of S0 and S are known to the writer [C40]. The AutoBot nuPlan held-out descriptive Top-1 FDE points are known to the writer [C41].
- The writer knows the ADE readings of W4 and W2 of AutoBot and Wayformer on WOMD [C42][C43]. It also knows DenseTNT's, which are internal to the owner's account and are not stated on this page [N08].
- No NDPNet value from the first read exists: by the coordinator's message of 2026-12-23 the first read is in preparation and is not released [N01]. No MTR value of these fields exists [N01]. The writer has seen no DenseTNT value of these fields [N08].
- The owner's own knowledge declaration is completed in the signing record [N01].

## 8 Writer's forecast, unscored, written before any NDPNet value exists

Pooled W4_FDE band wholly above zero: 0.60 [N09]. Pooled W2_FDE point positive: 0.50 [N10]. Reason: the AutoBot WOMD pooled W4_FDE point is positive [C40]; on ADE, W4 is positive at AutoBot WOMD and at Wayformer WOMD [C42]; on ADE the W2 point is positive at Wayformer WOMD, and the W2 band includes zero at AutoBot WOMD [C43]. Both probabilities also reflect DenseTNT's internal ADE readings, which this page does not state [N08].

## 9 Signature

The owner signs the SHA-256 of this file after the gate has filled the time [N01]. The signing record carries the knowledge declaration [N01]. Until then nothing on this page is registered [N01].

```claims
C01 | ruling | T5\cl1329_keyan11\ORDER_OWNER_T1_PREP_FDE_20261223.md | 10 | contains "终点误差：要加"
C02 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C03 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 33 | contains "读完就补不回来"
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C05 | line | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 9 | contains "the signed amendment r5"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 12 | contains "3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error"
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 56 | contains "W4 = gain(N6)"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 57 | contains "W2 = gain(S)"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 61 | contains "Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm"
C11 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 18 | contains "for every final scene, including scenes with L=0"
C12 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 19 | contains "over the existing legal replacement set, with abstention and zero extension"
C13 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 20 | contains "The nonnegative best FDE gain over the existing policy-legal deletion set"
C14 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 32 | contains "FDE(C-eval) − FDE(N6)"
C15 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 33 | contains "FDE(N6) − FDE(S(F0))"
C16 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 22 | contains "Select the oracle winners afresh in FDE"
C17 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 28 | contains "Each uses its corresponding ADE comparison's scene roster"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 26 | contains "Native Top-1 is the first maximum of each action's stored scores"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "score only raw21"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 29 | contains "fit all dependent arms on this fixed main view"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "Each seed's first truth read computes the main-ledger readings"
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 22 | contains "Failed seeds' error-class summaries retain the existing archive-only disposition"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 59 | contains "none gives gates and archive-only errors"
C24 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 51 | contains "with the two pooled rows in the joint products table"
C25 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 41 | contains "Report the cross-scene standard error in mm"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 60 | contains "PCG64 seed 20261115, first 2000 rows for base quantities"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 60 | contains "Scenario-wise seed average before resampling"
C28 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 35 | contains "A mismatch blocks the aggregate"
C29 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 56 | contains "窗口清单不同就不出合并值"
C30 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 24 | contains "Use a separate descriptive FDE reduction without bootstrapping"
C31 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 45 | contains "The pooled rows contain no standard-error field or numerical bound field"
C32 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 37 | contains "The report receives no new state"
C33 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 49 | contains "add zero per-action FDE columns"
C34 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 53 | contains "只算汇总，不写任何逐窗或逐动作的终点误差"
C35 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 41 | contains "four or fewer distinct scenes"
C36 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 55 | contains "出错只记缺，主表照常走"
C37 | sha | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | fac015c031ce7d783d1a0f76c1c7dbdfde7067b36fa42f1cf59dc929e797d4c1
C38 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 55 | contains "读本不改，在入口加一个模块"
C39 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 56 | contains "都调用 MTR 用的那几个登记函数"
C40 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 208 | contains "AutoBot WOMD 的终点 W4、W2 合并点为"
C41 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "Top-1 FDE 为 +3.127"
C42 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 43 | contains "15.406 [13.006, 17.788]"
C43 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 45 | contains "1.209 [−0.574, 3.071]"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 59 | contains "exactly two give statements over those two"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 62 | contains "Scope is the three registered seeds 20261006/20261007/20261008"
C46 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 58 | contains "登记补充由主线总表写，负责人签"
C47 | line | T5\cl1338_ndp_t1_prep\DISPATCH_NDP_T1_PREP_20261223.md | 51 | contains "NDPNet 的读本和入口都没有算终点误差"
N01 | nocode | Role, purpose and status stated by the coordinator's message that the owner pasted on 2026-12-23 11:01
N02 | nocode | New text of this supplement; it describes no existing code
N03 | nocode | The writer searched contract R3 for the word certificate on 2026-12-23 and found no occurrence
N04 | nonvalue | 95%,0.025,0.975 | Quantile levels of a 95 per cent band; a definition, not a result
N05 | nocode | Derived by the writer: linearity of the scene mean
N06 | nocode | Derived by the writer: 2,000 linear equations with known integer weights fix at most 2,000 unknown scene values
N07 | nocode | Statement by the writer about its own reading
N08 | nocode | Statement by the writer about its own knowledge: it holds the DenseTNT ADE readings inside the owner's account, for the internal board alone; no DenseTNT value is stated on this page
N09 | nonvalue | 0.60 | Forecast probability written by the writer before any NDPNet value exists
N10 | nonvalue | 0.50 | Forecast probability written by the writer before any NDPNet value exists
```
