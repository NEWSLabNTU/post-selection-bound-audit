# Registration supplement (candidate for owner signature): MTR WOMD first read. Part A, projection–sign extension site S7. Part B, five endpoint-error aggregates. Part C, certificate-side readings not computed

Tier 3 - if this text is wrong, a reading of the MTR WOMD first read is written under a wrong definition or is lost, and the single evaluation read per seed is not repeatable; recovered by an owner ruling.
Action: none
Kind: supplement

Written 2026-12-22 22:46 by the mainline session (Claude chat), at the coordinator's request, for the owner's signature before the MTR WOMD first read [N01]. It replaces the unsigned earlier text of this file, which held Part A alone [N01].

This page registers. It releases nothing: implementation acceptance, the first-read release and label access keep their separate approvals [N01].

## A. Projection–sign extension site S7

### A1 What is added, and what is unchanged

- Added: site S7 of the projection–sign analysis, in the manner in which contract R3 added S5 and S6 [C01][C02].
- Unchanged: every registered element of the projection–sign addendum v0.10, of the signed MTR plan and its Annex W, and of every other registration [C03][C04][C05].
- Why it is needed: Annex W imports the MTR projection definitions of §3.1 but names no WOMD site, and the sites listed in the frozen addendum are S1 to S4 [C06][C07][C23].

### A2 Site

S7: MTR, WOMD evaluation set, seeds 20261006, 20261007 and 20261008. It is an architecture-secondary extension site, not an original confirmatory site. Its site index is 7 [C02][N02]. MTR's nuPlan development and held-out rows, already registered in the plan §3.1, are not numbered by this page [C28].

S7 is not an independent sample of scenes. S1, S5, S6 and S7 are all read on the WOMD evaluation set [C07][C44][C43]. They are different predictors on one evaluation set, and the paper does not count them as independent replications [N02]. The addendum makes the corresponding statement for S2 and S3 [C42].

### A3 Definitions

The quantities e, δ, D, g, B, L and K, the 1 mm bands and the bound g − B ≤ D ≤ g are those of addendum v0.10, unchanged [C03].

MTR substitutions. Items 1 to 4 are taken from the signed plan §3.1; items 5 to 7 follow the addendum and contract K5; items 8 to 10 are new text of this page [N02].

1. Primary reading. For S0 and for each deletion separately, take the trajectory with the lowest realised ADE among that input's actual retained six. An exact tie goes to the lowest raw query ID [C08].
2. This tie rule replaces the addendum's rule at S7 and at no other site [N02]. The addendum keeps the probability winner on an exact tie; at MTR the probability winner is taken over all 64 queries and can lie outside the retained six [C09][C10][C06].
3. Switch means a changed raw ID, not a changed returned position. Whether a selected ID left or entered the other input's retained set is recorded and reported beside the switch split [C08].
4. Top-1 companion. The probability winner over the full 64 queries, ties to the lowest raw ID, for the native and the edited input [C10][C24]. It is the addendum's Top-1 version with this winner [C25].
5. Population. The formal ledger; every deletion in every eligible window [C11][C29]. The certificate ledger is not used [N02].
6. Donors. The donor windows are the model's actual item 12a draws; no new draw is made [C36][C37]. Each of the two versions uses the donor window's own S0 error direction of that version [N02]. The analysis recomputes the digest of the donor sequence, and the analysis fails for that seed if it differs from the digest item 12a recorded [C38].
7. Bootstrap: 1000 draws, SeedSequence([20261122, 35, 7]), reinitialised for each seed [C46][N02].
8. Not computed at S7, and written as absent in the output: (a) the fixed6 entry and (b) the replace group of the CL474 companion table [C12]; (c) that table's two movement columns, magnitude_motion and sign_motion [C35]. The signed plan defines the MTR projection quantities for S0 and for each deletion; it defines neither a replacement entry nor a fixed-mode entry [C08][C31][N02]. The movement columns average the displacement over six index-matched modes [C34], and at MTR each input returns its own six raw IDs [C33]. For (a) the omission is a choice of scope and not a technical limit: the 64 raw-query trajectories of each forward are stored [C33], so an entry on a fixed raw query could be defined [N02]. This page relies on the stay and switch split, with the membership counts of item 3, to separate deletions that keep their raw query from those that change it [N02].
9. The tier reading of section A4 attaches to the primary reading. The Top-1 companion is a secondary statistic and is reported without a tier [C25][C32].
10. Outputs are summaries structured as the S1 rows with the site name and site index replaced [C84]. A cell supported by four or fewer scenes keeps its identification and suppression metadata and no value [C47]. No scene key and no action key is exported [C39].

