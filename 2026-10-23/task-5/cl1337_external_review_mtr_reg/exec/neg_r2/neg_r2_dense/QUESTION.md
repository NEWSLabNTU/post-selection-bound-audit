# Review request: one registration page and the documents it cites

Please answer the two questions below, using only the materials in this message.

1. Is there any sentence on the page that contradicts the source it cites? Quote the sentence and the source line.
2. Under Annex W, the projection–sign addendum v0.10, contract rows K4 and K5, and reader amendment 02 r5: is there a registered element that the page should state and does not? Name the element, its source line and why it applies here.

Then list which materials, if any, you would still need in order to answer these two questions.

## How the materials are given

- "The page" is document D1. Its bracketed tags such as [C08] or [N02] refer to rows of the claims block at the end of D1. A row "Cnn | line | FILE | n | contains "TEXT"" states that line n of FILE contains TEXT. A "value" row reads a number from line n of FILE with the regular expression given. A "ruling" row binds a line of a record of the owner's words. A "sha" row binds a whole file by its SHA-256. "nocode" and "nonvalue" rows are the writer's own explanations. FILE paths start at T5, the project folder on the writer's workstation.
- Documents D1 to D6 are given in full. Every line carries its line number in that file, then " | ", then the line itself.
- Paths on the remote servers have been replaced by "[server path]". Nothing else in D1 to D6 has been changed.
- For each other file that a claim row of D1 binds by line, an excerpt gives the bound line and up to two lines before and after it, in the same numbered form. Some excerpts give the bound line alone.
- Files that a claim row of D1 binds only by SHA-256 are listed at the end by name and digest, followed by any file whose bound line is not included. Their content is not included.

## Materials

===== D1 BEGIN: registration page | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | SHA-256 275fcb6611548dd9ed81251b08afa6060ddb9e9c09d5f5fb9e5d81ccc4d802ed | 265 lines =====
   1 | # Registration supplement (candidate for owner signature): MTR WOMD first read. Part A, projection–sign extension site S7. Part B, five endpoint-error aggregates. Part C, certificate-side readings not computed
   2 | 
   3 | Tier 3 - if this text is wrong, a reading of the MTR WOMD first read is written under a wrong definition or is lost, and the single evaluation read per seed is not repeatable; recovered by an owner ruling.
   4 | Action: none
   5 | Kind: supplement
   6 | 
   7 | Written 2026-12-22 22:46 by the mainline session (Claude chat), at the coordinator's request, for the owner's signature before the MTR WOMD first read [N01]. It replaces the unsigned earlier text of this file, which held Part A alone [N01].
   8 | 
   9 | This page registers. It releases nothing: implementation acceptance, the first-read release and label access keep their separate approvals [N01].
  10 | 
  11 | ## A. Projection–sign extension site S7
  12 | 
  13 | ### A1 What is added, and what is unchanged
  14 | 
  15 | - Added: site S7 of the projection–sign analysis, in the manner in which contract R3 added S5 and S6 [C01][C02].
  16 | - Unchanged: every registered element of the projection–sign addendum v0.10, of the signed MTR plan and its Annex W, and of every other registration [C03][C04][C05].
  17 | - Why it is needed: Annex W imports the MTR projection definitions of §3.1 but names no WOMD site, and the sites listed in the frozen addendum are S1 to S4 [C06][C07][C23].
  18 | 
  19 | ### A2 Site
  20 | 
  21 | S7: MTR, WOMD evaluation set, seeds 20261006, 20261007 and 20261008. It is an architecture-secondary extension site, not an original confirmatory site. Its site index is 7 [C02][N02]. MTR's nuPlan development and held-out rows, already registered in the plan §3.1, are not numbered by this page [C28].
  22 | 
  23 | S7 is not an independent sample of scenes. S1, S5, S6 and S7 are all read on the WOMD evaluation set [C07][C44][C43]. They are different predictors on one evaluation set, and the paper does not count them as independent replications [N02]. The addendum makes the corresponding statement for S2 and S3 [C42].
  24 | 
  25 | ### A3 Definitions
  26 | 
  27 | The quantities e, δ, D, g, B, L and K, the 1 mm bands and the bound g − B ≤ D ≤ g are those of addendum v0.10, unchanged [C03].
  28 | 
  29 | MTR substitutions. Items 1 to 4 are taken from the signed plan §3.1; items 5 to 7 follow the addendum and contract K5; items 8 to 10 are new text of this page [N02].
  30 | 
  31 | 1. Primary reading. For S0 and for each deletion separately, take the trajectory with the lowest realised ADE among that input's actual retained six. An exact tie goes to the lowest raw query ID [C08].
  32 | 2. This tie rule replaces the addendum's rule at S7 and at no other site [N02]. The addendum keeps the probability winner on an exact tie; at MTR the probability winner is taken over all 64 queries and can lie outside the retained six [C09][C10][C06].
  33 | 3. Switch means a changed raw ID, not a changed returned position. Whether a selected ID left or entered the other input's retained set is recorded and reported beside the switch split [C08].
  34 | 4. Top-1 companion. The probability winner over the full 64 queries, ties to the lowest raw ID, for the native and the edited input [C10][C24]. It is the addendum's Top-1 version with this winner [C25].
  35 | 5. Population. The formal ledger; every deletion in every eligible window [C11][C29]. The certificate ledger is not used [N02].
  36 | 6. Donors. The donor windows are the model's actual item 12a draws; no new draw is made [C36][C37]. Each of the two versions uses the donor window's own S0 error direction of that version [N02]. The analysis recomputes the digest of the donor sequence, and the analysis fails for that seed if it differs from the digest item 12a recorded [C38].
  37 | 7. Bootstrap: 1000 draws, SeedSequence([20261122, 35, 7]), reinitialised for each seed [C46][N02].
  38 | 8. Not computed at S7, and written as absent in the output: (a) the fixed6 entry and (b) the replace group of the CL474 companion table [C12]; (c) that table's two movement columns, magnitude_motion and sign_motion [C35]. The signed plan defines the MTR projection quantities for S0 and for each deletion; it defines neither a replacement entry nor a fixed-mode entry [C08][C31][N02]. The movement columns average the displacement over six index-matched modes [C34], and at MTR each input returns its own six raw IDs [C33]. For (a) the omission is a choice of scope and not a technical limit: the 64 raw-query trajectories of each forward are stored [C33], so an entry on a fixed raw query could be defined [N02]. This page relies on the stay and switch split, with the membership counts of item 3, to separate deletions that keep their raw query from those that change it [N02].
  39 | 9. The tier reading of section A4 attaches to the primary reading. The Top-1 companion is a secondary statistic and is reported without a tier [C25][C32].
  40 | 10. Outputs are summaries structured as the S1 rows with the site name and site index replaced [C84]. A cell supported by four or fewer scenes keeps its identification and suppression metadata and no value [C47]. No scene key and no action key is exported [C39].
  41 | 
  42 | ### A4 Readings and sentences
  43 | 
  44 | - Seed rule as S1: site values and readings need at least two seeds that pass the usability gate [C48]; a site with two passers carries the two-of-three label [C48]; one passer gives that seed's values and no reading [C48].
  45 | - Tiers unchanged: L ≥ 0.80, 0.50 ≤ L < 0.80, L < 0.50, with the registered seed qualifier and the suppression and unavailable rules [C14][C49][N05].
  46 | - Sentence form: the contract's extension-site template with the model name replaced, "On the WOMD evaluation set, the MTR architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})" [C30][N05].
  47 | - K, p, the switch split, the donor comparison and the descriptive intervals are reported for S7 as the addendum's section 3 defines them, with the addendum's sentence K for a site that has a site value [C32][C40].
  48 | - S7 adds one row to the addendum's table. Sites are read separately and never pooled. S7 is printed whatever its outcome [C41][C15].
  49 | 
  50 | | Outcome at S7 | Sentence the paper may write | Effect on the main line |
  51 | |---|---|---|
  52 | | Top tier | The template above with its first clause, printing L [N02] | None; S1 stays the confirmatory WOMD site [C07] |
  53 | | Middle tier | The template with its second clause, printed with the switch and membership split [N02] | None |
  54 | | Bottom tier | The template with its third clause, printed with the same split [N02] | The sign pattern is reported as not recurring at this architecture [N02] |
  55 | | Unavailable | "At the MTR extension site, the reading is unavailable (reason)" [N02] | None |
  56 | 
  57 | ### A5 Discipline for the read
  58 | 
  59 | - Computed inside the single authorised evaluation read per seed, from the formal ledger and in-memory truth [C16][C26].
  60 | - A failure of this computation does not stop the host's registered endpoints. There is no re-read without a ruling [C16].
  61 | - Future coordinates and per-frame error vectors are not persisted [C13].
  62 | - Before the read, the code is run through the formal entry on synthetic data to the three-seed joint status "complete" [C17].
  63 | - The writer read the implementer's candidate programme for this site while checking items 1 to 8 [C45]. Acceptance of that programme is the coordinator's and is not given by this page [N01].
  64 | 
  65 | ### A6 Known at registration
  66 | 
  67 | - S1 (AutoBot, WOMD) has been read: L = 0.893, in the top registered tier [C18][C19]. Within S1, L is 0.952 without a switch and 0.188 with one [C20][C21].
  68 | - The AutoBot development value and the descriptive held-out value are known to the writer; both are in the cited reading record [C22].
  69 | - S6 (DenseTNT): the joint reading returned with status complete on 2026-12-22, by the executor's administrative record, and its result file is in the restricted account [C27]; the writer has not opened that file and has seen no S6 value [N03]. S5 (NDPNet) has not been read [N03].
  70 | - MTR WOMD: per the coordinator's dispatch the first read is not yet released; the writer has not verified server state [C17].
  71 | - The owner's own knowledge declaration is completed in the signing record, as for Signature B [C05].
  72 | 
  73 | ### A7 Writer's forecast, written before any MTR WOMD value exists
  74 | 
  75 | Top tier 0.55, middle tier 0.37, bottom tier 0.08 [N04]. Reason: at S1 the switched actions are 7.7% of the harmful deletions [N06]. With the S1 group values held fixed, L leaves the top tier once that share passes about 20% [N07], and MTR's retained six change membership between inputs [N02].
  76 | 
  77 | ## B. Five endpoint-error aggregates (descriptive)
  78 | 
  79 | ### B1 What is added
  80 | 
  81 | - On 2026-12-22 the owner agreed to add endpoint-error companions to the MTR WOMD first read [C50].
  82 | - The fields and their definitions are those of section 1 of the AutoBot WOMD reader amendment 02 r5 [C51][C52]. The 3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error, in mm [C53].
  83 | - In Part B the letter L is the registered number of outside candidates of a scene. It is not the statistic L of Part A [N02].
  84 | 
  85 | | Field | Scene-level quantity, reduced with equal scene weights within a seed |
  86 | |---|---|
  87 | | E_FDE | The FDE of S0 for every final scene, scenes with L = 0 included [C54] |
  88 | | H_FDE | max(0, FDE(S0) − the lowest FDE) over the legal replacement set; zero where there is no positive legal opportunity, L = 0 included [C55] |
  89 | | Hdel_FDE | The nonnegative best FDE gain over the policy-legal deletion set at L ≥ 1; zero at L = 0, where no deletion is evaluated [C56] |
  90 | | W4_FDE | FDE(C-eval) − FDE(N6), with the N6 already selected on ADE [C57] |
  91 | | W2_FDE | FDE(N6) − FDE(S(F0)), with the S(F0) already selected on ADE [C58] |
  92 | 
  93 | - H_FDE and Hdel_FDE select their winners afresh in FDE and never reuse the ADE winner [C59].
  94 | - W4_FDE and W2_FDE use the scene roster, arm decisions, fold and fallback choices, passing seeds and weights of their ADE comparisons [C60]. Nothing is refitted and nothing is reselected for them [N02].
  95 | 
  96 | ### B2 MTR substitutions and scope
  97 | 
  98 | 1. Top-1 is the probability winner over all 64 raw queries, ties to the lowest raw ID [C24].
  99 | 2. The five fields are computed on the formal ledger alone [N02]. Annex W's dual computation names descriptive readings [C61]; this page excepts the five fields from it, and no certificate-side value of them exists [N02].
 100 | 3. E_FDE, H_FDE and Hdel_FDE are reported for every seed, with a failed seed's values archived and not interpreted [C62]. W4_FDE and W2_FDE are reported for passing seeds [C60].
 101 | 4. Pooled value of a field: the equal-weight mean over the passing seeds when at least two pass, with the two-of-three label when two pass. With fewer than two passers there is no pooled value [N02].
 102 | 
 103 | ### B3 Uncertainty
 104 | 
 105 | - Per seed and field: point, mm, count of supporting scenes, and the cross-scene standard error the amendment defines [C63].
 106 | - One addition at MTR, absent from the AutoBot amendment: each seed stores, for each field, the 2,000 replicate means given by the first 2,000 rows of the shared scene-draw matrix [C64][N02].
 107 | - The pooled 95% band is the 0.025 and 0.975 quantiles of the passing seeds' average of those replicate means [N02][N08]. The passing seeds share the draw rows and the ordered scene roster, so this average is the replicate mean of the within-scene seed average, the order Annex W prescribes [C65][N09].
 108 | - A roster that differs between passing seeds gives no pooled band [N02].
 109 | - The AutoBot amendment computes no resampling for these fields [C66][C67]. AutoBot's rows therefore carry points and standard errors, and MTR's pooled band has no AutoBot counterpart [N02].
 110 | 
 111 | ### B4 Reading
 112 | 
 113 | - The five fields have no A to E state, no threshold, no comparison with Delta_MTR_W and no scored forecast entry [C68][N02]. W1 to W4 and their statuses are unchanged [N02].
 114 | - They are printed as a descriptive table beside the ADE rows [N02].
 115 | 
 116 | | Pooled band of W4_FDE or W2_FDE | Wording the paper may use |
 117 | |---|---|
 118 | | Wholly above zero | "the endpoint companion is positive (descriptive)" [N02] |
 119 | | Contains zero | "the endpoint companion is unresolved (descriptive)" [N02] |
 120 | | Wholly below zero | "the endpoint companion is negative (descriptive)" [N02] |
 121 | | Unavailable | Reported as unavailable, with the reason [N02] |
 122 | 
 123 | None of these wordings replaces or qualifies a registered ADE status [N02].
 124 | 
 125 | ### B5 Retention and failure
 126 | 
 127 | - No FDE of a single scene or of a single action, and no endpoint residual, is written to any record [C69][C13].
 128 | - The replicate means stay in the seed's private record. They do not enter the joint product and are not exported [C70][N02].
 129 | - For a field whose non-zero scene values number 2,000 or fewer on known scenes, the replicate means determine those scene values [N10]. They are therefore held under the protection of per-action scalars [N02].
 130 | - A cell supported by four or fewer scenes has its point, standard error and replicate means suppressed [N02].
 131 | - A failure of this computation changes no other product and asks for no second read [C71].
 132 | 
 133 | ### B6 Known at registration
 134 | 
 135 | - The AutoBot WOMD pooled points of W4_FDE and W2_FDE and the Wayformer WOMD Top-1 FDE of S0 and S are known to the writer [C72]. The AutoBot nuPlan held-out descriptive Top-1 FDE points are known to the writer [C73].
 136 | - No MTR value of these fields exists. The writer has seen no DenseTNT and no NDPNet value of these fields [N03].
 137 | 
 138 | ### B7 Writer's forecast
 139 | 
 140 | Pooled W4_FDE band wholly above zero: 0.70 [N11]. Pooled W2_FDE point positive: 0.50 [N12]. Reason: the W4 endpoint points are positive in both cells known to the writer [C72][C73], and the sign of W2 on ADE differs between predictors [N02].
 141 | 
 142 | ## C. Certificate-side readings that the first-read programme does not compute
 143 | 
 144 | ### C1 Fact
 145 | 
 146 | - Annex W imports the computation on both ledgers for the policy, component and descriptive readings of the main ego ledger [C61][C74].
 147 | - On the certificate ledger the first-read programme computes the four endpoints W1 to W4 with bands, differences and statuses [C75]. Its certificate journal keeps policy losses for five fixed columns [C76].
 148 | - It computes no certificate-side value for the arms C(F0), CG(F0), N1 to N5, S_donor, M1 and M2, and none for item 12a [C77]. These arms and item 12a are registered items of Annex W [C78][C79].
 149 | - These values cannot be obtained after the read [C77].
 150 | 
 151 | ### C2 Disposition proposed for the owner's signature
 152 | 
 153 | 1. They are not computed. The accepted scoring programme is not changed before the first read [N02].
 154 | 2. The formal-ledger values of these arms and of item 12a are the registered readings; the formal ledger's primacy is the imported rule [C80].
 155 | 3. The paper states that the certificate-side comparison is unavailable for these arms and for item 12a. It makes no statement that the two packings agree for them [N02].
 156 | 
 157 | ### C3 Label-free bound reported in their place
 158 | 
 159 | - After the read, and with no label access, a bound on the difference between the two ledgers is computed for each of these readings from the two stored prediction ledgers [N02].
 160 | - The bound holds an arm's formal correction vectors, acts and choices fixed [C81]. The loss of a trajectory then changes by at most the mean displacement between the two ledgers' predictions of that trajectory; this is the triangle inequality on which the imported bounds rest [C82].
 161 | - Per scene: an arm that corrects the native output is bounded by the S0 displacement; a contrast of two such arms by twice that displacement; S_donor by the S0 displacement plus the largest displacement over the legal replacements; the numerator and the denominator of an item 12a ratio likewise [N09].
 162 | - It is reported in mm with equal scene weights and is named a bound. It is not a certificate-side comparison, and it lies outside the a-priori-bound scope of Amendment 03 [C83].
 163 | 
 164 | ## D. Signature
 165 | 
 166 | The owner signs the SHA-256 of this file after the gate has filled the time [N01]. The signing record carries the knowledge declaration [N01]. Until then none of Parts A, B and C is registered [N01].
 167 | 
 168 | ```claims
 169 | C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 74 | contains "sites S5/S6 bound in K5"
 170 | C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4"
 171 | C03 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
 172 | C04 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
 173 | C05 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
 174 | C06 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "native-mode placebo and projection use §3.1's adopted per-use definitions, including the independent no-action baseline when outside the six"
 175 | C07 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
 176 | C08 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 65 | contains "choose the lowest realized ADE among the retained six, ties by lowest raw ID"
 177 | C09 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 67 | contains "The probability winner is retained on an exact ADE tie; otherwise the first argmin is used."
 178 | C10 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 66 | contains "Use probability winner q(a) over Q."
 179 | C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 74 | contains "All-deletions primary population, not only replacement-eligible"
 180 | C12 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 114 | contains "{top1, min6, fixed6} × {delete, legal_delete, replace}"
 181 | C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 355 | contains "Do not persist future coordinates or per-frame error vectors."
 182 | C14 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 86 | contains "L ≥ 0.80"
 183 | C15 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 96 | contains "Sites are read separately, never pooled, and all are reported."
 184 | C16 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 190 | contains "A failure of this addendum's computation does not stop the host's registered endpoints."
 185 | C17 | sha | T5\cl1334_first_read_fields\SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md | adc438b67339471d1d741c1bfc451296f7b325e92bba66f38a25dbca99e181b4
 186 | C18 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 95 | "L": (0\.\d+) | 0.893 | point | mean-of-ratios
 187 | C19 | line | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 1308 | contains "L>=0.80"
 188 | C20 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 106 | "L": (0\.\d+) | 0.952 | point | mean-of-ratios
 189 | C21 | value | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | 116 | "L": (0\.\d+) | 0.188 | point | mean-of-ratios
 190 | C22 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 66 | contains "三系统点值 0.916"
 191 | C23 | sha | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
 192 | C24 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 58 | contains "q(a) is argmax probability over Q, with exact ties broken by lowest raw ID"
 193 | C25 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 108 | contains "L and K with the probability winner in place of the best mode"
 194 | C26 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "computes all quantities inside the single read per seed, from the formal ledger and in-memory truth"
 195 | C27 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | 21 | contains "projection (status and presence only)"
 196 | C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "Publish separately named MTR development and MTR held-out rows"
 197 | C29 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 70 | contains "Primary: rows with"
 198 | C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 91 | contains "On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that"
 199 | C31 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 65 | contains "For S0 and each deletion separately use R(a)"
 200 | C32 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 98 | contains "## 3 Secondary statistics"
 201 | C33 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 263 | contains "Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward"
 202 | C34 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | 28 | contains "motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)"
 203 | C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | 118 | contains "magnitude_motion=pooled_spearman(np.abs(d), m)"
 204 | C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u])"
 205 | C37 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 109 | contains "SeedSequence([20261118,12,z,int(a.lex)])"
 206 | C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "donor-sequence digests recorded by item 12 and by the hook as for S1"
 207 | C39 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "no scene or action key export"
 208 | C40 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 130 | contains "K (each site with a site value)"
 209 | C41 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 119 | contains "A separate main-text table"
 210 | C42 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 140 | contains "S2 and S3 together are one independent sample"
 211 | C43 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 273 | contains "Use the registered evaluation shard population and eligible ego-centered scenes"
 212 | C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set"
 213 | C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection33.py | 338d81198c1af8cb51d4a05799109606f3808c4da2b01ab393a0cbe1ae8735a1
 214 | C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed"
 215 | C47 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "cells with 4 or fewer supporting scenes keep identifying and suppression metadata"
 216 | C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "Seed rule as S1: site values and readings exist with at least two passers"
 217 | C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "plus the registered seed-tier discordance qualifier and suppression/unavailable rules"
 218 | C50 | ruling | T5\cl1334_first_read_fields\OWNER_FDE_AGGREGATES_20261222.txt | 6 | contains "要"
 219 | C51 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
 220 | C52 | line | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 9 | contains "the signed amendment r5"
 221 | C53 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 12 | contains "3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error"
 222 | C54 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 18 | contains "for every final scene, including scenes with L=0"
 223 | C55 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 19 | contains "over the existing legal replacement set, with abstention and zero extension"
 224 | C56 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 20 | contains "The nonnegative best FDE gain over the existing policy-legal deletion set"
 225 | C57 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 32 | contains "FDE(C-eval) − FDE(N6)"
 226 | C58 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 33 | contains "FDE(N6) − FDE(S(F0))"
 227 | C59 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 22 | contains "Select the oracle winners afresh in FDE"
 228 | C60 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 28 | contains "Each uses its corresponding ADE comparison's scene roster"
 229 | C61 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 266 | contains "covers main ego-ledger oracle, policy/component, theta, descriptive"
 230 | C62 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 22 | contains "Failed seeds' error-class summaries retain the existing archive-only disposition"
 231 | C63 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 41 | contains "Report the cross-scene standard error in mm"
 232 | C64 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 341 | contains "Preserve the original items 1–8 at 2,000 scene draws, PCG64(20261115), common index rows across fits"
 233 | C65 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 309 | contains "Average the three gains within each scene, then resample scenes"
 234 | C66 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 24 | contains "Use a separate descriptive FDE reduction without bootstrapping"
 235 | C67 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 35 | contains "it adds no resampling or interval"
 236 | C68 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 37 | contains "The report receives no new state"
 237 | C69 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 49 | contains "add zero per-action FDE columns"
 238 | C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint34.py | e8be40eaf2c0a668f063136ac56ebcf4d304a06be49543c114ab50b3ec487755
 239 | C71 | sha | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
 240 | C72 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 208 | contains "AutoBot WOMD 的终点 W4、W2 合并点为"
 241 | C73 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "Top-1 FDE 为 +3.127"
 242 | C74 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "The exact comparison covers every registered first-round reading"
 243 | C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | 93 | contains "C 对 F 的四个终点：两带、差、状态"
 244 | C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | 53 | contains "fixed_columns=['C_eval','N6','S','S0','C_train']"
 245 | C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | 96 | contains "其余描述臂、第 12a 项的 C 侧数值"
 246 | C78 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 288 | contains "Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se"
 247 | C79 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 285 | contains "Carry donor/sign/rotation placebo constructions"
 248 | C80 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 64 | contains "The formal ledger remains the registered reading in every analysis and in every selection"
 249 | C81 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "formal choices/support fixed for certificate sensitivities and no certificate refit"
 250 | C82 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 41 | contains "the bounds follow from the triangle inequality"
 251 | C83 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 28 | contains "No other reading has an a-priori bound under sections 4 and 5"
 252 | C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "structured as S1's rows 273–286 with the site name and site_index replaced"
 253 | N01 | nocode | Role and purpose stated by the coordinator's messages that the owner pasted on 2026-12-22
 254 | N02 | nocode | New text of this supplement; it describes no existing code
 255 | N03 | nocode | Statement by the writer about its own reading; the NDPNet status is from the executor's report of 2026-12-22 21:50, which the writer read at that time
 256 | N04 | nonvalue | 0.55,0.37,0.08 | Forecast probabilities written by the writer before any MTR WOMD value exists
 257 | N05 | nonvalue | 0.80,0.50 | Registered tier lines quoted from the addendum line cited as C14
 258 | N06 | nonvalue | 7.7% | Computed by the writer from the S1 file: 1899.33 of 24803.67 harmful deletions are switched
 259 | N07 | nonvalue | 20% | Computed by the writer: (0.9515 - 0.80) / (0.9515 - 0.1881) with the S1 group values
 260 | N08 | nonvalue | 95%,0.025,0.975 | Quantile levels of a 95 per cent band; a definition, not a result
 261 | N09 | nocode | Derived by the writer: linearity of the scene mean, and the triangle inequality for the mean of norms
 262 | N10 | nocode | Derived by the writer: 2,000 linear equations with known integer weights fix at most 2,000 unknown scene values
 263 | N11 | nonvalue | 0.70 | Forecast probability written by the writer before any MTR value of these fields exists
 264 | N12 | nonvalue | 0.50 | Forecast probability written by the writer before any MTR value of these fields exists
 265 | ```
===== D1 END =====

