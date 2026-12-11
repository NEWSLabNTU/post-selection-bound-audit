# Resolution check of WOMD Addendum 04, draft v0.13

Four edits are required before freeze. One prevents an invalid retest sentence. Two correct when evidence must exist on the execution track. One removes a circular scientific-freeze requirement. Q12 was adopted at 12:19. Q10 and Q11 remain proposals. The count excludes those open choices and the six edits already scheduled in the CL402 gate record, lines 35–46.

## Disposition of findings 1–11

Line numbers in the tables refer to the v0.13 draft unless another file is named. CL268, CL306 and CL308 refer to their cited specifications, respectively `SPEC_CL268_v1_1.md`, `SPEC_CL306_v0_2.md` and `SPEC_CL308_v0_2.md`.

| Prior finding | Status | Evidence and remaining work |
|---|---|---|
| 1. Training tables | Resolved differently | 34, 518, 528, 554–555 identify both producers and receipts. Sealing arrays before science freeze and deriving tables afterward is feasible under Q10. The deadline for the table digests is too late under the existing execution contract. See MUST 3 and the Q10 alternative below. |
| 2. §9 deadlines | Partly resolved | 527–536, 542–567 name four milestones and preserve the independent execution track. Several deadlines conflict with first use, and step 2 requires its own timestamp in advance. See MUST 2–4. |
| 3. Wrapper and reader contracts | Resolved | 173, 526, 552–553, 557 require reviewed, pushed amendments to both older specifications, the 2,000-row prefix for frozen items, 20,000 rows for addendum quantities, P5/P6/P9 and both scorer checks. The 24/48/24-hour ruling replaces 18/36/18. Delivery of the amendments and binding the effective hashes remain prerequisites. |
| 4. H̄′/H̄ | Resolved | 169, 192, 241, 367 allow only the point, including after an integrity stop. Only the 0.1 m S/S′ bands enter branches 2–5. |
| 5. Integrity and item 9 | Resolved | 181–193 require one explicit winner or abstention per expected source scene, check identities and condition every retained output on its inputs. An implicated original input requires a lead ruling before interpretation. |
| 6. Declared absence | Partly resolved | 180, 194 correctly preserve unrelated quantities and permit available joins after three input-status reports. Line 180 still offers branch 2 when a required step-1 R is missing. See MUST 1. |
| 7. U32 | Resolved | 172, 367–368 reuse the matching frozen item-5 row and its existing interval on the same L ≥ 32 windows. |
| 8. Precision | Resolved | 474–477 require unrounded values, registered units and explicit tolerances. Zero denominators are undefined. The new summary table needs the qualifications below. |
| 9. Independence | Resolved | 169, 371 explicitly apply the scenario-independence assumption to every WOMD scenario-resampling band. The two diagnostic sentences retain their wording. |
| 10. Missing-output precedence | Partly resolved | 357 preserves a finite primary reading and names the pending C1 forecast label. Its “otherwise” leaves ambiguity when exactly two seeds pass. At zero passers, 352 and 354 still give different labels for noise readings. |
| 11. Status and scope labels | Partly resolved | 21–23, 233, 274, 311–312, 318, 544, 550, 564–565 correct push 52, the dated review and CL307 history, the search rationale, the item-12 heading and the α grid. The new dates match the file modification times. Line 25 and the new CL308 status cell at 557 still need correction. |

## Disposition of notes 12–17

| Note | Result |
|---|---|
| 12. Direct WOMD authority | Edit made. Lines 263 and 367 cite the WOMD rulings. Line 263 limits the replacement readings to their authorized scope. |
| 13. Search partition | Confirmed at 198–233 and 354–355. Of 4,096 symbolic six-band patterns, 3,367 contain a missing band, 1 gives both high, 26 only N1 high, 26 only N1b high, 1 low and 675 other complete patterns. The three-seed eligibility and item-9 integrity conditions apply first. |
| 14. Retest partition | Confirmed after the prerequisites pass. The conflict at 180 prevents a unique outcome before that point. The full partition is below. |
| 15. Description and forecast flags | Partly made. Lines 357, 425–433 and 449 preserve the separate tests. The edits at 430 (“for the corresponding contrast”) and 436 (identify the required 95% primary band) are outstanding and already scheduled. |
| 16. Five-step authority | Edit made at 527–536. The draft distinguishes P3.3, the drafting dispatch and CL308, names the signed all-seed root and references §9. The 11:36 ruling, lines 24–27, retains the order. |
| 17. Freeze docket | Edit made. `PENDING_CONFIRMATIONS_v0_13.md:12–82,84–103,105–131` separates choices, sign-offs and evidence, including the five older choices, P2 status, execution amendments, interface, predictions and receipts. Its deadlines should follow the corrections below. |

## New findings and smallest edits

