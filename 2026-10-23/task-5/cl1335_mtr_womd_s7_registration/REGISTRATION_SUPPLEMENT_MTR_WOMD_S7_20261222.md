# Registration supplement (candidate for owner signature): MTR WOMD first read. Part A, projection–sign extension site S7. Part B, five endpoint-error aggregates. Part C, certificate-side readings not computed

Tier 3 - if this text is wrong, a reading of the MTR WOMD first read is written under a wrong definition or is lost, and the single evaluation read per seed is not repeatable; recovered by an owner ruling.
Action: none
Kind: supplement

Written 2026-12-23 11:20 by the mainline session (Claude chat), at the coordinator's request, for the owner's signature before the MTR WOMD first read [N01]. It replaces the unsigned text of 2026-12-22 22:46 of this file, which went to one external review and to the implementer's line-by-line comparison [C118][C85]. That text is kept beside this file [C108], and Part E lists every change [N13].

This page registers. It releases nothing: implementation acceptance, the first-read release and label access keep their separate approvals [N01].

## A. Projection–sign extension site S7

### A1 What is added, and what is unchanged

- Added: site S7 of the projection–sign analysis, in the manner in which contract R3 added S5 and S6 [C01][C02].
- Unchanged by Part A: every element registered for sites S1 to S6 in the projection–sign addendum v0.10 and in contract R3 [C03][C01]. Part A adds a site; what is specific to that site is set out in A3 [N02]. Where this page departs from the signed MTR plan and its Annex W, it says so at the place: B2 item 2 and Part C [C04][C05][N02].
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
6. Donors. The donor windows are the model's actual item 12a draws; no new draw is made [C36][C37]. Each of the two versions uses the donor window's own S0 error direction of that version [N02]. The analysis recomputes the digest of the donor sequence; the seed's record keeps both digests, item 12a's and the analysis's own, and the analysis fails for that seed if they differ [C38][C96]. A window whose donor pool is empty keeps all its actions in L, K and p and contributes nothing to the donor entry; such windows are counted and reported [C93][C109].
7. Bootstrap: 1000 draws, SeedSequence([20261122, 35, 7]), reinitialised for each seed [C46][N02].
8. Not computed at S7, and written as absent in the output: (a) the fixed6 entry and (b) the replace group of the CL474 companion table [C12]; (c) that table's two movement columns, magnitude_motion and sign_motion [C35]. The signed plan defines the MTR projection quantities for S0 and for each deletion; it defines neither a replacement entry nor a fixed-mode entry [C08][C31][N02]. Each movement column is a pooled Spearman rank correlation, of the absolute value of D or of the sign of D, with a movement quantity [C35][C90]. That quantity averages the displacement over six index-matched modes [C34], and at MTR each input returns its own six raw IDs [C33]. For (a) the omission is a choice of scope and not a technical limit: the 64 raw-query trajectories of each forward are stored [C33], so an entry on a fixed raw query could be defined [N02]. This page relies on the stay and switch split, with the membership counts of item 3, to separate deletions that keep their raw query from those that change it [N02].
9. The tier reading of section A4 attaches to the primary reading. The Top-1 companion is a secondary statistic and is reported without a tier [C25][C32].
10. Outputs are summaries structured as the S1 rows with the site name and site index replaced [C84]. For S5 and S6 the contract routes such rows through a reader specification amendment [C84]; for S7 this item is the registration of the rows, and the implementing instruction is supplement 02 of the first-read fields [C17][N02]. A cell supported by four or fewer scenes keeps its identification and suppression metadata and no value [C47]. No scene key and no action key is exported [C39].

### A4 Readings and sentences

- Seed rule as S1: site values and readings need at least two seeds that pass the usability gate [C48]; a site with two passers carries the two-of-three label [C48]; one passer gives that seed's values and no reading [C48].
- Tiers unchanged: L ≥ 0.80, 0.50 ≤ L < 0.80, L < 0.50, with the registered seed qualifier and the suppression and unavailable rules [C14][C49][N05]. Tier comparisons use exact rational arithmetic on integer counts, as the addendum states [C92].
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