### A4 Readings and sentences

- Seed rule as S1: site values and readings need at least two seeds that pass the usability gate [C48]; a site with two passers carries the two-of-three label [C48]; one passer gives that seed's values and no reading [C48].
- Tiers unchanged: L ≥ 0.80, 0.50 ≤ L < 0.80, L < 0.50, with the registered seed qualifier and the suppression and unavailable rules [C14][C49][N05].
- Sentence form: the contract's extension-site template with the model name replaced, "On the WOMD evaluation set, the MTR architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})" [C30][N05].
- K, p, the switch split, the donor comparison and the descriptive intervals are reported for S7 as the addendum's section 3 defines them, with the addendum's sentence K for a site that has a site value [C32][C40].
- S7 adds one row to the addendum's table. Sites are read separately and never pooled. S7 is printed whatever its outcome [C41][C15].

| Outcome at S7 | Sentence the paper may write | Effect on the main line |
|---|---|---|
| Top tier | The template above with its first clause, printing L [N02] | None; S1 stays the confirmatory WOMD site [C07] |
| Middle tier | The template with its second clause, printed with the switch and membership split [N02] | None |
| Bottom tier | The template with its third clause, printed with the same split [N02] | The sign pattern is reported as not recurring at this architecture [N02] |
| Unavailable | "At the MTR extension site, the reading is unavailable (reason)" [N02] | None |

### A5 Discipline for the read

- Computed inside the single authorised evaluation read per seed, from the formal ledger and in-memory truth [C16][C26].
- A failure of this computation does not stop the host's registered endpoints. There is no re-read without a ruling [C16].
- Future coordinates and per-frame error vectors are not persisted [C13].
- Before the read, the code is run through the formal entry on synthetic data to the three-seed joint status "complete" [C17].
- The writer read the implementer's candidate programme for this site while checking items 1 to 8 [C45]. Acceptance of that programme is the coordinator's and is not given by this page [N01].

### A6 Known at registration

- S1 (AutoBot, WOMD) has been read: L = 0.893, in the top registered tier [C18][C19]. Within S1, L is 0.952 without a switch and 0.188 with one [C20][C21].
- The AutoBot development value and the descriptive held-out value are known to the writer; both are in the cited reading record [C22].
- S6 (DenseTNT): the joint reading returned with status complete on 2026-12-22, by the executor's administrative record, and its result file is in the restricted account [C27]; the writer has not opened that file and has seen no S6 value [N03]. S5 (NDPNet) has not been read [N03].
- MTR WOMD: per the coordinator's dispatch the first read is not yet released; the writer has not verified server state [C17].
- The owner's own knowledge declaration is completed in the signing record, as for Signature B [C05].

### A7 Writer's forecast, written before any MTR WOMD value exists

Top tier 0.55, middle tier 0.37, bottom tier 0.08 [N04]. Reason: at S1 the switched actions are 7.7% of the harmful deletions [N06]. With the S1 group values held fixed, L leaves the top tier once that share passes about 20% [N07], and MTR's retained six change membership between inputs [N02].

## B. Five endpoint-error aggregates (descriptive)

### B1 What is added

- On 2026-12-22 the owner agreed to add endpoint-error companions to the MTR WOMD first read [C50].
- The fields and their definitions are those of section 1 of the AutoBot WOMD reader amendment 02 r5 [C51][C52]. The 3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error, in mm [C53].
- In Part B the letter L is the registered number of outside candidates of a scene. It is not the statistic L of Part A [N02].

| Field | Scene-level quantity, reduced with equal scene weights within a seed |
|---|---|
| E_FDE | The FDE of S0 for every final scene, scenes with L = 0 included [C54] |
| H_FDE | max(0, FDE(S0) − the lowest FDE) over the legal replacement set; zero where there is no positive legal opportunity, L = 0 included [C55] |
| Hdel_FDE | The nonnegative best FDE gain over the policy-legal deletion set at L ≥ 1; zero at L = 0, where no deletion is evaluated [C56] |
| W4_FDE | FDE(C-eval) − FDE(N6), with the N6 already selected on ADE [C57] |
| W2_FDE | FDE(N6) − FDE(S(F0)), with the S(F0) already selected on ADE [C58] |