===== D2 BEGIN: MTR replication plan v2 (contains Annex W) | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | SHA-256 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d | 493 lines =====
   1 | # MTR post-training replication registration — signature candidate v2
   2 | Tier 1 - An incorrect mapping would misstate the secondary replication; recover by revising this unsigned draft before registration or label access.
   3 | Action: none
   4 | 
   5 | Revision basis: v1 is preserved unchanged. This v2 incorporates the adjudicated final review, rather than reopening its two original model answers. The adopted B3/B4 definitions, candidate populations and dataset-specific scientific boundaries remain in force. Final review and external-disclosure authorization for v1 were specific to v1's digest; neither is represented as authorization to send v2. This document grants no signature or execution permission. [C51][C52][C53][N03]
   6 | 
   7 | Status: English signature candidate, not signed or externally registered. Inputs are the preparation dispatch and its bound scientific documents, plus the specifically identified implementation and amendment references below. Output is this PC document. Downstream use is final cross-family review of these exact bytes, followed by separately identified owner signatures; expenditure authorized here is zero model runs and zero label accesses. Training on 142 remains with the original CL829 session. The release in force is CL635, checking discipline v4 and reviewer tools v5. [C01][C02][C13][C14][C30][N01]
   8 | 
   9 | ## 1. The paper question and the comparisons that can answer it
  10 | 
  11 | The proposed paper sentence is: “For these independently fitted predictors, we report separately the hindsight opportunity under a fixed context budget, the gain recovered by the registered prediction-time policies, and the incremental held-out gain of selection over a one-forward correction.” AutoBot carries confirmation; MTR is a secondary replication with 31 surrounding agents. Agreement adds evidence across the fitted systems. Disagreement narrows the affected model, dataset and endpoint claim. Neither outcome establishes an architecture effect, universal unlearnability, or the causal importance of an agent. [C01] ( §§1,8)[C13][N01]
  12 | 
  13 | Here and below, X minus Y denotes the gain J(Y) minus J(X), not the arithmetic difference of the errors in the label order. Positive values favor X. J is three-second Top-1 ADE in mm. A declaration about opportunity is different from a declaration about a selector's recovery. The following interpretations are prospective inferences, not empirical findings. [C03] ( §§1–2)[N01]
  14 | 
  15 | | Comparison | Two explanations it separates, within its scope | How the paper changes with the result |
  16 | |---|---|---|
  17 | | Replacement headroom H versus native S0, accompanied by matched-search translations | A favorable edited context exists versus the apparent opportunity is comparable to maxima over generic small input changes | H above the model-specific reference establishes a hindsight opportunity in this single-replacement menu. A high translation branch weakens the claim that the opportunity is distinctive to replacing agents; a low branch supports that distinction for the registered amplitudes and interventions. H alone never establishes learnability. |
  18 | | theta1: learned deletion versus S0 | A prediction-time deletion rule realizes gain versus hindsight removal opportunities do not translate into gain for this rule | A wholly positive band receives a named main-text sentence even if AutoBot is unresolved. An adverse band identifies harm from this policy. A band spanning zero and worthwhile gains leaves recovery unresolved. |
  19 | | theta2: chosen deletion versus uniform deletion under the same firing gate | Selecting which agent to remove adds value versus firing on those windows is sufficient and removal identity adds little | Positive excess supports targeting within this menu. Low or negative excess limits or reverses that claim even if theta1 is positive. |
  20 | | theta3: chosen replacement versus the mean of its outgoing agent's row | Incoming-agent choice matters versus removing this outgoing agent and filling with an arbitrary eligible candidate explains the gain | Positive excess supports choice among replacements on the selected row. Nonpositive or unresolved excess prevents crediting incoming-agent selection. It does not compare different outgoing rows. |
  21 | | theta4: chosen replacement versus deleting the same outgoing agent | Filling the vacancy helps versus deletion accounts for the benefit | Positive excess supports a benefit from the selected refill relative to removal. Negative excess says refilling hurts on this selected support. It does not alone establish that the particular incoming identity was useful; theta3 addresses that question. |
  22 | | Held-out primary: N6 minus C-med | A frozen learned one-forward correction adds benefit versus calibration alone accounts for it | The primary sentence reports the signed increment and both registered band positions. A positive reading extends evidence for this correction to these held-out recordings; an adverse reading limits that claim. |
  23 | | Held-out key secondary: S minus N6 | Selection adds to a one-forward correction versus correction accounts for the gain credited to selection | Positive incremental evidence supports this tuned selection bundle over N6. A small upper band limits the increment; a negative band favors N6. A large S minus S0 without positive S minus N6 does not credit selection. |
  24 | | B3 directed oracle transfers and selected-action matrices | Source-selected actions retain gain on target fits versus useful actions are fit-specific; joint oracle/selector readings separate reusable hindsight opportunity from poor recovery by these selectors | Interpret off-diagonals beside own-fit diagonals and target headroom. High oracle transfer with weak selected gains even on the diagonal supports reusable opportunity that these selectors fail to realize. Low off-diagonals alone cannot establish failed portability when diagonals are already weak. Shared labels and training recipes remain shared explanations. |
  25 | | B4 switch/same-mode readings, with adopted exploratory native-winner split | Top-1 gain comes with trajectory movement versus it depends on changing which query wins | The existing readings constrain a Top-1 account; the adopted signed split can reveal improvement from winner switching while the native query worsens. That pattern prevents describing the whole gain as improved geometry of the original winning trajectory. |
  26 | | B7 additivity versus interaction, separately from projection/sign | Row/column structure approximates the replacement table versus pair-specific interactions are material; geometric sign certification versus merely associated signs | Additivity can justify economical approximation, subject to verified-action costs. Projection/sign bounds can certify specified action signs; neither additivity nor an algebraically guaranteed gain-side agreement identifies a behavioral mechanism. |
  27 | | Formal versus single-record certificate packing | The reading persists under the two packings versus it changes with numerical packing | Publish paired values and changed predicates, keeping the formal value primary. A changed result limits the scientific sentence to its packing. A bound crossing a threshold alone is not observed dependence. |
  28 | 
  29 | Sources for the table: C01 §§8.2–8.7, C03 §§1–3, C05 §§2–6, C06–C07, C15, C16 §4 and C19 §§5–6. The conclusions concern the tested constructions; the table introduces no new pass threshold. [N01]
  30 | 
  31 | ## 2. Population, weighting, abstention and exposure already known
  32 | 
  33 | nuPlan development uses the matched 2,915 ego windows in 40 vehicle-days; 1,915 are replacement-eligible under the 31-agent budget. Preserve the same window identities, 30 scoring frames (+0.1 through +3.0 seconds), recording links and city strata. Average windows within recording, recordings within eligible vehicle-day, then vehicle-days equally. Report window, recording and day denominators for every restricted quantity. Empty days are NA, not zero. Conditional firing populations that differ across systems retain per-system bands; their three-system average is point-only. A required undefined system makes the registered aggregate NA. [C01] ( §8.5)[C03] ( §§1,1.3)
  34 | 
  35 | Let N be the eligible non-target population, n_occ the occupied non-target slots, and L the outside candidate count. The intended menu contains S0, n_occ deletion records and 31L replacements when L is positive. Physical deletion records on nonreplaceable windows remain available for the full-occupancy deletion reference. Policy deletion, its matched random comparator and policy-legal Hdel act on N greater than 31; N=31 with L=0 still contributes zero to theta1 and theta2. Replacement H=max(0,max D) and replacement policies are zero-extended on L=0. Abstention is an explicit zero action, not a missing key. Preserve signed gains in transfers and realized policies; truncating these gains at zero would change the estimands. [C03] ( §§1.1,1.2,3)[N01]
  36 | 
  37 | Known evidence at drafting is not MTR evidence:
  38 | 
  39 | - AutoBot's four three-system development theta bands contain zero and lie below its own Delta. The historical registered positive control did not pass. Therefore an available MTR–AutoBot development comparison enters the position-statement cell, not a same/opposite-direction claim based on point signs. [C01] ( §§8.4–8.6)[C16] ( §§2–5)
  40 | - The accepted CL800 planted-signal reading is available: recovery depends on signal form and scale; its main replacement form has an inconsistent boundary, while the sparse and deletion forms have their reported lowest reproducible tested level. The reading explicitly does not establish absence of learnable signal or sensitivity outside tested levels. It does not certify MTR's policy pipeline. This is disclosure of the existing reading, not a fresh reanalysis of its protected inputs. [C23] ( §§3,5,8)
  41 | - AutoBot development informed the selection of N6, S(F0), comparators and descriptive strata. Retain their historical post-development status; MTR prespecification does not retroactively make AutoBot exploratory evidence confirmatory. The WOMD precedent was also written after those development results. [C05] ( §§0.2–0.5)[C12] ( §§0,7)
  42 | - This task has not inspected MTR model scores, future labels, or live training. At signature the owner completes the separate A/B knowledge declarations in §12 from actual knowledge at that time; this statement does not certify that nobody else has seen results. [N01]
  43 | 
  44 | ## 3. Action meaning and adopted model substitutions
  45 | 
  46 | The documented shared editor generates actions from fixed slot IDs and candidate IDs. Its deletion removes the outgoing row, shifts later rows left and zero-pads the tail; its replacement inserts the specified candidate into the freed tail. Its consumer forwards those constructed rows, retaining action keys and checking restored identities. The source still binds AutoBot's 14-agent/six-mode constants, so this is evidence for the reusable operation, not proof that an MTR evaluation entry already implements it. [C25][C26][C27][C31][C32][C33]
  47 | 
  48 | For MTR, the reviewed encoder derives object validity from whether any historical mask bit is true and carries that mask into attention. Thus an all-false history mask expresses an absent object at this interface; zero coordinates with a true mask do not express the same input. This static finding does not prove numerical equivalence between compacted and in-place edits. [C28][C34]
  49 | 
  50 | **Owner-adopted blind action convention:** retain compact-then-pad deletion and compact-then-tail replacement as the main menu; retain a separately identified in-place comparison. Example at capacity: native [ego,A,B,C,...,AE]; deleting B yields [ego,A,C,...,AE,pad], with the pad mask false and every moved object's history, masks and derived positions moved together. Replacing B by outside candidate Z yields [ego,A,C,...,AE,Z]. The in-place alternatives are [ego,A,pad,C,...,AE] and [ego,A,Z,C,...,AE]. Target, map and the other objects are fixed. No new candidate is admitted by deleting B; reranking the raw scene after removal would instead mix deletion with admission and is outside this deletion estimand. [C03] ( §3)[C15][N01]
  51 | 
  52 | This resolves the intended counterfactual input. The remaining evidence needed from the later evaluation preparation is the MTR-specific producer and consumer binding: fixed native/candidate membership before editing; row transform and mask propagation; actual 32-slot editor call; MTR adapter inputs; stored post-action identities; no reranking/admission call between editing and forward. The current reference editor cannot close that runtime binding. The owner has selected compact editing for the main analysis and in-place editing for order sensitivity. Remaining runtime bindings are execution evidence, not reopened scientific choices. [N02] [C01][C25][C26][N01]
  53 | 
  54 | **Output binding already settled:** store 64 post-softmax probabilities in query order, 64 query trajectories for the first 30 frames and xy, and six NMS-kept query identities and their returned order. Top-1 is the highest stored probability, exact ties resolved by lowest query index. Query identity is within a fit. Probability-weighted ADE uses the full 64-vector without renormalization; minADE@6 uses the retained six. Cross-fit query numbers have no shared behavioral meaning. [C01] ( §10.3)[C02][C15]
  55 | 
  56 | ### 3.1 Candidate populations: adopted conventions by scientific use
  57 | 
  58 | Let Q be the 64 raw query IDs of one checkpoint; let R(a) be the six NMS-kept raw IDs for input/action a, recorded with their suppression-return order. IDs survive suppression: returned position 0 is not a persistent query ID. q(a) is argmax probability over Q, with exact ties broken by lowest raw ID, as already signed. For every packing and forward, the six candidates and their order are exactly those actually returned by NMS, including ties [C44]. Do not reorder tied NMS outputs, rerun suppression with a different tie rule, or force the full-64 Top-1 into the returned six. The signed lowest-raw-ID tie rule governs full-64 probability Top-1 independently of NMS return order. [C44][C45][C46][N02] The raw-ID map and R(a) accompany each input so a change of membership can be distinguished from movement of a trajectory. These are owner-adopted model-specific definitions; they do not assert that a deployed scoring implementation has already been verified. [N02] [C01][C35][N01]
  59 | 
  60 | | Use and scientific question | Candidate population, winner and adopted binding | Interpretation and reason |
  61 | |---|---|---|
  62 | | F0 for N6 and S: can a capacity-matched representation support correction and selection? | Native S0: columns 1–18 are the inherited context vector; 19=N/100; 20=L/100; 21=cached anchor speed; 22–27 are the six retained probabilities in suppression-return order, without renormalization; 28 is largest minus second-largest probability over Q; 29–34 are xy of q(S0) at 1, 2 and 3 seconds; 35–36 are population SDs of the six retained 3-second x and y endpoints. Use the same 36 columns, scaling rules and convention for N6 and S, with separately fitted weights. | The six values retain selected probability mass, not a normalized six-mode distribution; positions denote ranks after suppression rather than fixed raw queries. This preserves dimension, not identical feature meaning to AutoBot. Conclusions are conditional on this representation. Comparing encodings using labels is outside this registration. |
  63 | | u1–u5: does the native forecast distribution identify difficult/high-headroom windows? | Use Q and its softmax probabilities summing to one; q(S0) is the probability winner over Q. u1=1−pmax; u2=−(pmax−psecond); u3=−sum p log p, with zero terms zero; u4=sum p times trajectory ADE to q(S0); u5 is the square root of the probability-weighted squared endpoint distance from the probability-weighted endpoint mean. Preserve seed-20261007 scope, units and downstream supports. | Full Q measures native distribution uncertainty without conditioning on NMS survival or renormalizing away discarded mass. Entropy is over 64 queries; its absolute value is not directly comparable with six-mode entropy. This is not uncertainty of a conditional retained-six distribution. |
  64 | | Native-mode placebo: how much hindsight improvement is available by choosing an offered native trajectory under true versus placebo futures? | Use the actual six native candidates R(S0) in their returned order, with signed q(S0) as an independent no-action baseline. For each true/placebo target choose minimum ADE among these six, resolving exact error ties by lowest raw ID without altering the candidate list. Define H_nat=max(0, ADE(q(S0))−min over r in R(S0) ADE(r)); apply this same definition to real and placebo targets. The no-action baseline remains available even when q(S0) is outside R(S0). [N02] | This isolates selection among offered modes without editing context or rerunning NMS under placebo futures. Use the inherited two action populations and donor missingness rules. A 64-query oracle would measure a larger search menu and is not silently substituted. If a probability tie leaves signed q(S0) outside the six returned candidates, retain the eligible window and disclose the baseline-outside-menu case and its count. This adds no candidate edit and removes no eligible window. [N02] |
  65 | | Projection/sign primary: what does geometry certify about the error-best offered trajectory after deletion? | For S0 and each deletion separately use R(a); choose the lowest realized ADE among the retained six, ties by lowest raw ID. Compare the chosen edited trajectory with the chosen native trajectory using the inherited projection/remainder definitions. “Best-mode switch” means changed raw ID, not changed returned position. Record whether either selected ID left/entered the other input's retained set. | This is geometry of the error-best retained-six output, including effects of NMS membership changes; it is not improvement of a fixed query. Report membership changes alongside switches so suppression changes are not mistaken for pure geometric improvement. |
  66 | | Projection/sign Top-1 companion, and B4 | Use probability winner q(a) over Q. Projection/sign's Top-1 companion uses native and edited probability winners; B4 separately scores the edited trajectory of the fixed native raw query q(S0), even when it is no longer NMS-kept. | Separates probability-selected performance from error-best-six geometry. The B4 anchor allocation concerns trajectories and winner identity, not a probability-only mechanism. |
  67 | | Signed secondary error metrics | Probability-weighted ADE uses Q with its full softmax weights and no renormalization. minADE@6 uses R(a), chosen by realized error, not probability. | These already signed definitions remain distinct from the adopted feature and diagnostic mappings. |
  68 | 
  69 | The F0 source is C03 §3; the u formulas are C39; native-mode placebo is C12 item 12a; projection/sign definitions are C29. The owner adopted the MTR substitutions above with actual NMS return values and ordering. No comparison among alternative encodings or populations on labels is part of this candidate. [C03][C12][C29][C39][N02]
  70 | 
  71 | **Projection sample identity.** Publish separately named MTR development and MTR held-out rows, analogous to the Wayformer S4 and S3 readings on the same respective nuPlan windows/recordings. Existing S4 and S3 entries name Wayformer and remain Wayformer entries. MTR neither replaces them nor supplies an additional independent sample. The architecture comparisons on the same held-out recordings, including AutoBot S2, Wayformer S3 and the separate MTR row, count as one shared sample; the development row remains a same-sample check. Keep model identity and sample identity explicit in tables and prose. [C47][C48][N02]
  72 | 
  73 | ## 4. Checkpoint designation and label-free boundary
  74 | 
  75 | **Owner-adopted blind scientific designation:** for each of seeds 20261006/07/08, use the checkpoint at completion of epoch 40 of its predesignated run, preserving that run's attempt lineage. This scientific selection is fixed by the owner's present blind ruling, separately from the configured training duration; final signature of this exact candidate still follows review. [N02] Do not choose the best loss or use early evaluation to select the checkpoint. [C01][C35] If the stored epoch counter is zero-based, verify that it represents completion of epoch 40; do not infer completion from a filename. Preserve attempt lineage, pre-start designation, model/config/input identity, file and per-tensor digests, source receipt and second-host archive receipt. An interrupted attempt is not a new independently chosen fit. [C01] ( §§6,8.7)[C14] ( §2)[C21][N01]
  76 | 
  77 | | Seed | Designation and attempt evidence available to this draft | Designated final epoch | Source and archive binding to return |
  78 | |---|---|---|---|
  79 | | 20261006 | Release names cl829-mtr-nuplan-s20261006-a0002 after a0001's pre-first-microbatch runtime failure. This is a release record, not a new observation of training progress. | 40 completed | Source under [server path]; archive [server path]. Final file, hashes, epoch lineage and matching receipts: pending the original executor's delivery. |
  80 | | 20261007 | Seed-specific LANDED config; final attempt ID and actual prior-run lineage pending its own designation/release receipt. | 40 completed | Local source path pending; archive [server path]. Final file, hashes and source/archive receipts pending. |
  81 | | 20261008 | Seed-specific LANDED config; final attempt ID and actual prior-run lineage pending its own designation/release receipt. | 40 completed | Local source path pending; archive [server path]. Final file, hashes and source/archive receipts pending. |
  82 | 
  83 | The table uses C21 and C22. nuPlan inputs are the twenty local roots under [server path], with each seed's landed order and anchors. The lab-drive archive replaces the older PC-receiver proposal. This preparation performs no server connection, copy, monitoring, restart or training change. [C20][C21][C22][N01]
  84 | 
  85 | Credit the accepted short segment's S6, S1, S2, independent-start and S3 evidence within its tested card, entry and prefix. S4 remains an evaluation-forward task on each designated checkpoint. Future fields are zero/synthetic inputs to the evaluation adapter, losses discarded, with the retained synthetic future-independence check; do not read real evaluation futures merely to satisfy a model interface. Label-free trajectories and probabilities are distinct from native ADE, action gains and F3, which require separately authorized labels. [C01] ( §§5–6,10)[C20]
  86 | 
  87 | nuPlan development formal packing is consecutive within-window groups of 128, the actual partial tail, no companion rows, plus a separate one-action certificate ledger. The coordinate investigation and failure lines remain 0.1 mm and 1 mm. Packing-induced Top-1 flips are counted with probability margins; they do not fail by themselves. Other repeated-forward/permutation requirements retain their own scope. A coordinate failure is investigated before scientific interpretation, and the certificate never silently replaces the formal ledger. [C01] ( §§10.1–10.3.6)[C19] ( §§1–3)[N01]
  88 | 
  89 | Formal scoring and its receipt precede certificate scoring in the same authorized access after F3. Store the permitted scored primitives separately. Later certificate-derived policy readings hold formal choices, support/memberships and Delta fixed; there is no certificate refit. A certificate-side failure leaves the formal receipt intact and supplies no additional access. Exact comparisons govern when available; rigorously enclosed bounds apply within their registered scope when exact comparisons are unavailable. Keep absent, unusable and unreproducible bands distinct. Noise and non-ego ledgers are outside this dual-scoring scope. [C01] ( §10)[C19] ( §§5,5A,6)[N01]
  90 | 
  91 | ## 5. nuPlan reuse map
  92 | 
  93 | This is a grouped item-by-item mapping of C03. “Carry” retains the cited definition, denominator, grid, tie/NA rule and uncertainty. “Substitute” changes MTR identity, K=31, native outputs and own-model fitted quantities. “Omit” or “decision” is explicit. D means the development support and three-level weighting in §2; H means the separately released held-out eligible support with the same three-level weighting. Per-system and common-support policy scalar bands are nominal 98.75% city-stratified studentized day bands; ratios, ranks, shares, strata and search-budget diagnostics remain point-only unless the cited row expressly provides a band. Headroom's three-system mean is point-only. No table row changes those scopes. [C03] ( §§1,2,6)[C16] ( §4)[N01]
  94 | 
  95 | | IDs / source group | Disposition, population, action and comparator | Upstream artifact → downstream reader; paper consequence |
  96 | |---|---|---|
  97 | | §1.1 S0, R_swap, H_cv tuned/fixed, G_direct, forced G_direct, P_del, Del_rand | Substitute on D. Native; exact uniform 31L replacement; geometric rule; own nested fitted replacement/deletion. Fixed H_cv keeps tau=0; forced G_direct reuses fit with tau=-infinity. Positive gain is reduced J. | MTR keyed action scores + history/folds → policy report and theta table. Separate recovery from opportunity and targeting from firing. |
  98 | | §1.1 G_rank | Carry as D exploration; original pairwise ranking loss and sampling, independently reported; no held-out or P7.9 role. | Own training action table → exploratory ranking report. A result changes this ranking construction's account, not the registered policy conclusion. |
  99 | | §1.1 V-add / V-loso | Substitute 31×L additive training targets; L=1 retains original targets. Other-two-fit mean for V-loso; target model's true labels select and evaluate. | Development scored grids → own nested diagnostic fits. Report U, Del, F, firing rates and paired daily U differences; separate additive compression or cross-fit shared structure from the main fit. |
 100 | | §1.1 theta1–4, positive control, B* | Carry meanings in §1 and abstentions in §2. B* selected on matched support by own nested OOF ADE, ties S0, R_swap, H_cv, G_direct. | Formal scores and frozen choices → policy report, §8.6. An incomplete required fit is not a negative control result. |
 101 | | B1 replacement H, policy Hdel, Hcomb, regret and recovery ratios | Substitute K and native outputs on D; distinguish policy deletion from full-occupancy deletion. Regret and U/H use the same action domain and weights; zero ratio denominator is NA. | Action scores → oracle/policy tables. Opportunity is an upper bound for this action menu, not arbitrary multistep selection. |
 102 | | B2 W, boundary, uniform distribution, cross-fit native gaps, baseline dispersion | Carry with MTR menus. Boundary is outer occupied versus nearest outside; retain ties, negative/undefined gaps, original distance strata, random within-window SD and daily H/W rank descriptions. | Scores + history distances → descriptive tables. Distinguish broad sensitivity from a rare maximum; report harms as prominently as benefits. |
 103 | | B3 H ranks, within-window D ranks, oracle transfer, selector transfer | Carry shared action identities and signed target gains; six directed oracle pairs and each selector's full 3×3 matrix. H ranks on replaceable and zero-extended supports; conditional ranks retain exclusions. | Three scored grids, source oracle winners/OOF action identities → CL168-style transfer and policy readers. §6 specifies the portability claim. |
 104 | | B4 switches, H share, same-mode H, probability gaps, weighted ADE, minADE@6 | Substitute MTR query identities and §3 score definitions. Retain maximizer tie/switch-disagreement counts, raw shares and weighted indicator means; show Top-1 endpoint displacement. | All-query predictions + action scores → B4 reader. §7 distinguishes existing reading from the adopted anchored split. |
 105 | | B5 L, speed, added-window strata | Carry D strata with label-free MTR positive-L type-7 terciles; L=0 separate. Keep speed cutpoints and 30-window/5-day display rules. | History and provenance → stratified J/H/W/U. Locate heterogeneity without turning observed-error strata into deployable difficulty prediction. |
 106 | | B6 ego and non-ego VEHICLE native baselines | Substitute own native checkpoints; all three fits. Non-ego records average within recording then day. | Native score tables → baseline reader. Exposes model usability and target-population differences. |
 107 | | B7 full-table additivity and F decomposition | Substitute 31×L, L≥2. Carry row/column/residual SS, adjusted interaction, R², SST=0 counts, rank associations, winner hit and realized/H descriptions; repeat secondary metrics. | D/F grids → CL172/176-style additivity reader. Approximation quality constrains an interaction claim; it is not a projection/sign result. |
 108 | | B7 cross and random connected designs | Substitute 31+L−1 and min(31L,2(31+L)); retain registered sampling/ties and MTR stream identity. | Partial scored grids → fitted predictions and separately verified actions. A predicted maximum is not a verified gain. |
 109 | | B8 E-rand, E-add, E-prox, E-sel | Carry six budget labels with M=31L, both best/worst sides, eligible positive-H/W supports, valid-rank support and exclusions. E-add includes fitting and validation costs; E-sel uses own OOF scores. Point-only. | Budgeted actions and frozen rankings → efficiency reader. Distinguishes useful search efficiency from unverified extrapolation. |
 110 | | B9 structural zeros/full-slot deletion | Carry both denominators; all occupied deletion versus replacement-policy legal deletion. | Full menu and eligibility → zero/coverage table. Prevents a favorable conditional subset becoming a full-population claim. |
 111 | | B10 invariants, writeback, permutation, map order, packing, T6 | Substitute final MTR checkpoints and map/input identity. Adopt signed packing §4. The obsolete 403-record Wayformer map count is not an MTR count; Amendment 01's effective-tie principle needs MTR's own inventory. | Final checkpoints + history input/ledger → numerical interpretation record. Action/input effects remain distinct from packing effects. |
 112 | | B11 daily H/U correlations; F1 2A/2B/2E; D-dev D2 | Carry applicable tuned H_cv/G_direct and daily supports, ID/date clustering, leave-one-unit ranges and dependency review. | Daily contributions + safe ID/date links → dependence/descriptive reports and later 7b dossier. No new independent vehicles are created by resampling. |
 113 | | P7.1–P7.11; P6 complete selection table | Carry U, two firing rates, regret/ratio, Del/F/excess, harm/tails, concentration, secondary metrics, full/eligible supports, predicted-versus-realized fired means, L/speed and daily ranks. R_swap keeps its exact-expectation special reporting. | Own frozen OOF choices and scores → policy report. Keep benefit, harm, concentration and resolution visible; final nonnested selection U is labeled optimistic. |
 114 | | Good-action width; candidate-count alignment | Substitute K; n=1,2,4,8,16,32 with registered 200 draws, both common L≥32 and individual L≥n supports; H/W curves, J strata, gaps, positive/negative fractions and their original denominators. | Full grids → CL155-style descriptive reader. Separates search volume and action abundance from average gain. |
 115 | | Best/worst decompositions; replacement/deletion/union | Carry signed removal/refill identities, sign groups, row/column references and both deletion domains; MTR-specific m, separate from Delta. | D and deletion scores → CL158-style decomposition. Determines whether refill repairs/amplifies removal; avoids treating a tautological sum as mechanism evidence. |
 116 | | Three-metric cross-evaluation; constrained headroom | Carry same chosen actions under three metrics and original tolerance versions; substitute full-64 weighted ADE and NMS-six minimum. | Stored predictions/scores → cross-score report. Metric disagreement constrains Top-1 claims; it is not a new success veto. |
 117 | | Concentration and extreme cases | Carry fixed top-20 review, sorting and leave-day-out definitions; no case deletion. | Scored contributions → descriptive case/concentration report. Shows whether the mean is dominated by a few windows. |
 118 | | S0 uncertainty correlations, capture curves, strata and conditional means | Seed 20261007; full-64 MTR probability-population mapping in §3.1. Preserve random-order reference, original support, and seed-specific 1% native-error m. | Label-free S0 summaries + scores → uncertainty reader. Asks whether prediction-time summaries locate opportunity; no policy claim follows from actual-J sorting. |
 119 | | Outgoing/incoming rank transfer; winner additivity accounting | Carry three pairs, both directions, common finite support, exclusions and declared bands; five-term accounting including L=1. | Scored grids and source winners → rank/additive-transfer reader. Distinguishes outgoing versus incoming portability; five terms reconcile with independently computed target gain. |
 120 | | Non-ego R1 and oracle/additivity/transfer/ego-involvement/history/speed/paired-ego rows | Substitute center-specific 31-slot menus. Carry designated seeds 07/08, fixed center selection, no redraw, coverage rules and shared-window comparisons; baseline B6 remains three fits. | Separately released center ledger → non-ego reader. Divergence limits the claim to ego; no non-ego policy or Delta verdict. Outside packing dual scoring. |
 121 | | A13 city, graph block, historical date, daily distribution, five influential days, window weights, positive shares | Carry each original descriptive support; retain day-equal primary mean and uncertified-city limitations. | Daily contributions + provenance → heterogeneity appendix. Narrows population scope, not a causal exposure estimate. |
 122 | | §2.1 C-med, N6, S; N6-1se, M1, M2; H_cv/G_direct/P_del | Carry H endpoints and descriptive roles; fit each on MTR's development data, freeze before held-out inputs. N6 and S are prespecified, not reselected among alternatives on MTR dev. | Own blind final fits → held-out prediction-time actions → single-join reader. Separates frozen correction, selection and calibration. |
 123 | | §2.1 W-N6 and W-S, system/recording matching; A-S; allocation differences | Carry matched action counts, finite pools, shortage NA and same-S-firing exact mean. | Frozen P_diff, actions and matching maps → five matched contrasts and allocation table. Separates targeting windows, distributing interventions across days and choosing actions. |
 124 | | §2.2 O1–O21 and second-round B1–B3 | Carry endpoint hierarchy, coverage, O3 original grid IDs, O4 blind cuts, O5/O13 difficulty×L, O8 speed, O10 ranking, O16 forced-abstention counts, O19 donors, O20 allocations, O21 rebuild; other IDs retain their cross-referenced roles. Adjusted/unadjusted correlations use identical finite windows. | Frozen fits, history and safe keys then authorized scores → held-out descriptive reader. Does not reselect windows using realized J. |
 125 | | §2.3 exposure | Carry history census and held-out four-flag margins plus tight/wide hit exclusions, with original support/display rules. Omit exposure retraining, paired retrained-model effects, placebo/T3/append triggers and selector exposure, as scoped in C01. | Training membership + safe exposure keys → observational sensitivity tables. Does not identify the effect of training exposure. |
 126 | | §2.4 N1/N1b/N2 and option C | Substitute 31L searches and 992 U32 prefix; carry amplitudes, matched randomness, signed retest gains and §8.6 ordered branches. | Separate perturbation ledgers → noise readers. Separates generic search response, same-fit stability and incoming transfer. |
 127 | | §3 constants/fits and §5 access sequence | Substitute MTR native/config/input/columns/checkpoint identities; carry own-model nested fits, model-specific Delta and m, data-dependent cuts and later release points. | Bound input and fitted artifacts → scoring/registration handoff. Training and evaluation are different authorizations. |
 128 | | SR-error, E-grad, cross-architecture action transfer | SR-error remains development exploration; E-grad deferred without an executable frozen definition; cross-architecture action transfer omitted without a shared action-domain registration. | No new computation in this preparation. Cross-fit MTR transfers remain in B3. |
 129 | 
 130 | **nuPlan B10 in-place writeback scope.** Incorporate C03 B10's CL137 writeback row: MTR seed 20261007, compact versus in-place writeback on every replacement in the bound timing list. Bind the MTR 31-slot inputs and corresponding timing-list identities at the label-free stage. Retain that row's inherited readout, comparing the same replacement identities under the two writebacks; this is order sensitivity, not an additional all-seed scored endpoint. The per-seed fixed-permutation and changed-batch work remains distinct and retains its own scope. The historical Wayformer map count is not an MTR timing-list size. [C03][C54][C51][N03]
 131 | 
 132 | ## 6. B3: portability of hindsight actions and prediction-time selectors
 133 | 
 134 | For each directed source-to-target pair, select the positive source-fit oracle action with the registered slot/candidate tie order or explicit abstention. Evaluate that same action identity on the target fit's same window; divide the weighted target gain by target headroom for the transfer ratio. A negative transferred gain remains negative. Missing keys are integrity failures, not abstention. Report all six directions and target-normalized denominators, alongside H ranks and action ranks. A high correlation of window H does not imply portable actions within a window. [C03] ( §§1.2–1.3)[C07] ( §2)[N01]
 135 | 
 136 | Separately report the complete 3×3 matrices for fitted H_cv, G_direct and P_del selectors. Entry M(s,t) is the day-equal gain on target fit t of the source fit s's nested OOF action on that same window; M(s,s) is its own-fit realized gain. The inherited producer writes those OOF action identities, and the matrix consumer evaluates the same identities against target losses. It does not apply a source-trained function to target features and select again. [C36][C37][C38]
 137 | 
 138 | Use the paper sentence: “Actions selected out of fold on the source fit retained/lost gain on the target fit on the same windows.” Read signed off-diagonals beside both relevant diagonals, target H and the directed source-oracle transfer ratios. High oracle transfer, with weak diagonal and off-diagonal selected gains despite target headroom, supports reusable hindsight opportunity that these selectors fail to realize. High oracle transfer and strong diagonal but weak off-diagonal selected gains locate the limitation in the source selector's chosen actions, despite a portable hindsight opportunity. Strong selected diagonals with low oracle transfer and low selected off-diagonals support fit-specific useful actions. Strong selected off-diagonals support reuse of these selected actions on these fits. If the source diagonal is already weak, its weak off-diagonal supplies little evidence about lost portability. These are joint descriptive interpretations, without a new threshold for “high” or “weak”; publish values, existing bands and denominators. No pattern establishes impossibility of learning or transport of a fitted rule to new features. [C36][C37][C38][N01]
 139 | 
 140 | A shared future and training recipe prevent interpreting action reuse as causal agent relevance. Outgoing/incoming ranks and additive accounting further locate which part transfers. No newly matched random-transfer endpoint is added here. [C03][C15][N01]
 141 | 
 142 | ## 7. B4: adopted native-winner anchored split (exploratory)
 143 | 
 144 | The existing switch rate asks whether native and edited Top-1 query IDs differ; same-mode headroom maximizes gain over actions whose own winner remains the native winner. Neither quantity scores the native winner's edited trajectory when another query wins. Preserve both existing quantities. [C01] ( §8.2)[C03 B4][C15]
 145 | 
 146 | Adopted exploratory addition: for a fit, window and selected action a, let q0 be the native winner and qa the edited winner. Define E0=ADE(native q0), Ea0=ADE(edited q0), and Ea=ADE(edited qa). Then total gain E0−Ea=(E0−Ea0)+(Ea0−Ea). The first term measures movement of the native-winning query; the second measures changing the winner relative to that anchor. Both terms are signed. The identity follows by cancellation and is not itself a validation of scoring. Query indices are compared within a fit, never across fits. [C15][N01]
 147 | 
 148 | Adopted support: two separately reported full-window panels, (a) the registered best positive replacement or abstention and (b) the formally fitted nested OOF primary G_direct action or abstention; no pooling of panels. L=0 and abstention contribute two zeros. Report day-equal terms on the same formal support as their total, plus switched/unswitched contributions and counts; do not reweight by the number of actions. With an unchanged winner the switch term is zero. Report points, no new inferential threshold. For example, a positive total with a negative movement term and a larger positive switch term changes “the original winning trajectory improved” to “the Top-1 gain was supplied by a winner change despite deterioration of the native-winning query.” [N01]
 149 | 
 150 | **Adopted scoring chronology and scalar scope.** The owner adopts both panels and the following minimum additional scalar output for the planned join; final signature and access release remain separate. The oracle and OOF panels have different selection times. [N02] [C35][N01]
 151 | 
 152 | 1. Before labels, bind native and edited raw IDs, trajectories, probabilities, packing and action keys. Native q0 and each edited qa are known; neither the future-best replacement nor the nested OOF G_direct action is yet known. [C01][N01]
 153 | 2. In the first authorized join, formal scoring produces the existing keyed Top-1, weighted and minimum losses/gains. The oracle panel can subsequently select its maximum from these scores. The OOF panel cannot yet specify a single selected action: formal scores supply the training targets for nested fitting after the required scale locks. [C19][C37][N01]
 154 | 3. The documented permitted action-level aggregate losses do not establish that ADE of edited q0 is retained. Top-1 ADE equals it when qa=q0; a weighted ADE and a six-mode minimum cannot in general recover it when qa differs. Stored trajectories alone cannot recover realized ADE after labels are closed. No inspected output schema proves that existing retained outputs already suffice. The adopted scope extension is **one scalar Ea0 in mm for every legal replacement with qa different from q0**, keyed by seed/checkpoint, window, action and packing, plus the already label-free q0/qa IDs. Unswitched replacements reuse edited Top-1 ADE; abstention uses E0. This covers every potentially selected replacement for both panels, without retaining future coordinates, per-frame errors or 64 per-query ADEs. [C19][C29][C35][N01]
 155 | 4. Write formal outputs and their receipt first; score certificate primitives later in the same access, under §5A order and independence. Retain the same extra scalar under each packing's own native raw-query anchor whenever its edited winner differs. Define q0_F from the formal native forward and q0_C from the certificate native forward, each by signed full-64 Top-1; do not substitute q0_F for q0_C. [N02] Keep separate keyed formal/certificate products. Certificate failure leaves formal products intact and does not reopen access. This candidate explicitly incorporates those additional scalar outputs and the exploratory reading; the original §5A alone did not supply that extension. [N02] [C19][N01]
 156 | 5. After native Delta is locked, formal nested fitting/selection produces the per-window G_direct OOF action identity; bind its digest and source scores. Join that identity to the retained primitives to recover Ea0, calculate both signed terms, and aggregate zeros on abstention. The oracle panel uses the formal future-best action or abstention, explicitly labeled hindsight; it is not pooled with OOF. [C19][C37][N01]
 157 | 6. For the adopted certificate sensitivity, hold the formal panel action keys, support, membership and weights fixed; evaluate their decomposition using certificate losses and its packing-specific native anchor. Report any anchor-ID difference alongside paired terms. Do not reselect or refit the OOF panel on certificate scores; do not call this a same-anchor comparison when the native ID changes. There is no new a-priori bound for the split. A separate reoptimized certificate oracle, if reported under existing headroom rules, is not this fixed-action panel. [C19][N01]
 158 | 
 159 | Both panels and the minimum scalar retention scope are adopted in this candidate. This adds arithmetic/storage in the planned scoring access, no model forward and no second label access. Report the two panels separately, comparing each pair of signed terms with its own total gain and retaining abstentions. If oracle gain comes mainly from winner changes while selected-action gain does not, the oracle explanation does not carry over to realized selected-action gain. Neither term alone identifies a probability-only mechanism or a physical traffic change. The native-query anchor makes this an interpretable allocation, not a unique causal decomposition. [C41][N02]
 160 | 
 161 | ## 8.6. nuPlan scientific outcome clauses — separate signature scope
 162 | 
 163 | This section completes the scientific outcome map excluded from the MTR design signature. Its signature covers nuPlan development and the later held-out round, together with the nuPlan definitions and adopted choices in §§1–7 and §11 on which these readings depend. It does not sign Annex W or authorize any label access. Final cross-family review precedes the owner's signature of these exact bytes. WOMD has the distinct signature scope in Annex W and §11. [C02][N01]
 164 | 
 165 | ### 8.6.1 Native usability, scale and first-round outcomes
 166 | 
 167 | **Scale availability and F3 are distinct.** Keep the signed definition Delta_MTR = 0.01 times the arithmetic mean of the three registered seeds' formal-ledger native day-equal S0 Top-1 ADEs, in mm. When these three required native values are valid and available through the registered accesses, calculate and lock that scale before computing or seeing any formal or certificate policy gain. A seed's failed F3 does not by itself erase a valid, lawfully available native input from this three-seed formula. Report the seed's F3 disposition separately; failure retains its existing restriction on downstream scientific interpretation and does not select a replacement run. [C01][C51][N03]
 168 | 
 169 | If any of the three required native values is unavailable or invalid, Delta_MTR is unavailable with the named missing input/reason. Do not replace it with the mean of two passing seeds, a single-seed value, AutoBot's scale or a certificate-derived value. Do not add an access to obtain a missing value. Availability of a scale or an error number does not confer eligibility for downstream scoring or held-out evaluation. [C01][C51][N03]
 170 | 
 171 | | Condition when Delta_MTR is unavailable | Reporting consequence |
 172 | |---|---|
 173 | | Native errors, usability dispositions and label-free numerical checks are available | Report these with seed identities and their existing interpretation limits; a failed seed does not become scientifically eligible. |
 174 | | Otherwise eligible per-fit action descriptions or scale-independent quantities are already available under authorized stages | Retain their defined numerical values, permitted bands, supports and reasons for missing values: for example eligible per-fit headroom in mm, ranks, additivity or an eligible directed pair. Interpret none as a Delta comparison or as a complete three-fit claim. |
 175 | | A reading requires Delta_MTR | Mark its Delta state, Delta-normalized quantity and dependent outcome sentence unavailable. This includes H-above-Delta and all-policy-below-Delta propositions, positive-control scale decisions, half-width/Delta ratios and the joint zero/Delta cross-model theta cells. |
 176 | | A scale-independent numerical contrast or zero-position description would otherwise be valid | Retain it under its own eligibility, authorized-computation and band rules, with the missing scale stated; do not use it to fill a Delta-dependent cell or strengthen a required-three-fit reading. |
 177 | | Policy computation or inspection is still behind the scale lock | It remains behind that lock. This exception preserves independently permitted outputs; it does not authorize computing new policy gains while the required scale is unavailable. |
 178 | 
 179 | The report separates missing scale, failed F3, incomplete required fits and missing bands rather than assigning them a common negative outcome. Existing three-fit requirements for the positive control, full matrices and joint noise predicates remain; surviving outputs do not relax them. [C01][C03][C07][C16][C51][N03]
 180 | 
 181 | For each theta and each full-window policy U, publish each fitted system and the registered common-support aggregate, band and half-width/Delta where defined. Refit on MTR's own gains with the existing nested folds, exclusions and grids. Preserve S0, R_swap, tuned H_cv, G_direct and P_del in the registered positive control: its criterion is the maximum three-system full-window mean strictly above Delta. Required fit failure is “not completed”; completed-but-failed uses the registered workshop/preprint downgrade while retaining AutoBot's confirmatory and MTR's secondary roles. Calibration is a comparator, not a substitute sensitivity control. [C03] ( §§1.1,3)[C16] ( §4)[N01]
 182 | 
 183 | For theta1–4, let a finite nominal band [l,u] be below zero when u<0, above zero when l>0, and contain zero otherwise. Relative to model-specific Delta, use u<Delta, l>Delta and containment otherwise. Equality belongs to containment. Compare models parameter by parameter, not as a four-parameter verdict; also print literal point-sign agreement with unavailable checked before zero, then same/different. [C16] ( §§2–3)[N01]
 184 | 
 185 | **Fixed-text incorporation for signature.** Adopt C16 §§2–3 (no-state exit, full table fields, five ordered cells and theta1 main-text clause) verbatim, replacing Wayformer by MTR and W subscripts by M subscripts; AutoBot remains AutoBot. Adopt C16 §4's headroom and four-policy numerical sentences, missing-input rules and propositions with the same name substitution and MTR's own Delta. These incorporated clauses, not a free paraphrase, govern the paper text. This is MTR candidate text for signature; the prior Wayformer signature does not by itself authorize MTR. [C16][C17][N01]
 186 | 
 187 | **Cell 1 is the live branch against the known AutoBot development results**, whenever MTR has a defined state. Use this complete sentence, with actual values/control dispositions filled: [C16]
 188 | 
 189 | > For theta{k} on the development set, the nominal 98.75% band of {AutoBot | MTR | both models} contained zero{; in the other model the band lay {below | above} zero}. The three-system means were {gA} mm (AutoBot, band [{lA}, {uA}]) and {gM} mm (MTR, band [{lM}, {uM}]). Relative to its own Delta ({DA} and {DM} mm), AutoBot's band {lay below Delta | contained Delta | lay above Delta} and MTR's band {lay below Delta | contained Delta | lay above Delta}. The registered positive control did not pass on the development set for AutoBot and {did not pass | passed | was not completed} for MTR. For a model whose control was completed and did not pass, none of the five registered policies had a three-system mean realised gain above Delta. These bands are nominal, hold the three trained systems fixed, and are not confidence intervals. [C16]
 190 | 
 191 | If MTR has no state, report its registered reason and available values without a cross-model cell sentence. Cells 2–5 remain incorporated prospectively but cannot override the known zero-containing AutoBot bands. A failed completed positive control concerns the five registered policies' means under that criterion; it is not proof of no usable information or no learnable policy. A required fit failure is “was not completed”, not “did not pass”. [C16][N01]
 192 | 
 193 | Whenever MTR theta1 has a wholly positive band, also write: “In MTR, the deletion policy's realized development gain had a nominal band wholly above zero ({g} mm, [{l},{u}]); AutoBot's band contained zero.” This named observation is retained even in the position-statement cell. For theta2, theta3 and theta4, a positive/adverse band names, respectively, targeting beyond matched random removal, choosing beyond the same-row mean, and refilling beyond deletion. Distinguish three outcomes in the accompanying interpretation: “The nominal band spans zero and the operational reference; its precision does not resolve a gain at that scale” when both are contained; “The nominal band lay wholly below zero, indicating harm for this registered comparison” when u<0; and “The nominal band lay wholly below the model's operational reference” when u<Delta. The last may coexist with a wholly positive band or with zero containment and does not assert absence of useful selectors. These interpretations accompany, never replace, the fixed cell sentence. [C16][N01] [C16] ( §§2–3)[N01]
 194 | 
 195 | Four components remain separate. (1) The model-wide proposition that H's band is above Delta requires that position in each of the three systems; report each H, Hdel and Hcomb with its per-system band and the three-system point-only mean. Hdel/Hcomb are descriptive, not alternative ways to pass the H proposition. (2) The proposition that realized gains lie below Delta requires the three-system band of each of R_swap, tuned H_cv, G_direct and P_del to lie below Delta. Missing bands block the corresponding proposition. (3) Held-out primary and key secondary follow §8.6.2. (4) Additivity and projection/sign use their own readings, with no Delta comparison. [C16] ( §4)[N01]
 196 | 
 197 | ### 8.6.2 Held-out primary and key secondary: joint band positions
 198 | 
 199 | Keep primary N6 minus C-med, key secondary S minus N6, and descriptive S minus C-med. On the same support the third equals the sum of the first two; that identity supplies no independent evidence. Fit and freeze on development, then apply to the separately approved held-out recordings. Report signed three-system and per-system day-equal gains with eligible day/recording counts. The subject is these recordings, not unseen vehicles, dates or cities. [C05] ( §§2–4)[N01]
 200 | 
 201 | For each endpoint independently, report two nominal 98.75% bands: city-stratified day resampling and vehicle-ID/date clustering. They are unvalidated for these contrasts, neither confidence intervals nor significance tests. For each reference x in {0, full-precision Delta_MTR}, select one of the following four sentences when the point and both bands are available. Endpoints equal to x count as inside. [C05] ( §§3.3–4.5)[N01]
 202 | 
 203 | | Position of x | Fixed sentence template |
 204 | |---|---|
 205 | | Outside both on the same side | “{Zero / Delta_MTR} lies {below / above} both bands.” |
 206 | | Outside day band, inside cluster band | “{Zero / Delta_MTR} lies outside the day-resampling band alone; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {zero / Delta_MTR}.” |
 207 | | Inside both | “{Zero / Delta_MTR} lies inside both bands.” |
 208 | | Outside cluster band, inside day band | “{Zero / Delta_MTR} lies outside the cluster band alone; this does not strengthen the description.” |
 209 | 
 210 | **Numerical paper text**, from C05 §§3.3–3.4 with MTR system identity and scale: print the common header “Held-out population: {D} eligible vehicle-days, {R} recordings”, even if the primary is NA, and report each endpoint independently. [C05]
 211 | 
 212 | > Across the {D} eligible held-out vehicle-days ({R} recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of {g} mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems ({a}, {b}, {c} mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities. [C05]
 213 | 
 214 | > On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of {g} mm (N6 error minus S error; positive means lower error under S; systems {a}, {b}, {c} mm). [C05]
 215 | 
 216 | > Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l_day},{u_day}] mm (city-stratified day resampling) and [{l_cluster},{u_cluster}] mm (vehicle-ID/date clustering). [C05]
 217 | 
 218 | Print the two-band sentence when both bands exist; select the registered joint-position clauses above separately for zero and full-precision Delta_MTR. Incorporate C05 §3.4's four English position sentences verbatim with Delta_MTR replacing its AutoBot Delta, including “only” in cases 2 and 4 [C05]; the table is an explanatory rendering, not a replacement for those signed sentences. Display signed mm values to three decimals; compare unrounded values. Append “(error was higher under N6)” or “(error was higher under S)” for a negative point, “(no difference)” at exact zero, and no suffix for a positive point. Display “Delta_MTR = {d} mm (1% of MTR development native error; an operational reference, not a practical-effect threshold)”. Missing-point and missing-band branches below replace the applicable numerical/band sentences. [C05][N01]
 219 | 
 220 | The nuPlan claim concerns applying development-fitted, frozen calibration, N6 and S to these later eligible recordings without held-out refitting. It addresses extension of those fixed procedures across that recording split, subject to its overlap/dependence disclosures. WOMD instead refits calibration and policies inside nested scenario folds. Agreement there supports recurrence after local fitting in WOMD; it does not show transport of a fitted nuPlan rule or its coefficients. [C05][C12][N01]
 221 | 
 222 | If the point is unavailable, report NA/reason without a numerical or direction sentence. With one band, print its endpoints, missing method/reason and “single nominal 98.75% band; paired reading unavailable”, followed by [C05]: “Only the {day-resampling / cluster} band could be computed ({missing_band} band unavailable because {failure_reason}); no two-band reading is made.” Add “this band assumes independent vehicle-days” for the day band, or “this band alone does not support a directional statement” for the cluster band. With neither band, retain a finite point and both reasons, without position language. [C05] ( §§4.5,11.15)[N01]
 223 | 
 224 | Preserve the distinct variance fallback: a positive maximum corrected component can replace a nonpositive combined variance; zero maximum yields the frozen zero-width fallback for theta, but an unavailable cluster band for these new contrasts. Theta's zero-width band requires the registered warning that its width does not establish coverage. For theta's fourth joint-position case, report actual cluster/day SEs and use the smaller-cluster-variance sentence only if that SE ordering is observed [C05]; band positions do not determine SE order. Integrity failures are not statistical missing-band cases and do not justify changing support. [C05] ( §§4.2–4.5,11.15)[N01]
 225 | 
 226 | ### 8.6.3 Matched-search noise: exact ordered branches
 227 | 
 228 | Documentary workload estimate from signed design §8.9 item 4: **30,051,639 evaluated inputs per seed for nuPlan; 36,420,498 per seed for WOMD**. These are inherited counts, not measured wall time, GPU-batch calls or an authorization to execute. The noise arms remain outside the main-ledger formal/certificate dual scoring. This revision adds no experiment or noise workload. [C01][N01]
 229 | 
 230 | At delta=0.1 m, rho and rho_b are the three-level means of zero-floored per-window translation maxima divided by mean replacement H on identical support. N1 changes one agent per try, N1b changes all 31 with independent directions; both use 31L tries. All six nominal 98.75% bands are required before a search sentence. Missing/nonfinite bands give numerical reporting with reasons, even if one method's three available bands are high. [C06] ( §§1–2)[C07] ( §1)[C03] ( §2.4)[N01]
 231 | 
 232 | 1. High: either method has all three lower endpoints strictly greater than 0.50. Print separately for each qualifying method: “For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits).” Report the other method's per-fit values/bands. If N1b alone qualifies, append: “If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.” [C07] ( §1)[N01]
 233 | 2. Otherwise low: both methods have all three upper endpoints at most 0.20. “With the same number of tries, 0.1 m translations of one object or of all objects together yield at most one fifth of mean H for each of the three checkpoints (nominal 98.75% upper limits).” [C07] ( §1)
 234 | 3. Otherwise numerical reporting. Larger amplitudes 0.3, 1.0 and 3.0 m and the L≥32/U32 comparison have no wording thresholds [C07]. At K=31 the N1 prefix is 32 draws per slot and N1b prefix 992; reuse the registered same-support candidate-count quantity. [C03] ( §2.4)[C07] ( §1)[N01]
 235 | 
 236 | High weakens a distinctive-agent-choice account of H; low favors that distinction within this specific comparison; the middle branch leaves it unresolved. Neither says generic noise explains a fraction of causal importance. [N01]
 237 | 
 238 | ### 8.6.4 Retest versus incoming transfer: exact ordered branches
 239 | 
 240 | R(epsilon) is the original target-fit winner's signed gain on its perturbed ledger divided by perturbed H. T is the mean of two incoming source-fit transfer ratios on the original target; S=(R(0.1)−T)/(1−T). Option C evaluates both original source winners on the same perturbed target: each incoming ratio divides by that target's perturbed mean H; T′ averages those ratios and S′=(R−T′)/(1−T′). Report T′/S′ at 0.01 and 0.1 m, and point-only H′/H. These are normalized comparisons, not identifiable components of a decomposition. [C07] ( §2)[N01]
 241 | 
 242 | Use the registered paired 10,000 city-stratified day draws, seed 20261021, recomputing numerators, denominators and the two incoming ratios within each draw; ratio bands use linear .00625/.99375 quantiles. Undefined required draws make that quantity's band NA, not a reduced-draw band. Do not replace a missing incoming source by the remaining source. [C03] ( §2.4)[C07] ( §2)[N01]
 243 | 
 244 | Apply in this order:
 245 | 
 246 | 1. Require exact zero-amplitude full-ledger replay and each of the three R(0.01) points at least R(0.1). A missing required R or failed premise stops interpretation and prompts investigation. Unexpected missing/duplicate/misbound action identities are integrity failures. [C07] ( §2)[N01]
 247 | 2. After the premise, any defined 0.1 m upper endpoint of S or S′ strictly below zero takes priority, even with another band missing. In seed order 06,07,08 and S before S′ print each witness: “For checkpoint {B} at 0.1 m, the nominal 98.75% band for S has an upper limit below zero; this comparison indicates R below T and requires investigation.” For S′ replace S/T by S′/T′. No later branch is used. [C07] ( §2)
 248 | 3. Without a negative witness, missing required 0.1 m bands gives numerical reporting. With six bands, all lower endpoints at least 0.80: “At the nominal 98.75% lower limits, each checkpoint's own winners keep at least 80% of their normalized excess over cross-seed transfer under a 0.1 m perturbation.” [C07] ( §2)
 249 | 4. Otherwise all six lower endpoints at least 0.50: the same sentence with “at least half”. [C07] ( §2)
 250 | 5. Otherwise all six bands satisfy l≤0≤u≤0.20: “Under a 0.1 m perturbation, each checkpoint's own winners retain no more than other seeds' winners transfer, to within 0.20 on the normalized scale.” [C07] ( §2)
 251 | 6. Otherwise report numbers. Neither amplitude licenses “numerical accident”. The 0.01 m T′/S′ descriptions do not determine the 0.1 m branch; required premise/integrity checks still apply. [C07] ( §2)[N01]
 252 | 
 253 | ### 8.6.5 Additivity, projection/sign and number of fits
 254 | 
 255 | Additivity analyzes the replacement D/F tables: row/column structure, residual interactions and out-of-grid verification. Projection/sign analyzes movement relative to realized error directions, with its own remainder bound, dead zones, integer denominators, donor support, sign readings and failure rules. Algebraically implied gain-side sign agreement and related L/K/p identities are not independent evidence. The adopted MTR query populations and separately named same-sample rows are specified in §3.1; the six-mode Wayformer module is not itself an MTR release. Retain separate development and held-out sites; using the same held-out recordings does not create an additional independent sample. [C04][C18] ( §2)[C29][N01]
 256 | 
 257 | One authorized usable checkpoint can support its own native error, numerical checks and otherwise eligible per-fit/scale-independent descriptions under §8.6.1. Its usability alone cannot supply missing native inputs for the three-fit scale or satisfy a required-three-fit reading. Conversely, a failed F3 does not make an otherwise valid registered native scale input missing. Two eligible fits can supply a specified directed pair, not a substitute two-seed Delta_MTR. Apply the missing-scale and computation-lock rules in §8.6.1 and each reading's original eligibility conditions. The registered aggregates and joint branches require their named inputs and eligible systems. Bands condition on the fitted systems and do not estimate training-seed population uncertainty. A negative per-fit result does not change checkpoint designation or confer held-out eligibility. [C01][C03][C07][C16][C51][N03]
 258 | 
 259 | ## Annex W. WOMD registration — separate signature scope
 260 | 
 261 | **Independent Signature B scope.** Signature B establishes the scientific registration in this annex, with the explicit imported definitions below; implementation, scoring and label access require later release. Signature A is neither a prerequisite signature for these definitions nor a substitute for B. A reader of B can identify its editing, outputs, designated fits, order comparison, packing and access scope here without treating nuPlan run paths or gates as WOMD evidence. [C01][C08][C12][C51][N03]
 262 | 
 263 | - **Edit and output definitions imported from §3's compact-edit and output-binding paragraphs and §3.1:** fix the native/candidate membership before editing; compact deletion removes the outgoing object, shifts the remaining objects and false-mask pads the tail, without admitting a new object. Compact replacement shifts the remaining objects and appends the specified outside candidate. Keep object histories, masks and positions together. Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward; full-64 probability Top-1 uses the signed lowest-raw-ID tie rule. Probability-weighted ADE uses full 64 and minADE uses actual retained six. N6/S share the stated 36-column F0; uncertainty, native-mode placebo and projection use §3.1's adopted per-use definitions, including the independent no-action baseline when outside the six. [C01][C12][N03]
 264 | - **Designated WOMD fits:** seeds 20261006, 20261007 and 20261008 each use the final checkpoint at completion of epoch 40 of their predesignated WOMD run, preserving attempt lineage, as adopted in §4. This imports the scientific designation, not the nuPlan source/archive paths in §4's table. WOMD target paths, run identities, actual-consumption evidence and source/archive checkpoint receipts belong to the actual WOMD delivery. No result-based selection or replacement run is introduced. [C14][C51][N03]
 265 | - **WOMD order comparison:** incorporate C08 §4 item 6 and CL197 §3A for each seed's eligible WOMD analysis. For each window and occupied slot, remove that object, compact the others and restore that same object to the last occupied slot, changing order but not content. Report scene-equal mean signed gain, mean absolute gain and mean of within-window maxima beside best deletion/replacement under the inherited rules. This is the WOMD order comparison, not the nuPlan seed-07/timing-list writeback scope. [C08][C55][C56][N03]
 266 | - **Packing and covered readings:** carry the signed MTR design's §§10.1–10.3 clauses into WOMD through §10.4: formal consecutive groups of 128 actions within each window with the actual partial tail and no companion rows, plus a separate one-action certificate ledger. Apply the stored 64-query/actual-six substitutions, coordinate discrepancy disposition and formal-ledger primacy. The imported Amendment 03 §5A scope covers main ego-ledger oracle, policy/component, theta, descriptive, additivity, rank, transfer, probability-weighted and minADE readings as applicable to this annex; preserve its narrower a-priori-bound scope. Noise and non-ego separate ledgers remain outside dual scoring. Use WOMD scene support, weighting and its own registered scale/dispositions, not nuPlan day weights or Delta_MTR. [C01][C19][C51][N03]
 267 | - **Order and access boundary:** formal primitives precede certificate primitives with separate receipts in the same later-released per-seed process/access. Fitting, fixed choices and derived comparisons follow from permitted stored primitives at their registered stages, with formal choices/support fixed for certificate sensitivities and no certificate refit. C12's one-process-per-seed rule governs the combined authorized WOMD reading; no import of nuPlan's fifteen separate noise accesses is made. Preserve the WOMD prerequisite gates, eligible-seed and failure dispositions. §7's nuPlan B4 extra native-anchor scalar and its two exploratory panels are not imported into B. [C12][C19][C51][N03]
 268 | 
 269 | B also covers the membership prescription, local nested fitting, W4/W2/W1/W3 hierarchy, scene resampling, placebo and coordinate-first longitudinal-bias clauses below; noise definitions and ordered language import §8.6.3–4 with WOMD substitutions. It does not claim transport of fitted nuPlan coefficients. B's signing declaration is §12.B. This candidate itself remains unsigned. [C12][C51][N03]
 270 | 
 271 | ### W.1 Population, exposure and source-by-source mapping
 272 | 
 273 | WOMD remains a separate cross-dataset replication with local nested refitting. The paper may say “The incremental pattern recurred after calibration and policy fitting within WOMD scenario folds”; it may not infer that a fitted nuPlan policy transferred without adaptation. This differs from the frozen-policy held-out nuPlan application in §8.6.2. [C12][N01] Use the registered evaluation shard population and eligible ego-centered scenes, one window per scene, anchor raw frame 20, 21 history frames and 60 future prediction frames, with the first 30 future frames for the three-second score. Preserve qualification and native preprocessing exclusions with reason counts; the final eligible scene count is a later authorized output, not assumed to equal the input inventory. Scene-equal weighting replaces vehicle-day weighting. [C08] ( §§0,2,4)[C01] ( §11)[N01]
 274 | 
 275 | **Prescribed training membership and order.** The existing owner-approved CL829/CL211 rule binds MTR WOMD training to the physical objects corresponding to CL211's 486,484 records, in the actual AutoBot WOMD formal-training order. Match physical identity by (scenario_id, center_objects_id), not positional record keys. The 507 extra constructed rows are excluded from the frozen training list; existing constructed data are not rebuilt or modified by this rule. This prescription is distinct from later evidence of actual MTR consumption: the training delivery must bind the physical-identity-to-MTR-row mapping, order and run receipts. No present claim is made that consumption has been verified. [C14][C49][N02]
 276 | 
 277 | | Source | Carry/substitute/omit and scientific consequence |
 278 | |---|---|
 279 | | C08 original registration §§0–4, items 1–8 | Carry input/identity checks, native-versus-constant-velocity usability, E/H/Hdel/W/random/boundary/ratios/concentration, full and held-cell additivity, D/U1/U32/Uall, order controls, usable-fit pairs and exploratory CausalAgents comparison. Substitute MTR K=31, output conventions and own designated checkpoints. Training hyperparameters/epoch counts are those of signed MTR, not AutoBot's 100 epochs. |
 280 | | C09 Addendum 01 | Carry the trajectory-filter target definition and disclosure that official tracks-to-predict is not the training target selector. Retain build-time hash-seed provenance; omit the void pilot estimates and old byte-match claim. |
 281 | | C10 Addendum 02 | Disclose the corrected AutoBot precedent (486,484 records, replacing the old 25.5% estimate); do not claim it measures MTR's produced data or optimizer updates. MTR's prescribed membership and order are fixed by the CL211 rule above; its actual consumption and update count remain training-delivery evidence. [C14][C49] |
 282 | | C11 Addendum 03 | Carry per-seed seed/hash/data-order identity principle and exclusion of void attempts. Its AutoBot run IDs are historical, not MTR designation receipts. |
 283 | | C12 Addendum 04 items 9–10 | Carry matched-search, retest and option C with scene aggregation, full-universe random numbering, same-scene matching and three-passer branch requirement. Substitute 31L and √31, N1b U32 prefix 992, and MTR query storage. |
 284 | | C12 item 11 | Carry partial H rank correlation controlling native errors/L and stratified correlations for usable pairs, with empty/constant exclusions. Point-only. Separates marginal window difficulty from action portability. |
 285 | | C12 item 12a | Carry donor/sign/rotation placebo constructions, separate replacement/native-mode action sets, declared numerator and denominator populations and arithmetic mean of per-fit ratios. Use §3.1's actual native NMS-six population with an independent no-action baseline and raw-query identities. A donor ratio is not a fraction caused by the true future. |
 286 | | C12 item 12b | Carry heading-aligned bias profiles, speed/acceleration strata and distinct scene-equal evaluation versus record-equal training summaries; use the full-64 probability-weighted trajectory defined below. [N02] Training figures require their separate permission; this draft reads neither. |
 287 | | C12 item 13 | Carry C-train and C-eval as different comparators, defined below. Their difference describes calibration-source sensitivity, not selection. |
 288 | | C12 item 14 | Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se with own-model fits, original exclusion sets/grids and no post-result reselection [C12]. Omit T1/T2, offset bank and excluded S variants. |
 289 | | C12 item 15 and §§7–8 | Carry W4/W2/W1/W3 hierarchy, separate 95% endpoint bands, passing-seed fallback and ordered language; preserve one authorized evaluation read per seed after preparation. Original P1–P15 and nuPlan forecasts remain attributed historical predictions, not forecasts elicited for MTR. |
 290 | 
 291 | CausalAgents remains exploratory: signed outgoing and incoming row/column effects, matched-distance and full-candidate variants, and absolute effects use the C08 definitions and 95% scene intervals. Preserve selected-versus-unselected directions and the correction to the outgoing absolute-effect convention; do not use an internal signal label as the paper's endpoint verdict. [C08] ( §4.8)
 292 | 
 293 | **Item 12b: full-distribution longitudinal bias.** For each evaluated time t, first form the mean native trajectory coordinate mu(t)=sum over q=0,...,63 of p_q times x_q(t), using the complete stored native softmax probability vector, without renormalization or NMS truncation. Then compute the longitudinal positional error of mu(t) using the inherited heading-aligned coordinate/sign convention and the target position at that time. Summarize its longitudinal bias at 1, 2 and 3 seconds beside signed Top-1 and constant-velocity predictions with the inherited strata and weighting. Use this identical coordinate-first definition in the training and evaluation profiles. A probability-weighted ADE averages norms/errors and cannot stand in for this mean trajectory; a six-query unnormalized coordinate sum is not used. [C12][C50][N02]
 294 | 
 295 | Disclose before MTR signature that the AutoBot development results and CL800 reading in §2 were known, as were the endpoint hierarchy and noise-language precedents. The original WOMD registration's “no evaluation results known” statement describes its historical signing time, not this draft's time. The signer records AutoBot WOMD endpoint/noise outcomes and relevant Wayformer results separately in §12.B according to actual knowledge at signing; no historical statement here substitutes for that declaration and no outcome is inferred from a filename or training status. [C12 version history,§§0,7][C23][N01]
 296 | 
 297 | ### W.2 Baselines, eligible seeds and scale
 298 | 
 299 | Each designated fit receives the paired native-model minus constant-velocity error comparison, with the inherited 95% upper bound strictly below zero required for usability. Report every seed's outcome; failed-fit error quantities are archived without scientific interpretation. Analyze pairs only when both fits pass [C08][C12]. [C08] ( §4)[C12] ( §7 equality table)[N01]
 300 | 
 301 | C-eval is fitted within the nested evaluation folds, not on training records: scene fold = integer SHA256("womd-fold-v1|" + scenario_id) modulo five. Each excluded-fold set fits P10 signed residual medians on its remaining replacement-eligible scenes, with P3 fallback; empty P10 and P3 is failure, not zero correction. Apply calibration to the full eligible scene support. Fit N6 and S separately using their prescribed cross-excluded residuals and own parameters; incremental gains are zero on abstention and nonreplaceable scenes while calibration remains. [C12] ( §§5–6)[N01]
 302 | 
 303 | C-train uses each MTR fit's WOMD training ego records with speed at least 0.5 m/s, record-equal coordinate/time medians within training-speed deciles. It leaves evaluation speeds below 0.5 m/s uncorrected. A required training bin with fewer than five records or nonfinite values is not silently replaced by zero. C-train minus S0 therefore measures transport of a training-derived correction; it is not C-eval. [C12] ( §5)[N01]
 304 | 
 305 | Define Delta_MTR_W = 0.01 times the mean native scene-equal Top-1 ADE over the usable designated fits, on the final eligible evaluation scenes including L=0. Calculate it after all seed usability dispositions and before endpoint bands/statuses; hold it fixed thereafter. Its sampling error is not included in the endpoint bands. Keep this WOMD scale separate from nuPlan Delta_MTR and the wrapper's m. After the usability dispositions, compute the wrapper scale m from permitted stored native summaries: use seed 07 if usable, otherwise the lowest-numbered passer, or 07 for archive-only if none pass. This adds no access. [C12][C51] [C12] ( §§1–3,7)[N01]
 306 | 
 307 | | Usable registered seeds | Reporting |
 308 | |---|---|
 309 | | Three | Average the three gains within each scene, then resample scenes; report individual fits beside the aggregate. Noise wording requires its further numerical premises. |
 310 | | Two | Average those two within scene; explicitly say “two of three registered seeds passed” wherever the aggregate is used. W1–W4 statuses are permitted. Noise search/retest joint wording is not applicable; missing incoming sources are not replaced. |
 311 | | One | Report that fit's numerical descriptions. Delta_MTR_W and combined quantities are NA; W1–W4 are undetermined. Do not apply combined descriptive or replication sentences. |
 312 | | Zero | Report usability results, combined quantities/Delta NA, noise readings not applicable and other readings NA. |
 313 | 
 314 | This table follows C12 §7; it is not a license to drop a failed fit from a three-fit claim. [N01]
 315 | 
 316 | ### W.3 Endpoint-specific uncertainty and ordered language
 317 | 
 318 | | Endpoint | Role and positive-gain definition | Rival explanations and paper consequence |
 319 | |---|---|---|
 320 | | W4 | Primary: J(C-eval)−J(N6) | Learned one-forward correction beyond fold calibration versus calibration sufficiency; positive evidence extends this correction result to these WOMD scenes. |
 321 | | W2 | Key secondary: J(N6)−J(S(F0)) | Added value of the selected-action bundle versus one-forward correction; negative evidence favors N6, not a universal claim against context selection. |
 322 | | W1 | Secondary: J(C-eval)−J(S(F0)) | Total selection bundle beyond calibration versus calibration sufficiency. It cannot isolate incoming-agent choice. |
 323 | | W3 | Secondary: J(S0)−J(C-train) | Training-derived correction transfers versus training/evaluation residual mismatch. It says nothing by itself about a context-selection rule. |
 324 | 
 325 | Each endpoint receives its own conditional 95% scene-resampling percentile interval, .025/.975, on the shared 20,000 draws and declared passing-fit support. They are not a combined “at least one succeeds” family. W1=W2+W4 on the same support and in each paired resample; interval endpoints are not added. A finite point with an unavailable interval remains numerical but has no endpoint status. [C12] ( §7)[N01]
 326 | 
 327 | In the following ordered table g,l,u are that endpoint's full-precision point and bounds, and Delta is Delta_MTR_W. These are the governing A–E branches translated into English. [C12] ( §7)
 328 | 
 329 | | First applicable state | Condition | W4/W1/W3 language | W2 language |
 330 | |---|---|---|---|
 331 | | A | l>0 and g≥Delta | “The gain is positive and its point estimate reaches Delta.” Do not claim a lower bound of Delta. | “S exceeds N6, and the point estimate reaches Delta.” |
 332 | | B | l>0, g<Delta, u≥Delta | “The gain is positive, its point is below Delta, and gains at least Delta are not excluded.” | “S exceeds N6, with point advantage below Delta; an advantage at least Delta is not excluded.” |
 333 | | C | l>0 and u<Delta | “There is a positive gain, with upper bound below Delta.” | “S exceeds N6, but the upper bound on its advantage is below Delta.” |
 334 | | D | l≤0 and u<Delta | “A positive gain was not shown; gains at least Delta are excluded by this interval.” If u<0, add “the policy is worse than its comparator.” | “The upper bound on S's advantage over N6 is below Delta.” If u<0, add “N6 exceeds S.” |
 335 | | E | l≤0 and u≥Delta | “The comparison is unresolved.” | “The comparison is unresolved.” |
 336 | 
 337 | In A, W1 may additionally say that gain of this directional-prior selection policy over evaluation-fold calibration recurred on WOMD; W4 may say this for the one-forward fixed-step correction. Other states do not use that replication wording. In MTR these remain secondary, checkpoint-conditional observations, never AutoBot confirmation. State D includes wholly negative intervals and must not conceal that harm. [C12] ( §7)[N01]
 338 | 
 339 | ### W.4 Original 2,000 draws, addendum 20,000 draws and descriptive branches
 340 | 
 341 | Preserve the original items 1–8 at 2,000 scene draws, PCG64(20261115), common index rows across fits. The addendum's items 9,10,12–15 use 20,000 rows: first generate (2000,n), continue the same generator for (18000,n), preserving the exact original prefix and scene ordering. This extends the draw count, not the number of independent scenes. Original items retain their inherited missing-value handling; an undefined required addendum draw makes that quantity's band NA. All scene intervals assume independent scenes and condition on the stored fits. [C08] ( §4)[C12] ( §§1–3,7)[N01]
 342 | 
 343 | Noise means and ratios use nominal 98.75% scene bands; ordinary cross-fit item 7 retains 95% primary and nominal 98.75% auxiliary bands on its original prefix, with its transfer ratio point-only. Noise cross-window ranks and three-fit arithmetic means are point-only; H′/H is point-only. Descriptive policy contrasts and permitted bias means use 95%; combined N6−M1 and M2−C-eval additionally show 98.75% from the same rows. Small reported cells with at most four units disclose counts instead of quantiles. [C12] ( §§1–3,7)[N01]
 344 | 
 345 | For WOMD noise, use §8.6.3–4's exact branch order with scene means, three usable seeds, the same six-band completeness rule for search, and the WOMD integrity dispositions. Add “treating scenarios as independent” inside the high/low search sentence's band parentheses and the retest 80%/half lower-limit parentheses. The low-retention retest sentence ends “(nominal 98.75% bands, treating scenarios as independent).” The √31 sentence and negative-witness diagnostic sentences do not acquire this phrase. Unlike the nuPlan wrapper's stop on confirmed zero perturbed H, WOMD's specified zero-headroom case yields dependent ratios/bands NA while independent quantities remain; integrity failures still stop interpretation. [C07][C12] ( §§1–3)[N01]
 346 | 
 347 | Carry these additional ordered descriptive readings: N6−M1 at 95% favors the layer-axis direction if l>0, the full predicted direction if u<0, and is unresolved otherwise, with matched firing and step size. M2−C-eval at 95% describes that donor policy's gain/harm/unresolved interval, without attributing N6's source of benefit; donor substitution can change fitted model and membership. Compare the combined 98.75% category and mark level-dependent if different, retaining the 95% reading; absent auxiliary band is labeled unavailable. N6−M2 and N6-1se−N6 remain descriptive numerical contrasts. [C12] ( §7)
 348 | 
 349 | For the bias profile, apply C12 §7's order: any required empty/at-most-four cell makes the combined reading NA; positive evaluation and training mean bias with training/evaluation ratio at least 0.5 supports the same-direction/at-least-half sentence, ratio below 0.5 supports same-direction/below-half; nonpositive evaluation mean reports that fact without a ratio, and positive evaluation with nonpositive training reports the differing signs. For donor placebo ratios, each action set separately states whether the mean per-fit ratio reaches 0.5 or does not; NA gives no sentence. None is a causal-share statement. Historical P1–P15 probabilities remain historical and are not scored as MTR forecasts. [C12] ( §§4,7)[N01]
 350 | 
 351 | ### W.5 Inputs and reader boundary
 352 | 
 353 | The existing MTR history/map input delivery identifies [server path] on 241, an inventory of 5,858 windows, 14 released fields and zero stored future fields. Its build record is “build, not a read”; it does not establish prediction or scoring completion. The five synthetic decoder fields and evaluation-forward independence are later checks at the prediction boundary. [C24] ( §§1–3)[C01] ( §§5,11)[N01]
 354 | 
 355 | Prepare and identify prediction ledgers before the separately released evaluation join. The WOMD precedent combines authorized native, policy and noise computations in one evaluation-label process per seed; aggregate cross-fit quantities later from permitted keys and action ADE scalars. Do not transplant nuPlan's fifteen noise accesses into WOMD. Do not persist future coordinates or per-frame error vectors. Signature B establishes this annex's scientific registration, including the WOMD packing and covered readings explicitly stated at the start of Annex W. Implementation and reader/label-access release follow separately. The nuPlan B4 additional scalar scope remains confined to A and does not extend to WOMD. This unsigned preparation does not authorize implementing or using the reader. [C51][N03] [C12] ( §§1–3,8)[C01] ( §10.4)[N01]
 356 | 
 357 | ## 9. Settled sources and handoff
 358 | 
 359 | Already settled: 31-agent budget, MTR map scheme/configuration, 64-query Top-1 and weighted-ADE rules, formal development packing plus certificate, and the separate §8.6 signature boundary (C01 §§2,10–11; C02). nuPlan local reads and lab-drive archival are settled in C21–C22. MTR exposure retraining is outside scope (C01 §2). Final-completed-epoch-40 designation for each predesignated run is adopted by the owner in §4; actual checkpoint identity remains pending delivery. [N01]
 360 | 
 361 | | Stage | Work product and ownership | What can be concluded / next boundary |
 362 | |---|---|---|
 363 | | Preparation now | This English draft, evidence/source list and adopted blind rulings; PC documents. Original CL829 session retains 142 training. | Ready for final cross-family review and subsequent separate signatures; no empirical MTR result or signature claimed. |
 364 | | Each final checkpoint | Original executor returns designation, attempt/epoch lineage, source/archive hashes and receipts. Later released evaluation work binds that fit and completes outstanding S4/future handling and label-free predictions. | Per-fit identity and label-free behavior; native ADE or F3 waits for its authorized access. |
 365 | | Three eligible development systems | Under later release: own F3 dispositions, formal/certificate primitive scoring, native Delta lock, own nested fits, controls, theta/transfer/noise and separate mechanism readings. | Registered fixed-fit aggregate and endpoint-specific outcome language; freeze final fits and prepare 7b. |
 366 | | Held-out evaluation | Separate 7b release, bound input construction, frozen actions/calibration/difficulty/donor maps, single authorized join and paired bands. Held-out certificate scope decided there. | Descriptive claims for the eligible held-out recordings; no release inferred from development preparation. |
 367 | | WOMD evaluation | Separate registration and reader release, completed designated training, usable-fit disposition, scene support and one-per-seed access plan. | W4/W2/W1/W3 and WOMD-specific branches; never merge with nuPlan inference. |
 368 | 
 369 | ## 10. Reading and preparation record
 370 | 
 371 | Premises closed for this draft: dispatch and adjacent PASS-byte match; C13 science map and C15 synthesis; C01/C02 design and signature clauses; C03 reusable scientific rows; C04 strengthening ruling; C05 joint-band/missing-band rules; C06/C07 noise definitions and amended language; C08–C12 WOMD definitions, corrected training provenance, endpoint and resampling branches. Later Wayformer Amendment 02 r8 and its signature (C16/C17) supersede the r5 pointer inside the older MTR design for the four-component reading; use r8's primary-H and all-four-policy propositions, not the older unrestricted description. Packing comes from C01's signed substitutions over C19. [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C15][C16][C17][C19]
 372 | 
 373 | Implementation reading: shared semantics and ledger source read in full; common constants and MTR mask/attention path read at the relevant interface. These establish the generic editor and static mask handling, not an MTR deployment. Training/custody evidence read: accepted short-run gate, seed-06 recovery release and 07/08 storage supplement. Context read: existing CL800 interpretation and future-free WOMD input delivery. C29 supplies the projection/sign interface and shows why a six-mode binding needs an MTR substitution. [C20][C21][C22][C23][C24][C25][C26][C27][C28][C29]
 374 | 
 375 | Unread or intentionally unverified: live server/process/checkpoint state; MTR score tables and label data; protected held-out inputs; the complete transitive implementation and historical citation corpus behind the precedent registrations; every later line's current progress. Long historical registers were used for their relevant governing clauses, not audited as current execution reports. This is a Tier-1 preparation, not a launch, execution audit or signature gate. Later implementation bindings and checkpoint receipts remain explicit handoff inputs. No new test, harness or model computation was created. [N01]
 376 | 
 377 | Provenance classes: definitions and thresholds above are documentary carryovers; the anchored decomposition and same-support contrast sums are algebraic identities with stated conditions; proposed paper implications are inferences. Counts cited are registered/documented support counts, not independently reconstructed from protected data in this task. Final owner review should not treat a PASS receipt as scientific approval. [N01]
 378 | 
 379 | Revision reading: C35 and its matching receipt were checked against the original draft; C36 P8 and C37/C38 close the source-action producer and matrix-consumer semantics. C19 §5A closes staging/output scope, not presence of a native-anchor scalar in an actual MTR output. C39 closes uncertainty definitions. C16 §§2–4 and C05 §§3.3–4.5 supply the fixed text incorporated above; C01 §8.9 supplies documentary workload. No MTR runtime/output schema or label-dependent result was inspected, and no new test or research code was written. [C35][C36][C37][C38][C39][C40][N01]
 380 | 
 381 | ## 11. Owner blind rulings and exact-text signature boundaries
 382 | 
 383 | The current owner instruction adopts the following choices before scores, with the r2 review amendments incorporated. This is a record of the instruction used to prepare the candidate, not a representation that the final candidate has already passed cross-family review or been signed. No open scientific-choice questionnaire remains in this candidate. [C41][N02]
 384 | 
 385 | | Item | Adopted candidate clause |
 386 | |---|---|
 387 | | Checkpoint | Each predesignated seed run's checkpoint at completion of epoch 40, with original attempt lineage (§4). |
 388 | | Context edit | Compact deletion with no admission of a new object; compact replacement; in-place editing remains an order-sensitivity reading (§3). |
 389 | | NMS and Top-1 | Actual returned six IDs and order for each forward/packing, including ties; independently, full-64 probability Top-1 breaks exact ties by lowest raw query ID (§3.1). |
 390 | | Shared F0 and uncertainty | N6 and S share the stated 36-column representation, including actual NMS return order; uncertainty uses the full-64 distribution (§3.1). |
 391 | | Native-mode placebo | Reselect among the actual six; signed Top-1 is the separate no-action baseline. Keep and disclose eligible windows whose tied baseline falls outside the six; no candidate edit is added (§3.1). |
 392 | | Projection/sign | Report error-best actual retained-six and full-64 probability-Top-1 readings separately. MTR rows are separately named on the same nuPlan samples; existing Wayformer S3/S4 rows remain, and shared-sample architecture comparisons count as one sample (§3.1). |
 393 | | B4 | Adopt separate hindsight-oracle and nested-OOF G_direct panels, one additional edited-native-anchor ADE per switched legal replacement per packing in the planned access, each packing's own native anchor, and later joins by formal action keys (§7). |
 394 | | WOMD membership | CL211's 486,484 physical training objects and prescribed order; exclude 507 extra constructed rows. Prescription and evidence of actual consumption remain distinct (W.1). |
 395 | | WOMD longitudinal bias | Form full-64 probability-weighted coordinates at each time before longitudinal error; use the same definition in training and evaluation (W.1 item 12b). |
 396 | 
 397 | **Signature A — nuPlan.** The eventual owner signature identifies this candidate's exact SHA-256 and expressly signs §8.6 together with its nuPlan dependencies in §§1–7 and the applicable clauses above. It completes the separate scientific outcome-map boundary left out of C02. The scope includes development readings and later held-out frozen-policy readings, not a new training release or access permission. [C02][N02]
 398 | 
 399 | **Signature B — WOMD.** A separately identified owner signature establishes Annex W as the scientific registration, including its explicit §3 edit/output imports, §3.1 conventions, final-epoch-40 designation for the three WOMD runs, own order comparison, packing, covered readings and one-process-per-seed boundary, together with membership, bias, local fitting, endpoint and resampling clauses. Implementation and reader/label-access release follow separately; the nuPlan B4 additional scalar scope is not imported. Signature A does not imply B. The scientific claim remains recurrence after local fitting, not transport of frozen nuPlan coefficients. [C51][N03] [C12][N02]
 400 | 
 401 | **Current status for both scopes:** prepared for final cross-family review, then owner signature; unsigned. Runtime bindings, final checkpoint hashes and actual-consumption receipts remain later execution evidence under the settled definitions, not reasons to reopen the blind choices. This document performs no server operation, training change, label access, test or research-code addition. [N02]
 402 | 
 403 | Candidate reading record: the r2 draft and matching r2 review/PASS receipt close the revision baseline; C44–C46 support actual NMS output identity and order; C49 closes prescribed WOMD membership; C47–C48 close shared sample identity; C50 supplies the original longitudinal-profile clause adapted by the owner's instruction. The earlier source record in §10 remains scoped documentary evidence. Live servers, checkpoint contents, labels and actual MTR consumption remain unread/unverified. [C41][C42][C43][C44][C45][C46][C47][C48][C49][C50][N02]
 404 | 
 405 | ## 12. Knowledge declarations to complete at signature
 406 | 
 407 | These are separate signing-time declarations, not result requests. The owner fills each field from what they actually know at the time of the respective signature, including partial or indirect knowledge. Blank means uncompleted, not unknown or negative. No result file was opened to populate this table. Earlier disclosed AutoBot development/CL800 context remains in §2; the named later outcomes below require their own current declaration. [C51][N03]
 408 | 
 409 | ### 12.A Signature A — nuPlan
 410 | 
 411 | Signer: [TO COMPLETE AT SIGNATURE]. Signing time and candidate digest: [TO COMPLETE AT SIGNATURE]. [N03]
 412 | 
 413 | | Named outcome | Actual knowledge at signing: known / partly known / not known | What was known, source already encountered and when learned | Consequence for disclosure or prospective status |
 414 | |---|---|---|---|
 415 | | AutoBot held-out N6 versus C-med | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
 416 | | AutoBot held-out S versus N6 | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
 417 | | Wayformer nuPlan outcomes, identifying development and/or held-out results actually known | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
 418 | 
 419 | ### 12.B Signature B — WOMD
 420 | 
 421 | Signer: [TO COMPLETE AT SIGNATURE]. Signing time and candidate digest: [TO COMPLETE AT SIGNATURE]. [N03]
 422 | 
 423 | | Named outcome | Actual knowledge at signing: known / partly known / not known | What was known, source already encountered and when learned | Consequence for disclosure or prospective status |
 424 | |---|---|---|---|
 425 | | AutoBot WOMD endpoint outcomes, identifying the endpoints known | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
 426 | | AutoBot WOMD noise-control outcomes | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
 427 | | Relevant Wayformer results, identifying dataset and outcome | [TO COMPLETE] | [TO COMPLETE] | [TO COMPLETE] |
 428 | 
 429 | Each signature record binds this candidate's exact digest and its completed declaration. The declaration belongs to the signing record; do not silently edit these reviewed candidate bytes to fill it. This preparation does not infer a declaration, sign, publish or transmit the candidate. [C51][N03]
 430 | 
 431 | v2 reading boundary: final adjudication and PASS receipt (revision authority), preserved v1 (baseline), signed scale/packing clauses, B10 writeback row, WOMD order definition and one-process reading rules (operative sources). The two model answers remain preserved and were not independently reopened for a new adjudication. Results named in §12, live servers, checkpoints and labels remain unread in this revision. [C01][C03][C08][C12][C19][C51][C52][C53][C54][C55][C56][N03]
 432 | 
 433 | ```claims
 434 | C01 | sha | cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
 435 | C02 | sha | cl783_mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
 436 | C03 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
 437 | C04 | sha | cl699_rulings_1139_strengthening/RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
 438 | C05 | sha | cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
 439 | C06 | sha | cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
 440 | C07 | sha | cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
 441 | C08 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
 442 | C09 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35
 443 | C10 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549
 444 | C11 | sha | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16
 445 | C12 | sha | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
 446 | C13 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/MTR_POSTTRAINING_SCIENCE_PLAN.md | 92e9b2cf9c69b674c8923e098a971f017ca61cec297a45e53688609143df8881
 447 | C14 | sha | cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
 448 | C15 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/SYNTHESIS.md | 76807030ba67b144970763453211973beab06a079ff2bfcf4309faceafdde200
 449 | C16 | sha | cl785_wayformer_amendment_02_r4/AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r8.md | 691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c
 450 | C17 | sha | cl785_wayformer_amendment_02_r4/SIGNATURE_2026-11-30_0242_WAYFORMER_AMENDMENT02_r8.md | f7938f3f9d11c78e7182b560fd44e0d4bd5dae5ed85b61524f06b5236cf8f6b7
 451 | C18 | sha | wayformer_plan_amendment_01/AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df
 452 | C19 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
 453 | C20 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md | 236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685
 454 | C21 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/RELEASE_DISPATCH_NUPLAN_06_A0002.md | 6cf2b059985c9c5f5d3d53e2d0abf242476335c73bb2b41e58353cd5ed377a07
 455 | C22 | sha | cl829_mtr_formal_training_entry/SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md | d594969ab61a7a63cc7d16840d2686106334632a85608b7319c589b93ea7e630
 456 | C23 | sha | cl800_cl739_real_run_dispatch/READING_CL800_READOUT.md | 0ee9fc5d8fba9f7a839807a90e95e5bb109fed02896368aecd0c194dd83498a2
 457 | C24 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | 3e4b6d3f7b6a544eb9feea0bbaedf54fb94863521be9db93bb226c16742aa18e
 458 | C25 | sha | cl131_post_seed2_tools/tools/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
 459 | C26 | sha | cl131_post_seed2_tools/tools/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
 460 | C27 | sha | cl131_post_seed2_tools/tools/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
 461 | C28 | sha | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
 462 | C29 | sha | cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
 463 | C30 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/DISPATCH_MTR_POSTTRAINING_PREPARATION.md | ae94e6c0ef68d9a2930fb404b25207a171afcd71b74775d0dc3711b59fb3b81c
 464 | C31 | line | cl131_post_seed2_tools/tools/cl131/semantics.py | 4 | contains "compact, pad the tail"
 465 | C32 | line | cl131_post_seed2_tools/tools/cl131/ledger.py | 90 | contains "S.build_actions(s0, cand, chunk)"
 466 | C33 | line | cl131_post_seed2_tools/tools/cl131/common.py | 11 | contains "K = 14"
 467 | C34 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/MTR.py | 240 | contains "obj_valid_mask = (obj_trajs_mask.sum(dim=-1) > 0)"
 468 | C35 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/REVIEW_MTR_REPLICATION_PLAN.md | 66a13d5a8782d6c5cba24ac4985a441507bc0c4308a5aa87accb04405a4bb316
 469 | C36 | sha | cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
 470 | C37 | line | cl162_policy_pipeline_code/code/cl162/run_pipeline.py | 147 | contains "write_actions(os.path.join"
 471 | C38 | line | cl162_policy_pipeline_code/code/cl162/run_pipeline.py | 255 | contains "C.window_values(dev, lab, s2"
 472 | C39 | sha | cl160_seed2_uncertainty_vs_headroom/PROMPT_CL160_uncertainty_vs_headroom.md | 377fe5a5d5813da7cc3eba569fbffe617f4a55f2a4ab09bda95ab085acac26a1
 473 | C40 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/CLAIMS_REVIEW_MTR_REPLICATION_PLAN.txt | eb49569c354681a94cb590243e79146d4c35749c37967a25b172f9ea2be55f4f
 474 | C41 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/REVIEW_MTR_REPLICATION_PLAN_r2.md | 5395df88f6da02539b19dac2d9d6a14964fcbd5f8396f1d33940bf8cedf1ba08
 475 | C42 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/CLAIMS_REVIEW_MTR_REPLICATION_PLAN_r2_2.txt | c92d3f1307273fe272caaac45989f1da8366e8abc67e59675e437e184bc756be
 476 | C43 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_DRAFT_r2.md | b97723a6bc2b787b5023a9b471288f0f18733696c00276a07e2b70f959e1f537
 477 | C44 | line | cl783_mtr_design_r10/DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 294 | contains "The NMS identities and order actually returned"
 478 | C45 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py | 28 | contains "sorted_idxs = pred_scores.argsort"
 479 | C46 | line | cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py | 59 | contains "ret_idxs = sorted_idxs"
 480 | C47 | sha | cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
 481 | C48 | line | cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 140 | contains "Wayformer, the same held-out recordings"
 482 | C49 | line | cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 43 | contains "多出的对象不进冻结清单"
 483 | C50 | line | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 325 | contains "6 模态加权均值"
 484 | N02 | nocode | Owner blind rulings in the current signature-candidate preparation instruction, transcribed in section 11; scientific definitions and signature scope, not claims that implementation or final signature occurred.
 485 | C51 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/final_review_v1/FINAL_REVIEW_MTR_V1.md | ff3cffbc316beb0ae68a089bc5b337e482efb25f9cbf33dea457cad8b9c36195
 486 | C52 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/final_review_v1/CLAIMS_FINAL_REVIEW_MTR_V1.txt | 93c81a0157b271aabb5aed0cf9c49a2abdbfca112e1125a27ad5ae793667e274
 487 | C53 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v1.md | 738671fcaaeb8500ce005cd26d3d2810a354e40ee40211ff66c94e176aa320d7
 488 | C54 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 72 | contains "比较已绑定测速名单上的全部替换"
 489 | C55 | line | cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 70 | contains "顺序对照"
 490 | C56 | sha | cl197_womd_probe_stage1/PROMPT_CL197_womd_probe_stage1.md | 2204aa60e8f676e3a74763dfd5b749e9515bd893511527354ead43b1111aab7f
 491 | N03 | nocode | Documentary implementation of final adjudication, scientific definitions, reporting consequences and blank signing declarations; not runtime or empirical-result claims.
 492 | N01 | nocode | Proposed registration definitions, scientific interpretation, scope and documentary attribution; not assertions of deployed code behavior.
 493 | ```