- Computed inside the single authorised evaluation read per seed, from the formal ledger and in-memory truth [C16][C26]. It runs after item 12a, whose donor draws it uses; the contract places the S5 and S6 hook after item 12 [C94][C95].
- A failure of this computation does not stop the host's registered endpoints. There is no re-read without a ruling [C16].
- Future coordinates and per-frame error vectors are not persisted [C13].
- Before the read, the code is run through the formal entry on synthetic data to the three-seed joint status "complete" [C17].
- The writer read in full the implementer's final candidate programmes, for this site [C45] and for Part B [C70], and the implementer's line-by-line comparison of them with the unsigned text of 2026-12-22 [C85]. Acceptance of the programmes is the coordinator's and is not given by this page [N01].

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
3. E_FDE, H_FDE and Hdel_FDE are computed for every seed [N02]. For a seed that fails the usability gate they are archived in the private record under that disposition; they are not interpreted, not pooled and not printed among the readings [C62][C103][C105][N02]. W4_FDE and W2_FDE exist for passing seeds alone [C60].
4. Pooled value of a field: the equal-weight mean over the passing seeds when at least two pass, with the two-of-three label when two pass. With fewer than two passers there is no pooled value [N02]. The AutoBot amendment pools W4_FDE and W2_FDE alone [C89]; pooling E_FDE, H_FDE and Hdel_FDE is an addition of this page [N02]. A pooled value exists only on one ordered scene roster, as B3 states [C86].

### B3 Uncertainty

- Per seed and field: point, mm, count of supporting scenes, and the cross-scene standard error the amendment defines [C63].
- One addition at MTR, absent from the AutoBot amendment: each seed stores, for each field, the 2,000 replicate means given by the first 2,000 rows of the shared scene-draw matrix [C64][N02].
- The pooled 95% band is the 0.025 and 0.975 quantiles of the passing seeds' average of those replicate means [N02][N08]. The passing seeds share the draw rows and the ordered scene roster, so this average is the replicate mean of the within-scene seed average, the order Annex W prescribes [C65][N09].
- One ordered roster is required. Each passing seed records the digest of its ordered scene list; if the passing seeds and the joint step do not all hold the same ordered list, the field has no pooled point and no pooled band, and the reason is written [C86][C102]. Each seed's own values stay [N02].
- The AutoBot amendment computes no resampling for these fields [C66][C67]. Its per-seed rows carry point, mm, support and a standard error; its pooled rows carry point, mm and support alone, with no standard error [C87][C88]. MTR's pooled rows carry point, mm, support and the band, and likewise no standard error; the band has no AutoBot counterpart [N02].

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
- For a field whose non-zero scene values number 2,000 or fewer on known scenes, the replicate means determine those scene values [N10]. They are therefore kept where the per-action losses are kept, in the seed's private record [N02]. That record is treated as equivalent to the labels: per-action losses together with the stored predictions can rebuild a scene's future [C101][N14].
- A cell supported by four or fewer scenes has its point, standard error and replicate means suppressed [N02].
- A failure of this computation changes no other product and asks for no second read [C71].

### B6 Known at registration

- The AutoBot WOMD pooled points of W4_FDE and W2_FDE and the Wayformer WOMD Top-1 FDE of S0 and S are known to the writer [C72]. The AutoBot nuPlan held-out descriptive Top-1 FDE points are known to the writer [C73].
- The writer knows the ADE readings of W4 and W2 of AutoBot and Wayformer on WOMD [C119][C120]. It also knows DenseTNT's, which are internal to the owner's account and are not stated on this page [N17].
- No MTR value of these fields exists. The writer has seen no DenseTNT and no NDPNet value of these fields [N03].

### B7 Writer's forecast

Pooled W4_FDE band wholly above zero: 0.70 [N11]. Pooled W2_FDE point positive: 0.50 [N12]. Both probabilities are those written on 2026-12-22 [N13]. Reason, restated on 2026-12-23: the AutoBot WOMD pooled W4_FDE point is positive [C72]; on the nuPlan held-out set the descriptive Top-1 FDE point of N6 minus C-med is positive, and that comparison is not W4 [C73][C91]; on ADE the W2 point is positive at Wayformer WOMD, and the W2 band includes zero at AutoBot WOMD [C120]. The probability for W2_FDE also reflects DenseTNT's internal ADE reading, which this page does not state [N17].

## C. Certificate-side readings that the first-read programme does not compute

### C1 Fact

