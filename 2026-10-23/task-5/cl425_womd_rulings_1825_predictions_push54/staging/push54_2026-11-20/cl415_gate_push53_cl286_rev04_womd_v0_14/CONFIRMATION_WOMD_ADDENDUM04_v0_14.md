# Confirmation of WOMD Addendum 04 v0.14

All four MUST and three SHOULD findings from v0.13 are resolved. The draft is ready for the last revision. Scientific freeze still requires the work and decisions in items 6 and 8. Line numbers below refer to v0.14 unless a source is named.

## 1. Prior findings

| Finding | Disposition | Evidence |
|---|---|---|
| MUST 1 · Missing R and a negative witness | Resolved | 194–196, 256–258. A missing required R stops interpretation. A negative witness can override a missing band only after step 1 passes and step 1a clears integrity. |
| MUST 2 · Receipts by wave | Resolved | 544–550, 575–576. The third seed needs its reference before its own gates. The common producer pin precedes positives, the signed root closes step 3, and integrated scorer equivalence is bound at step 4. |
| MUST 3 · Features, training tables and step 1a | Resolved | 531, 542, 570, 574, 579–582. Third-seed features and training-table digests are due by step 4. The field and output contract is due before scientific approval. Implementation and stand-in verification are due by step 4. |
| MUST 4 · Circular timestamp requirement | Resolved | 543, 557, 585–586 give the same sequence. Approval identifies the exact bytes. Timestamping and pushing those bytes completes step 2. |
| SHOULD 5 · Equality qualifications | Resolved | 507, 515, 517, 520, 523 distinguish meeting a cutoff from assigning a state, including a cell, writing a statistic or selecting a winner. |
| SHOULD 6 · Missing-output precedence | Resolved | 366–373, 446, 452. Zero passers gives inapplicable item-9/10 readings. Exactly two still permit eligible pooled forecasts. Each forecast uses its own contrast and inputs. A finite 95% descriptive reading survives a missing companion. |
| SHOULD 7 · Provenance | Resolved | 26 identifies modification-time entries. Lines 558–561 and 576 cite the first CL308 resume report and distinguish its yield from a K pass. |

## 2. Scope and byte comparison

An independent line-by-line byte comparison found 23 change blocks and 567 matching predecessor lines (635 lines to 658). Every change falls under the thirteen CL406 instructions. In diff order, blocks 1–5 cover version history, provenance and precision (items 7, 13), 6–7 cover Q12 (1, 10), 8–11 cover missing outputs and contrast wording (6), 12–15 cover equality (5), 16–17 cover Q10 and freeze order (4, 8), 18–22 cover §9 deadlines, receipts and status (2–4, 8–9, 12–13), and 23 records the rulings (11). All eight English output sentences match byte for byte, including both diagnostics at 260 and 262. The entire appendix at 622–658, including its eight disclosures, matches v0.13 lines 599–635. The two diagnostics are part of the eight body sentences.

## 3. Q12 in context

The four conditions in the dispatch now give a unique action for every combination once the three-seed usability requirement is met. Apply the following rules in order (194–209, 256–276, 370–371).

| Condition | Action |
|---|---|
| Detected step-1a integrity failure at either amplitude | Suppress every retest sentence. Log any negative witness as unissued. If a required R is also missing, record and investigate that failure too. An implicated original input requires a lead ruling before any reading. |
| Integrity clear, but required R missing or step 1 otherwise fails | Stop and investigate, whatever the bands show. |
| Prerequisites clear and any defined 0.1 m upper endpoint is negative | Issue branch 2 for each known witness, even if another 0.1 m band is missing. |
| Prerequisites clear, no witness, at least one required 0.1 m band missing | Report numbers only. |
| Prerequisites clear, no witness, all six bands present | Apply branches 3–6 in order. |

Declared absence affects only dependent quantities. Missing only a descriptive 0.01 m T′/S′ leaves the decision available. Section 7 expressly retains the ordered retest prerequisites.

## 4. Every §9 deadline

All 21 rows can be met in the stated order. Steps 2 and 3 can proceed independently. Both must finish before step 4. I checked the deadlines against `SPEC_CL308_v0_2.md:9–11,41,49–52,106`, the 12:54 ruling at 30–37,43 and the 13:06 confirmation at 18–19.

| §9 row(s) | Deadline and first use |
|---|---|
| 567–570 | F0/folds and analysis (567), CL298 port/replay (568), CL307 evidence (569) and third-seed features (570) are bound by step 4. The fold reference is bound earlier for gates that use it. |
| 571–572 | Wrapper specification, final eligible-window ordering rule and both reviewed, pushed amendments precede scientific approval. The amendments govern the downstream reader. The actual eligible IDs and their bootstrap matrix arise during authorized reads. |
| 573–574 | Seal the three sets of arrays in step 1 (573). Compute item-12b and C-train tables after step 2 and bind their digests at step 4 (574). Q10 excludes a pre-freeze feasibility run. |
| 575–576 | Verify the third checkpoint and formal xy30 ledger before that seed’s gates and positives (575). For the first wave, P/T/U/K and the pseudo-truth array check precede full R/V and resolution of R investigations, then pin the producer. Qualify the third seed under that pin. Verify ten positive sets per seed and sign the 30-set root at the end of step 3. Bind root and integrated scorer equivalence at step 4 and verify the signed package at step 5 (576). |
| 577–582 | Item-12 code (577) and the unified reader/stand-in (578) are due by step 4. Bind the step-1a field/output contract before scientific approval (579). Its implementation (580), integration (581) and independent stand-in checks (582) are due by step 4. |
| 583–587 | Final forecasts (583), independent review (584) and the P2 sentence (587) precede approval. Exact-byte approval (586) precedes the timestamp push (585). |