1. **MUST 1 — A missing required R can release a retest sentence.** In §§1–3, suppose a declared unavailable 0.01 m target ledger removes that seed’s R(0.01 m), and another seed has a finite 0.1 m S upper endpoint below zero. Line 180 permits branch 2. Lines 240 and 242 require a stop and investigation before branch 2. Without a witness, 180 also omits the required investigation. Replace the sentence that groups missing R and missing bands with “Stop and investigate if step 1 fails or any required R point is missing. Once step 1 passes and step 1a has no integrity failure, a defined negative 0.1 m witness takes precedence over another missing 0.1 m band. Without a witness, a missing required band gives numbers only.” This implements `QUESTIONS_FOR_LEAD_2026-11-20_1204.md:36` as adopted by `RULINGS_2026-11-20_1219_thirteen_items.md:19`.

2. **MUST 2 — §9 puts receipts on both sides of the wrong event.** At 556–557, the third formal reference ledger and all 30 positive sets can wait until reader release, while “each gate” is due at producer pin. Seal receipts cannot exist at that pin. The third reference is needed for that seed’s R/V, and 534–535 require the signed root before final code freeze. Replace the two deadline cells with the wave-specific order in the §9 table below. Name the early array test separately from integrated scorer equivalence. Sources are CL308:9–11,41,49–52,106 and draft:526,530–536.

3. **MUST 3 — §9 defers final-freeze inputs and part of the scientific specification.** Lines 551 and 555 allow the third seed’s features and training-table digests to arrive at reader release. CL308:11 requires both in the preceding final code freeze. Line 560 also allows the step-1a interface to be specified at final code freeze, although 173 and 552–553 require a reviewed, pushed wrapper specification covering its fields and outputs by scientific freeze. Change 551 and 555 to final code freeze. Split 560 into the interface contract by scientific freeze, implementation and stand-in evidence by final code freeze, and real values during the authorized read. CL306:19–21 and CL308:17,108–110 establish when final membership and the real matrix can exist.

4. **MUST 4 — Step 2 requires its own timestamp in advance.** Line 529 says every scientific-freeze row must already be complete before the addendum is frozen and timestamped. Rows 565–566 include that timestamp push and the lead’s freeze decision. Change 529 to say that prerequisite rows must be complete before approval, the lead approves the exact bytes, and timestamping and pushing those bytes completes step 2. This gives the events at 543 and 565–566 an executable order and preserves `RESPONSE_ROUND31.md:58–60`.

5. **SHOULD — Qualify the equality table (§7, 489, 497, 499, 501, 503).** Change the point-equality entry to “meets the point condition for 甲,” the 30-window entry to “clears the count floor,” and five units to “clears small-cell suppression.” Cite 294 for applying the C-train correction. Say that N6-1se equality admits a candidate to the tie-break. The controlling qualifications appear at 269, 294, 336, 369 and 373–381. Line 477 gives the body precedence.

6. **SHOULD — Apply seed eligibility to the particular output (§7, 350–357).** Replace “otherwise” at 357 with “If enough seeds pass for this reading or forecast, continue with its required inputs.” At 352 specify NA for unavailable quantities and “inapplicable” for item-9/10 readings. Exactly two passers still permit eligible pooled forecasts, including point-only P6/P7 when the point and Δ_W are finite. Lines 350, 354, 356, 383, 449 and 459–460 support that distinction.

7. **SHOULD — Correct two provenance statements (§§0, 9).** At 25 qualify the source of the writing times with “except entries marked as local file modification times” (21–23, 39). At 544 and 557 cite the first CL308 resume report. It records 19 completed K partitions and a yield during the twentieth, without a K pass. The 12:19 ruling knew of no second resume report and did not verify live state. Date both statements accordingly. This concerns a different cell from the two status corrections already scheduled. Sources are `REPORT_CL308_WAVE1_RESUME.md:13–22` and `RULINGS_2026-11-20_1219_thirteen_items.md:51–53`.

## Item 3 · Step 1a and the six bands

**The current text has one conflicting case class, missing required R. No clause authorizes an item-9 reading from a faulty input.** Missing pre-read gate evidence blocks release. After the authorized scoring, item-9/10 readings require three usability passes. Step 1 requires V and all three finite R comparisons with R(0.01 m) ≥ R(0.1 m). For available inputs, any unexpected omission, duplicate or identity mismatch at either amplitude or both suppresses every retest sentence, including an otherwise valid negative diagnostic. A concurrent declared absence cannot cancel a detected failure. Record the affected joins, retain only independent numbers with the incomplete-item label and diagnose from stored keys and scalars. An original-ledger or original-winner fault requires a lead ruling before any reading. Item 9 can proceed after an isolated fault only if independence is established and its own eligibility and six-band rules permit it. See 178–194, 198–200, 240–242 and 354–355.