- H_FDE and Hdel_FDE select their winners afresh in FDE and never reuse the ADE winner [C59].
- W4_FDE and W2_FDE use the scene roster, arm decisions, fold and fallback choices, passing seeds and weights of their ADE comparisons [C60]. Nothing is refitted and nothing is reselected for them [N02].

### B2 MTR substitutions and scope

1. Top-1 is the probability winner over all 64 raw queries, ties to the lowest raw ID [C24].
2. The five fields are computed on the formal ledger alone [N02]. Annex W's dual computation names descriptive readings [C61]; this page excepts the five fields from it, and no certificate-side value of them exists [N02].
3. E_FDE, H_FDE and Hdel_FDE are reported for every seed, with a failed seed's values archived and not interpreted [C62]. W4_FDE and W2_FDE are reported for passing seeds [C60].
4. Pooled value of a field: the equal-weight mean over the passing seeds when at least two pass, with the two-of-three label when two pass. With fewer than two passers there is no pooled value [N02].

### B3 Uncertainty

- Per seed and field: point, mm, count of supporting scenes, and the cross-scene standard error the amendment defines [C63].
- One addition at MTR, absent from the AutoBot amendment: each seed stores, for each field, the 2,000 replicate means given by the first 2,000 rows of the shared scene-draw matrix [C64][N02].
- The pooled 95% band is the 0.025 and 0.975 quantiles of the passing seeds' average of those replicate means [N02][N08]. The passing seeds share the draw rows and the ordered scene roster, so this average is the replicate mean of the within-scene seed average, the order Annex W prescribes [C65][N09].
- A roster that differs between passing seeds gives no pooled band [N02].
- The AutoBot amendment computes no resampling for these fields [C66][C67]. AutoBot's rows therefore carry points and standard errors, and MTR's pooled band has no AutoBot counterpart [N02].

### B4 Reading

- The five fields have no A to E state, no threshold, no comparison with Delta_MTR_W and no scored forecast entry [C68][N02]. W1 to W4 and their statuses are unchanged [N02].
- They are printed as a descriptive table beside the ADE rows [N02].

| Pooled band of W4_FDE or W2_FDE | Wording the paper may use |
|---|---|
| Wholly above zero | "the endpoint companion is positive (descriptive)" [N02] |
| Contains zero | "the endpoint companion is unresolved (descriptive)" [N02] |
| Wholly below zero | "the endpoint companion is negative (descriptive)" [N02] |
| Unavailable | Reported as unavailable, with the reason [N02] |

None of these wordings replaces or qualifies a registered ADE status [N02].

### B5 Retention and failure

- No FDE of a single scene or of a single action, and no endpoint residual, is written to any record [C69][C13].
- The replicate means stay in the seed's private record. They do not enter the joint product and are not exported [C70][N02].
- For a field whose non-zero scene values number 2,000 or fewer on known scenes, the replicate means determine those scene values [N10]. They are therefore held under the protection of per-action scalars [N02].
- A cell supported by four or fewer scenes has its point, standard error and replicate means suppressed [N02].
- A failure of this computation changes no other product and asks for no second read [C71].

### B6 Known at registration

- The AutoBot WOMD pooled points of W4_FDE and W2_FDE and the Wayformer WOMD Top-1 FDE of S0 and S are known to the writer [C72]. The AutoBot nuPlan held-out descriptive Top-1 FDE points are known to the writer [C73].
- No MTR value of these fields exists. The writer has seen no DenseTNT and no NDPNet value of these fields [N03].

### B7 Writer's forecast

Pooled W4_FDE band wholly above zero: 0.70 [N11]. Pooled W2_FDE point positive: 0.50 [N12]. Reason: the W4 endpoint points are positive in both cells known to the writer [C72][C73], and the sign of W2 on ADE differs between predictors [N02].

## C. Certificate-side readings that the first-read programme does not compute

### C1 Fact

- Annex W imports the computation on both ledgers for the policy, component and descriptive readings of the main ego ledger [C61][C74].
- On the certificate ledger the first-read programme computes the four endpoints W1 to W4 with bands, differences and statuses [C75]. Its certificate journal keeps policy losses for five fixed columns [C76].
- It computes no certificate-side value for the arms C(F0), CG(F0), N1 to N5, S_donor, M1 and M2, and none for item 12a [C77]. These arms and item 12a are registered items of Annex W [C78][C79].
- These values cannot be obtained after the read [C77].