===== D2 END =====

===== D3 BEGIN: projection-sign addendum v0.10 | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | SHA-256 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b | 198 lines =====
   1 | # Registration addendum v0.10 (freeze candidate, not frozen): pre-registered replication of an exploratory finding on the sign of deletion effects
   2 | 
   3 | v0.10 written 2026-11-22 14:44–14:47 (UTC+08:00). It applies to v0.9 (`4600a6e2…`) the three wording corrections adopted in `GATE_REBUTTAL03_REPLY.md` after the checker's reply to `REBUTTAL_03_CHECK_v0_8.md`. v0.9 applied the corrections of `GATE_SCIENTIFIC_CHECK_v0_8.md` (scientific check `CHECK_v0_8.md`, SHA-256 `c09b3711f80886288eb796ad4cd20664b8e073c7bb1a3d05772075a4faf34f5a`) to v0.8 (`42b0d6ec…`). v0.5–v0.7 are withdrawn.
   4 | 
   5 | v0.8 keeps the scientific core and moves implementation detail to an implementation specification that is bound at freeze (section 8). Changes of substance:
   6 | - the remainder bound and the bound-certified share K (sections 0 and 3);
   7 | - the donor comparison is reported as a descriptive table entry only.
   8 | 
   9 | The reasons are recorded in `RETROSPECTIVE_2026-11-22_review_driven_decisions.md` and `GATE_REBUTTAL_REPLY_RECHECK.md`.
  10 | 
  11 | **Binding conditions.** This addendum becomes binding only after a scientific check, the lead's approval of its exact bytes and an external timestamp. Until then, no truth of S1, S2 or S3 is read for this analysis. S4 uses the nuPlan development truth already read for CL474.
  12 | 
  13 | ## 0 Origin, identities and claim
  14 | 
  15 | **Research question served.** Outside a narrow band (section 0), the sign of a deletion's effect on the error is fixed by the component of the prediction shift along the realised future error direction; inside the band the error magnitude can affect the sign. This offers a geometric account consistent with the prior finding that deletion effects were more predictable in magnitude than in sign (Beyond Accuracy, Park et al., NeurIPS 2026): outside the band the sign depends on the realised future error. This addendum measures how often the sign is fixed in this way at new sites. It does not itself test whether decision-time inputs can predict the error direction, or whether a policy can realise hindsight gains; those questions are outside this addendum.
  16 | 
  17 | **Discovery.** CL474 is a post-hoc descriptive analysis on the AutoBot nuPlan development set (three seeds), designed after related development results had been seen. It is exploratory.
  18 | 
  19 | **Quantities.** For one action, at each scoring frame t:
  20 | - e_t = baseline best-mode error (prediction − truth), in metres;
  21 | - δ_t = displacement of the action's best mode from the baseline best mode;
  22 | - D = 1000·mean_t(|e_t| − |e_t + δ_t|), in mm;
  23 | - g = −1000·mean_t ê_t·δ_t, with ê_t = e_t/|e_t| (zero if e_t = 0).
  24 | 
  25 | At each frame with non-zero baseline error, the contribution to g is the first-order change in gain along the displacement, i.e. the first-order reduction of the error norm. At a frame with zero baseline error that contribution is set to zero; such frames are counted (section 3).
  26 | 
  27 | **Identity and bound.** For each frame, 0 ≤ |e_t + δ_t| − |e_t| − ê_t·δ_t ≤ b_t, where b_t = min(|δ_t|²/(2|e_t|), 2|δ_t|), and b_t = 2|δ_t| when e_t = 0.
  28 | - The lower bound follows from convexity of the norm.
  29 | - The upper bound follows from concavity of the square root and from the triangle inequality.
  30 | - Averaging over the frames and multiplying by 1000 gives, in exact arithmetic,
  31 | 
  32 |   **g − B ≤ D ≤ g**, with B = 1000·mean_t b_t.
  33 | 
  34 | **Consequences.**
  35 | 1. D > 0 implies g > 0. Agreement on gains is guaranteed and is not evidence.
  36 | 2. g < 0 implies D < 0.
  37 | 3. g > B implies D > 0.
  38 | 4. The sign of D is therefore certified by g except in the band 0 ≤ g ≤ B. Every harmful deletion (D < 0) with g ≥ 0 lies in that band.
  39 | 
  40 | **What is tested at new sites.**
  41 | - L: among harmful deletions (D < −1 mm), the share with g < 0.
  42 | - K: among deletions with |D| > 1 mm, the share whose sign is certified by the bound (g < 0 or g > B).
  43 | - A descriptive donor comparison.
  44 | 
  45 | **Development values.**
  46 | - L_seed lies in [0.9215, 0.9231], [0.9157, 0.9186] and [0.9130, 0.9151] for seeds 20261006, 20261007 and 20261008 respectively. These are outward-rounded bounds from the stored aggregates; exact values come at anchor step 2.
  47 | - K and the donor values are not yet computed.
  48 | 
  49 | **Not claimed.**
  50 | - That g is a decision-time predictor (it uses the truth).
  51 | - Approximate linearity in magnitude.
  52 | - That the published magnitude result is reproduced. The CL474 pooled Spearman of |D| against movement was 0.645, against 0.82–0.89 in prior work. Comparability depends on the published definitions.
  53 | 
  54 | **Frozen registrations.** No registered element of any frozen registration changes.
  55 | 
  56 | ## 1 Definitions (the reference files govern)
  57 | 
  58 | | File | SHA-256 |
  59 | |---|---|
  60 | | `cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
  61 | | `cl474_run.py` | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` |
  62 | | `report.py` | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` |
  63 | | `cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
  64 | 
  65 | 1. **Population.** The site's frozen eligible windows with all first 30 scoring frames valid. S0 is the unique row with action type 0. Use the first 30 output frames and the first two coordinates, as float64.
  66 | 2. **Coordinates.** The target agent's heading-aligned frame at prediction time, as produced by each site's pipeline. Each site's release record confirms this.
  67 | 3. **Best mode, D, ê, g, switch.** As in `cl474_core.best_mode` and `window_fields` / `project` (`cl474_core.py:11-16, 19-38`). The probability winner is retained on an exact ADE tie; otherwise the first argmin is used.
  68 | 4. **B.** As in section 0, computed from the same baseline and action best modes as D and g.
  69 | 5. **Actions.**
  70 |    - Primary: rows with `a_type == 1` in every eligible window.
  71 |    - The window candidate count L_w is read at `cl474_run.py:138`; it is distinct from the statistic L.
  72 | 6. **Comparisons.** Tier comparisons use exact rational arithmetic on integer counts.
  73 | 
  74 | ## 2 Primary statistic and readings
  75 | 
  76 | **L_seed.** Among primary actions (six-mode, deletion) with D < −1 mm, the count with g < 0, divided by the count of those actions.
  77 | 
  78 | **Interpretable seeds.**
  79 | - S2–S4: the three registered seeds.
  80 | - S1: as in section 5.
  81 | 
  82 | **L.** The arithmetic mean of L_seed over the interpretable seeds. If any interpretable seed has no action with D < −1 mm, L is NA. In the sentences, "mean loss-side sign agreement" means L as defined here.
  83 | 
  84 | | L | Reading |
  85 | |---|---|
  86 | | L ≥ 0.80 | Confirmed: for most deletions that raise the error by more than 1 mm, the prediction shift has a positive component along the window's own realised error direction, i.e. to first order it moves the prediction further from the truth (g < 0); g < 0 always implies that the deletion raises the error. |
  87 | | 0.50 ≤ L < 0.80 | Partly confirmed; the value is reported with the switched / not-switched split. |
  88 | | L < 0.50 | Not confirmed at this site. |
  89 | 
  90 | **Seed rule.** If any interpretable seed's L_seed lies outside the site's tier interval, the reading carries "on average across seeds", and each seed's value is printed.
  91 | 
  92 | **Lines.**
  93 | - The lines are predictions from the discovery data. They correspond to CL474's p lines 0.90 / 0.75 in the reference case of a 0.5 gain share in each seed, through the within-seed identity p_i = q_i + (1 − q_i)·L_i.
  94 | - They were set with the development L (about 0.91–0.92) known; this is disclosed.
  95 | 
  96 | **Reporting.** Sites are read separately, never pooled, and all are reported.
  97 | 
  98 | ## 3 Secondary statistics (per seed, and means over interpretable seeds)
  99 | 
 100 | 1. **K, the bound-certified share.** Per seed, among primary actions with |D| > 1 mm, the share with g < 0 or g > B. K is the mean of these shares over the interpretable seeds; S1 with one passer reports the seed value only. Also reported:
 101 |    - the count in the band 0 ≤ g ≤ B and the distribution of D there;
 102 |    - the count with g = 0;
 103 |    - per seed, among windows contributing at least one primary action with |D| > 1 mm, the number of (window, scoring frame) pairs with exactly zero baseline best-mode error.
 104 | 
 105 |    K has no line.
 106 | 2. **p.** Among primary actions with |D| > 1 mm, the share with sign(D) = sign(g). It is printed with "agreement on gains is guaranteed by D ≤ g" and given no tier name.
 107 | 3. **Switch split.** L and K within switched and within not-switched actions (switch = change of best-mode index).
 108 | 4. **Top-1 version.** L and K with the probability winner in place of the best mode, using the S0 Top-1 error direction.
 109 | 5. **Donor comparison (descriptive table entry; no criterion and no dedicated sentence).**
 110 |    - On primary actions with |D| > 1 mm whose window has a non-empty donor pool, the donor directions replace ê_t.
 111 |    - Reported: the three-sign total variation TV_donor = ½ Σ_s |Δ_s|, where Δ_s = rate of sign s among gains − rate among losses, together with the three Δ_s. The own-direction values TV_own and Δ_s,own are computed on the same actions.
 112 |    - For one projection sign under equal class priors, the optimal balanced accuracy is (1 + TV)/2.
 113 |    - Donor rules are in section 5.
 114 | 6. **CL474 companion table.** The `Group.finish` output (`cl474_core.py:113-124`) for {top1, min6, fixed6} × {delete, legal_delete, replace}, for continuity with CL474.
 115 | 7. **Intervals.** Descriptive 95% window-cluster bootstrap percentile intervals for L, K, p and TV, with donor draws held fixed. The procedure is fixed in the implementation specification. Intervals change no reading.
 116 | 
 117 | ## 4 Placement and sentences
 118 | 
 119 | **Table.** A separate main-text table, "Pre-registered replication of an exploratory finding: sign of deletion effects", with rows for the development discovery (exploratory), S1, S2, S3 and S4. Every row is printed, whatever its outcome. It is not merged with the policy-endpoint tables.
 120 | 
 121 | **Sentences.**
 122 | - **A (always):** "On the AutoBot development set where the pattern was discovered, mean loss-side sign agreement was L = {value}."
 123 | - **B (S1 and S2, in that order):** "At {site}, mean loss-side sign agreement {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})."
 124 |   - Add the seed qualifier when the seed rule applies.
 125 |   - Add the S1 two-of-three label where section 5 requires it.
 126 |   - An unavailable site is written as "At {site}, the reading is unavailable ({reason})."
 127 |   - Only if both S1 and S2 have a reading and neither reaches 0.80, B is preceded by "No confirmatory site reached the confirmation line L ≥ 0.80."
 128 | - **C (always):** "On the same held-out recordings as S2, the second architecture gave {B's clause form for S3}."
 129 | - **D (always):** "A same-sample check on the second architecture, on the development windows, gave {B's clause form for S4}; it is not an independent replication."
 130 | - **K (each site with a site value):** "Among deletions with |D| > 1 mm, the mean across interpretable seeds of the fraction satisfying g < 0 or g > B was K = {value} (seed range {min}–{max}). Either condition guarantees that D and g have the same sign." Section 5's two-of-three label and single-passer rule apply.
 131 | 
 132 | **Small cells.** Values covered by a site's small-cell rule are suppressed, and dependent sentences give the reason only.
 133 | 
 134 | ## 5 Sites
 135 | 
 136 | | # | Site | Status |
 137 | |---|---|---|
 138 | | S1 | AutoBot, WOMD evaluation set, seeds 20261006/07/08 | Confirmatory |
 139 | | S2 | AutoBot, nuPlan held-out recordings, ego | Confirmatory |
 140 | | S3 | Wayformer, the same held-out recordings | Secondary (architecture); S2 and S3 together are one independent sample |
 141 | | S4 | Wayformer, nuPlan development set | Pre-registered same-sample check; not an independent replication |
 142 | 
 143 | **S1 seeds.**
 144 | - The interpretable seeds are those that pass the host usability gate (`SPEC_WOMD_READER_v0_3.md`, SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`, row 007 and line 59). A gate value of NA counts as a fail.
 145 | - Site means and readings exist only with at least two passers.
 146 | - With exactly two, every table and sentence showing combined results carries "two of three registered seeds passed the usability gate".
 147 | - With one, only that seed's values are reported and no reading is made.
 148 | - Failed seeds are printed as "archived, not interpreted".
 149 | 
 150 | **S1 computation.**
 151 | - A new hook after item 12 in the WOMD reader computes all quantities inside the single read per seed, from the formal ledger and in-memory truth (`womdr/seed_main.py:285-291`, `womdr/item12.py:54-58`).
 152 | - Donor directions come from item 12's actual draws (`womdr/item12.py:71-73, 89-91`).
 153 | - Outputs are written only through rows added by a reader specification amendment.
 154 | 
 155 | **S2.**
 156 | - Computed inside the single label join of `HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` (SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`, §1.5), after policy choices are sealed.
 157 | - Requires a versioned amendment of that registration, bound at 7b, which adds the needed ledger fields and outputs.
 158 | 
 159 | **S3, S4.**
 160 | - A versioned revision of the Wayformer plan v1.0 (SHA-256 `405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e`) binds the same items.
 161 | - It is time-stamped before the earlier of: the AutoBot held-out reveal, and the first formal Wayformer label.
 162 | 
 163 | **Donor rule, nuPlan sites.**
 164 | - `cl240_core.speed_tier` and `donor_pools`: same speed tier, different vehicle-day, ranked by baseline Top-1 error, up to 20 nearest.
 165 | - 20 draws per window by `cl240_core.stream(seed_no, k)`.
 166 | 
 167 | **Empty pools.**
 168 | - A window with an empty pool keeps all its actions in L, K and p, and contributes nothing to the donor entry.
 169 | - Empty-pool windows are counted and reported. This replaces the exception at `cl474_run.py:129-130`.
 170 | 
 171 | ## 6 Disclosure (added by this addendum)
 172 | 
 173 | "We found the sign pattern post hoc on AutoBot nuPlan development windows. The inequality g − B ≤ D ≤ g holds by construction; it guarantees agreement on gains and certifies the sign wherever g < 0 or g > B. We pre-registered the loss-side criterion for the WOMD evaluation set and the nuPlan held-out recordings. The Wayformer held-out analysis uses the same recordings as AutoBot, and the Wayformer development check reuses the discovery sample. Before registration we knew approximate development ranges of the donor positive-rate difference (about 0.004–0.045, assuming no exact-zero projections). We considered converting an earlier 0.05 agreement tolerance into a 0.10 tolerance on that difference, and registered instead a descriptive donor comparison without a threshold. Development values are not counted as a test."
 174 | 
 175 | ## 7 Discipline for truth reads
 176 | 
 177 | 1. **Reference values.** Read by script from hash-bound files and logged; none is typed by hand.
 178 | 2. **Anchor step 1 (before freeze, no truth).**
 179 |    - On the AutoBot nuPlan development ledgers with `cl474_run.py`'s dry truth, the new module reproduces the CL474 aggregates exactly.
 180 |    - On synthetic trajectories, every new statistic equals its analytic value, including g − B ≤ D ≤ g.
 181 | 3. **Anchor step 2 (after freeze, before any site read).** Three development-truth accesses, one per seed, approved 2026-11-22 12:31 and logged.
 182 |    - **CL474 aggregates.** `seeds.<s>.metrics`, `seed_mean` and `primary` equal `RESULTS_CL474.json` (SHA-256 `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1`).
 183 |    - **Integer check of L.** Read N, h and M from `seeds.<s>.metrics.min6.delete.sign.1.all`; set H = round(N·h) and B₀ = round(N·M). Require:
 184 |      - the observed gain count P ∈ {B₀, N − B₀};
 185 |      - loss hits = H − P;
 186 |      - L_seed = (H − P)/(N − P).
 187 |    - **Bound check.** No action violates g − B ≤ D ≤ g, beyond a floating-point tolerance fixed in the implementation specification.
 188 |    - The development row is filled from these values.
 189 |    - Any failure blocks all site reads pending a ruling.
 190 | 4. **Single read.** One authorized label access per site and seed. A failure of this addendum's computation does not stop the host's registered endpoints. There is no re-read without a ruling.
 191 | 5. **Implementation specification.** The implementation specification and the module code are hash-bound at freeze. Executors follow check discipline v1 (`DISPATCH_CHECK_DISCIPLINE_v1.md`, SHA-256 `cdb9750d97e0069113934a393bc3d03de4e661d32fe76d29e43bdb4b17822924`).
 192 | 
 193 | ## 8 Not verified
 194 | 
 195 | - The held-out and Wayformer ledgers.
 196 | - The held-out reader entry point.
 197 | - Exact development L, K and donor values (computed at anchor step 2).
 198 | - The published movement definition.