- Annex W imports the computation on both ledgers for the policy, component and descriptive readings of the main ego ledger [C61][C74].
- On the certificate ledger the first-read programme computes the four endpoints W1 to W4 with bands, differences and statuses [C75]. Its certificate journal keeps policy losses for five fixed columns [C76].
- It computes no certificate-side value for the arms C(F0), CG(F0), N1 to N5, S_donor, M1 and M2, and none for item 12a [C77]. These arms and item 12a are registered items of Annex W [C78][C79].
- After the read these values cannot be obtained without the scenes' futures [C77]. The futures could be rebuilt from the per-action losses in the private journals [C101][N14]; that would be a second use of the labels, needs the owner's separate approval, and is not proposed by this page [N02].
- N6-1se, the remaining arm of that Annex W item [C78], is not in this list. It applies N6's correction and N6's gate score with its own threshold [C97]. On the certificate side its loss in a scene is therefore the stored N6 loss where it acted and the stored C-eval loss where it abstained [C76][N16]. The certificate-side N6-1se value and the contrast of N6-1se against N6 [C111] are formed after the read from those stored columns and the stored act flags, with no label access [C110][C99].
- A scene where N6-1se acted and N6 abstained has no stored certificate loss. The number of such scenes is reported per seed, and a seed with any has no certificate-side N6-1se value [N02]. On the implementer's three synthetic seeds the number was zero [C98].
- For a seed that fails the usability gate the certificate ledger is not read, so it has no certificate-side value of any kind [C100].

### C2 Disposition proposed for the owner's signature

1. They are not computed. No certificate-side computation of these arms or of item 12a is added to the first-read programme [N02].
2. The formal-ledger values of these arms and of item 12a are the registered readings; the formal ledger's primacy is the imported rule [C80].
3. The paper states that the certificate-side comparison is unavailable for these arms and for item 12a. It makes no statement that the two packings agree for them [N02].

### C3 Label-free bounds reported in their place

- After the read, and with no label access, bounds on the difference between the two ledgers are computed from the two stored prediction ledgers [C112][N02]. Formal fits, corrections, acts and choices are held fixed [C81].
- Notation. For a scene and one of its inputs, the displacement is 1,000 times the mean over the 30 scored frames of the distance between the trajectories the two ledgers score for that input, in mm [N02]. It is taken on the scored trajectories, so it stays defined where the two ledgers pick different raw IDs [N02]. The loss of a fixed trajectory against a fixed target changes by at most the displacement of that trajectory; this is the triangle inequality on which the imported bounds rest [C82][N09].
- Arms that correct the native output: C(F0), CG(F0), N1 to N5, M1 and M2. The arm's loss in a scene changes by at most the S0 displacement of that scene. Its increment against C-eval, and any contrast of two such arms, changes by at most twice that displacement [N09].
- S_donor. Its loss changes by at most the sum of three displacements: the scene's S0, the donor scene's S0 and the donor scene's chosen replacement. Its increment against C-eval changes by at most that sum plus the scene's S0 displacement once more [N09].
- Item 12a, the true-future denominators of both action sets. They need no bound: after the read they can be formed on the certificate side from the stored per-action losses [C113][N02]. They are not part of the exception of C2 [N02].
- Item 12a, sign and rotation numerators. These placebo targets are built from each ledger's own S0 output and error [C114][C115], so a target moves by at most twice the S0 displacement [N09]. On the replacement action set the scene value changes by at most three times the S0 displacement plus the largest displacement over the scene's legal replacements [N09]. On the native-mode action set it changes by at most three times the S0 displacement plus the Hausdorff distance, under the same displacement, between the two ledgers' retained six S0 trajectories [N09]. The Hausdorff distance needs no matching of raw IDs, so this bound also holds where the two ledgers retain different six [N02].
- Item 12a, donor numerators. No bound is reported. The donor target rescales the donors' errors by a ratio of the ledger's own losses, and the donor pool is formed from those losses [C116][C117]. The certificate-side donor ratio is stated as unavailable, without a bound [N02].
- Reporting. Each bound is the equal-weight scene mean of the scene bounds, in mm, per seed, and is named a bound [N09]. Beside it are reported the number of scenes whose S0 Top-1 raw ID differs between the two ledgers and the number whose retained six differ [N02]. A bound is not a certificate-side comparison, and it lies outside the a-priori-bound scope of Amendment 03 [C83].
- The writer checked these inequalities on synthetic data, with different raw IDs and different retained sets on the two sides; none was violated [N15]. That is a check of the algebra and no evidence about MTR [N02].

## E. Changes from the unsigned text of 2026-12-22

Sources: the external review's answer [C118], the coordinator's messages of 2026-12-23 [N01] and the implementer's merged delivery [C85]. The writer read each cited original and the two final programmes before changing a sentence [N13].