### C2 Disposition proposed for the owner's signature

1. They are not computed. The accepted scoring programme is not changed before the first read [N02].
2. The formal-ledger values of these arms and of item 12a are the registered readings; the formal ledger's primacy is the imported rule [C80].
3. The paper states that the certificate-side comparison is unavailable for these arms and for item 12a. It makes no statement that the two packings agree for them [N02].

### C3 Label-free bound reported in their place

- After the read, and with no label access, a bound on the difference between the two ledgers is computed for each of these readings from the two stored prediction ledgers [N02].
- The bound holds an arm's formal correction vectors, acts and choices fixed [C81]. The loss of a trajectory then changes by at most the mean displacement between the two ledgers' predictions of that trajectory; this is the triangle inequality on which the imported bounds rest [C82].
- Per scene: an arm that corrects the native output is bounded by the S0 displacement; a contrast of two such arms by twice that displacement; S_donor by the S0 displacement plus the largest displacement over the legal replacements; the numerator and the denominator of an item 12a ratio likewise [N09].
- It is reported in mm with equal scene weights and is named a bound. It is not a certificate-side comparison, and it lies outside the a-priori-bound scope of Amendment 03 [C83].

## D. Signature

The owner signs the SHA-256 of this file after the gate has filled the time [N01]. The signing record carries the knowledge declaration [N01]. Until then none of Parts A, B and C is registered [N01].

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 74 | contains "sites S5/S6 bound in K5"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4"
C03 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C04 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C06 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "native-mode placebo and projection use §3.1's adopted per-use definitions, including the independent no-action baseline when outside the six"
C07 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 65 | contains "choose the lowest realized ADE among the retained six, ties by lowest raw ID"
C09 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 67 | contains "The probability winner is retained on an exact ADE tie; otherwise the first argmin is used."
C10 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 66 | contains "Use probability winner q(a) over Q."
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 74 | contains "All-deletions primary population, not only replacement-eligible"
C12 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 114 | contains "{top1, min6, fixed6} × {delete, legal_delete, replace}"
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "Do not persist future coordinates or per-frame error vectors."
C14 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 86 | contains "L ≥ 0.80"
C15 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 96 | contains "Sites are read separately, never pooled, and all are reported."
C16 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 190 | contains "A failure of this addendum's computation does not stop the host's registered endpoints."
C17 | sha | T5\cl1334_first_read_fields\SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md | adc438b67339471d1d741c1bfc451296f7b325e92bba66f38a25dbca99e181b4
C18 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 95 | "L": (0\.\d+) | 0.893 | point | mean-of-ratios
C19 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 1308 | contains "L>=0.80"
C20 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 106 | "L": (0\.\d+) | 0.952 | point | mean-of-ratios
C21 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 116 | "L": (0\.\d+) | 0.188 | point | mean-of-ratios
C22 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 66 | contains "三系统点值 0.916"
C23 | sha | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 58 | contains "q(a) is argmax probability over Q, with exact ties broken by lowest raw ID"
C25 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 108 | contains "L and K with the probability winner in place of the best mode"
C26 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "computes all quantities inside the single read per seed, from the formal ledger and in-memory truth"
C27 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 21 | contains "projection (status and presence only)"
C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "Publish separately named MTR development and MTR held-out rows"
C29 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 70 | contains "Primary: rows with"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 91 | contains "On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that"
C31 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 65 | contains "For S0 and each deletion separately use R(a)"
C32 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 98 | contains "## 3 Secondary statistics"
C33 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward"
C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | 28 | contains "motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | 118 | contains "magnitude_motion=pooled_spearman(np.abs(d), m)"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u])"
C37 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 109 | contains "SeedSequence([20261118,12,z,int(a.lex)])"
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "donor-sequence digests recorded by item 12 and by the hook as for S1"
C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "no scene or action key export"
C40 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 130 | contains "K (each site with a site value)"
C41 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 119 | contains "A separate main-text table"
C42 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 140 | contains "S2 and S3 together are one independent sample"
C43 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 273 | contains "Use the registered evaluation shard population and eligible ego-centered scenes"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set"
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection33.py | 338d81198c1af8cb51d4a05799109606f3808c4da2b01ab393a0cbe1ae8735a1
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed"
C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "cells with 4 or fewer supporting scenes keep identifying and suppression metadata"
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Seed rule as S1: site values and readings exist with at least two passers"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "plus the registered seed-tier discordance qualifier and suppression/unavailable rules"
C50 | ruling | T5\cl1334_first_read_fields\OWNER_FDE_AGGREGATES_20261222.txt | 6 | contains "要"
C51 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C52 | line | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 9 | contains "the signed amendment r5"
C53 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 12 | contains "3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error"
C54 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 18 | contains "for every final scene, including scenes with L=0"
C55 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 19 | contains "over the existing legal replacement set, with abstention and zero extension"
C56 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 20 | contains "The nonnegative best FDE gain over the existing policy-legal deletion set"
C57 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 32 | contains "FDE(C-eval) − FDE(N6)"
C58 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 33 | contains "FDE(N6) − FDE(S(F0))"
C59 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 22 | contains "Select the oracle winners afresh in FDE"
C60 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 28 | contains "Each uses its corresponding ADE comparison's scene roster"
C61 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "covers main ego-ledger oracle, policy/component, theta, descriptive"
C62 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 22 | contains "Failed seeds' error-class summaries retain the existing archive-only disposition"
C63 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 41 | contains "Report the cross-scene standard error in mm"
C64 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 341 | contains "Preserve the original items 1–8 at 2,000 scene draws, PCG64(20261115), common index rows across fits"
C65 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 309 | contains "Average the three gains within each scene, then resample scenes"
C66 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 24 | contains "Use a separate descriptive FDE reduction without bootstrapping"
C67 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 35 | contains "it adds no resampling or interval"
C68 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 37 | contains "The report receives no new state"
C69 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 49 | contains "add zero per-action FDE columns"
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint34.py | e8be40eaf2c0a668f063136ac56ebcf4d304a06be49543c114ab50b3ec487755
C71 | sha | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
C72 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 208 | contains "AutoBot WOMD 的终点 W4、W2 合并点为"
C73 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "Top-1 FDE 为 +3.127"
C74 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "The exact comparison covers every registered first-round reading"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | 93 | contains "C 对 F 的四个终点：两带、差、状态"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 53 | contains "fixed_columns=['C_eval','N6','S','S0','C_train']"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | 96 | contains "其余描述臂、第 12a 项的 C 侧数值"
C78 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 288 | contains "Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se"
C79 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 285 | contains "Carry donor/sign/rotation placebo constructions"
C80 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 64 | contains "The formal ledger remains the registered reading in every analysis and in every selection"
C81 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "formal choices/support fixed for certificate sensitivities and no certificate refit"
C82 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 41 | contains "the bounds follow from the triangle inequality"
C83 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 28 | contains "No other reading has an a-priori bound under sections 4 and 5"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "structured as S1's rows 273–286 with the site name and site_index replaced"
N01 | nocode | Role and purpose stated by the coordinator's messages that the owner pasted on 2026-12-22
N02 | nocode | New text of this supplement; it describes no existing code
N03 | nocode | Statement by the writer about its own reading; the NDPNet status is from the executor's report of 2026-12-22 21:50, which the writer read at that time
N04 | nonvalue | 0.55,0.37,0.08 | Forecast probabilities written by the writer before any MTR WOMD value exists
N05 | nonvalue | 0.80,0.50 | Registered tier lines quoted from the addendum line cited as C14
N06 | nonvalue | 7.7% | Computed by the writer from the S1 file: 1899.33 of 24803.67 harmful deletions are switched
N07 | nonvalue | 20% | Computed by the writer: (0.9515 - 0.80) / (0.9515 - 0.1881) with the S1 group values
N08 | nonvalue | 95%,0.025,0.975 | Quantile levels of a 95 per cent band; a definition, not a result
N09 | nocode | Derived by the writer: linearity of the scene mean, and the triangle inequality for the mean of norms
N10 | nocode | Derived by the writer: 2,000 linear equations with known integer weights fix at most 2,000 unknown scene values
N11 | nonvalue | 0.70 | Forecast probability written by the writer before any MTR value of these fields exists
N12 | nonvalue | 0.50 | Forecast probability written by the writer before any MTR value of these fields exists
```