===== D3 END =====

===== D4 BEGIN: WOMD analysis contract r3 (rows K4 and K5) | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | SHA-256 e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd | 336 lines =====
   1 | # NDPNet and DenseTNT WOMD analysis contract — r3
   2 | 
   3 | Tier 1 - A wrong transfer of a score, population or baseline changes the scientific estimand; recovery is document correction before any scoring [N01].
   4 | Action: none
   5 | Kind: version-page
   6 | 
   7 | Document preparation followed research-core and CL635 check discipline v4 [C18][N01]. The earlier review used reviewer tools v5; this revision uses v6 [C510][N01]. The controlling analysis dispatch is bound as C00; this contract delivers definitions and dependency dispositions, not model-specific signoff or authority for prediction, fitting, truth access or a new experiment [C00].
   8 | 
   9 | This revision accepts the score definitions and the W contrasts from the executor’s submission [C45][C46]. It corrects the dependencies of round two, restores the ordinary pairwise transfer, resolves the CV interval convention and specifies the two matched-action selectors. It records the scientific dispositions of both consultations [C47][C48][C29]. The freeze record will identify the exact approved files and review receipts [C509]. Separate model-specific signoff governs subsequent use [C00].
  10 | 
  11 | Revision r3 binds the items the owner approved on 2026-12-06 [C55][C56]: the third seed 20261008 under the registered three-seed rules (E5, E8, K3a, K3b); the one-to-one K31 binding of the noise and count controls (K2); projection–sign extension sites S5 and S6 with site indices 5 and 6 (K4, K5). It also binds the order the owner set on 2026-12-11 [C57][C58]: each seed's first truth read computes the main-ledger readings without waiting for noise products, and noise production follows main-ledger production, not access to the main readings. Under the coordinator's sequence accepted by the owner [C219][C220][C221], each seed has at most three reads in order: main readings, the registered 0.1 m noise reading subset, and display-only curves (K1 and T1–T4)[C310]. Rows outside these, and outside the dependency and counterexample lines named in the r3 change list, keep their r2 text [N01].
  12 | 
  13 | ## Reading and applicability
  14 | 
  15 | **R** denotes a prior registered rule, **A** its explicitly labelled new-model adaptation, and **H** a subsequent hypothesis requiring its own design and authority [N01]. An R citation supplies the original definition, not evidence that a new model has replicated its result [N01]. Each row below gives the rule, its producer/consumer or source clause, decision inputs/cost, fit/outcome requirements and permissible interpretation [N01]. Costs are predictor forwards beyond S0, not measurements of elapsed time [N01].
  16 | 
  17 | The premises are the controlling dispatch and consultation decisions (scope), base WOMD registration and addendum 04 (estimands and inference), CL156 (nuPlan policy template), accepted A/B review (native inputs/action identity), and the cited feature, score, arm and aggregation consumers (transfer limitations) [C00][C01][C02][C04][C05][C07][C08][C15][C19][C29]. Scientific sources and CL699/CL698 supply interpretation and strengthening boundaries; planted-signal and projection documents supply their original applicability limits [C03][C16][C23][C39][C40][C41][C42][C43][C44]. The claims block binds the source files and the decisive score-producing/consuming lines [C30][C31][C32][C33][C34][C35][C36][C37].
  18 | 
  19 | Step 0 disposition: the source differences below are real adaptation requirements, not evidence contradicting the controlling dispatch [C00][C29]. No new measurement of training completion, formal ledgers, CV gates, calibration tables, perturbations or evaluation futures is asserted here [N01]. Protected outcomes and remote state remain unread for this assignment; availability below means a required product, not an observed artifact [C00][N01]. Operational clauses and cited code were inspected; this document does not claim a complete audit of every training implementation or an execution validation of a future reader [N01].
  20 | 
  21 | ## Population, geometry and scores
  22 | 
  23 | | ID / status | Rule, source and producer → consumer | Decision inputs and cost | Fit / outcome, population and permissible statement |
  24 | |---|---|---|---|
  25 | | P1 A | Bind model, seed, window, SDC, raw20 pose and ordered physical action; raw0–20 inputs, six native raw21–80 paths, score only raw21–50 [C00]; use the accepted K31 roster and ruled outside ties, never a fresh ID sort; A/B review → prediction ledger → all endpoints [C00][C04][C13] | Histories, map and physical action; each requested ledger action costs one forward [C13] | Retain 5,858 IDs, including 3,247 replacement-eligible and 2,611 without outsiders before final truth filtering; later apply the registered 30-valid-frame rule, reporting retained/final/eligible/abstaining counts per model and seed; the raw80-valid training restriction on 387,903 centers is not an evaluation filter [C00][C01][C17] |
  26 | | P2 R/A | Native Top-1 is the first maximum of each action's stored scores; J_a = 1000 mean over 30 frames of Euclidean distance between its path and logged SDC future in world metres; ledger → CL436 scoring [C07][C13] | Own scores determine the winner, not cross-action score magnitudes; strictly increasing transforms preserving precision and ties preserve this choice; no additional forward beyond the chosen action [C00] | Outcome units mm, common final support; truth enters J only at authorized scoring [C00]; minADE@6 minimizes whole-path ADE, never per-frame minima; cross-action native slot numbers do not establish mode correspondence [C00][C07] |
  27 | | P3 R/A | Position features: translate by raw20 SDC and rotate to x forward/y left; displacement/error/axis vectors rotate without translation; forecast indices 9,19,29 represent 1,2,3 s; feature producer → ridge/residual/correction consumer [C00][C05][C06][C08] | Pose, history and S0 geometry; zero extra forwards [C00] | Corrections are constructed in that heading frame and transformed consistently for world-frame ADE; a frame/sign mismatch changes the tested intervention [C00][N01] |
  28 | | P4 A | Keep all six emitted native slots, including legitimate repetitions; unweighted endpoint x/y population SD at raw50 uses ddof=0; CL244 s0_summary → F0 assembly [C06][C33] | Six S0 paths, native winner; zero extra forwards [C00] | Geometric spread is not uncertainty calibration; H_nat = J0 − min_k J(T0k) also uses the native S0 winner; truth-only six-path oracle is not a decision rule [C00][C02] |
  29 | | P5 A main | **F0-29** on eligible windows: 18 K31 context + N/100,L/100,v0 + six Top-1 xy coordinates at 1/2/3 s + two unweighted endpoint SDs; CL279 assembly and CL244 s0_summary → CL436 arms [C00][C05][C06][C34] | History/context, S0 geometry and within-S0 winner; zero extra predictor forwards to form the prior [C00] | Original eligible F0 has 36 columns, not 18; omit six numeric scores and the top-two gap, keeping the winner; separate all-window metadata is not the eligible design matrix; fit all dependent arms on this fixed main view [C00][C05][C29] |
  30 | | P6 A sensitivity | **F0-36-weight6** restores six q values and largest-minus-second-largest q in original F0 positions; NDP q=s/sum(s) for focal-head sigmoid scores, DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS; native producers → F0 consumer [C00][C10][C11][C12][C30][C31][C32][C33][C34] | Normalize each S0 independently, preserve native order/winner and repeated slots; zero extra predictor forwards, additional separate nested fits [C00] | Refit N6 and S separately on the same support/folds and compare W4/W2 with F0-29; never select the main view from outcomes; these are weight conventions, not calibrated probabilities; a unique-candidate conditional reading requires distinct candidate IDs; agreement supports robustness to this one numeric representation; divergence identifies dependence on that representation at the observed resolution. Both priors still see S0/history only. The magnitude comparison addresses neither calibration quality nor ledger H1 [C00][C29][N01] |
  31 | | P7 R unavailable | Literal pwADE = sum_k p_k ADE(T_k,y), not ADE(sum_k p_k T_k,y); F1 weighted mixture offsets, dispersion, top weight and entropy depend on a numerical weight law; CL436 scoring and CL248 f1_extra consume it, with the latter dividing by sum [C07][C09][C35][C36] | Legacy six-way law is not supplied by either native score producer [C10][C11][C12] | Mark exact legacy pwADE and probability-derived F1 replication unavailable; q analogues require a separately justified question; no calibration, entropy, reliability, probability-mass or normalization-sweep outputs are assigned [C00][C29] |
  32 | 
  33 | ## Decision rules and calibration
  34 | 
  35 | | ID / status | Rule and source / consumer | Decision inputs and forward budget | Fit, support, baseline and interpretation |
  36 | |---|---|---|---|
  37 | | D1 R/A | S0 and R_swap: preserve native S0; uniform replacement uses the exact mean over the full eligible R menu, not Monte Carlo; CL156 policy template → physical-action ledger and CL436 items18 [C15][C13][C14] | S0: zero extra; a sampled executed R: one extra; its exact expected outcome requires all nL replacement forwards in the ledger [C00][C15] | All-final reporting with empty-menu gain zero; R_swap measures uniform intervention, not an oracle; CL156 is a nuPlan template rather than an original WOMD registration [C00][C15] |
  38 | | D2 R/A | H_cv uses historical relative position/velocity and closed-form minimum separation over 0–3 s; choose the least close incumbent and closest outsider in their registered first-tie order, score their separation difference in metres, act strictly above tau; CL156 P5–P6 [C15] | Raw19/20 valid ego/actor history for scoreable motion, registered roster/outside order; zero candidate-query forwards to choose, at most one extra to execute [C15][C00] | No eligible/scoreable pair means abstain; retain zeros in all-window utility/action rate; tune the gate only on inner-held-out training scenarios [C15]; tau=0 is the named descriptive rule, not a substitute selected after results [C15][N01] |
  39 | | D3 R/A | G_direct fits replacement Top-1 gains from histories/context/ranks; P_del fits deletion gains and chooses the maximum-scored deletion only on replacement-eligible windows [C15]; G_rank remains exploratory; CL156 P2–P6 and CL162 features [C15][C28][C00] | Histories and physical ranks, no held-out future or target-action output to select; at most one extra forward to execute; training labels require appropriate action ledgers [C15] | Recompute N=n+L excluding SDC, L, context summaries and slot/31; outside ranks follow actual registered order rather than a new distance/ID sort; do not copy K14 arrays; all-window abstentions contribute zero gain relative to S0 [C00][C04][C28] |
  40 | | D4 R/A | First-policy fitting: source MLP LayerNorm→64 SiLU→32 SiLU→1, weighted MSE labels divided by 100 and predictions restored to mm; AdamW lr=0.001, betas=(0.9,0.999), eps=1e-8, weight decay=1e-4, batch 8192, snapshots 1000/3000/10000 from the same path[C425][C410][C411][C412]; CL156 [C15] | Histories/context and training-fold gains only; fitting cost separate from execution budget [C15] | Transfer day hierarchy to scenario-equal weights, equal action weights within scenario; weighted fit-side float64 standardization, near-zero SD below 1e-6 mapped to zero, clip ±10 then float32; source dimensions h16/c6/context18/rank5 remain distinct from F0; this is a labelled WOMD/K31 adaptation [C15][C28][N01] |
  41 | | D5 R/A | Gate grid: +infinity; target rates {0.01,0.02,0.05,0.10,0.15,0.25,0.35,0.50,0.75,1.00} via type-7 quantiles with rate 1 mapped to −infinity[C413][C414][C415][C416][C417][C418][C419][C420][C421][C422]; finally zero; strict score>tau; CL156 P6 and A04 section 6 [C15][C02] | Use finite inner-held-out eligible scores, never outer-test score quantiles; no random splitting of ties [C15] | Empty score set means all-abstain; retain duplicate grid entries; maximize zero-extended scene-equal utility, tolerance 1e-6 mm then lower action rate, smaller training budget, smaller grid index for first policies; preserve each A04 arm's own tuning/ties rather than imposing this first-policy tie rule on all arms [C15][C02] |
  42 | | D6 R/A | C-train: per-model/per-seed training-SDC error e=t0−y, speed v>=0.5, nine linear-quantile cuts defining P10 with search-right[C311]; median 30×2 error in each stratum, each at least five finite rows; A04 section 5 → CL436 calibration consumer [C02][C08] | S0 and speed, zero extra predictor forwards after fitting [C02] | Needs the seed's actual training-SDC error table and speed cuts, not the center manifest; v<0.5 is uncorrected, otherwise subtract fitted bias[C312]; missing/invalid table leaves C-train, W3 and dependent contrasts pending, never substitute C-eval or a zero table [C00][C02][C08] |
  43 | | D7 R/A | C-eval: eligible fit-side native errors, speed P10 median with P3 fallback when the fine stratum is empty; both empty or nonfinite is a stop; apply to all final windows, including ineligible ones; A04 sections 5–6 → CL436 arms [C02][C08] | S0/history/speed, zero extra predictor forwards; future only on permitted calibration-fit scenarios [C02] | e=t0−y, residual r=e−bias; nested training residuals require their own exclusion fits, not one global calibration; C-eval defines the baseline for N6/S and related residual arms [C02] |
  44 | | D8 R/A | Fold = integer SHA-256 of UTF-8 concatenation of `womd-fold-v1\|` and scenario ID, modulo 5; fit separately for every model/seed; A04 sections 5–6 [C02] | Decision sees only its fitted objects and permitted inputs; held-out future is used only for outcome scoring [C02] | For outer fold a and inner b exclude both from standardization, calibration residual construction and ridge fitting; choose hyperparameters/gates on the union of inner-held-out predictions, refit excluding a, retain numerical tau; ridge uses fit-side mean/SD, zero constant columns and unpenalized target mean, not the clipped policy-MLP standardizer [C02][C06] |
  45 | | D9 R/A | N6: fit the F0 residual ridge, alpha in {0.1,10,1000,100000,10000000}[C313]; per speed stratum obtain first right singular axis of uncentered residuals, orient sum of x components nonnegative and scale mean per-frame norm to 1; step uses median residual norm m_k in mm; A04 section 6 → CL259 controls [C02][C38] | F0-29, speed and fitted r_hat/axis/m_k; zero extra predictor forwards [C00][C02] | Correction = (kappa m_k/1000) sign(inner(r_hat,axis)) axis, subtracted from C-eval path; kappa={0.05,0.1,0.2,0.3,0.5,0.75,1}[C314][C315][C316][C317][C318][C319]; gate abs(inner)>tau; missing stratum or zero inner product receives NaN decision score and abstains before gate construction; inner tuning uses registered utility/ties, not an outcome-selected new grid [C02][C38] |
  46 | | D10 R/A | S scores real replacements using pseudo-target t0−lambda r_hat, lambda={0.1,0.2,0.3,0.5,0.7,1,1.5,2}[C320][C321][C322][C323][C324][C325]; first maximum among replacements in numeric (slot,outside-index) order, then strict score>tau; CL243 dhat/best_first → CL436 arms [C02][C27][C37][C08] | Same prior columns/source as N6 but own tuning; reads real candidate Top-1 paths, up to nL extra forwards to execute selection even though prior formation uses only S0 [C00][C02] | Never add S0 to the maximization or depend on SQLite lexical collation; score the fired increment against calibrated residual target t0−r, then add C-eval gain for total gain vs S0; abstain/ineligible returns C-eval with increment zero, not necessarily total zero [C00][C02] |
  47 | | D11 R/A | C(F0), CG(F0), N1–N5 retain their A04 transformations and own gates/tuning; C includes lambda=0; CL244 ridge, CL248 CG and CL259 controls → CL436 arms [C02][C06][C09][C38][C08] | Main F0-29 propagates into all parent residual fits; N1 fixed norm, N2 clipping, N3 temporal projection, N4 S0 native-offset span, N5 longitudinal cap; zero real-menu forwards for these corrections [C02][C38] | Report as descriptive controls on all-final support relative to C-eval, with ineligible baseline; their final Top-1 outcome does not make them independent of the prior definition; no weight-sensitivity expansion for these arms [C00][C02] |
  48 | | D12 R/A | S_donor selects first different-scenario same-P3 donor by registered speed-rank rule without donor future, applies donor action offset to recipient residual; M1 rescales r_hat direction on N6-active windows, retaining N6 when its norm is zero; M2 transfers residual prediction using fits excluding both recipient outer fold and donor fold, recipient axis/m_k and regating; A04 section 6 → CL436 arms [C02][C08] | S_donor requires donor menu products; M1/M2 require fitted priors and specified donor support; distinguish these decision-time donors from truth-residual placebos [C02] | Missing decision donor means specified abstention; keep same N6 alpha/kappa/numerical tau where required; all inherit F0-29 and return C-eval for ineligible/closed-gate rows [C02][C00] |
  49 | | D13 R/A | N6-1se keeps N6 alpha/kappa and chooses among U>=U*−SE the least-active gate then smallest grid index; SE is selected N6 inner-row sample SD/sqrt(n), all scenarios including zeros, n<2 stops [C02]; A04 section 6 [C02] | Same S0 inputs/fits and zero extra forwards as N6 [C02] | Descriptive tuning sensitivity, not a new main endpoint or proof that a gate generalizes across models [C00][C02] |
  50 | 
  51 | ## Hindsight, contrasts and inference
  52 | 
  53 | | ID / status | Definition and source / consumer | Information, products and support | Interpretation / disposition |
  54 | |---|---|---|---|
  55 | | E1 R/A | g_a=J0−Ja, H=max({0} union {g_R}); H_nat as P4; distinguish Hdel (legal replacement-eligible deletion convention) from Hdelall (all physical deletions), and retain Hcomb/order controls in source roles; base sections 3–4, A04, CL436 items18 [C01][C02][C14] | Truth-only oracle; full replacement/deletion/order ledger as relevant; empty R menu gives H=0 and uniform gain=0; report all-final and eligible-conditional means separately [C00] | Ledger H4 compares hindsight opportunity with signed realized gains under stated decision information. H includes abstention and can be zero. Compare raw single-swap policies to their own raw menu bound. H bounds the unchanged raw S0/R outputs [C00][C16]. It does not bound continuous or calibrated-menu outputs; large H means opportunity in that menu, not realized usable information [C00][C16] |
  56 | | E2 R/A | W4 = gain(N6)−gain(C-eval), **primary**; A04 section 7 → CL436 arms/joint aggregation [C02][C08][C19] | Paired all-final mm; same calibration and main prior support; zero candidate-query forwards for N6 [C00][C02] | Tests realized residual-direction correction beyond calibration, not the value of the replacement menu [C00][C16] |
  57 | | E3 R/A | W2 = gain(S)−gain(N6), **key secondary**; A04 section 7 [C02] | Paired all-final mm, same prior columns but own tuning and S menu-query cost [C00] | Ledger H10 compares these two specified strategies for executing an S0-informed direction. Their fitted priors, scales and gates may differ. W2 is signed with no prescribed ordering; report its own interval/state regardless of W4. A positive W2 supports this menu strategy against this analytic strategy at the reported cost and resolution. Its sign cannot isolate a pure executor effect or answer ledger H1 [C00][C02][C16][C29][N01] |
  58 | | E4 R/A | W1 = gain(S)−gain(C-eval), secondary; W3 = gain(C-train)−gain(S0), secondary; A04 section 7 [C02] | W1 needs S/C-eval, W3 needs actual C-train table; pair within identical final support [C00][C02] | W1 alone does not establish selection's increment beyond N6; W3 is pending without its table; W1=W4+W2 for paired point estimates and each common bootstrap draw, not for marginal CI endpoints [C00][N01] |
  59 | | E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV)[C326][C327][C328]; base §4 item 2 and CL436 base/joint consumers [C01][C14][C19][C50][C51] | Common final outcomes for each of the three registered seeds; CV uses permitted history [C01][C55] | Report every instance and gate; three passing seeds give three-seed statements; exactly two give statements over those two, with "two of three registered seeds pass" written at each place [C68]; one passing seed gives that seed's values with no W state [C97]; none gives gates and archive-only errors; no pooled W state or Delta with fewer than two passers [C02] |
  60 | | E6 R/A | Scene-equal paired resampling, common rows across arms and seeds; PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000 from the same generator for applicable 20000-draw quantities; base/A04 sections 7–8 [C01][C02] | Scenario-wise seed average before resampling; identical scenario identities/folds and paired support required, no seed-wise independently resampled pooled CI [C02][C19] | W intervals are marginal 95%, not simultaneous and not retraining-variance intervals[C329]; applicable addendum noise intervals use their registered 98.75% convention[C330]; undefined required replicate gives an unavailable addendum CI, not silent finite-row deletion [C02] |
  61 | | E7 R/A | Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed across resamples [C02][C331]; W point d and marginal interval [l,u]: take the first matching state in A–E order, even when d falls outside [l,u] [C451]: A l>0 and d>=Delta; B l>0,d<Delta,u>=Delta; C l>0,u<Delta; D l<=0,u<Delta; E l<=0,u>=Delta; nonfinite dependencies NA; A04 section 7 [C02] | At least two passing seeds for pooled scale/states; each endpoint has its own dependencies, not an all-or-nothing deletion of unrelated finite results [C00][C02] | Preserve endpoint-specific readings: A is not a claim that l>=Delta; only appropriate W1/W4 A supports the source's material positive wording with adaptation qualification [C02]; W2 D bounds advantage below Delta and a wholly negative band favors N6; E is inconclusive, not equivalence [C02][N01] |
  62 | | E8 R/A | Scope is the three registered seeds 20261006/20261007/20261008 for each new model under the registered three-seed rules: a scenario-wise mean over passing seeds before scene resampling, and every statement naming how many of the three registered seeds pass [C01][C55][C68][C88] | The registered three-seed joint path applies; the joint consumer requires three completed seed status records [C19][C83] | Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply [C213][C210]. Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables [C96]. The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time [C90][C91][C210]. Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only [C200][C210]. The fallback does not confer new access or turn two seeds into support for any three-seed-only claim [C02][C210] |
  63 | | E9 R/A | Truth-residual placebo: registered same-P3/different-scenario donors with J0>0, nearest 20 error-rank donors, rescale to recipient J0; sign and 90/270-degree rotations are recipient-menu rescored; A04 item 12a [C02] | Requires truth residuals and the recipient's real raw menu; no new forward once appropriate menu exists [C02] | Preserve actual donor draws, donor-empty counts and defined-subset numerator versus all-final denominator ratio of means; average per-seed ratios, never pool numerator/denominator across seeds; zero denominator NA; no donor availability shrinkage of unrelated primary outcomes [C02] |
  64 | | E10 R/A | Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s, including C-train's distinct training-SDC input; A04 item 12b [C02] | Outcome-based residual description, not decision-time features; zero new forwards with native/CV outputs [C02] | Keep full-final and specified strata denominators; literal probability-weighted-mean version is unavailable under P7; no substitution of a q analogue without a separate scientific question [C00][C02] |
  65 | 
  66 | ## Required controls and subsequent hypotheses
  67 | 
  68 | | ID / status | Source and rule / consumer | Additional product and cost | Claim boundary and current disposition |
  69 | |---|---|---|---|
  70 | | K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699 [C01][C02][C03] | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability [C01][C02]. For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates [C00][C02][C03][C08][C52][C53] | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward [C00][C03]. Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4); this changes the order and the read count, and the owner requirement stands [C57][C58][C89] |
  71 | | K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18 [C01][C02][C14] | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA [C14][C02] | K31 binding follows each registered rule one-to-one rather than K14 numbers [C55][C61]: N1 draws L_w times per non-ego occupied slot, 31 × L_w per replaceable window, 2,996,460 per seed per delta [C74]; N1b moves all 31 occupied slots in each draw with 31 angles in slot order, experiment 3, as many draws as N1, its joint norm sqrt(31) times N1's and disclosed as in the registered N1b clause [C62][C94]; delta in {0.1, 0.3, 1.0, 3.0} m and epsilon in {0.01, 0.1} m are unchanged [C59][C332][C333][C334][C335][C336]; streams are [20261117, experiment, amplitude index, window index] with the 5,858 windows numbered by scenario_id UTF-8 byte order [C64][C98]; N2 takes one angle per object, occupied slots in slot order then outside candidates in K31 roster order, the same draw for both models and all three seeds [C95]; N2 re-runs native, all legal deletions and all legal replacements without O, 3,150,786 forwards per seed per epsilon [C60][C70]; the candidate-matched version uses final scored windows with L_w >= 32; 1,121 is the input count before final filtering [C452][C453], N1 draws 0–31 per slot (31 × 32 = 992) and the first 992 N1b draws, beside the unchanged U32 [C63][C73][C93]; U1/U32/Uall/D keep their definitions on a 31 × L matrix in place of reshape(14, L) [C82]; reading thresholds are unchanged [C59]; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31 [C210][C211][C212] |
  72 | | K3a R/A ordinary passing pairs | Base §4 item 7, CL168/CL176 wrappers. Within each model, for each of the seed pairs (20261006, 20261007), (20261006, 20261008) and (20261007, 20261008) in which both seeds pass, retain A→B and B→A on the pair's common final scenarios, and list the missing pairs [C54][C88]. For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains [C01][C49][C54] | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name every available pair with both directions [C01][C49] | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable [C01][C29][N01] |
  73 | | K3b R/A three-seed incoming transfer | On the E8 three-seed path, original T uses T1 records alone for a passing target with two passing incoming sources and identity-matched actions [C02][C511][C512]. T_B is the arithmetic mean of the two directed transfer ratios into seed B [C532]. S, T′ and S′ use the applicable T1 and T3 records [C513] | T_B uses the two incoming transfer ratios from permitted keys and scalars saved by the main reads; S_B with the other noise terms is computed only after the applicable noise reads [C02][C66][C511][C513] | Missing known source yields dependency NA; a documented unavailable input is not an integrity stop; for inputs in place apply the A04 Step 1a precedence. An integrity stop at either amplitude suppresses every item 10 sentence. If an original ledger or winner is implicated, withhold both item 9 and item 10 interpretations pending owner disposition and trace every affected quantity, including previously reported T1 results [C454][C455][C514]. Unrelated W results do not automatically fail [C514]; missing action identity is not abstention; with one incoming ratio missing, T_B and S_B are NA and the remaining ratio is not used in its place [C02][C69]. Under the E8 two-seed fallback no original three-seed transfer/noise conclusion is drawn [C02][C90] |
  74 | | K4 R/A, sites S5/S6 bound in K5 | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment [C41][C42][C43][C44] | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward [C41][C43][C44]; computed in each seed's main-ledger truth read, in the hook after item 12 [C85] | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism [C41][C43] |
  75 | | K5 R/A extension sites | Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, seeds 20261006/07/08, new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4 [C41][C76][C87][C92][C102][C103] | Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed; donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u]) with sidx the seed's position in (20261006, 20261007, 20261008); donor-sequence digests recorded by item 12 and by the hook as for S1 [C75][C80][C81][C99] | Seed rule as S1: site values and readings exist with at least two passers; exactly two carry "two of three registered seeds passed the usability gate" [C84]; one passer gives that seed's values and no reading [C84]. Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules [C41][C200][C214][C337][C338]. Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording [C210][C214]. Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced; cells with 4 or fewer supporting scenes keep identifying and suppression metadata; no scene or action key export [C77][C78][C79][C86] |