| Where | Change | Origin |
|---|---|---|
| A1 | The scope of "unchanged" is confined to Part A, and the page's departures are named [N13] | Review part 1 item 4 |
| A3 item 6 | Both donor digests are recorded; the empty-pool rule is written out [N13] | Review part 2 item 4, part 2 item 5 |
| A3 item 8 | The two movement columns are rank correlations with a movement quantity, not that quantity [N13] | Review part 1 item 3; writer's error |
| A3 item 10 | States where the S7 output rows are registered [N13] | Review part 2 item 4 |
| A4 | Exact tier arithmetic is written out [N13] | Review part 2 item 5 |
| A5 | Position after item 12a; the two programmes rebound to their final files [N13] | Review part 2 item 4; coordinator |
| B2, B3 | A failed seed's values are archived, not printed; no pooled point without one roster; AutoBot's pooled rows carry no standard error; pooling all five fields is named as an addition [N13] | Review part 1 item 2, part 1 item 4, part 2 item 2; coordinator; writer's error |
| B5 | The reason for the private retention is stated [N13] | Coordinator |
| B7 | The second known cell is N6 minus C-med on the held-out set, not W4; the probabilities are unchanged [N13] | Review part 1 item 1; writer's error |
| B6, B7 | The writer's knowledge of the ADE readings is declared; the earlier reason held a sentence that implied the sign of an internal DenseTNT reading, and it is removed [N13] | Writer's error |
| C1 | N6-1se is given its disposition; "cannot be obtained" is made exact; the failed seed is stated [N13] | Review part 2 item 1; coordinator; writer's error |
| C3 | The bounds are restated reading by reading; the native-mode set and differing retained sets are covered; the donor numerators get no bound; the S_donor bound gains the donor scene's S0 term, which the earlier text lacked [N13] | Review part 2 item 3; coordinator; writer's error |

