# Closure review: S2 Amendment 01, r6

## Verdict

**REVISE.** r6 is not ready for owner signature on these bytes. One of the two prior blockers is closed and the review history is accurate. The other blocker, on release and suppression of registered outputs, is narrowed but still open, and the r5 edit introduced a small regression in the same sentence. The fix is one paragraph plus a diff check; no further scientific review is needed.

I could not recompute any SHA-256. The verdict applies to the supplied text, taken to be the bytes `75aa5903…`.

## 1. Reporting obligations, site restrictions and gate 7b

**What the sources require.**
- **Reporting.** C02 §2 says all sites "are reported", and §4 says "Every row is printed, whatever its outcome." C02 §3 registers K, p, the switch split, the Top-1 version, the donor entry, the companion table and the intervals.
- **Suppression.** C02 §4 suppresses only "values covered by a site's small-cell rule".
- **Where the rule must live.** C02 §5 says the host amendment is what "adds the needed ledger fields and outputs". C03 makes the adapter responsible for "站点发布限制", and C07 binds the adapter in the site release record before the read. A restriction must therefore exist as a frozen rule before the adapter is bound.
- **Host restrictions.** C01's 30-window/5-day threshold attaches to named tables only (§1.6, §11.5, §11.8, §11.18). No supplied record contains a small-cell rule that reaches any S2 output.
- **Role of 7b.** C01 §9.9 lets 7b decide ledger retention and budget. C01 §11.14 has 7b cite the last frozen version and check credentials, and says "修改另发新版本". So 7b can bind, verify and approve, but it cannot create or reinterpret a display rule.

**What r6 gets right.**
- It scopes §11.5 to host tables and applies no new threshold to L, K, p or their registered variants.
- 7b now "verifies" a schema instead of deciding each field's "disposition".
- Everything is settled before label access, which keeps the post-join withholding concern from C10 closed.
- The single join, the three-seed rule and the interval and p labels are consistent with C01 §1.5, §4.1 and C02 §2.

**What remains unresolved.**
1. **"Existing site rules" are not identified.** r6 neither names a rule nor says that none applies to S2.
2. **The exemption is partial.** It covers "overall L, K, p or their registered variants" only. The donor entry, companion table, band and B distributions, zero-error counts and intervals are not covered.
3. **Internal tension on single-action values.** r6 releases "the registered summaries of the band distribution", whose minimum and maximum are single-action D values, while keeping "per-action losses" inside the boundary.
4. **"Resolve any conflict between those rules before label access" has no instrument.** It names no resolver, and "those rules" has no clear referent. If the resolution changes what is printed, C01 §11.14 requires a new version, but r6 places the resolution at the gate.
5. **Item 10 still tests "suppression"** although no rule exists to exercise.

**Consequence.** On the natural reading everything registered is released, and the primary reading is protected. But the frozen text would still let a pre-access gate settle the display of registered secondary outputs after development values are known. C06 shows the switched split is unfavourable there (L 0.17–0.21), and that split is protected only against one form of threshold. The estimand is unaffected; the registered reporting set is not yet fixed.

**Closing wording.** "No small-cell or display restriction applies to any S2 output registered in C02 §§2–4 and enumerated in C03, including the band-distribution summaries; all are released as registered. Host thresholds apply only to the host tables that name them. 7b verifies that the release schema equals that list; a mismatch bars label access. Any restriction on a registered S2 output requires a new amendment version frozen before 7b." In item 10, replace "suppression" with "NA and unavailable-reason rendering".

## 2. Prior signature blockers

| Blocker | Status in r6 | Strongest evidence |
|---|---|---|
| C12 B1: display of registered outputs left to the gate | **Narrowed, still open** | The r5 diff swaps "Resolve the disposition of every registered field at 7b" for "verify the release schema… Resolve any conflict between those rules". Neither option C12 offered (declare no rule, or state the rule) was adopted. |
| C12 B2: revision log certifies its own review | **Resolved** | The r6 diff deletes "incorporated the independent document review". It cites C09–C12 by path and digest, with the revision each covered. The filename no longer says "REVIEWED". Nothing claims that r5 or r6 was reviewed. |
| C10 withholding clause | **Stays closed** | All release decisions precede label access. |