For a declared unavailable input, mark only its dependants NA. An unperformed join supplies no pass. An explicit abstention contributes zero. A complete all-abstaining roster can pass the zero-offending-key check. An absent record cannot supply a zero. A missing descriptive 0.01 m T′/S′ alone leaves the reading available. Zero headroom follows the arithmetic exceptions at 169 and 176. If it makes a required R unavailable, step 1 stops. After MUST 1 these rules cover mixed absence, integrity and band cases without a second interpretation or another label read.

For each usable 0.1 m band [l,u], N means u < 0, A means l ≥ .80, B means .50 ≤ l < .80, Z means l ≤ 0 ≤ u ≤ .20, O covers other finite bands and M denotes an unavailable band. Conditional on passing the prerequisites, the following rows exhaust the 46,656 ordered patterns at 242–260.

| Six-band pattern | Count | Output |
|---|---:|---|
| Any N, including with M elsewhere | 31,031 | Branch 2. Emit each known diagnostic in seed order, S before S′. |
| No N and any M | 11,529 | Numbers only. |
| All A | 1 | Branch 3. |
| All A/B with at least one B | 63 | Branch 4. |
| All Z | 1 | Branch 5. |
| Other complete patterns without N | 4,031 | Branch 6, numbers only. |

## Item 4 · Equality audit

These checks use the unrounded comparison at 476. Each row describes the boundary with the other prerequisites held fixed.

| Table line | Cited body line(s) | Result |
|---|---|---|
| 481 | 202, 230 | Yes. l = .50 fails search high. |
| 482 | 210, 230 | Yes. u = .20 clears the low cutoff. |
| 483 | 240 | Yes. Equal R points pass that seed’s monotonicity comparison. |
| 484 | 242 | Yes. u = 0 cannot trigger a negative witness. |
| 485 | 248, 252 | Yes. .80 and .50 clear their respective floors for each band. Test all six and apply branch 3 first. |
| 486 | 256 | Yes. Zero and .20 are inclusive for each of the six bands. |
| 487 | 171 | Yes for tolerance. Exactly .001 m with unchanged Top-1 still requires investigation before pin under CL308:49. |
| 488 | 377–381 | Yes. A finite lower endpoint of zero takes the 丁/戊 side. |
| 489 | 377 | Incomplete. Point = Δ_W clears the point threshold. 甲 also requires l > 0. |
| 490 | 373, 378, 381 | Yes, subject to order. Upper = Δ_W takes the ≥ side wherever the upper endpoint decides the state. |
| 491 | 422, 449 | Yes. Both lines explicitly include a zero endpoint. P13 tests containment and P14 tests strict negativity on its respective contrast. |
| 492 | 440, 456 | Yes. With the required positive means and eligible cells, T̄/Ē = .5 qualifies. |
| 493 | 445 | Yes. A defined donor-ratio average of .5 qualifies separately for each action set. |
| 494 | 457, 458, 461 | Yes. Both .6 and .9 are included for P4, P5 and P8. |
| 495 | 468 | Yes. P15 includes −1.0 × Δ_W and +0.5 × Δ_W. |
| 496 | 269 | Yes. Ties go above all equal cutpoints. Collapsed bins can be empty. |
| 497 | 268 | Incomplete. Thirty clears the count floor. Under 269 a constant H on either side still excludes that cell. |
| 498 | 293 | Yes. The stratum index counts cuts ≤ v0, including ties. |
| 499 | 293 | Correct outcome, incomplete citation. Line 293 includes .5 m/s in training. Line 294 applies correction to an evaluation window at .5 m/s. |
| 500 | 438 | Yes. Exactly 5 m/s belongs to the high-speed stratum. |
| 501 | 369 | Incomplete. Four units suppress the quantile. Five removes this suppression if the statistic is requested and defined. |
| 502 | 323, 326 | Yes. Score = τ abstains. |
| 503 | 336 | Yes for eligibility only. Equality enters the qualifying set. Action rate, then grid index, selects the winner. |

All four external boundaries check out. At 509, a 95% usability upper endpoint of zero fails the strictly-below-zero test (CL308:120). At 510, exactly .0001 m alone does not trigger investigation. Exactly .001 m requires the cause to be established and reported before pin, with finite fields and unchanged Top-1. Above .001 m or any Top-1 change fails (CL308:49). At 511, both ±.5 m/s² are in the middle acceleration stratum (`SPEC_CL247_v1_0.md:38`). At 512, both ±m_mm are in the middle transfer class (`cl168_cross.py:108–110`).

## Item 5 · §9 deadlines and the Q10 alternative

Steps 2 and 3 are unordered relative to each other. Both feed step 4. Step 5 releases the reader. A prerequisite already bound at an earlier step is verified again at release. The following covers every §9 data row.

