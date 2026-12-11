## Q-A

**Choice.** Option 3, split. An exactly zero fallback variance gives a flagged singleton cluster band for θ1–θ4. It makes the cluster band unavailable for each of the three new contrasts.

**Rule text**

Use effective days and the three finite, individually corrected variance components. If the smaller of the effective ID and date counts is below 2, the cluster band is unavailable. A count of exactly 2 qualifies. Use the registered total V when V > 0. When V ≤ 0, count the occurrence and take the largest corrected component. A positive fallback gives the usual band about the unstratified day-equal point, with the registered t multiplier. At exactly zero, print [point, point] for θ1–θ4 and flag the frozen fallback. For a new contrast, record the cluster band as unavailable with reason “largest corrected component is zero.” A negative fallback, an undefined component or an uncomputable endpoint makes the cluster band unavailable with its reason. If the point itself is uncomputable, record its reason as well.

Report a degenerate day-resampling result as unavailable. For the everywhere-abstaining example, the point is 0 mm and every day has the same value. With undefined studentization at zero standard error, print the following. The fallback occurrence also enters the tally.

| Quantity | Printed point and band status | Printed conclusion |
|---|---|---|
| θ1–θ4, for each affected θ | Point 0 mm. Day-resampling band unavailable (day-resampling standard error is zero). Cluster band [0, 0] mm (zero-width frozen fallback). | “Only the cluster band could be computed (day-resampling standard error is zero); no two-band reading is made.” |
| Affected new contrast, under its “nominal, unvalidated for these contrasts” heading | Point 0 mm. Day-resampling band unavailable (day-resampling standard error is zero). Cluster band unavailable (largest corrected component is zero). | End the entry after the point and both reasons. |

Neither row gets a four-case reading against 0 or against Δ = 3.1852250056378315 mm. For the θ row, 0 is inside the reported singleton and Δ is above its upper endpoint. Those are positions relative to one band. All-zero components alone do not determine the point. If the common contrast is c, print c and, where applicable, [c, c].

If the largest component is positive and the day band is degenerate, report the computable cluster endpoints for either family, using V or its fallback as specified above. Print the same cluster-only sentence with the actual day-band reason. If a separate failure also prevents the cluster calculation, print the point and both reasons only. Whenever only the day band is available, print its endpoints and “Only the day-resampling band could be computed ({reason}); no two-band reading is made.” Substitute the cluster failure reason. When both bands are available, use the registered four-case wording for each applicable reference. Equality at either endpoint is inside. Equality fails a strict point comparison.

**Reasons.** The frozen instruction supplies a numerical operation even when its result is zero. Taking its square root then gives a half-width of zero. The 19 November ruling expressly preserves the four-parameter family. The later unavailability rule can govern all three new contrasts within the new registration. This split requires a disclosed precedence clarification and **no deviation** from the frozen θ formula or its four-case wording. The one-band sentence fills a reporting gap where the four cases cannot be evaluated.

**What would change your answer.** An authoritative frozen θ-specific zero-variance exception would change the θ ruling. The frozen studentizer's actual return can change the printed day-band status independently. If it expressly defines a valid available [0, 0] band in the abstention case, retain it for the frozen analysis. For a θ, 0 would then be inside both bands and Δ above both, triggering the corresponding frozen wording. For a new contrast with that available day band, use the day-only sentence with “largest corrected component is zero.” A pair of identical input values or endpoints alone does not establish successful studentization.

## Q-B

**Choice.** Seal the per-record arrays before M1. Compute, validate and seal both derived tables by separate dispatch after M1 and in time to bind their digests at M3.

**Rule text**

Before the scientific freeze, retain the sealed training arrays and their recorded SHA-256. Limit further reporting to record counts, speed distributions and hashes. At M1, freeze and timestamp the table definitions and the forecast. After that timestamp, verify the array digest and apply those definitions in a training-only job. Bind the validated item-12b and per-seed C-train table digests at the final prospective code freeze. Evaluation truth remains sealed until reader release.

For C-train, include v0 = 0.5 m/s on the eligible side. A stratum of exactly five passes the count check. Fewer than five records or a non-finite required value triggers “stop and report.” If the array digest cannot be verified or a required table cannot be produced under the frozen rules, record the reason and hold M3. Preserve the failed attempt and prospectively version and timestamp any necessary scientific amendment before proceeding. A failed fit supplies no correction value.

Record the pre-freeze disclosure that all three seeds had lower mean Top-1 training ADE than constant-velocity extrapolation. The disclosed comparison was strict and the two means stayed sealed. Identify its date, audience and authorization in the forward-pass spec, and the discrepancy with the 18 November reporting list. Account for the second yes/no flag in the same disclosure record. Retain P3's dated wording and probability of 0.70 and identify the information its author had seen.