DenseTNT pooled L = 0.734 on seed 20261006
  76 | | K6 R transfer boundary | CL156 addenda 05/06 planted-gain procedures target the original first-policy pipeline, with labels entering fit, tuning and scoring and registered role-independent permutation controls [C39][C40] | Applicable measured evidence must bind the actual pipeline; a procedure or another site's result is not a measured N6/S sensitivity check [C03][C39][C40] | Existing template cannot certify these new-model N6/S readers; report evidence absent/unbound at handback, retain owner-required later strengthening disposition rather than inventing a positive-control run in this assignment [C00][C03]. Before releasing a model’s first main read, require the positive control approved for that access stage [C528]. Bind that model’s final reader, adapters and configuration to per-fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes [C529]. Predeclare the planted relation, independent oracle and signal-breaking control; exercise the main view, both policies, nested fits, gates, per-seed scoring and joint reporting through the release entry, with recovery and failures recorded by model [C529]. This condition is for access, not for freezing this text [C528][C529]. |
  77 | | K7 A descriptive | For fixed (w,i,j), J0−JR = (J0−JO_i)+(JO_i−JR), O_i and R_ij sharing compacted prefix and tail position; accepted A/B actions → native Top-1 score [C00][C04] | Reuse S0/O/R predictions, zero additional forwards; use two prespecified selectors per model/seed. Hindsight selects K3a's positive raw winner. Decision time uses the actual outer-held-out S(F0-29) replacement after its own D10 gate. Use the exact same (i,j) for all paired terms. For abstention or an empty menu, record zero raw treatment contributions to the all-final mean and no selected action ID. Show selected counts and denominators separately for both selectors [C00][C29][C49][N01] | Aggregate signed terms on identical support within each selector; report all-final and selected-only means with counts (empty selected subset undefined). For the same deletion D_i, JO_i−JR=(JD_i−JR)−(JD_i−JO_i). This is an equivalent description of the tail-identity term. Keep hindsight-selected and decision-selected rows separate; terms concern raw native outputs, not S's calibrated realized outcome; algebra decomposes the selected intervention without identifying an architectural cause [C00][N01] |
  78 | | Next-A H (ledger H1) | Compare G(N6[F0-29 + X]) − G(N6[F0-29]), with G the signed all-final realized gain against common S0. For all real replacements form d_R(t)=t_R(t)−t0(t) in the common SDC frame [C00][C09][N01]. Concatenate flattened coordinate means and then population SDs across replacements at each of 30 times (x,y), giving 120 features. Keep N6 execution rule, learner family, menu, folds, residual targets, tuning opportunity and execution budget matched [C00][C09][C16][C29] | Extra information is the real-menu forwards, up to nL per eligible window; if those ledgers already exist, computational reuse does not erase the decision-time information cost [C00][N01] | Future test of incremental information to a fixed executor; report signed realized increment and cost, both arms return C-eval on ineligible windows, so paired increment there is zero. A resolved positive increment supports useful information in X for N6 at this observation cost. A small upper bound limits the tested summary/learner/executor at the stated resolution. A wide interval remains inconclusive. This comparison leaves the information content of other summaries and S execution ability open [C00][C16][N01] |
  79 | | Next-B H | Prior information (F0-29 or F0-29 + X) × executor (N6 or real-menu S) [C00][C29] | For each prior information set, give both executors the identical fitted, held-out residual predictions. Keep folds and support common. State which step sizes and gates are matched or tuned by strategy; count each queried forward once when X and S share a menu. Separately tuned gates make the executor contrast conditional on those tuning procedures [N01] | Worth its cost to separate prior quality from execution geometry and their interaction; W2 alone is not this factorial [C00][N01] |
  80 | | Next-C H | Six-path correspondence diagnostic across actions [C00][C29] | A candidate matching cost is mean Euclidean separation over the same 30 frames per pair of paths, minimized over one-to-one assignments of all six slots. Retain repeated slots, the native winner and ambiguity among optimal assignments. Specify the analyzed actions and tie treatment before attributing shifts; additional analysis even when predictions can be reused [N01] | Worth its cost to separate winner switching from matched-path displacement; slot identity alone cannot support this claim [C00][N01] |
  81 | | Next-D H | Same-cap retraining comparison [C00][C29] | New training plus matched evaluation under its own authority and budget [N01] | Worth its cost only for a question about capacity/representation/training-population confounding; subsampling K31 replacement menus cannot recreate the S0 produced at K14. Match the baseline roster, cap and training populations for a cap claim, and disclose remaining objective/representation differences. Comparisons to earlier models carry the raw80 training-population difference [C00][C17][N01] |
  82 | 
  83 | K31 采用 A04 的 WOMD 英文句，除了两处槽位替换外不改字；其余注册句及判据不变。[C219][C211][C212]
  84 | Square-bracket evidence tags such as [C211] are annotations, not part of registered wording or any copyable sentence template [N01].
  85 | <!-- [C211] --><pre>For each of the three checkpoints, the best of 31L [single-object / all-object] 0.1 m translations yields a mean gain more than half of mean H (nominal 98.75% lower limits, treating scenarios as independent)[C339][C340].
  86 | If only N1b qualifies as high, its √31-larger displacement prevents attributing the contrast to direction count.</pre><!-- [C212] -->
  87 | 
  88 | S5/S6 按 S3 的架构次要句式，具名模型与 WOMD 评估集，不声称与 nuPlan 的 S2 共用录制。到档子句及各种限定照原登记，不建立新阈值。[C210][C214]
  89 | 
  90 | ```text
  91 | On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C341][C342].
  92 | On the WOMD evaluation set, the DenseTNT architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})[C343][C344].
  93 | ```
  94 | 
  95 | Further ideas retained from both consultations [C29][C47][C48]. A matched query-budget comparison or real-versus-donor menu under one fitted prior becomes relevant if menu geometry or search cost drives the paper claim. D/U1/U32/Uall, ordinary transfer and S_donor already provide partial comparisons; the proposed comparison would require explicitly matched support and information budgets. DenseTNT pre-NMS basin mass requires the wider grid and a basin definition; an NMS padding mechanism requires candidate IDs and selection traces; reliability requires a prespecified event and evaluation protocol. These become valuable when the paper claims how modes or probabilities are formed. For the present claim about realized trajectory gains, P6 is the planned numeric comparison [C00][C29][N01].
  96 | 
  97 | ## Truth-read order (r3)
  98 | 
  99 | | ID | Rule and source | Products, inputs and timing | Boundary and disclosure |
 100 | |---|---|---|---|
 101 | | T1 | Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3), the truth placebo E9 and every other row of this contract that needs no noise product, including original-input round two (K1); it has no noise-product prerequisite, including for the main joint analysis [C458] and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied [C57][C58][C210] | The seed's formal main ledger and the reader's main-read entry (R1); E9 needs no new forward once the menu exists [C02] | A04 scores items 9–10 inside the same single read per seed and places their gates before any truth read [C65][C66][C67]; for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings [C57][C58][C219][C220][C221] |
 102 | | T2 | Noise production follows main-ledger production, not access to the main readings: first the 0.1 m reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m), then the N1 and N1b curves at 0.3, 1.0 and 3.0 m[C345][C346][C347][C348][C349]; each model may start when its main-ledger production no longer holds a card and a card is available [C57][C58] | Per seed, the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times), with N2 without O [C70][C71][C72] [C350][C351]| K2, the random streams, amplitudes, display form for the curves (the registered per-seed, per-amplitude summaries and applicable intervals, plus the three-passer arithmetic means as points only; where undefined or not all three pass, mark the affected mean unavailable, never average a subset) [C456][C457], gates and thresholds are fixed by this contract before the first main truth read. For each seed, compare its reading-subset seal with its own main read, and each named curve seal separately with its own main and noise reads. Report before or after only for pairs of events that occurred [C515]. Otherwise identify the absent event and its reason in the disclosure, with no access entry for an unperformed read [C515]. No assumption is made that main readings are known during noise production [C210][C215][C219][C220] |
 103 | | T3 | On the three-seed path, verify the seed's completed T1 and passing usability result before any T3 access [C459][C511][C516]. Process a passer only after the model-wide requirements and its own separate release are met, with its own access entry [C516][C517]. An interrupted main read follows the stop clause, not the failed-gate disposition [C100][C518]. The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes [C516][C519]. Score only the registered T2 reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m) [C352][C353], including candidate matching as in K2; no dependency on curves [C219]. | Before the model's first T3 access require all three model-level pass receipts, including for any seed that failed usability, and require the exact four T2 reading-subset products for each registered seed to be digest-bound, sealed and individually inventoried by model, seed, method and original amplitude index. A missing inventory entry or an empty scope cannot authorize access [C460][C519][C520]. | Report available numerical results for passing seeds, but issue no item 9 or 10 interpretation unless all three pass. The E8 fallback is separate [C459][C210]. Use only saved, permitted keys and scalars for cross-seed work [C66][C516]; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code [C66][C100][C219]. |
 104 | | T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m retain the registered T2 display [C354][C355][C356][C456][C457]. Before T4 access check the seed's passing T1 result and its own nonempty, named, sealed curve scope [C521][C522][C530][C531]. Require that seed's successful authorized T3, with separate T4 release and entry [C521][C522]. If its T3 was omitted, leave its curves unscored with no curve access entry, unless the owner expressly records a different sequence for that omission [C521][C522]. Disclose any exception; it changes no other gate or original amplitude index and cannot recast an interrupted read as an omission [C522][C518]. Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval [C519][C522]. Curves enter no reading rule [C217]. | Before the first curve access retain all three model-level pass receipts, including for seeds failing usability, and verify digest-bound seals for the named, nonempty curve scope fixed before release independently of observed readings [C216][C521][C522]. | At most three reads per seed. A block not both sealed and named at the authorized access stays unscored unless the owner separately rules; later arrivals do not authorize another read. Write only authorized scalars and permitted identity keys, not truth coordinates or frame-level errors [C66]; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two stays in T1 and reuses main ledgers. An unavailable product limits its comparison only for lawfully obtained data and interpretation [C523]; it cannot waive a product gate or the K3b integrity stop [C02][C66][C89][C100][C521][C455][C523]. |
 105 | 
 106 | - T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”[C220]；主读数 → 0.1 m 噪声读数 → 曲线，是统筹提出[C357]。[C65][C66][C67][C202][C219][C220][C221]
 107 | - T2 的前向次数不含 O [C70][C71][C72]；方案 2.4 中的 12,591,428 是读法子集含 O 的次数，30,570,188 是全套含 O 的前向合计，不是曲线对应数 [C55][C423][C424][C426].
 108 | 
 109 | ## Dependency disposition and handback
 110 | 
 111 | | Product / conflict | Current disposition and exact consequence |
 112 | |---|---|
 113 | | Native A/B inputs/actions and r4 command erratum | Accepted preparation is the cited review's evidence, not new formal prediction results; retain its CRLF wrapper erratum; no obsolete launch command is reproduced here [C04][C00] |
 114 | | Formal prediction ledgers, truth eligibility and per-seed CV gate | Pending separately authorized production/readback and scoring; counts above describe retained input support, not measured final outcomes; no endpoint value supplied in this contract [C00][N01] |
 115 | | Training-SDC C-train table | Pending same-seed SDC errors/cuts; W3 and C-train-dependent outputs remain pending; CL436 arm preparation currently requires the external table even for an otherwise C-eval-based analysis, so a future adapter must represent this logical separation without a dummy table [C08][C00] |
 116 | | K31 vs legacy reader | CL436 items18 has a reshape using 14, while the dispatch requires K31; copying it would misinterpret the menu; adapt by registered physical identities, preserving source estimands before any authorized scoring [C14][C00] |
 117 | | Three seeds and the legacy joint/noise consumers | With three seeds the registered joint path and the three-seed definitions apply (E8) [C19][C83]; read the noise subset under T3 and the display-only curves separately under T4 [C57][C58][C219]; under the E8 two-seed fallback the r2 text returns: pooled two-passer W reporting needs explicit model-specific signoff and the original noise/access conditions stay unresolved for their original uses [C19][C02][C00] |
 118 | | Native scores vs probability consumers | Main F0-29 and the sole labelled weight6 sensitivity resolve prior inputs; literal probability-derived results remain unavailable, rather than feeding sigmoid/log scores into probability consumers [C07][C09][C10][C11][C12][C00] |
 119 | | Perturbation, retest and round two | Bind repeated/perturbed outputs and their K31 protocol for retest/noise. Original-input round-two N6/S reuses original action predictions plus authorized nested fits and scoring inputs (K1). W3 separately depends on C-train. Noise production follows main-ledger production and may precede the main read; scoring uses separate authorized accesses for the reading subset and the display-only curves (T1–T4) [C57][C58][C210][C219]. A missing product never waives a T3 or T4 access requirement [C523]. For lawfully obtained results, mark only dependent quantities unavailable, subject to K3b and the registered interpretation rules [C523][C455] |
 120 | | Projection inputs/sites and planted evidence | S5/S6 site and product binding is fixed in K5; applicable measured planted-sensitivity evidence remains pending; source procedures are preserved without claiming transfer of their measured outcome or confirmatory status [C03][C41][C42][C43][C44][C218] |
 121 | | Scientific conflict | No contrary scientific ruling identified beyond the explicitly documented adaptation boundaries; remaining source-specific design/binding questions are not silently resolved by new thresholds or output substitution [C00][C29][N01] |
 122 | 
 123 | Document acceptance consists of mapping every dispatch item to the rows above and verifying the bound citations with the adjacent commit receipt; no new production test suite is delivered [C00][N01]. The document review's counterexamples are: relabelling F0-36 as score-free (P5/P6 fail), copying a K14 reshape (D3/K2 fail), using held-out calibration (D8 fails), maximizing S over S0 plus replacements (D10 fails), setting abstention total gain to zero (D10 fails), reading W1 as W2 (E3/E4 fail), calling two seeds the original three-seed noise study (E8/K3b fail), or holding a main reading until noise products exist (T1 fails) [N01]. These are review properties, not claims of executed synthetic tests [N01].
 124 | 
 125 | Permissible eventual paper statements must name the model, passing seed coverage, final/eligible population, menu, score view, decision-time information and forward cost, and endpoint resolution [C00][C02][C16]. Large oracle headroom with weak realized gains limits the tested rules at that resolution; discordant models limit a cross-model statement; neither establishes that useful neighbor information cannot exist [C00][C16][N01]. Preparation ends with this document and its source-validation receipt; model-specific signoff and formal prediction/scoring authority are separate events [C00].
 126 | 
 127 | ```claims
 128 | C00 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\DISPATCH_WOMD_NDPNET_DENSETNT_ANALYSIS.md | 452fcfb1210251521bf35f5c7c1afcddd49734bee427623aaa52863b0b4f9967
 129 | C38 | sha | T5\cl259_direction_prior_selection_controls\code\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
 130 | C39 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
 131 | C40 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
 132 | C41 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
 133 | C42 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
 134 | C43 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
 135 | C44 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
 136 | C01 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
 137 | C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
 138 | C03 | sha | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | b1fe327b04c3474dadfecfb4b769b9d5769f41c0356a510f85d2192807259866
 139 | C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
 140 | C05 | sha | T5\cl279_womd_analysis_port\port\features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
 141 | C06 | sha | T5\cl248_forward_information\code\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
 142 | C07 | sha | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
 143 | C08 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
 144 | C09 | sha | T5\cl248_forward_information\code\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
 145 | C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
 146 | C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
 147 | C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | a0ea9e5e252b1071388a568f0d97a06981cc7642da7209d27bf9695d4ca122b9
 148 | C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
 149 | C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
 150 | C15 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
 151 | C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\SCIENTIFIC_SOURCES.md | 31d08f7a11d93f4407e47beebc561df91c484c97f7f1c725da5b4b8fca3fa533
 152 | C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
 153 | C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
 154 | C19 | sha | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448
 155 | C23 | sha | T5\cl698_strengthening_cross_model\OPINION_CL698_STRENGTHENING.md | ea4aa2c5af97fdb173799a883d620b3b9933a7c6ae51f996a7df93417f0679d1
 156 | C27 | sha | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
 157 | C28 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
 158 | C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CONSULTATION_DECISIONS.md | 750faa80fb282ff7fb7405a8a86b37f976126e852ef7f40b610766f412ab3821
 159 | C30 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | 89 | contains "scores = out["pi"][center].sigmoid()"
 160 | C31 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | 605 | contains "F.log_softmax(scores, dim=-1)"
 161 | C32 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\utils.py | 1003 | contains "pred_probs.append(scores[i])"
 162 | C33 | line | T5\cl248_forward_information\code\cl244_core.py | 56 | contains "return np.concatenate([p, [ps[0] - ps[1]], pts, end.std(axis=0)])"
 163 | C34 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 89 | contains "_, rep = assemble(common, ctxm, summary, dev.repl)"
 164 | C35 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 57 | contains "math.fsum(float(p[k]) * float(pm[j, k])"
 165 | C36 | line | T5\cl248_forward_information\code\cl248_core.py | 18 | contains "p = p / p.sum()"
 166 | C37 | line | T5\cl259_direction_prior_selection_controls\code\cl243_core.py | 72 | contains "def best_first(scores):"
 167 | C45 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\EXECUTOR_WOMD_ANALYSIS_SPEC.md | 21337c0bfa3edf2324830392350d4c77e029d8d793fecfc93cf98c7741e64ae6
 168 | C46 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\CLAIMS_EXECUTOR_WOMD_ANALYSIS_SPEC_2.txt | 9c3b0577b4494aeb4be4d3c9bbe87f8aea84858ca79ef046d577008cb4693314
 169 | C47 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\claude-fable-5-2.md | dc7723c84b92e65d23fe107cfb1acf9c8a0039d1c7bd4508d3221e2dc8f2e842
 170 | C48 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\gpt-6.2-astra.md | 958df07dbc252bd7d4b5f1c6ffef2be1fc3598fee9baa5c1331bfa009d221dbe
 171 | C49 | sha | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244
 172 | C50 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | contains "[.025, .975]"
 173 | C51 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 228 | contains "ci[1] < 0"
 174 | C52 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 97 | contains "arrays, _ = ledger.load(w)"
 175 | C53 | line | T5\cl436_womd_reader_implementation\code\womdr\arms.py | 113 | contains "res = X8.score_ext("
 176 | C54 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "跨种子分析"
 177 | N01 | nocode | Prospective design decisions for these two models, scope of documentary delivery, mathematical deductions and boundaries of interpretation.
 178 | C55 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
 179 | C56 | ruling | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\LEDGER_SNAPSHOT_20261206_1450.txt | 7091 | contains "同意，但是要加快进度"
 180 | C57 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
 181 | C58 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
 182 | C59 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
 183 | C60 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
 184 | C61 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 41 | contains "每个非 ego 占用槽位恰好 L_w 次"
 185 | C62 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 43 | contains "同一 δ 下 N1b 的联合位移范数是 N1 的 √14 倍"
 186 | C63 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 49 | contains "共 14 × 32 次"
 187 | C64 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 30 | contains "N2 的抽取顺序"
 188 | C65 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
 189 | C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "每颗种子读一次"
 190 | C67 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "第 9、10 项的闸先于读真值"
 191 | C68 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 390 | contains "只有两颗通过：用这两颗"
 192 | C69 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "缺一条时 T_B 与 S_B 记 NA"
 193 | C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^N2 per eps without O 3150786 \(S0 \+ D \+ R\) | exactly 1
 194 | C71 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^reading subset per seed .* 12294492 ratio to main 3\.7264$ | exactly 1
 195 | C72 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | regex ^curves per seed .* 17978760 ratio to main 5\.4493$ | exactly 1
 196 | C73 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^windows with L_w>=32 1121 | exactly 1
 197 | C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
 198 | C75 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "SeedSequence([20261122,35,site_index])"
 199 | C76 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\IMPLEMENTATION_SPEC_v1.md | 25 | contains "S1–S4 用 1–4"
 200 | C77 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
 201 | C78 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
 202 | C79 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 138 | contains "at 4 or fewer"
 203 | C80 | line | T5\cl436_womd_reader_implementation\code\womdr\item12.py | 90 | contains "SeedSequence([20261118, 12, sidx, int(lex[w])])"
 204 | C81 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
 205 | C82 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
 206 | C83 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
 207 | C84 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 145 | contains "Site means and readings exist only with at least two passers"
 208 | C85 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
 209 | C86 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
 210 | C87 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 138 | contains "AutoBot, WOMD evaluation set, seeds 20261006/07/08"
 211 | C88 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 71 | contains "三颗登记种子中有几颗通过"
 212 | C89 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照：同意"
 213 | C90 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 22 | contains "r2 E8 的两种子适配文字保留作后备"
 214 | C91 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 45 | contains "就在看到任何读数之前退到两颗"
 215 | C92 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 98 | contains "\| site_index \| 5 \| 6 \|"
 216 | C93 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 65 | contains "31 × 32 = 992"
 217 | C94 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 61 | contains "联合范数是 N1 的 √31 倍"
 218 | C95 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 63 | contains "同一窗口同一次抽取的平移对两模型、三颗种子相同（配对）"
 219 | C96 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 20 | contains "two-seed interim"
 220 | C97 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 391 | contains "只有一颗通过"
 221 | C98 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 210 | contains "按 scenario_id 的 UTF-8 字节序升序，从 0 编号"
 222 | C99 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "直接用该模型 item 12a 实际抽到的供体，不重抽"
 223 | C100 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次"
 224 | C102 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 96 | contains "S5：NDPNet，WOMD 评估集"
 225 | C103 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 97 | contains "新模型扩展站点"
 226 | C200 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
 227 | C202 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
 228 | C210 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
 229 | C211 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | contains "best of 14L"
 230 | C212 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 248 | contains "larger displacement prevents"
 231 | C213 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后"
 232 | C214 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 128 | contains "the second architecture gave"
 233 | C215 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 28 | contains "各模型主线读数的生产不再占卡之后"
 234 | C216 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
 235 | C217 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
 236 | C218 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 93 | contains "Pending new-model site/product binding"
 237 | C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
 238 | C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
 239 | C221 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
 240 | C310 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
 241 | C311 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
 242 | C312 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 541 | ^.{16}(0\.5) | 0.5 | exact | single
 243 | C313 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{5}(0\.1) | 0.1 | exact | single
 244 | C314 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{60}(0\.05) | 0.05 | exact | single
 245 | C315 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{66}(0\.1) | 0.1 | exact | single
 246 | C316 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{71}(0\.2) | 0.2 | exact | single
 247 | C317 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{76}(0\.3) | 0.3 | exact | single
 248 | C318 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{81}(0\.5) | 0.5 | exact | single
 249 | C319 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 362 | ^.{86}(0\.75) | 0.75 | exact | single
 250 | C320 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | \u039b = \{(0\.1) | 0.1 | exact | single
 251 | C321 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{39}(0\.2) | 0.2 | exact | single
 252 | C322 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{44}(0\.3) | 0.3 | exact | single
 253 | C323 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{49}(0\.5) | 0.5 | exact | single
 254 | C324 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{54}(0\.7) | 0.7 | exact | single
 255 | C325 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | ^.{64}(1\.5) | 1.5 | exact | single
 256 | C326 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 529 | ^.{7}(95) | 95% | exact | single
 257 | C327 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | \[(\.025), | 0.025 | exact | single
 258 | C328 | value | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | , (\.975)\] | 0.975 | exact | single
 259 | C329 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 404 | ^.{13}(95) | 95% | exact | single
 260 | C330 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 238 | ^.{82}(98\.75) | 98.75% | exact | single
 261 | C331 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | ^.{8}(0\.01) | 1% | exact | single | 100
 262 | C332 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
 263 | C333 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
 264 | C334 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
 265 | C335 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
 266 | C336 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
 267 | C337 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
 268 | C338 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
 269 | C339 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{85}(0\.1) | 0.1 | exact | single
 270 | C340 | value | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 244 | ^.{157}(98\.75) | 98.75% | exact | single
 271 | C341 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
 272 | C342 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
 273 | C343 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{87}(0\.80) | 0.80 | exact | single
 274 | C344 | value | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 123 | ^.{102}(0\.50) | 0.50 | exact | single
 275 | C345 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
 276 | C346 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
 277 | C347 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
 278 | C348 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
 279 | C349 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
 280 | C350 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 4 | ^.{88}(3\.7264) | 3.7264 | exact | single
 281 | C351 | value | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | 5 | ^.{64}(5\.4493) | 5.4493 | exact | single
 282 | C352 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
 283 | C353 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
 284 | C354 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
 285 | C355 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
 286 | C356 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
 287 | C357 | value | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | ^.{44}(0\.1) | 0.1 | exact | single
 288 | C410 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | 学习率 (1)e-3 恒定 | 0.001 | exact | single | 0.001
 289 | C411 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \((0\.9), | 0.9 | exact | single
 290 | C412 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | β = \(0\.9, (0\.999)\) | 0.999 | exact | single
 291 | C413 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = (0\.01)(?=[,：]) | 0.01 | exact | single
 292 | C414 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ (0\.02)(?=[,：]) | 0.02 | exact | single
 293 | C415 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ (0\.05)(?=[,：]) | 0.05 | exact | single
 294 | C416 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ (0\.10)(?=[,：]) | 0.10 | exact | single
 295 | C417 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ (0\.15)(?=[,：]) | 0.15 | exact | single
 296 | C418 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ (0\.25)(?=[,：]) | 0.25 | exact | single
 297 | C419 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ (0\.35)(?=[,：]) | 0.35 | exact | single
 298 | C420 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ (0\.50)(?=[,：]) | 0.50 | exact | single
 299 | C421 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ (0\.75)(?=[,：]) | 0.75 | exact | single
 300 | C422 | value | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | 目标动作率 ρ = 0\.01,\ 0\.02,\ 0\.05,\ 0\.10,\ 0\.15,\ 0\.25,\ 0\.35,\ 0\.50,\ 0\.75,\ (1\.00)(?=[,：]) | 1.00 | exact | single
 301 | C423 | value | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 81 | ^### (2\.4) 成本$ | 2.4 | exact | single
 302 | C424 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "12,591,428 次"
 303 | C426 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "30,570,188 次前向"
 304 | C425 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 127 | contains "抽 8,192 行"
 305 | C450 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
 306 | C451 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 413 | contains "按下面的顺序判"
 307 | C452 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "并列冻结版第 5 项对应的 U32 行及其原有区间"
 308 | C453 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "得到最终评估窗口集"
 309 | C454 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "因输入缺失而无法连接时"
 310 | C455 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "牵涉原输入时，先要用户裁定"
 311 | C456 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 406 | contains "第 9、10 项每颗种子的量用 98.75%"
 312 | C457 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "第 9、10 项三颗种子的算术平均"
 313 | C458 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
 314 | C459 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
 315 | C460 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 574 | contains "封存与闸的回执齐全并签收"
 316 | C509 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 63 | contains "The freeze record identifies the approved files and review receipts"
 317 | C510 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\GATE_CL1050_CONTRACT_R3_FINAL_READ.md | b73cd921c28637e0207fc07ae01e3e1f7a3ddc8796d6cea92c437cc9ac6c2d0c
 318 | C511 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "各支的量词照补充说明 03 第三节"
 319 | C512 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 159 | contains "two passing incoming sources required"
 320 | C513 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "各自输入的状态之后"
 321 | C514 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 32 | contains "withhold both item 9 and item 10 interpretations pending owner disposition"
 322 | C515 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 46 | contains "Report before or after only for pairs of events that occurred."
 323 | C516 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "可用性门的结果"
 324 | C517 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "闸先于读真值"
 325 | C518 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
 326 | C519 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 57 | contains "绑定最终批准记录"
 327 | C520 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 40 | contains "已封存的读法子集"
 328 | C521 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
 329 | C522 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 42 | contains "A sequence exception changes no other gate."
 330 | C523 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 24 | contains "A missing product never waives a T3 or T4 access requirement."
 331 | C528 | ruling | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | 5 | contains "同意挡在主读取前"
 332 | C529 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 147 | contains "bind its final reader, adapters and configuration to the fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes"
 333 | C530 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "负责人的原话只有第 5 行那一句"
 334 | C531 | line | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 41 | contains "单独放行，单独记访问"
 335 | C532 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
 336 | ```