Not changed: the definitions of Parts A and B, the tiers, the five fields, the dispositions of C2 and every forecast probability [N13]. The writer found no change above that the two bound programmes do not already satisfy; C3 is computed after the read and is in neither programme [N13].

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
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection39.py | 416ae808a62178f693d682386606edd166675a6e62a33d3426b39c406adc5bad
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
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint40.py | 9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73
C71 | sha | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
C72 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 208 | contains "AutoBot WOMD 的终点 W4、W2 合并点为"
C73 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "Top-1 FDE 为 +3.127"
C74 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 60 | contains "The exact comparison covers every registered first-round reading"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 184 | contains "C 对 F 的四个终点"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 105 | contains "fixed_columns=['C_eval','N6','S','S0','C_train']"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 186 | contains "C 侧的其余描述臂和第 12a 项"
C78 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 288 | contains "Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se"
C79 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 285 | contains "Carry donor/sign/rotation placebo constructions"
C80 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 64 | contains "The formal ledger remains the registered reading in every analysis and in every selection"
C81 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 267 | contains "formal choices/support fixed for certificate sensitivities and no certificate refit"
C82 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 41 | contains "the bounds follow from the triangle inequality"
C83 | line | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 28 | contains "No other reading has an a-priori bound under sections 4 and 5"
C84 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "structured as S1's rows 273–286 with the site name and site_index replaced"
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | c29eb015691ecc895b04f9071c621608d54b126037b8eb63ad0b5b35b1807fca
C86 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 35 | contains "A mismatch blocks the aggregate"
C87 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 45 | contains "The pooled rows contain no standard-error field or numerical bound field"
C88 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 51 | contains "The pooled W objects contain point, mm and support alone"
C89 | line | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 51 | contains "with the two pooled rows in the joint products table"
C90 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection_sign\frozen\cl474_core.py | 119 | contains "sign_motion=pooled_spearman(np.sign(d), m)"
C91 | line | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | 64 | contains "三种次要误差下 N6 − C-med 的三系统点值"
C92 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 72 | contains "Tier comparisons use exact rational arithmetic on integer counts"
C93 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 168 | contains "A window with an empty pool keeps all its actions in L, K and p"
C94 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 74 | contains "in the hook after item 12"
C95 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection39.py | 17 | contains "seed() after item 12a"
C96 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\projection39.py | 184 | contains "seq = dict(item12_sha256=item12, hook_sha256=None"
C97 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 399 | contains "x['c']), x['sc'], ch1['tau']"
C98 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 23 | contains "三颗都是 0 个"
C99 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 187 | contains "读后可算，已用自造数据试过，逐位相同"
C100 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 34 | contains "C 不读，所以也没有 C 侧"
C101 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 32 | contains "F、C 日志等同标签，只留私有区"
C102 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint40.py | 131 | contains "no pooled point and no pooled band"
C103 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\endpoint40.py | 116 | contains "failed: archived, not interpreted"
C105 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 59 | contains "Archive failed seeds"
C108 | sha | T5\cl1335_mtr_womd_s7_registration\superseded_unsigned\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222_275fcb66_unsigned.md | 275fcb6611548dd9ed81251b08afa6060ddb9e9c09d5f5fb9e5d81ccc4d802ed
C109 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 169 | contains "Empty-pool windows are counted and reported"
C110 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 7 | contains "per arm and window whether the arm acted"
C111 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 347 | contains "N6−M2 and N6-1se−N6 remain descriptive numerical contrasts"
C112 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\DELIVERY_FIRST_READ_SUPP02_REPLY03_SUPP04_SUPP05_SUPP06_MTR_20261223.md | 190 | contains "两份预测账本加已存值"
C113 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields\staged_r10.py | 103 | contains "columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6']"
C114 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 107 | contains "calculate((a.Y[0]+e[i])[None],'sign')"
C115 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 108 | contains "c.rot(e[i],1),c.rot(e[i],3)"
C116 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 112 | contains "c.scaled_donor_fields(e[pair],j0[i])"
C117 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\native.py | 95 | contains "pools=c.donor_pools("
C118 | sha | T5\cl1337_external_review_mtr_reg\exec\ANSWER.md | 2208f5fa2e6bbcf4a5a414fe40bebca8146381d9f7a6345bb57cf119673cb534
N01 | nocode | Role and purpose stated by the coordinator's messages that the owner pasted on 2026-12-22 and 2026-12-23
N02 | nocode | New text of this supplement; it describes no existing code
N03 | nocode | Statement by the writer about its own reading, still true on 2026-12-23; the NDPNet status is from the coordinator's message the owner pasted on 2026-12-23 11:01, by which its first read is still in preparation
N04 | nonvalue | 0.55,0.37,0.08 | Forecast probabilities written by the writer before any MTR WOMD value exists
N05 | nonvalue | 0.80,0.50 | Registered tier lines quoted from the addendum line cited as C14
N06 | nonvalue | 7.7% | Computed by the writer from the S1 file: 1899.33 of 24803.67 harmful deletions are switched
N07 | nonvalue | 20% | Computed by the writer: (0.9515 - 0.80) / (0.9515 - 0.1881) with the S1 group values
N08 | nonvalue | 95%,0.025,0.975 | Quantile levels of a 95 per cent band; a definition, not a result
N09 | nocode | Derived by the writer: linearity of the scene mean, the triangle inequality for the mean of norms, and the fact that a sign change or a rotation keeps every norm
N10 | nocode | Derived by the writer: 2,000 linear equations with known integer weights fix at most 2,000 unknown scene values
N11 | nonvalue | 0.70 | Forecast probability written by the writer before any MTR value of these fields exists
N12 | nonvalue | 0.50 | Forecast probability written by the writer before any MTR value of these fields exists
C119 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 43 | contains "15.406 [13.006, 17.788]"
C120 | line | T5\cl_mainline_five_models_20261222\MAINLINE_BOARD_FIVE_20261222.md | 45 | contains "1.209 [−0.574, 3.071]"
N17 | nocode | Statement by the writer about its own knowledge: it holds the DenseTNT ADE readings inside the owner's account, for the internal board alone; no DenseTNT value is stated on this page
N13 | nocode | Statement by the writer about this revision and about what it read for it
N14 | nocode | Shown on synthetic data only: the implementer's report, and the writer's own trial of 2026-12-23 (Claude Science run_pm9w504jpg7ztn1ytny0tt5zmr), in which most windows with 100 or more actions were recovered within 1 mm; no real ledger was touched
N16 | nocode | Derived by the writer from the cited code line: with N6's correction and N6's score, the arm's output is N6's output where it acts and the C-eval output where it abstains
N15 | nocode | Claude Science run_0yp2k3pt22wf14xd6x402pch78 on the owner's computer, 2026-12-23: 6,000 synthetic scenes, ten readings, no violation above 1e-9 mm; the run is not in T5
```