Some prerequisites have no standalone row. The six rulings required by 543 are recorded at 607. The all-three-training condition at 550 has evidence under 573 and 575. The separately dated common pin and final prospective code-freeze record are required at 547 and 549, with their evidence carried forward under 576. CL308:11 requires a separate reader release and an access log before each opening. CL308:41 also requires confinement and host admission before the early gates. These requirements remain in force through the cited rules. The outstanding lead choices and sign-offs are kept on the confirmation sheet.

## 5. Scientific-freeze order

Yes. Step 2 at 543, the deadline definition at 557 and the two rows at 585–586 all require prerequisite completion, then approval of exact bytes, then timestamp and push. The table prints the push row first, but its deadline explicitly puts it after approval. A change to the approved bytes, including a changed P2 disclosure, requires approval of the updated bytes.

## 6. Rows marked 科学冻结

| Row | Status for the lead |
|---|---|
| 571 · Wrapper and final ordering | Binding still outstanding in the reviewed, pushed CL306 amendment. It covers both wrappers and the order used for final-window numbering and bootstrap rows. The actual list is produced later. |
| 572 · CL306 and CL308 amendments | Both recorded as unwritten. Each requires review and push before approval. |
| 573 · Three-seed training arrays | Complete and accepted according to `GATE_RECORD_CL268_STAGE2.md:3,19–21,30,36`. The recorded seal covers 36,854 selected records. |
| 579 · Step-1a field and output contract | Unwritten. Include it in the CL306 amendment. The 13:06 ruling confirmed this deadline. |
| 583 · Final WOMD_PREDICTIONS | No final version verified. The row identifies an earlier v0.1 draft. |
| 584 · Independent review | v0.12 review and v0.13 resolution recorded. This report supplies the requested v0.14 confirmation for the last revision. |
| 587 · Freeze-time P2 sentence | Unwritten. The reviewer must supply the dated nuPlan truth-read status and disclose any intervening exposure required at 288 and 606. |
| 586, then 585 · Approval and timestamp push | Both pending for the final bytes. These actions complete the freeze after the prerequisite rows. |

All five items in the reviewer’s list belong. The complete record also includes the accepted arrays and the independent confirmation. Before approving the final wording, the lead must settle C1/C2/C6, confirm C3’s five English sentences and review the five earlier sign-offs covering the m_mm reference seed, ordinary-pair interval levels, superset numbering, same-window U32 and the single-read arrangement (`PENDING_CONFIRMATIONS_v0_14.md:9–37,50–59`). Third-seed features, derived training tables, positive seals and the integrated stand-in are later milestones.

## 7. Equality table

All five qualifications match their controlling text. Line 507 requires a positive lower endpoint for 甲 (393). Line 515 clears the 30-window floor while excluding constant-H cells (284–285). Line 517 covers both training and evaluation at 0.5 m/s (309–310). Line 520 lifts small-cell suppression at five units (385). Line 523 admits equality to the candidate set and then applies both tie-breaks (349–352). All 27 rows have identifiable sources. Some deliberately name two or more specific clauses, such as 497–498 for branch and boundary, 509 for description and forecast, and 522 for N6 and S(F0). Each named rule can be located unambiguously. I also checked the external boundaries directly. Gate R uses the strict investigation trigger above .0001 m, including .001 m, and usability requires an upper endpoint strictly below zero (`SPEC_CL308_v0_2.md:49,120`). Both ±0.5 m/s² and both ±m_mm fall in their respective middle classes (`SPEC_CL247_v1_0.md:38`, `cl168_cross.py:108–110`).

## 8. Recommendations for the lead

- **C1.** Adopt “不判分：带不可用” for an otherwise eligible P13 or P14 when either required pooled band is unavailable. With fewer than two usable seeds, retain “不适用” (372–373, 449, 465).
- **C2.** Score each forecast on its own pooled contrast over the usable seeds, with at least two required. Only the pooled contrast has both registered levels for this comparison (381, 442–445, 482–483).
- **C6.** At scientific freeze, bind the exact version and SHA-256 of the reviewed, pushed CL308 amendment at 540 and in the freeze record. If the amendment is a supplement, bind the base and supplement together and identify the effective 24/48/24-hour ruling already cited at 576.

## 9. New faults

One citation needs a small correction. At 576, extend the reference to `REPORT_CL308_WAVE1_RESUME.md:13–22` through line 23. Lines 17–21 support the partial K run and absence of a K receipt. Line 23 supports the separate statement that pseudo-truth, R/V, pinning, positive production and sealing had not run. This changes no deadline or reading. I found no new MUST.

## Verification limits

The dispatch and all ten required input hashes matched. I checked document bytes, rule text and cited aggregate receipts offline. I did not verify live job state, remote seals or permissions, production behavior, label-access history or a later forecast artifact. I ran no study code and opened no evaluation labels, prediction shards, split-list entries, per-window or per-scene results, held-out data or sealed data.

Ready for the last revision: 0 MUST