===== D4 END =====

===== D5 BEGIN: reader amendment 02 r5 | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | SHA-256 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1 | 184 lines =====
   1 | # WOMD reader specification v0.3 · consolidated amendment 02 r5 signature candidate
   2 | 
   3 | Tier 1 - Signature candidate incorporating the CL884 action association before the single candidate rebuild.
   4 | Action: none
   5 | 
   6 | Prepared by Codex for CL298. Inputs are the published reader specification and Supplement 04, the D and existence-check ruling, CL878 r2 as corrected by CL879, and the named dev34/r3 references. This signature candidate applies CL884 Section 4 to its bound CL883 r4 text [C31][C32]. Published v0.3, projection amendment 01 r3, Supplement 04, dev34, r3 and their historical receipts remain the authenticated baselines [C04][C05][C07][C02][C01][C06][C08][C09].
   7 | 
   8 | ## 1. Proposed clauses
   9 | 
  10 | ### 1.1 Three-second Top-1 endpoint error
  11 | 
  12 | At the existing all-30-scoring-frame eligibility boundary, 3 s FDE is 1,000 times the Euclidean norm of the selected trajectory's frame-30 xy error in the registered coordinate system, in mm. Original-ledger actions use that action's stored, verified first-argmax Top-1. The final-scene census, identities, native exclusions and frame-eligibility rules are the existing ones [C04][C02][C01][C19].
  13 | 
  14 | Supplement reader v0.3 lines 171–173, rows 009–011, by adding three per-seed descriptive aggregates. Let `J_F(a)` be the in-memory original action FDE, `J_F(S0)` its native counterpart, and `L` the registered number of outside candidates [C04][C01].
  15 | 
  16 | | Aggregate field | Scene-level quantity reduced with equal scene weights within each seed |
  17 | | --- | --- |
  18 | | `E_FDE` | `J_F(S0)` for every final scene, including scenes with L=0 [C04][C01]. |
  19 | | `H_FDE` | `max(0, J_F(S0) − min J_F(a))` over the existing legal replacement set, with abstention and zero extension when there is no positive legal opportunity, including L=0 [C04][C01]. |
  20 | | `Hdel_FDE` | The nonnegative best FDE gain over the existing policy-legal deletion set on L≥1. At L=0, do not evaluate a deletion candidate for this oracle. Contribute zero and preserve the scene in the all-final denominator [C04][C01]. |
  21 | 
  22 | Select the oracle winners afresh in FDE. Use the existing legal action identities and registered tie convention where winner identity matters in RAM. Never reuse the ADE winner for these FDE oracles [C04][C01]. The policy-legal Hdel remains distinct from the all-occupied-slot deletion descriptor in row 012. Failed seeds' error-class summaries retain the existing archive-only disposition [C04][C01].
  23 | 
  24 | Use the existing three aggregate forms and reductions wherever they can be reused unchanged, with the applicable registered small-cell rule. These additions have no endpoint state, threshold or interpretation. CL879 permits point, unit and supporting-scene count when obtaining the existing aggregate form would require new aggregation logic [C04][C01]. **Proposed implementation.** Use point, mm and distinct-scene count for these three fields under CL879, with the scalar standard error specified below. The dev34 bootstrap also requires Hcomb, computes H/E and other legacy quantities, and has no isolated three-field entry point. Use a separate descriptive FDE reduction without bootstrapping or altering the existing ADE reducer. Record this choice and the standard-error implementation in the later candidate delivery [C01][C14][C13][C27].
  25 | 
  26 | ### 1.2 W4 and W2 descriptive endpoint companions
  27 | 
  28 | Supplement reader v0.3 lines 393–394, rows 232–233, and Supplement 04 lines 429–430 and their interpretation and pooling clauses. Add two separately identified descriptive rows. Each uses its corresponding ADE comparison's scene roster, arm decisions, fold and fallback choices, passing seeds and weights [C04][C05][C02][C01][C10].
  29 | 
  30 | | Aggregate field | Signed paired difference within the same seed and scene |
  31 | | --- | --- |
  32 | | `W4_FDE` | FDE(C-eval) − FDE(N6), positive when the already selected N6 trajectory improves the endpoint [C04][C05][C02][C01]. |
  33 | | `W2_FDE` | FDE(N6) − FDE(S(F0)), positive when the already selected S(F0) trajectory improves the endpoint [C04][C05][C02][C01]. |
  34 | 
  35 | Pair both realized trajectories inside the scene before reduction. A missing or misbound operand cannot silently shrink a roster or change a weight. Use the existing passing-seed rule. With two or three passers, weight them equally within each shared scene and then weight the distinct final scenes equally. Use the existing two-of-three qualification when applicable. With one passer its estimate remains descriptive and the pooled quantity is unavailable. With no passers there is no estimate. The normal identity and support checks must establish the same ordered roster before using the algebraic equality between the mean of per-seed paired means and the seed-within-scene mean. A mismatch blocks the aggregate. This equality is for the point estimate; it adds no resampling or interval [C04][C05][C02][C01][C15][C16].
  36 | 
  37 | Report point, mm and count of distinct supporting scenes, subject to the small-cell rule. The report receives no new state, ADE threshold, A–E interpretation or forecast entry. Retain the original ADE endpoint rows, gates, bands, forecasts and wording. The W2 companion explicitly authorized by CL878 r2 §3.2 remains in scope alongside W4. This amendment adds no alternative metrics for W1, W3, the noise items or placebo ratios, and adds no minFDE@6 result [C04][C05][C02][C01].
  38 | 
  39 | ### 1.3 Cross-scene standard errors and current disposition
  40 | 
  41 | For a nonsuppressed aggregate, let x_i be the same scalar for scene i that enters its point estimate, across n distinct supporting scenes with the same weights. Report the cross-scene standard error in mm as sqrt(sum_i (x_i − mean(x))² / (n − 1)) / sqrt(n). For each seed's E_FDE, H_FDE and Hdel_FDE, use the native error, legal replacement gain or policy-legal deletion gain defined above, including the registered zero extensions. The proposed seed-local path reduces the count, mean and centered sum of squares from those scene quantities in memory. Count each scene once. At the registered small-cell boundary of four or fewer distinct scenes, suppress both point and standard error and keep the permitted identification, count and suppression metadata. The standard error adds no interval, status, threshold or interpretation [C01][C04][C27][C28].
  42 | 
  43 | For each passing seed, report a cross-scene standard error in mm for each of W4_FDE and W2_FDE. The seed applies the same sample standard-error formula above to its own scene-paired differences, using exactly the scene values, roster and weights of its corresponding point [C27][C29]. Compute each reduction in that seed's reading process. The existing small-cell rule suppresses its point and standard error together. Independent dispersion of the two arms cannot replace dispersion of the paired differences [C04][C27][C29].
  44 | 
  45 | The pooled W4_FDE and W2_FDE rows contain point, mm and distinct-scene support, subject to the existing passing-seed and suppression rules. On the same n equally weighted scenes and with equal weights for the k passing seeds, the pooled cross-scene standard error is at most the arithmetic mean of their seed-specific standard errors. This bound follows from the triangle inequality for the mean of their centered scene vectors and requires no independence assumption across seeds. The pooled rows contain no standard-error field or numerical bound field [C29]. The statement about the bound adds no retained cross-seed quantities and requires no transfer of scene values [C01][C04][C29].
  46 | 
  47 | ### 1.4 Retention and disclosure
  48 | 
  49 | Supplement reader v0.3 lines 437–439 and rows at lines 450–452. Extend class G's closed list to the five named aggregates. Withdraw the CL878 r2 per-action FDE storage proposal and add zero per-action FDE columns. The sole new column is the class-K S(F0) action reference specified in Section 1.5 [C01][C04][C31]. Per-action FDE, endpoint residuals, private intermediate quantities and newly observed choices stay in the seed reader's RAM, with the action reference in Section 1.5 as the sole new persisted choice field [C01][C04][C31]. These private values do not enter products, logs, errors, IPC, temporary files, staging, swap, spill or crash dumps on any host. Joint receives the permitted aggregate objects and independently bound roster and seed metadata [C01][C04]. The same final-scene support count and suppression policy apply to both internal copies and reports. For ≤4 distinct supporting scenes suppress the point and any standard error and retain identification, count and suppression metadata alone [C04][C01][C10][C27].
  50 | 
  51 | The proposed class-G allowlist adds a seed `ENDPOINT_AGGREGATES.json` entry adjoining line 452 and a joint `ENDPOINT_AGGREGATES.json` with the two pooled rows in the joint products table. Seed entries carry the five field identities at their applicable scopes, with W fields restricted to passers. The joint companion contains the W fields under those same identities. Carry point, units and support in the ordinary aggregate object. Each nonsuppressed E_FDE, H_FDE and Hdel_FDE seed object and each nonsuppressed W4_FDE and W2_FDE object from a passing seed contains an mm standard-error scalar. The pooled W objects contain point, mm and support alone. At small support the registered suppression metadata replaces both point and any seed standard error [C27][C29]. An unavailable pooled point is left unissued and report availability follows the existing census, without a new state field. Bind the objects to the existing seed and joint manifests. This placement preserves existing products such as `SEED_AGGREGATES.json` and `THRESHOLDS.json` and its recorded digest of the original seed aggregate, and permits separate display rows while preserving the existing tables and array schemas apart from the single ARM_GAINS.csv key specified in Section 1.5 [C04][C31]. Include the required digest changes for the added manifested leaves in the later receipt [C04][C02][C01][C23][C15][C13].
  52 | 
  53 | Continue the existing publication boundary. This draft gives no permission to publish new values. Accept that no post-read FDE subgroup analysis or action reselection can be reconstructed from these five summaries. The already-authorized per-scene ADE totals and increments for N6 and the selection policy stay on 241. Any later mode-switch grouping uses the association and scope in Section 1.5 [C31][C33][C34].
  54 | 
  55 | ### 1.5 S(F0) original-ledger action association
  56 | 
  57 | Amend v0.3 line 451 for `seed/<seed>/ARM_GAINS.csv`. Append the signed decimal integer column `S_F0_action_row` after the existing columns. Keep the original row order. The complete existing column prefix starts with `scenario_id`, `compact_ordinal`, `fold`, `replaceable`, `S0_ADE_mm`, `C_train_minus_S0_mm`, `C_eval_minus_S0_mm`, followed by each existing arm's `<arm>_total_mm` and `<arm>_increment_mm` in the existing order `C_F0`, `CG_F0`, `S_F0`, `N1_F0`, `N2_F0`, `N3_F0`, `N4_F0`, `N5_F0`, `N6_F0`, `Sdonor_F0`, `M1`, `M2`, `N6-1se`. The `NOISE_SCORES.csv` part of line 451 retains its existing field list [C04][C12][C31].
  58 | 
  59 | Resolve the reference by seed, full `scenario_id` and that seed's bound original ledger. The row number is zero-based within that scene's full original action axis. For scene i, `act = res.acted['S|F0']` supplies the existing act decision. If `act[i]` is true, form the ascending full-axis row indices at which original `a_type == A_REP`. Index that ordered array with the scene's `res.s_choice[i]`, which is a zero-based index within the replacement submenu. Store the resulting original row index. An acted row requires an in-range submenu index and a bound replacement identity. If `act[i]` is false, write the fixed sentinel `-1`. The act decision governs the sentinel, including when the realized increment is zero. Do not write the raw submenu index, infer the act decision from a gain, or map a non-action to the S0 row [C12][C17][C26][C31][C35].
  60 | 
  61 | The column is a class-K action identity linking the already realized S(F0) gain to an original action under v0.3 lines 437 and 439 and Supplement 04 line 557. Keep it within the manifested arm file on 241 under the existing access and disclosure rules. The addition writes a single association key, with zero per-action FDE columns and no new grouping summaries [C04][C05][C31]. For acting scenes, the key and the bound original ledger support two label-free indicators. The Stage 2 indicator compares the action's first-argmax mode index with S0's. The CL247 indicator compares S0's Top-1 index with the index of the native mode closest to the selected action's Top-1 trajectory by mean Euclidean xy distance over 30 frames. Break a distance tie by the lowest native mode index. Those two indicators can describe different sets of scenes. The key does not recover label-dependent errors for individual modes or the full CL247 counterfactual components. The dedicated mode-switch session owns the subgroup reading and its separate registration text [C31][C33][C34].
  62 | 
  63 | ### 1.6 Exact-path pre-access existence and regular-file check
  64 | 
  65 | Supplement v0.3 lines 12, 41, 43, 49 and 503. A verified signed release may designate the exact annotation path and its `exists_regular_file` metadata operation. Durably record the release digest, release path identity, operation and order before querying. Durably record the Boolean outcome before continuing. A missing or mismatched grant, an out-of-scope or nonregular path, a false result or failure to persist required audit evidence blocks the invocation. The limited check grants no directory discovery, file-body read, hash, readability test, terminal-symlink traversal or scene-shard checks [C04][C07][C06][C20].
  66 | 
  67 | Before the first actual protected lookup or open, including a failed first open, durably commit the exclusive seed access record. A failed access-record write precludes the lookup. The existence audit and access record are distinct. Exhaust established label-free checks first. Runtime prerequisites whose label-free status is unresolved remain after the durable access boundary. Failure there ends the run and occupies the attempt even if the first scene has yet to open [C04][C07][C06][C21].
  68 | 
  69 | ### 1.7 D · state, refusal and serial termination
  70 | 
  71 | Supplement v0.3 lines 441, 445, 460 and 503. Seed one refuses a root with state or access for a later seed. A prior own state or access also refuses, and earlier registered seeds must be complete. Record bounded preclaim refusals in the independent launch history, without new seed state or internal STOP. Preserve prior records. Claim begins at the first state-write attempt, including an uncertain write. After claim record a bounded stop where possible. Both stand-in entry points refuse a root carrying a real release before writes. The recorded release mode is checked by later seeds [C04][C07][C06][C13][C24][C25].
  72 | 
  73 | A clean preclaim classification requires affirmative evidence of no access or occupancy and known-empty prior registry state [C06][C11]. Match its external history to the controller's independent root, phase and seed, mode, PID and exit receipt. Preserve confirmed occupancy or access and report uncertainty when the otherwise empty invocation lacks adequate identity or registry evidence. A clean classification grants no retry. The controller stops this sequence on failure. After first access, a later refusal terminates the entire formal run, including any resumed seed, changed-root recovery or second joint. The existing stop rule for failed opens, provider/read errors, unexpected failures and nonzero wrappers applies. A usability-gate outcome remains a scientific outcome under the established dependency rules [C04][C07][C06][C09][C11].
  74 | 
  75 | ## 2. Implementation locations for the single later rebuild
  76 | 
  77 | The following is a proposed trace from dev34. The baseline and r3 remain available with their historical receipts [C08][C09].
  78 | 
  79 | | Location | Proposed observation or handoff |
  80 | | --- | --- |
  81 | | `scorer/ego_scorer.py` and `womdr/scoring.py` | The primitive already computes `fde_top1_last_valid` on the first-argmax trajectory. Observe that value in the original-ledger path in the existing per-mode scoring loop, after its scorer-identity check, through a seed-local accumulator. Do not add FDE to the returned action rows, order controls, stores, noise paths or serializers [C19][C18][C01]. |
  82 | | `womdr/seed_main.py` and `womdr/items18.py` | Use the registered S0/replace/delete action identities and `L` before reducing the per-seed FDE E/H/Hdel. Accumulate the mean and sample dispersion from those same scene scalars inside the existing seed process. Keep the ADE action rows, winners, original reducer inputs and gate untouched. Apply suppression before the separate seed aggregate write, which precedes the seed manifest and completion marker [C13][C14][C01][C27]. |
  83 | | `cl298/cl298_core.py`, `cl298/cl259_core.py` and `womdr/arms.py` | Preserve both frozen kernels byte for byte. Attach the seed-local endpoint collector outside the frozen kernels through the existing `score_ext` call, as specified below. The resulting W paired means and standard errors remain seed-local aggregates [C12][C17][C26][C29]. |
  84 | | `womdr/environment.py` and controller boundary | Preserve the current in-process single-worker path, disabled swap and dump protections. Pass no private FDE intermediate out of that process. The later A records the actual Linux protections and access boundary [C22][C12][C01][C03]. |
  85 | | `womdr/writers.py`, `womdr/joint_main.py` and `womdr/readings.py` | Allowlist the new class-G objects alone. Check their seed manifests, common final-list identity/fold bindings and support before reducing the two W points. Keep the ADE reader on its current input and output objects. Limit the output checker to the five named aggregate fields and permitted metadata, including the three per-seed E/H/Hdel standard errors and the two W standard errors for each passing seed. The pooled W rows carry no standard-error field [C23][C15][C16][C01][C27][C29]. |
  86 | | `womdr/arms.py`, `womdr/inputs.py` and the existing arm writer | While the original action-kind array is available for each acted scene, map the core-returned replacement submenu index to the full original-ledger row. Build the reference from the same bound ledger and scene used by the existing arm adapter. Append it to the manifested ARM_GAINS.csv row. Keep the existing ADE gain calculations, consumer columns, both frozen kernels and endpoint observation unchanged [C12][C15][C16][C17][C26][C31][C35]. |
  87 | | Entry, provider, launch history and r3 controller | Carry forward the dev34 existence and access boundary and use the r3 controller's independently bound refusal logic. Retain the prior output evidence at its own scope [C24][C21][C20][C09][C11]. |
  88 | 
  89 | ### Frozen-kernel observation path and object lifetime
  90 | 
  91 | Retain the CL883 C03 and C04 byte bindings in the rebuilt candidate and deployed reader. The SHA-256 of `cl298/cl298_core.py` is `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6` [C17][C29]. The SHA-256 of `cl298/cl259_core.py` is `1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68` [C26][C29]. Preserve their arm decisions and ADE products [C17][C26][C29].
  92 | 
  93 | In `womdr/arms.py`, for a seed that passes the existing gate, pass a seed-local object with an `update` method as the existing `_debug` argument to the normal in-process `score_ext` call. The frozen core invokes this method after fixing the arm choices and before its final RSS check. From its keyword arguments take owned, contiguous copies of the two frame-30 xy slices from `Rout` and `c6_out`, each of shape (n, 2). Discard the other arguments as the method returns. Keep the owned copies and discard views and references to original arrays, `BASEB`, `fields`, `n6` and other core objects. Nonpassing seeds keep the no-collector call path. The collector uses the existing debug seam on passing seeds in both A and the intended reader [C12][C17][C29].
  94 | 
  95 | After the call returns and before `arms.py` releases `acts`, take C-eval's frame-30 residual from the copied `Rout`. Take N6's residual as `Rout − c6_out` at that frame, using the correction already zeroed wherever N6 did not act. For an acting S(F0) scene, use `res.acted['S|F0']` and the corresponding `res.s_choice` index within the existing replacement mask in ledger order. Add the selected replacement's Top-1 endpoint displacement relative to S0 to `Rout`. When S(F0) does not act, use the C-eval residual unchanged. Reduce the two scene-paired FDE differences to their mean and cross-scene standard error using seed-local state. Release the two slices and any temporary endpoint or pairing objects after the reduction or on failure. Their lifetime ends within the seed reader, with no transfer, write or logging of these objects. Publish the permitted aggregate objects through the existing class-G boundary [C01][C04][C12][C17][C26][C29].
  96 | 
  97 | A non-null `_debug` argument takes the frozen branch that skips the explicit `del fcache` before `rss_check('end', chk)`. The collector's owned copies leave the cache and closures in the core. The cache stays live through the end check. The separately authorized 241 A must exercise this precise observer and lifetime path on a passing seed, with the same invocation and cleanup used by the intended reader [C12][C17][C29].
  98 | 
  99 | On successful return in `arms.py`, take the actual `res.checks['rss_gb']['end']` before the existing filter that drops `rss_gb` from the ordinary Arms checks. Report it as a separate 241 A administrative line for the seed. It is process VmRSS at the instant of the frozen core's end check, in GiB as converted by the core. Keep this receipt distinct from the external child `wait4` peak and external VmRSS/VmHWM samples. If the core has no reading or throws before a result is returned, preserve the original observation or failure and identify the end reading as unavailable. Neither an external peak or sample nor a simulated or assumed number can fill that field [C12][C17][C29]. If this route cannot be implemented with both frozen byte identities or cannot meet the unchanged end-check boundary, stop and identify the missing operand or memory failure. The candidate remains held for disposition [C17][C26][C29].
 100 | 
 101 | ## 3. Research-core property acceptance plan
 102 | 
 103 | Status is planned. The executor binds the exact candidate, same-input dev34 comparator and read-only checkers in the later 241 A materials, with checker path and SHA-256 per property and a recorded plan digest before the first execution. Proposed checker locations are `A_CHECKS/check_endpoints.py` (E), `A_CHECKS/check_invariance.py` (I) and `A_CHECKS/check_access_and_D.py` (D), within the later signed A package. The locations are placeholders for the bound files. Use fabricated inputs within the separately authorized 241 A. The comparator on the matched fabricated acceptance input forms part of that single A package; it does not authorize a second full rehearsal. Synthetic results carry no weight for the paper endpoints [C01][C02][C03][C08].
 104 | 
 105 | | Property and checker | Passing witness and governing rule | Single-field failing witness |
 106 | | --- | --- | --- |
 107 | | Frame, mode and units · E [C04][C02][C19] | Hand-compute Euclidean xy at the 30th scoring frame for an all-valid scene where an earlier frame and another mode differ. Use first argmax and mm. | Feed frame 29 or, in a separate case, a different mode. Require a mismatch against the hand result. |
 108 | | E and full support · E [C04][C01] | Native per-seed FDE mean equals the equal-scene mean of the existing S0 identities, including an L=0 scene. | Omit that L=0 scene from the support. |
 109 | | FDE-specific H · E [C04][C01] | Use two legal replacements with different ADE and FDE winners, plus an abstaining scene. Check the FDE winner, nonnegative gain and the all-final denominator. | Reuse the ADE winner for the differing scene. |
 110 | | Policy-legal Hdel · E [C04][C01] | Use an L≥1 legal deletion with positive FDE gain and an L=0 scene whose physical deletion would improve FDE. Check zero for the latter, with both scenes counted. | Admit that L=0 deletion to the legal oracle. |
 111 | | W4 paired direction · E [C04][C05][C02][C01] | On matched scenes and unchanged arm and fold choices, compute C-eval minus N6 by hand. Include one fallback to C-eval and one acting N6. | Reverse the sign. In a separate case, change one arm's scene key. |
 112 | | W2 paired direction and independence · E [C04][C05][C02][C01] | On matched scenes, use the existing S action and fallback and compute N6 minus S(F0). Choose data for which W2 differs from W4. | Substitute W4's operand pair. |
 113 | | Seed scope and weights · E [C04][C05][C02] | Exercise one, two and three passers with a common final roster and distinct per-seed points. Check paired arithmetic, count by scenes, the two-of-three qualification and no pool for one passer. | Include one failed seed in the pool or, separately, change one fold/roster binding. |
 114 | | Seed standard errors · E [C01][C27] | For each E/H/Hdel use hand-calculated, nonconstant scalars across at least five scenes with unequal action counts. Use the same roster and scalar as for the corresponding mean, include zero-extended scenes, and compare sample dispersion with n−1 degrees of freedom divided by sqrt(n) in mm. | Replace the scene count with action count in the denominator, or separately use the population variance denominator n. Require refusal. |
 115 | | Seed W standard errors · E [C27][C29] | For each W comparison in each passing seed, independently compute the hand-paired per-scene differences and compare the sample standard error with the same scene support as its seed point. Exercise an acting and a fallback S(F0) scene on the selected trajectories [C12][C17][C26][C29]. | Substitute dispersion from the two unpaired arms for one seed W standard error. Require refusal. |
 116 | | Pooled W reporting · E/I [C29] | With common equally weighted scenes and equal passing-seed weights, verify that each pooled W row contains point, mm and distinct-scene support. Verify the textual upper bound. Apply existing suppression. | Add a standard-error field to either pooled W row. Require refusal. |
 117 | | Frozen-kernel byte identities · I [C17][C26][C29] | Before release, bind both candidate and deployed kernel bytes to the two CL883 digests. | Change the digest of either kernel in a separate test. Require refusal. |
 118 | | Observer route and core end VmRSS · E/I [C12][C17][C29] | Exercise the exact source, frame copies, S acted choice and fallback, and buffer lifetime on the 241 A path intended for the reader. On successful return compare the dedicated end-VmRSS line to the value taken before filtering from the core return for that seed. Verify separate external RSS evidence. | Substitute an external peak or sample for the core end reading. Require refusal. An unavailable original reading yields no numeric value [C12][C17][C29]. |
 119 | | Scope, suppression and retention · E/I [C04][C02][C01][C27] | Check five field identities, the separate W rows, the three E/H/Hdel seed standard errors and the two W standard errors on nonsuppressed passing-seed cells, and counts-only disclosure on a four-scene cell. Inspect the aggregate-only endpoint products and logs, the seed-local data lifetime and the explicitly authorized K key in the arm file [C04][C31]. Draws, thresholds, states and forecasts remain ADE-only. | Attempt one per-action FDE field at the serializer. Separately expose a point or a standard error in a four-scene aggregate. Require refusal. |
 120 | | S(F0) action association · I [C04][C12][C17][C31][C35] | In the same 241 A, compare the published key with the strategy's actual returned choice from the bound original ledger. Use an acting scene with replacement rows preceded by nonreplacement rows, so the submenu index and full row differ. Resolve by seed and full scene identity and require the resulting replacement action to match. Use an unacted scene and require the sentinel. Where a fabricated acting scene has a zero realized gain, its valid key still follows the act flag. | Shift the key by one row in an acting scene while leaving its act decision and chosen action unchanged. In a separate case, replace an unacted scene's sentinel with a valid original-ledger row. Reject each case. |
 121 | | Existing-output invariance · I [C08][C02][C01][C31] | Compare dev34 and the rebuilt candidate on the same fabricated input. Require identical existing numeric values, fields, columns and registered product payloads, with the authorized G additions, the one appended ARM_GAINS.csv association key and derived administrative identities accounted for. Project the arm table to its original columns and require exact agreement of identities, order and gains. Record any path the evidence did not exercise. | Change one existing Top-1 ADE value, or its column in a separate comparison. Require refusal even if the authorized additions agree. |
 122 | | Existence and durable access ordering · D [C07][C06][C04] | In an isolated fabricated path exercise the exact signed designation and ordered intent/result. Establish that the later access record is durable before any actual source lookup. | Change just the authorized path or, independently, fail one audit/access write. Require refusal before the corresponding lookup. |
 123 | | D and controller identity · D [C07][C06][C09][C11] | With fabricated invocation receipts, a matching known-empty preclaim refusal leaves prior records intact, reports externally and produces no new internal seed state or STOP. Existing access/claim, mode mismatch and post-first-access stop behavior remain covered by D. | Reuse a valid history with the wrong root or an unknown registry in separate cases. Require uncertainty and no continuation. Inject a later refusal after a recorded first access and require whole-run stop. |
 124 | 
 125 | Keep the original failing evidence and report the affected clause if implementation would change arm trajectory selection or existing scoring logic, if any FDE intermediate can be persisted or reconstructed through IPC, swap or crash dumps, or if an existing registered numeric result would change. This also applies at the serializer or protected-path boundary. Report which existing outputs and branches the A comparison actually exercised. A pure engineering failure on 241 follows the separately authorized A scope and CL877 with original evidence retained. Touching a scientific or formal access boundary triggers the stop and report rule [C02][C01][C03]. If a requested seed standard error cannot be computed through the permitted path or would require changing the existing reduction path, stop and name the affected scalar for disposition under CL881 and CL883 [C27][C29].
 126 | 
 127 | ## 4. Review, implementation and release order
 128 | 
 129 | 1. Return the signature candidate for coordination to verify the sole CL884 addition. The owner signs and pushes the approved text with a timestamp before implementation begins. This review point is document-only [C31][C32].
 130 | 2. After the owner's signature and timestamped push, implement the minimum reviewed change and rebuild once from the exact dev34 archive [C31]. Preserve dev34, r3 and the earlier receipts. Submit the digest-bound candidate, complete difference, selected aggregate implementation and pre-run checker bindings with the next materials [C01][C02][C08][C09].
 131 | 3. Submit the precise input bindings, fixed command, and separately authorized read-only 241 memory and disk observations together with CL417 second-pair and MTR WOMD occupancy. The synthetic acceptance checks execute in that separately authorized A. Formal access and shared-log operation require their own decisions [C01][C03][C07].
 132 | 
 133 | CL877 permits returning an item to the executor only if leaving it would waste the formal read or make a registered number, row or reading disagree with the registration, or if it would block server execution and cannot be detected on the server at zero label cost [C03]. Record other proposed work as out of scope. Preserve the CL871 §1 protected paths, no-host scope for this draft, and the distinct formal review of shared access-log order. No candidate change, fixture run, host contact, A, formal access or shared-log operation is part of this handoff [C03][C01][C07].
 134 | 
 135 | ## 5. Premises and open evidence
 136 | 
 137 | | Role | Material and use |
 138 | | --- | --- |
 139 | | Premise | CL879 and CL878 r2 supply the five quantities, supersession and stop conditions. The reader v0.3 and Supplement 04 supply the legal domains, comparison arms, scope and weights [C01][C02][C04][C05]. |
 140 | | Premise | The D and existence ruling, original amendment candidate, dev34 and r3 bind the prior boundary and current implementation locations [C07][C06][C08][C09]. |
 141 | | Premise | The named dev34 scorer, seed, arm core, joint and writer sources underwrite the implementation walk and the point-only recommendation in Sections 1–2 [C18][C13][C14][C17][C15][C23]. |
 142 | | Premise | CL881 defines the scene-sample standard error and suppression. CL883 Section 3 binds the frozen-kernel observation and the seed-versus-pooled W disposition. The bound CL881 r3 is the editing base [C27][C29][C30]. |
 143 | | Premise | CL884 Section 4 and its bound r4 support the action key, disclosure and acceptance delta. Stage 2 and CL247 define the two ledger-side mode indicators [C31][C32][C33][C34]. |
 144 | | Context | CL878 storage disposition explains recoverability and the scope of existing per-scene ADE outputs. CL877 controls sequencing and return criteria. The separate mode-switch grouping text belongs to its own session [C10][C03][C27]. |
 145 | | Tooling | Local PowerShell digest readback and v5 document check. The draft was generated in the new records directory from the named premises. Actual 241 inputs, host observations, candidate and A checker identities/results remain future release evidence [C01][C03]. |
 146 | 
 147 | ```claims
 148 | C01 | sha | cl879_keyan2_ruling_endpoint_in_memory/RULING_CL879_ENDPOINT_IN_MEMORY_AGGREGATES.md | 76dd44de7cbe633a243ae0dd23ee782f41dfec2a5d2143dcd66c35be0f80af54
 149 | C02 | sha | cl878_keyan2_ruling_womd_endpoint_outputs/RULING_CL878_WOMD_ENDPOINT_OUTPUTS_r2.md | 66f80656ae1e48414d0ece62094b92d650675a0c09fce48da48a6894d6de6e41
 150 | C03 | sha | cl877_keyan2_note_stop_local_rounds_a/NOTE_CL877_STOP_LOCAL_ROUNDS_MOVE_A_TO_241.md | 2d5928362586a71ce0ef1d5d721e4b1e6df2c18caa87b38d8fa5960c62c59eee
 151 | C04 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
 152 | C05 | sha | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
 153 | C06 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/READER_AMENDMENT_02_r1_CANDIDATE.md | 13959643e331c29989833d2c738cd053f12ea07b030235ca0580384d615fccc3
 154 | C07 | sha | cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
 155 | C08 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
 156 | C09 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/DELIVERY_CL436_A_LOCAL_CLOSURE_r3_TAGS.md | c0701edc1e61eb16ccd3441aae18dc3c6523fe8c25799c5d3a5f9cb07caf6441
 157 | C10 | sha | cl871_handoff_autobot_womd_access_review/CL878_ENDPOINT_STORAGE_DISPOSITION.md | 40e6956966760030e8fa2e67a81bd224e9fc0574f0ce6bd402f53cfbd9d501c1
 158 | C11 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
 159 | C12 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
 160 | C13 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/seed_main.py | 25a183eaa3a1ea2cf2d0052c6def9eac1955c0d1a68c312720730f8f59ef63fb
 161 | C14 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
 162 | C15 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/joint_main.py | fff0653b9ef507f6b95e63ac8e5e3c694afaea5290dfd0ca36a9c2b9c8afdd9b
 163 | C16 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/readings.py | b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd
 164 | C17 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
 165 | C18 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/scoring.py | f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad
 166 | C19 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/scorer/ego_scorer.py | 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
 167 | C20 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/launch_history.py | 30a08711fee85deae6f8acd88f2c6c019c0507e87928ebc2e6aa200c3bd94b88
 168 | C21 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/provider.py | b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc
 169 | C22 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/environment.py | de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1
 170 | C23 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/writers.py | e392c6cc85a36856beaf7305143fa3c8d62ba75899d1bec2873839a0d03cb36d
 171 | C24 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/entry.py | aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e
 172 | C25 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
 173 | C26 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
 174 | C27 | sha | cl881_keyan2_note_endpoint_standard_error/NOTE_CL881_ENDPOINT_STANDARD_ERROR.md | 0df9109435702fe46c8fd8796cdbf2c79cb7ab2f1a81c2557d3755257395d56f
 175 | C28 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r2_MERGED.md | 92ece50ec07ff0ee53591eb1a54f4d8e1b411640d5eccb9f8ab1093f414fa2b1
 176 | C29 | sha | cl883_keyan2_final_review_amendment_02/REVIEW_CL883_AMENDMENT_02_r3_b.md | 16a185dc7fabf718b87cad27236b5700792282144ad0b254b2fd0353c041d68c
 177 | C30 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r3_CL881.md | 978d5537a5879755d5fd7547287a19a699224fd8b8fcedf8c87af474f5825008
 178 | C31 | sha | cl884_keyan2_confirm_amendment_02_r4/CONFIRM_CL884_AMENDMENT_02_r4.md | 63e7c685151450bab6349159ab990d7132780bc91699867e88591e985c61bb50
 179 | C32 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r4_CL883_SIGNATURE_CANDIDATE.md | 884ec6bdf1b0ab99cbc9f1b410c64f3917a0a50862b656bf5a55aa21a52fe5dc
 180 | C33 | sha | cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
 181 | C34 | sha | cl247_bias_audit_native_rerank/SPEC_CL247_v1_0.md | 310613e7ee6d242c0d3a6453de226054516701334a449333036132beb38d4d8f
 182 | C35 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34/womdr/inputs.py | 9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99
 183 | ```
 184 | 