C12's four recommended clarifications were not adopted, and r6's history does not say so. They are not signature blockers, since each can be bound at 7b:
- **Window ordering.** "Canonical window ordering" is still undefined against C03's CL474 ordering. This affects donor draws and TV only.
- **Two-seed guard.** The clash with C03 and C04 `site_summary` is governed by "Never… combine surviving seeds" but is not documented as a conflict.
- **Wayformer row.** It still does not say what happens if the timestamp is absent.
- **Preconditions.** Anchor step 2 (C02 §7.3), the coordinate-frame confirmation (C02 §1.2) and the scientific check of v0.10 are not in the 7b table.

## 3. Accuracy of the review history

| Version | r6 statement | Check |
|---|---|---|
| r2 | "first substantive Fable review requested revision of r2 [C09]" | Accurate. C09 is titled "draft r2" and says "Not ready to freeze; revise and recheck." C11 confirms the earlier request produced no opinion. |
| r3 | "medium effort… freeze after four wording edits and a diff check [C10]" | Accurate. The disposition is C10's own words. The effort level comes from C11's table, not C10. |
| r4 | "HQ incorporated edits… checked the diff locally [C11]"; "reviewed r4 at high effort and returned REVISE before signature [C12]" | Accurate, and ordered correctly. C11's "Document review is complete" predates C12 and r6 rightly does not repeat it. The local diff check is HQ self-report. "High effort" rests on the filename only. |
| r5 | "7b verifies the release schema… with conflicts resolved before label access" | Accurate to the diff, which changed only that passage. The history does not say that r5 left B2 and the four clarifications untouched. |
| r6 | "records this history" | Accurate. The diff also adds four claims rows and removes the r4 log sentence. |

The history is accurate. Its gaps are minor: no dates, no r5 digest, and no disposition of C12's recommendations. C09–C12 are cited as history only, and the normative chain remains C01–C04, which is correct.

## 4. New defects in the r5 and r6 changes

- **Material, same passage as B1.** r5 deleted "An unresolved registered disposition blocks access at 7b" and attached no bar to a schema mismatch. Combined with "Additional unapproved fields stay inside the protected boundary", a registered secondary output omitted from the 7b schema could be retained without violating the text. The wording in section 1 fixes this.
- **Minor.** "Those rules" is ambiguous, and the conflict-resolution sentence presupposes a conflict that the text never identifies.
- **None in the r6 history edit.** It introduces no new obligation and no self-certification.

## 5. Signature prerequisites and later evidence

**Before signature.**
- The release wording in section 1, with the item 10 edit.
- A diff check of r6 against the final bytes, showing no other change.
- The owner's approval naming the final digest.

**Recommended in the same revision, but deferrable.**
- C12's four clarifications listed in section 2.

**Evidence for 7b, not a signature condition.**
- Final amendment digest, timestamp and the external review record (items 1, 6).
- Wayformer revision timestamp (item 5).
- Ledger format, precision and budgets (item 8).
- Actual reader, hook, adapter and specification, with synthetic end-to-end evidence (item 10).
- Sequence record (item 11).
- Declarations and approval (items 12, 13).
- The anchor step 2 gate and access records that C06 left unopened.

## 6. Missing evidence and its consequence

- **Hashes.** None was recomputed. The C09 and C10 digests match C11's claims block; the C11 and C12 digests have no second source. The verdict is therefore tied to the supplied text.
- **Earlier texts.** Full r2–r5 and `R3_TO_R4.diff` are not supplied. Only the two supplied diffs are verified, so r6's descent from r4 is otherwise unconfirmed.
- **Other site rules.** No S2-applicable small-cell rule appears in the supplied records, and S1's reader specification is not supplied. If such a rule exists, it must be written into the amendment, not discovered at 7b.
- **Scientific check of v0.10.** The check receipt for the exact v0.10 bytes and the push-59 dispatch are not supplied. C02's own binding conditions are therefore unconfirmed. This is a provenance item to attach at 7b, not a wording defect.
- **Reference code.** `cl240_core.py` and `cl474_run.py` are not supplied, so the donor ordering and non-finite-speed behaviour cannot be checked. This affects only the descriptive donor entry.

END OF REVIEW