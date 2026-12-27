# Registration supplement (candidate for owner signature): MTR WOMD as projection–sign extension site S7

Tier 3 - if this text is wrong, the MTR WOMD sign reading cannot be written as a registered reading, and the single evaluation read per seed is not repeatable; recovered by an owner ruling.
Action: none
Kind: supplement

Written 2026-12-22 22:11 by the mainline session (Claude chat), at the coordinator's request, for the owner's signature before the MTR WOMD first read [N01].

This page registers one site. It releases nothing: implementation acceptance, the first-read release and label access keep their separate approvals [N01].

## 1 What is added, and what is unchanged

- Added: site S7 of the projection–sign analysis, in the manner in which contract R3 added S5 and S6 [C01][C02].
- Unchanged: every registered element of the projection–sign addendum v0.10, of the signed MTR plan and its Annex W, and of every other registration [C03][C04][C05].
- Why it is needed: Annex W imports the MTR projection definitions of §3.1 but names no WOMD site, and the sites listed in the frozen addendum are S1 to S4 [C06][C07][C23].

## 2 Site

S7: MTR, WOMD evaluation set, seeds 20261006, 20261007 and 20261008. It is an architecture-secondary extension site, not an original confirmatory site. Its site index is 7 [C02][N02]. MTR's nuPlan development and held-out rows, already registered in the plan §3.1, are not numbered by this page [C28].

## 3 Definitions

The quantities e, δ, D, g, B, L and K, the 1 mm bands and the bound g − B ≤ D ≤ g are those of addendum v0.10, unchanged [C03].

MTR substitutions. Items 1 to 4 are taken from the signed plan §3.1; items 5 and 6 follow the addendum and contract K5; items 7 to 9 are new text of this page [N02].

1. Primary reading. For S0 and for each deletion separately, take the trajectory with the lowest realised ADE among that input's actual retained six. An exact tie goes to the lowest raw query ID [C08].
2. This tie rule replaces the addendum's rule at S7 and at no other site [N02]. The addendum keeps the probability winner on an exact tie; at MTR the probability winner is taken over all 64 queries and can lie outside the retained six [C09][C10][C06].
3. Switch means a changed raw ID, not a changed returned position. Whether a selected ID left or entered the other input's retained set is recorded and reported beside the switch split [C08].
4. Top-1 companion. The probability winner over the full 64 queries, ties to the lowest raw ID, for the native and the edited input [C10][C24].
5. Population. The formal ledger; every deletion in every eligible window [C11][C29]. The certificate ledger is not used [N02].
6. Donor directions are the model's actual item 12a draws; no new draw is made. Bootstrap: 1000 draws, SeedSequence([20261122, 35, 7]), reinitialised for each seed [C02][N02].
7. Not computed at S7: the fixed6 and replace entries of the CL474 companion table [C12]. The signed plan defines the MTR projection quantities for S0 and for each deletion; it defines neither a replacement entry nor a fixed-mode entry [C08][C31][N02]. A fixed-mode entry would need the edited trajectory of a native raw query that may no longer be retained; the plan scores a no-longer-retained fixed query in B4, and B4 is confined to nuPlan [C10][C13]. The output states "not defined for MTR" [N02].
8. Reported in addition: the number of actions in which an exact tie decided the primary trajectory, so that the effect of item 2 can be seen [N02].
9. The tier reading of section 4 attaches to the primary reading. The Top-1 companion is a secondary statistic and is reported without a tier [C25][C32].

## 4 Readings and sentences

- Seed rule as S1: site values and readings need at least two seeds that pass the usability gate [C02]; a site with two passers carries the two-of-three label [C02]; one passer gives that seed's values and no reading [C02].
- Tiers unchanged: L ≥ 0.80, 0.50 ≤ L < 0.80, L < 0.50, with the registered seed qualifier and small-cell suppression [C14][C02][N05].
- Sentence form: the contract's extension-site template with the model name replaced, "On the WOMD evaluation set, the MTR architecture gave mean loss-side sign agreement that {reached 0.80 / reached 0.50 but fell below 0.80 / fell below 0.50} (L = {value})" [C30][N05].
- Sites are read separately and never pooled. S7 is printed whatever its outcome [C15].

| Outcome at S7 | Sentence the paper may write | Effect on the main line |
|---|---|---|
| Top tier | The template above with its first clause, printing L [N02] | None; S1 stays the confirmatory WOMD site [C07] |
| Middle tier | The template with its second clause, printed with the switch and membership split [N02] | None |
| Bottom tier | The template with its third clause, printed with the same split [N02] | The sign pattern is reported as not recurring at this architecture [N02] |
| Unavailable | "At the MTR extension site, the reading is unavailable (reason)" [N02] | None |

## 5 Discipline for the read

- Computed inside the single authorised evaluation read per seed, from the formal ledger and in-memory truth [C16][C26].
- A failure of this computation does not stop the host's registered endpoints. There is no re-read without a ruling [C16].
- Future coordinates and per-frame error vectors are not persisted [C13].
- Before the read, the code is run through the formal entry on synthetic data to the three-seed joint status "complete" [C17].

## 6 Known at registration

- S1 (AutoBot, WOMD) has been read: L = 0.893, in the top registered tier [C18][C19]. Within S1, L is 0.952 without a switch and 0.188 with one [C20][C21].
- The AutoBot development value and the descriptive held-out value are known to the writer; both are in the cited reading record [C22].
- S6 (DenseTNT): the joint reading was completed on 2026-12-22 and its result file is in the restricted account [C27]; the writer has not opened that file and has seen no S6 value [N03]. S5 (NDPNet) has not been read [N03].
- MTR WOMD: per the coordinator's dispatch the first read is not yet released; the writer has not verified server state [C17].
- The owner's own knowledge declaration is completed in the signing record, as for Signature B [C05].

## 7 Writer's forecast, written before any MTR WOMD value exists

Top tier 0.55, middle tier 0.37, bottom tier 0.08 [N04]. Reason: at S1 the switched actions are 7.7% of the harmful deletions [N06]. With the S1 group values held fixed, L leaves the top tier once that share passes about 20% [N07], and MTR's retained six change membership between inputs [N02].

## 8 Signature

The owner signs the SHA-256 of this file after the gate has filled the time [N01]. The signing record carries the knowledge declaration [N01]. Until then S7 is not a registered site [N01].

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
C27 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261222_r4.md | 0adf4998ff10ab00af08b932125f36d03ddc7fd825f4253e9df43c03b1c706e8
C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 71 | contains "Publish separately named MTR development and MTR held-out rows"
C29 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 70 | contains "Primary: rows with"
C30 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 91 | contains "On the WOMD evaluation set, the NDPNet architecture gave mean loss-side sign agreement that"
C31 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 65 | contains "For S0 and each deletion separately use R(a)"
C32 | line | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 98 | contains "## 3 Secondary statistics"
N01 | nocode | Role and purpose stated by the coordinator's reply that the owner pasted on 2026-12-22
N02 | nocode | New text of this supplement, following the cited K5 pattern; it describes no existing code
N03 | nocode | Statement by the writer about its own reading; the NDPNet status is from the same report cited as C27
N04 | nonvalue | 0.55,0.37,0.08 | Forecast probabilities written by the writer before any MTR WOMD value exists
N05 | nonvalue | 0.80,0.50 | Registered tier lines quoted from the addendum line cited as C14
N06 | nonvalue | 7.7% | Computed by the writer from the S1 file: 1899.33 of 24803.67 harmful deletions are switched
N07 | nonvalue | 20% | Computed by the writer: (0.9515 - 0.80) / (0.9515 - 0.1881) with the S1 group values
```