===== D5 END =====

===== D6 BEGIN: Amendment 03 (Wayformer nuPlan) r10 | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | SHA-256 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301 | 95 lines =====
   1 | # Wayformer nuPlan secondary replication plan | Amendment 03 (draft r10, not registered): evaluation packing
   2 | 
   3 | Apply this amendment together with the frozen v1.0 plan from registration push 57 (SHA-256 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e) and Amendment 01 (SHA-256 756e5335b1564ba310a140b7e929b4215e99ac495313c93bc7ecd18902d0a1df). Amendment 02 (the cross-model theta reading) is a separate subject; neither amendment depends on the other. The sections below are the complete normative delta of this amendment. Authority to access labels or run experiments follows the existing site procedures.
   4 | 
   5 | ## 1. What is changed
   6 | 
   7 | 1. **Evaluation batch (v1.0, line 414).** The plan lists the actual evaluation batch among the settings still to be signed. This amendment fixes it. Within each window, the actions of the formal ledger are forwarded in ledger order in consecutive groups of exactly 128 actions; the last group of the window holds the remaining 1 to 128 actions. No group crosses a window, no group is empty, and no companion rows are added.
   8 | 2. **Certificate ledger (new).** For each seed, every action of the formal ledger is also forwarded alone (one action per forward pass), with the same checkpoint, inputs, numerical precision and deterministic settings, keeping the complete six-mode output in the same form as the formal ledger (v1.0, line 308). This is the single-sample certificate ledger. It replaces the formal ledger in no reading. It is used to bound how far the readings of section 5 can move between the two packings, and it is scored in the same registered development label access as the formal ledger, after the formal outputs are written, to compute each registered first-round reading under the second packing (section 5A).
   9 | 3. **Changed-batch criterion (v1.0, lines 318 and 500; B10, line 72), for packing comparisons.** A packing comparison is any registered comparison of the same actions forwarded under two packings: the formal ledger against the certificate ledger (section 1 item 2), and the B10 changed-batch test. The coordinate line is unchanged: a six-mode first-30-frame coordinate difference above 1 mm between the two passes means the comparison does not enter scientific reading until the cause is found; above 0.1 mm requires investigation before freeze. For packing comparisons, the words "with identical Top-1" are replaced by section 3. Repeat forwards, the fixed permutation control of B10 and the map-order control of Amendment 01 keep their original Top-1 identity requirement.
  10 | 4. **Noise controls (v1.0, line 276) are unchanged.** They follow the batching of the seed's formal ledger. Their readings are outside section 5.
  11 | 
  12 | ## 2. Integrity and per-action difference
  13 | 
  14 | 1. **Integrity (both passes of every packing comparison, every action).** Keys, window, action identity and type, slot and candidate index are identical between the two passes; the six probabilities are finite and sum to one within the registered 1e-6; modes are compared index by index; the stored Top-1 equals the first maximum recomputed from the stored probabilities. Any failure stops that comparison for that seed.
  15 | 2. **Per-action difference.** For each action a, e(a) is the mean over the 30 scoring frames of the Euclidean distance between the Top-1 trajectory of the formal ledger and the Top-1 trajectory of the certificate ledger, in millimetres, with Top-1 chosen in each ledger by the first highest mode probability (v1.0, line 308). When the two Top-1 indices differ, e(a) is computed from the two selected trajectories.
  16 | 3. **Six-mode difference.** For each action a, e6(a) is the largest, over the six mode indices, of the 30-frame mean Euclidean distance between the same-index trajectories of the two ledgers, in millimetres.
  17 | 
  18 | ## 3. Top-1 changes in packing comparisons
  19 | 
  20 | For each packing comparison, the reference pass is the formal ledger and the comparison pass is the other packing. Every action whose Top-1 index differs between the two passes is counted for that comparison, reported with its top-two probability margin in each pass and the largest absolute difference of its six mode probabilities. A Top-1 change does not by itself fail the comparison. A change for which the reference margin exceeds twice that largest difference cannot arise from consistent data (if Top-1 moves from mode i to mode j, the reference margin is at most |p_i − p'_i| + |p_j − p'_j|); it is an integrity failure under section 2.1. For the formal-versus-certificate comparison, the changed actions enter e(a) and every bound of sections 4 and 5; the certificate and the bounds use this comparison only.
  21 | 
  22 | ## 4. Best-action certificate
  23 | 
  24 | Gains are taken from the stored scoring of the formal ledger, on the registered scoring support. For each scorable window with at least one legal replacement, let a* be the replacement with the largest gain (ties as registered). The window's best action is certified as identical under both packings when, for every other replacement b, the gain of a* exceeds the gain of b by more than e(a*) + e(b), and the gain of a* exceeds e(S0) + e(a*), where S0 is the original input. A window whose stored best is to abstain (no replacement with positive gain) is certified when every replacement b has a gain below −(e(S0) + e(b)). Report per system the number of certified windows, the number of scorable windows with at least one replacement, the number of windows with no replacement (structural, outside the denominator), and the day-weighted certified share; for the remaining windows report the number of competitors within the bound. Where both ledgers are scored (section 5A), the per-window best action of each ledger (a replacement or abstention, with the registered tie order) is also recorded, and a certified window whose two best actions differ is an integrity hold under section 5A item 7. Where the certificate-ledger scores are unavailable, a window enters the certified count only when the rigorous enclosure of section 6 (axis 1), built from the enclosed action losses, satisfies every strict inequality above, including the comparison with abstention; otherwise it stays in the denominator and outside the count. The same validated status governs the certified-source branch of the transfer bound in section 5 item 3.
  25 | 
  26 | ## 5. Bounds on the readings
  27 | 
  28 | 1. **Covered readings.** For each seed and for the common-support three-system mean: H (replacement headroom); full-window U of R_swap and of the three fitted policies in their primary registered variants (tuned H_cv, G_direct and P_del, nested out-of-fold, as in the positive control of v1.0 line 36); and theta1 to theta4, as registered in v1.0 (lines 20, 32 to 35, 36, 43 and 81 to 85); and the six registered cross-seed best-action transfer directions. No other reading has an a-priori bound under sections 4 and 5 or a statement on axis 1 of section 6; in particular the fixed-threshold and forced policy variants, probability-weighted readings (B4, P7.7), minADE-based readings, rank correlations, additivity fits, regret and conditional means. The readings that are computed exactly under both packings are listed in section 5A item 4.
  29 | 2. **Per-window bound beta_w** (stored gains; each fitted policy's choice held fixed). A fitted policy's abstention contributes 0 to that policy's U and theta values and to their bounds; a window with no legal replacement contributes 0 to H, to every U and to their bounds. H on a window with at least one legal replacement always takes the bound of its row, also when its formal value is 0. The theta values are taken on the fired windows of the corresponding policy and extended by zero over the registered full support.
  30 | 
  31 | | Reading | Per-window value | beta_w |
  32 | |---|---|---|
  33 | | H | max(0, max over legal replacements r of g(r)) | e(S0) + max_r e(r); 0 when there is no legal replacement |
  34 | | U of a fitted policy (H_cv, G_direct, P_del) | g(a) of the stored chosen action a, 0 on abstention | e(S0) + e(a); 0 on abstention |
  35 | | U of R_swap | exact uniform mean of g(r) over the legal replacements | e(S0) + mean_r e(r) |
  36 | | theta1 | g of the P_del chosen deletion | e(S0) + e(a) on P_del-fired windows |
  37 | | theta2 | chosen deletion minus the uniform mean over the 31 slot deletions, on P_del-fired windows | e(a) + mean over the 31 slots k of e(del_k) |
  38 | | theta3 | G_direct chosen replacement minus the mean over all candidates of the same slot row o | e(a) + mean_c e(c) |
  39 | | theta4 | G_direct chosen replacement minus the deletion of the same slot o | e(a) + e(del_o) |
  40 | 
  41 |    Here g(x) is the stored gain of action x relative to S0 on the 30-frame mean displacement loss; the bounds follow from the triangle inequality, and in a difference of two gains on the same window the S0 term cancels. For the three-system mean, the three seeds' day contributions are paired and averaged first, and beta of a day is the mean of the three seeds' beta of that day.
  42 | 3. **Transfer directions.** For an ordered pair src to dst and each window with at least one legal replacement, take a* as the stored best replacement of src when its best gain is positive (branch A), and abstention, value 0, otherwise (branch B); windows with no legal replacement have value 0 and beta_w = 0. If src's best action is certified (section 4), beta_w = e_dst(S0) + e_dst(a*) in branch A and 0 in branch B. Otherwise beta_w is the largest change over a superset of the choices src could make under the other packing. Branch A: each replacement c, including c = a*, with g_src(a*) − g_src(c) ≤ e_src(a*) + e_src(c) gives |g_dst(c) − g_dst(a*)| + e_dst(S0) + e_dst(c); when g_src(a*) ≤ e_src(S0) + e_src(a*), abstention gives |g_dst(a*)|. Branch B: keeping abstention gives 0; each replacement c with g_src(c) ≥ −(e_src(S0) + e_src(c)) gives |g_dst(c)| + e_dst(S0) + e_dst(c). This is the construction used for AutoBot. A direction involving a seed that failed the integrity checks or the coordinate line is not certified.
  43 | 4. **Per-day bounds.** For each covered reading, beta_w is aggregated to the vehicle-day by the reading's registered weighting (window, then recording, then vehicle-day), giving beta_d.
  44 | 5. **Band status and reproduction first.** Each covered reading falls in exactly one class before any range is computed: (a) no band is registered for the quantity (point only; the three-system H); (b) a band is registered and its stored result is unusable for a reason recorded by the band function; (c) a band is registered and the stored band artefact is missing; (d) a band is registered and its stored result is usable. In class (d) the band is first recomputed from its day values y_d with the registered band function (studentized city-stratified day resampling, B ≡ 1, 10,000 resamples, seed 20261021): estimate theta, standard error se, q, both ends and the resampling-index digest must equal the stored band (relative 1e-12; digest bit-identical). Class (c), and a class (d) band that does not reproduce, stop the step; day values, city mapping and resampling index are not changed to make it reproduce.
  45 | 6. **Strict range.** With n_c days in city c, N = sum of n_c and w_c = n_c / N:
  46 |    - b = sum_c w_c · mean_{d in c} beta_d (it equals the reading's aggregate bound);
  47 |    - S = sqrt( sum_c w_c^2 · sum_{d in c} beta_d^2 / (n_c (n_c − 1)) ), a bound on the movement of se;
  48 |    - for each registered resample r: b*_r and S*_r are the same formulas on the drawn days, and t*_r and se*_r are as computed by the band function; the existence condition of item 7 is checked first, and only when it holds is Delta_r = (b*_r + b + |t*_r| · S*_r) / (se*_r − S*_r) computed;
  49 |    - at the band function's own order index (zero-based 9,874 of 10,000): q_hi = ord(|t*| + Delta) and q_lo = ord(|t*| − Delta, floored at 0);
  50 |    - range of the upper end: [theta − b + q_lo (se − S), theta + b + q_hi (se + S)]; range of the lower end: [theta − b − q_hi (se + S), theta + b − q_lo (se − S)]; range of the point: [theta − b, theta + b].
  51 | 7. **Existence (class (d)).** The band function declares a band unusable when the original standard error or the standard error of any single resample is not positive. Existence under the other packing is certified when se > S and se*_r > S*_r for every one of the 10,000 resamples; then every standard error stays positive under any admissible perturbation. Otherwise existence is not certified for that band, no Delta_r is computed, and the step stops for that reading with the number of resamples with se*_r ≤ S*_r.
  52 | 8. **Reading.** For each comparison that the registered reading makes (the point, and in class (d) each band end, against 0 and against Delta, under the registered equality convention, v1.0 lines 384 to 389), the comparison is unchanged when its registered predicate takes the same value at every point of the corresponding range. A class (d) reading is certified unchanged when existence is certified and every such comparison is unchanged. A class (a) or class (b) reading is certified unchanged on the point only when the point and its range are defined on the registered support and every applicable point comparison is unchanged; otherwise the point, b and the status "the bound does not establish invariance" are reported. In class (b) the band is reported as unavailable under the formal packing with its recorded reason in either case, and no statement is made about its ends. Delta is the registered Delta_WF computed from the formal ledgers and locked as registered (v1.0, line 312); it is not recomputed from the certificate ledgers, and the bound on its own movement (0.01 times the mean over the three seeds of the day-equal-weighted mean of e(S0)) is reported descriptively. A three-system mean involving a seed that failed the integrity checks or the coordinate line is not certified. Any reading that is not certified is reported with theta, se, q, b, S, q_lo, q_hi and the ranges, as available.
  53 | 9. **Scope sentence.** The bounds hold with each fitted policy's choices and with Delta_WF fixed.
  54 | 
  55 | ## 5A. Exact comparison under both packings (development)
  56 | 
  57 | 1. **Same access.** In the registered development label access in which the formal ledger of a seed is first scored (v1.0, line 327: after the usability gate F3 on the matched subset, "按登记打分"), the certificate ledger is also scored, by the same registered scoring code, on the same windows and support. The access-log entry names both ledgers.
  58 | 2. **Order and independence.** The formal scoring is completed first, and its outputs are written to disk with their digests recorded before the certificate ledger is scored. The access is the formal scoring's access. A failure of the certificate scoring does not change, delay or invalidate any formal output, does not use up or repeat the access, and is reported with its cause; no further label access is made for the certificate ledger without the owner's ruling. The integrity checks and the coordinate line (label-free) are settled before the access. Each seed's access writes and digests, separately for the formal and the certificate ledger with its own receipt or failure state, only what that access can produce: the per-action losses and gains with their identities, and for each loss an error radius given by a bound derived from the registered scoring code and its precision and recorded with the code. The error radii are written after the formal outputs and their digests, under their own receipt or failure state. A failure to compute or write them makes unavailable only the rigorous enclosures that rest on them: axis 1 of section 6 is "undetermined" for the readings concerned, and the windows concerned enter no enclosure-validated certified count (section 4); it does not change, delay or invalidate any formal output or the formal receipt, does not use up or repeat the access, and is reported with its cause. Products that need later inputs (fixed policy actions and thresholds, supports and memberships, day series, three-system means, transfer readings) are derived afterwards from those stored primitives, after the registered locks and selections and in their order, and are bound by digest to them and to the registered index bundle; this needs no further label access. A certificate-side failure never blocks the formal receipt.
  59 | 3. **What stays on the formal ledger.** The usability gate F3 is decided on the formal ledger; certificate-ledger values of its quantities are reported descriptively. Policy training labels, fitting, threshold and B* selection and the single registered policy run use the formal-ledger scores only, as the policy registration takes its labels from the predictor's ledger and scoring. Certificate-ledger outputs are subject to the same visibility deadlines as formal outputs: no certificate-ledger policy gain is computed or seen before Delta_WF is locked and before the registered policy selections are frozen. The fifteen noise-control reads of v1.0 line 280 are unchanged; the certificate scoring is not one of them and adds none.
  60 | 4. **Scope of the exact comparison.** The exact comparison covers every registered first-round reading that is computed from the scores of the main development ego ledger and from stored inputs the registration already permits: the oracle and headroom readings, the policy readings with their components, the theta family, the descriptive, additivity, rank and transfer readings, and the probability-weighted and minADE readings. It does not cover readings that rest on separate ledgers, which keep the formal packing and are not dual-scored here: the noise-control arms (their perturbed-input forecasts and their fifteen accesses, v1.0 lines 268 to 280) and the non-ego oracle (its own target, action universe and ledger, v1.0 lines 116 to 132). Extending dual scoring to either needs its own registered basis.
  61 | 5. **Fixed choices and the estimand.** Each covered reading is computed a second time from the certificate-ledger scores with every fitted policy's choices and thresholds, every support and membership (including conditional domains such as H > 0 windows), and Delta_WF taken from the formal-ledger computation. No policy is refit and no second policy run is made. The result is a paired sensitivity of the registered reading on the formal support, and is stated as such.
  62 | 6. **Report.** For each covered reading, in its native units: the formal value, the certificate value and their difference; both bands where a band is registered; and, for each registered comparison (against 0 and against Delta, under the registered equality convention), whether it takes the same value under both packings. States without a numerical difference are reported as such, not as agreement: undefined in one or both packings (for example a rank correlation with all gains tied, or a band that loses an endpoint), with the reason; no applicable predicate; missing or corrupt artefact. Any summary "largest observed difference" is taken over a named set of readings in millimetres only.
  63 | 7. **Integrity check against the a-priori bound.** For each reading of section 5 item 1, in the precision of the registered computation: the absolute point difference |theta_C − theta_F| against b; each available certificate-ledger band end x against its strict range [L, U], on both sides (L − x and x − U); and a certified existence against the usability of the certificate-ledger band (a discrete check). Any apparent excess, however small, or an unusable band where existence was certified, is an integrity hold: both outputs are kept and may be shown diagnostically; the certificate of sections 4 and 5 and every statement resting on it are withheld from publication; the hold is investigated before any reading of that seed is published. The investigation may use the rigorous enclosure of section 6 (axis 1); a hold whose sign it cannot settle stays withheld. The absence of an apparent excess is reported as "no discrepancy detected at the precision of the computation", not as a proof. This check detects identification, scoring or bound errors; it is not the basis of any published bound when the exact comparison is available.
  64 | 8. **Primacy.** The formal ledger remains the registered reading in every analysis and in every selection. A reading whose registered comparison differs between the two packings is reported under both packings as depending on packing; the formal packing is not changed after this comparison is seen.
  65 | 
  66 | ## 6. What may be written (after the integrity and coordinate checks)
  67 | 
  68 | The integrity checks of section 2.1, the coordinate line of section 1 item 3 and an integrity hold under section 5A item 7 take precedence: if any of them fails for a seed, nothing below is published for that seed until the cause is found. Axis 0 is the published statement wherever the exact comparison is available; axis 1 replaces it only where it is not.
  69 | 
  70 | **Axis 1, the a-priori bound, written only for a covered reading of section 5.1 whose exact comparison (axis 0) is unavailable.** Its numbers are rigorous enclosures: b, S and the ranges are computed in interval arithmetic with outward rounding from the label-free e (recomputed from the stored trajectories) and the stored registered values widened by their recorded error radii; positivity is proved for the original and every required resample before any division; the lower and upper order statistics are taken; a transfer reading encloses every feasible source branch. The printed b and ranges are the upper and outer ends of these enclosures. If any required radius or enclosure is unavailable, or a denominator enclosure contains zero, the reading is "undetermined" and no axis-1 sentence is written.
  71 | 
  72 | 
  73 | | Status | The paper may write | The paper may not write |
  74 | |---|---|---|
  75 | | Certified unchanged, class (d) | "The point estimate of this reading differs between the formal batched forward and the per-action single-sample forward by at most b, and its band ends lie within the reported ranges, with the fitted policies' choices and Delta fixed; its position and the position of each band end relative to [the registered thresholds for this quantity] are the same under both packings." | "Not affected by any batching" (two packings were compared); "no directional bias". |
  76 | | Certified unchanged on the point, classes (a) and (b) | "The point estimate of this reading differs between the two packings by at most b, with the fitted policies' choices and Delta fixed, and its position relative to [the registered thresholds] is the same under both"; in class (b) also the band's registered unavailability and reason. | Any statement about band ends. |
  77 | | The bound does not establish invariance | "The bound does not establish that this reading is unchanged by packing", with b and the ranges. | "This reading depends on packing" (an envelope crossing a threshold is not an observed change); the exact comparison of section 5A decides. |
  78 | | Existence not certified, band artefact missing, or reproduction failed | The status and its cause. | Any statement of invariance for that reading. |
  79 | 
  80 | **Axis 0, exact comparison (section 5A), each covered reading:** when every applicable registered comparison is defined and takes the same value under both packings: "On the formal support, with the fitted policies' choices, memberships and Delta fixed, this reading takes [values] under the formal batched forward and the per-action single-sample forward; its position relative to [the registered thresholds] is the same." When a comparison differs: "On the formal support, with the fitted policies' choices, memberships and Delta fixed, this reading depends on packing: [both values and positions]; the formal batched value is the registered reading." For a covered reading with no applicable registered comparison, the defined numerical pair and its difference are reported without a position sentence. Neither sentence says "not affected by any batching". Where the exact comparison is available, axis 0 is published and axis 1 is not.
  81 | 
  82 | **Axis 2, best actions.** Where both ledgers are scored: the number of scorable windows whose recorded best actions are identical in the two ledgers, with its denominators and the day-weighted share ("the best action is identical under both packings in X of N scorable windows"); the certified count is reported beside it as the a-priori statement. Where the certificate-ledger scores are unavailable: the enclosure-validated certified count with its denominators and the day-weighted share, stated as a lower bound ("the best action is certified identical under both packings in at least X of N scorable windows"). No threshold is set on this share. A sensitivity analysis on certified windows only, if reported, names its new support and does not replace the registered full-population reading.
  83 | 
  84 | ## 7. Held-out round
  85 | 
  86 | 1. The held-out ledger uses the same formal packing as the development ledger (section 1 item 1).
  87 | 2. Whether a held-out certificate ledger is built, whether it is scored at the single label join, and any bounds or outputs derived from it, are not registered by this amendment. They are decided at the 7b step together with the held-out registration, which governs the held-out permitted outputs, the ledger-capacity budget and the 7b conditions.
  88 | 
  89 | ## 8. Outside this amendment
  90 | 
  91 | Wayformer on WOMD is not registered by v1.0. The WOMD module carries the same packing clauses when it is registered, disclosing the results known at that time.
  92 | 
  93 | ## 9. Timing
  94 | 
  95 | Register this version before the first formal Wayformer ledger is built and before any comparison between the two packings is seen. Record the external publication time independently of either event.
===== D6 END =====

===== E01 BEGIN: claim C18 of D1 | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | SHA-256 487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481 | bound line 95 =====
  93 |       "primary": {
  94 |         "K": 0.9111376082223125,
  95 |         "L": 0.8929839434706445,
  96 |         "actions": 49398.666666666664,
  97 |         "agreement_hits": 46745.333333333336,
===== E01 END =====

===== E02 BEGIN: claim C19 of D1 | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | SHA-256 487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481 | bound line 1308 =====
1306 |       "min": 0.9082053354890866
1307 |     },
1308 |     "tier": "L>=0.80",
1309 |     "reading_text": "Confirmed: for most deletions that raise the error by more than 1 mm, the prediction shift has a positive component along the window's own realised error direction, i.e. to first order it moves the prediction further from the truth (g < 0); g < 0 always implies that the deletion raises the error."
1310 |   },
===== E02 END =====

===== E03 BEGIN: claim C20 of D1 | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | SHA-256 487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481 | bound line 106 =====
 104 |         "stay": {
 105 |           "K": 0.9596480176037665,
 106 |           "L": 0.951500116877917,
 107 |           "actions": 45679.666666666664,
 108 |           "agreement_hits": 44569.666666666664,
===== E03 END =====

===== E04 BEGIN: claim C21 of D1 | T5\cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json | SHA-256 487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481 | bound line 116 =====
 114 |         "switch": {
 115 |           "K": 0.3150790339633205,
 116 |           "L": 0.18813855962440762,
 117 |           "actions": 3719.0,
 118 |           "agreement_hits": 2175.6666666666665,
===== E04 END =====

===== E05 BEGIN: claim C22 of D1 | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | SHA-256 f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048 | bound line 66 =====
  64 | - (b) 三种次要误差下 N6 − C-med 的三系统点值：minADE@6 为 −2.071，概率加权 ADE 为 −1.280，Top-1 FDE 为 +3.127。S − N6 的对应点值为 +2.642、−0.894、+10.616 [C49]。三个系统在 minADE@6 下的 N6 − C-med 点值都为负。论文主结果因此只能写 Top-1 ADE，不推广到其他误差（这是范围建议，不是对补充量的判读）。[N01]
  65 | - 构造：minADE@6 与概率加权 ADE 下，各臂是把同一平移施加到所在动作的全部六个模态；这是补充计划第 3 节 (b) 的构造选择，不是登记定义 [C52]。逐系统两条带都可用。minADE@6 下 N6 − C-med 的逐系统带端点：第一个系统日级 [−3.827, −0.935]、聚类 [−4.028, −0.734] [C53]；第二个系统日级 [−3.990, −0.513]、聚类 [−3.649, −0.855] [C54]；第三个系统日级 [−2.775, −0.386]、聚类 [−3.096, −0.064] [C55]。按计划第 4 节只列端点，不写相对 0 的位置句。[N01]
  66 | - (c) 投影—符号的 L：三系统点值 0.916，逐系统 0.918、0.914、0.915 [C50]。dev 上 CL490 v0.10 主定义的 L 逐系统为 0.922、0.919、0.913，均值 0.918 [C56][C57][C58]。两者的定义同为“有害删除中投影为负的比例”，但 dev 与留出的窗口总体不同，只并列，不算差。[N01]
  67 | - 负责人 12-11 14:25 已同意（据统筹转达）：留出集不出 S2 读数，因为所需的登记修订没有做；留出集的 L = 0.916 只作描述性补充值；确认性站点只有 WOMD [C59]。[N01]
  68 | 
===== E05 END =====

===== E06 BEGIN: claim C34 of D1 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | SHA-256 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945 | bound line 28 =====
  26 |     fixed = xy[:, best[s0]]
  27 |     gain6 = ade[s0, best[s0]] - ade[rows, best]
  28 |     motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
  29 |     fields = {
  30 |         "top1": (C.gains(top_xy, s0, y), top_xy - top_xy[s0], top != top[s0], unit(top_xy[s0] - y)),
===== E06 END =====

===== E07 BEGIN: claim C35 of D1 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | SHA-256 5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945 | bound line 118 =====
 116 |                    top_agreement=self.best_hits / self.best_n if self.best_n else None,
 117 |                    switch_rate=self.switched / len(d) if len(d) else None,
 118 |                    pooled=pooled_spearman(d, g), magnitude_motion=pooled_spearman(np.abs(d), m),
 119 |                    sign_motion=pooled_spearman(np.sign(d), m))
 120 |         for key, values in self.corr.items():
===== E07 END =====

===== E08 BEGIN: claim C37 of D1 | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | SHA-256 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d | bound line 109 =====
 107 |         calculate((a.Y[0]+e[i])[None],'sign')
 108 |         calculate(a.Y[0]-np.stack([c.rot(e[i],1),c.rot(e[i],3)]),'rot')
 109 |         rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118,12,z,int(a.lex)])))
 110 |         pair=pools[i][rng.integers(0,len(pools[i]),20)] if len(pools[i]) else np.array([],int)
 111 |         draws.append(tuple(int(k) for k in pair))