**Reasons.** The dispatched forward task explicitly reserved the fit for a later job using the frozen addendum. Its hashed arrays fix the inputs to both tables. Rewording step 1 preserves the **order** of the five steps, but changes what a literal reading of step 1 requires in hand. Adopt that clarification expressly before signing M1 and align section 8 items 3 and 9. State that the arrays exist at step 1 and the derived digests bind at step 4. Step 3 keeps its existing timing relative to M1.

A pre-freeze fit would establish feasibility earlier. Even if successful values stayed sealed, a stop for sparsity would reveal that a support condition failed, and a non-finite stop would reveal a numerical defect. A reason naming the affected stratum could localize it. A missing digest or delayed freeze could signal failure by itself. That information could influence tier definitions, fallback rules or P3 while they were still editable. A post-freeze fit risks a later stop and a delayed M3, possibly requiring a disclosed amendment after training-side access. It makes the original definitions and forecast auditable in that event.

The disclosed flag gives aggregate training-performance information. It gives neither the sign of the high-speed signed error nor the training-to-evaluation comparison in P3. Keep it in the information record without rescoring, withdrawing or updating P3 on its account. Check the other flag's content and exposure before describing P3's degree of blinding.

**What would change your answer.** A binding requirement for the *derived-table digests themselves* in the scientific timestamp would move the training-only job before M1 and require an explicit revision of the forward-task dispatch. Evidence that a forecast author saw a P3-specific result before dating or revising P3 would change its prospective status and should be disclosed with that version.

## Q-C

**Choice.** Adopt the following deadlines in section 9's “required by” column.

**Rule text**

“By” means the completed artifact and its required validation can be verified when the milestone is signed. Inclusion in that signing qualifies. An artifact supplied afterward is late. If required evidence is missing or cannot be validated, hold the named milestone and record the reason. M2 precedes generation of positive-amplitude predictions, and M4 precedes every evaluation-truth read. The scientific freeze may proceed independently of Gate K, seed-three production and positive seals.

| Row | Required by | What would be compromised by a slip |
|---|---|---|
| (a) Reviewed and pushed execution-spec amendments, including final window ordering | **M1** | Signing with conflicting row counts, missing-input predicates, time budgets or window order would leave executors with competing instructions, including which 2,000 rows form the frozen prefix of the 20,000. |
| (b) Seed three's formal evaluation ledger and complete 36-column feature table | **M2** | Pinning the producer without a verifiable seed-three scenario order and feature baseline would leave the provenance of its positive runs ambiguous. |
| (c) Item 12 placebo-truth and bias-profile code | **M3** | Adding a descriptive calculation later would put part of the evaluation analysis outside the prospectively frozen code. |
| (d) Single entry point for one read per seed, wired to every item and exercised end to end on stand-in truth | **M3** | A later dry run could not supply the gate spec's required evidence that the exact frozen reader completes all items in one pass. |
| (e) Step 1a cross-seed retest interface, reader wiring and constructed-case validation | **M3** | Deferring the lookup or its validation would leave cross-seed selection behavior unverified when the reader is frozen. |
| (f) Dated, frozen WOMD_PREDICTIONS document | **M1** | A later current-version forecast could incorporate training-side information released after M1, weakening its standing as a forecast made at the scientific freeze. |
| (g) Validated and hashed item-12b and C-train tables | **M3** | Under Q-B, later delivery would leave the formal pre-read code freeze without the training-table digests it must bind. |

**Reasons.** Row (a) freezes reviewed instructions, including the wrapper-port specification and ordering rule. Their implementation can follow. Row (b) concerns label-free production evidence. Completion of the forward pass alone establishes neither the 15 dependent feature columns nor alignment of the finished table with the ledger. Row (f) remains a separate dated document, with its information cutoff recorded alongside the addendum's P1–P5. M4 retains the release check on all gate receipts and the signed root manifest for all 30 sealed positive-prediction sets.

**What would change your answer.** If producer qualification demonstrably uses an independently pinned order and baseline and both artifacts in (b) serve only the reader, M3 would suffice for (b). A deliberately later forecast with a separately declared information cutoff could be bound at M3 under that description. An explicit M1 derived-digest requirement would move (g) with Q-B.

## Missing facts

- The frozen day studentizer's documented return, status and diagnostic at exactly zero standard error. These determine whether the conditional one-band displays above are the actual ones.
- Whether any binding instrument beyond the quoted wording expressly requires derived-table digests at M1. The packet establishes the digest requirement at the formal pre-read freeze.
- The second flag's definition and values, who saw either flag and when, and the version of P3 in place at each disclosure. These are needed for a complete exposure record.
- Per-stratum support after applying the frozen cut points and finiteness of the required training values. The reported totals cannot establish that C-train will pass.
- Which seed-three ledger or feature fields the qualified producer actually consumes or binds, and whether the complete feature table has been validated. The stated completion date covers the forward pass.
- The intended information cutoff and actual prior access of the WOMD_PREDICTIONS authors. M1 is the recommended cutoff for that document.