| §9 lines | Latest defensible milestone under the proposed choices |
|---|---|
| 548–550 | Final code freeze for the complete F0/fold package, analysis, CL298 work and reviewed CL307 evidence. Bind the fold reference used in the producer identity map before the gates that consume it (CL308:11,17,102). |
| 551 | Third-seed features by final code freeze, consistent with 548 and CL308:11. |
| 552–553 | Reviewed and pushed specifications and final ordering rule by scientific freeze. Bind any producer-affecting clause before its first gate or pin if step 3 runs earlier (CL308:7,9). The ordering and m_mm rules can be frozen then. Their realized inputs and numerical m_mm arise after eligibility and the seed census (170, 173–174). |
| 554–555 | Under Q10, seal all three sets of per-record arrays before science freeze. A separately dispatched training-only producer computes item 12b and C-train using the frozen definitions afterward. Both table digests must exist by final code freeze (CL268:16,105 and CL308:11). |
| 556–557 | Before the common producer pin, obtain P/T/U/K, the pseudo-truth array pass, full R/V on available references and resolution of R investigations. The third checkpoint and formal xy30 reference must precede that seed’s own gates and positives under the same pin. Verify ten sets per seed, then all 30 in the signed root at the end of step 3. Bind the root and integrated scorer-equivalence evidence by step 4. Step 5 verifies the complete signed package (CL308:9–11,41,49–52,106). |
| 558–562 | Final code freeze for item-12 code, unified reader, implemented step-1a interface, fixtures and integrated stand-in. Line 560’s field contract belongs with 552. Only stand-in values can demonstrate it before release. Real eligible IDs, winners, ADE/H′ and the shared matrix indexed by real survivors arise in or after the authorized reads (173, 177, 194, 360, 516, 519–520). |
| 563–567 | Forecasts, independent review and the P2 replacement sentence can precede approval. Lead approval and the timestamp push complete scientific freeze in that order. See MUST 4. |

**Q10 is feasible as a production choice. As written, §9 permits an invalid schedule.** Computing tables between steps 2 and 4 satisfies both the proposed choice and CL308:11. Computing them between steps 4 and 5 satisfies line 555 but leaves step 4 without its required digests. Clarify the shorthand “training-side numbers” at 527 to mean the sealed arrays under this choice. The previously disclosed Boolean and the decision on how to document it are already on the gate docket.

**If prior finding 1 is adopted instead**, change 34, 518 and 527–529 so step 1 includes the actual validated three-seed item-12b tables and fitted C-train values. Retain CL268 as the array producer at 554. At 555 name the separately authorized pre-freeze training-only producer, pin the §§4–5 definitions it uses, require table SHA receipts before scientific freeze, and limit pre-freeze returns to counts, v0 distributions and hashes. If the definitions change, the receipt must cover the final definitions. State the authorized timing exception to CL268:16. Its existing job excludes table computation at 105. Align the change summary at 40 and the docket at `PENDING_CONFIRMATIONS_v0_13.md:14–27,44–52,110–113,130`. Reviewer access to the table values still follows scientific freeze under `RULINGS_2026-11-18_1202_baseline_and_sealing.md:12`. The five-step order and the independent execution track can stand under either choice.

## Item 6 · Change scope and verification limits

The draft’s claim at 40 about arms, W1–W4 definitions, state predicates, interval levels and registered numerical thresholds holds. The broader claim that only three rules changed omits the newly explicit unrounded-comparison rule, which can change a decision at display precision. Qualify that sentence and retain the explicit reporting clarifications for H̄′/H̄, U32 and missing outputs. The table summaries at 489 and 497 do not amend the operative rules because 477 gives the body precedence.

I checked all 21 changed blocks against both files. The v0.13 spans are 1, 3, 21–23 and 27–41 for history and scope, 169, 180, 186, 192, 194, 233 and 263 for noise readings and attribution, 274 and 311–312 for the item-12 heading and existing α grid, 357, 367–368, 371 and 474–513 for reporting and comparisons, and 518, 527–529, 533–536 and 542–567 for production and freeze. The other 527 predecessor lines match byte for byte. No nuPlan-only sampling unit, reading, access count or stop rule entered WOMD. The eight English sentences at 204, 208, 212, 244, 246, 250, 254 and 258 each match their v0.12 bytes including line endings. The entire appendix from 599 to 635 matches v0.12 from 534 to 570, including all eight disclosures. Five English sentences still have their existing freeze-time sign-off at 198.

The dispatch and all eleven required input SHA-256 values matched. This was an offline review of documents, source text and symbolic rule states. Execution status is limited to the cited dated records. I did not inspect live jobs, actual seals or tables, production behavior, label-access history, restricted data or the excluded CL268 stage-2 report. No study code ran and no server was contacted.

Ready to freeze after the listed edits: 4 MUST