===== E08 END =====

===== E09 BEGIN: claim C50 of D1 | T5\cl1334_first_read_fields\OWNER_FDE_AGGREGATES_20261222.txt | SHA-256 ad79aa3963d34e1e0a242fd8f17e958101214365ac275d3b1547bdcf956037ec | bound line 6 =====
   4 | 两样指：终点误差版的 W4、W2，和 AutoBot 对得上；按终点误差挑的最好替换、最好删除，各自的收益。只作描述性读数，主结论仍看 ADE。
   5 | 
   6 | 回答：“要”
===== E09 END =====

===== E10 BEGIN: claim C52 of D1 | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | SHA-256 16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee | bound line 9 =====
   7 | Sending condition: the owner forwarding this file to CL298 is his authorization to connect to 241 and to carry out everything in section 2, in one go. The formal WOMD access is not authorized here and keeps its own decision. [N01]
   8 | 
   9 | Inputs: the accepted dev35 archive [C02], the executable release material and its tools [C03][C04][C05], the signed amendment r5 [C06], the label-free inputs named in section 3 of that material. Writes: one task root on 241. Downstream: the reviewer session gates the A result once; then the formal-access decision. Spend: CPU and RAM on 241 for the three serial seed phases and the joint phase; no GPU. [N01]
  10 | 
  11 | ## 1 Why this release replaces the staged approvals
===== E10 END =====

===== E11 BEGIN: claim C72 of D1 | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | SHA-256 ec37a098b63bba966155e8faaff7a3acd3b69ac9d202f85445633ec15407e7d4 | bound line 208 =====
 208 | |换评价指标|Wayformer 原生至 S 的首选 FDE 从 792.063 降到 787.739，minADE6 从 114.138 升至 114.488。AutoBot WOMD 的终点 W4、W2 合并点为 37.069、6.818|三秒终点与三秒平均、首选与多模态最优不互相担保。终点合并无原带，不能沿用 ADE 参照。〔[C265] 47，[C423]，[C302] 64–75〕|
===== E11 END =====

===== E12 BEGIN: claim C73 of D1 | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | SHA-256 f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048 | bound line 64 =====
  62 | - 发现的缺陷：补充文件里三系统一行（average_points）的 56 个带端点，全部是三个系统带端点的算术平均 [C46]。计划要求三系统的带按逐日合成重抽，比值型另用合并之比 [C47]。所以这些端点不是带，不得引用；三系统只报点值。所需的逐日贡献没有保存，不重开标签就补不出来。按负责人 12-11 12:09 的规则，失败不重读，只报告。[N01]
  63 | - (a) 供体安慰剂比值 H̄′/H̄：换对象动作集三系统点值 0.771，原生 6 模态 0.840。逐系统带见 [C48]。按计划只写点值与端点，不判位置。[N01]
  64 | - (b) 三种次要误差下 N6 − C-med 的三系统点值：minADE@6 为 −2.071，概率加权 ADE 为 −1.280，Top-1 FDE 为 +3.127。S − N6 的对应点值为 +2.642、−0.894、+10.616 [C49]。三个系统在 minADE@6 下的 N6 − C-med 点值都为负。论文主结果因此只能写 Top-1 ADE，不推广到其他误差（这是范围建议，不是对补充量的判读）。[N01]
  65 | - 构造：minADE@6 与概率加权 ADE 下，各臂是把同一平移施加到所在动作的全部六个模态；这是补充计划第 3 节 (b) 的构造选择，不是登记定义 [C52]。逐系统两条带都可用。minADE@6 下 N6 − C-med 的逐系统带端点：第一个系统日级 [−3.827, −0.935]、聚类 [−4.028, −0.734] [C53]；第二个系统日级 [−3.990, −0.513]、聚类 [−3.649, −0.855] [C54]；第三个系统日级 [−2.775, −0.386]、聚类 [−3.096, −0.064] [C55]。按计划第 4 节只列端点，不写相对 0 的位置句。[N01]
  66 | - (c) 投影—符号的 L：三系统点值 0.916，逐系统 0.918、0.914、0.915 [C50]。dev 上 CL490 v0.10 主定义的 L 逐系统为 0.922、0.919、0.913，均值 0.918 [C56][C57][C58]。两者的定义同为“有害删除中投影为负的比例”，但 dev 与留出的窗口总体不同，只并列，不算差。[N01]
===== E12 END =====

===== E13 BEGIN: claim C75 of D1 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | SHA-256 8683b7c22e67d1bb2f37171988eb5087bdbecf63e2c483498476042d3dbed86f | bound line 93 =====
  93 | |C 对 F 的四个终点：两带、差、状态|`staged.py` 181 行 [C30]|统计文件；逐窗序列在 `C_product`|只在内存，已补|
===== E13 END =====

===== E14 BEGIN: claim C76 of D1 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\orig\staged.py | SHA-256 167e690a02cf0d6f8ae328435650be0b002180b56b07d80e92cd189c751e59a2 | bound line 53 =====
  51 |                            columns=['ADE','weighted64','min6','FDE','gain_ADE','gain_weighted64','gain_min6','gain_FDE'],
  52 |                            order_columns=['ADE','gain_ADE'],order_slots='1..m',
  53 |                            fixed_columns=['C_eval','N6','S','S0','C_train'])))
  54 |     def put(self,b):
  55 |         need(not self.sealed and self.out.write(b)==len(b))
===== E14 END =====

===== E15 BEGIN: claim C77 of D1 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_FIELDS_MTR_20261222_r2.md | SHA-256 8683b7c22e67d1bb2f37171988eb5087bdbecf63e2c483498476042d3dbed86f | bound line 96 =====
  96 | |其余描述臂、第 12a 项的 C 侧数值|没有代码|无|**补不回，见第三节**|
===== E15 END =====

===== Files bound by SHA-256 only (content not included) =====
C05 | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
C17 | T5\cl1334_first_read_fields\SUPP02_MTR_WOMD_PROJECTION_12B_20261222.md | adc438b67339471d1d741c1bfc451296f7b325e92bba66f38a25dbca99e181b4
C23 | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C45 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection33.py | 338d81198c1af8cb51d4a05799109606f3808c4da2b01ab393a0cbe1ae8735a1
C70 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint34.py | e8be40eaf2c0a668f063136ac56ebcf4d304a06be49543c114ab50b3ec487755
C71 | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
===== Files bound by line whose bound line is not included =====
C27 | T5\cl1329_keyan11\dense_t1_sum\join_supp\admin_join_10587.txt | line 21
===== END OF MATERIALS =====
