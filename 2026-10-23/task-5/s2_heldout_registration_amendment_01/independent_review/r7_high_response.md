# Closure review: S2 Amendment 01, r7

## Verdict

**PASS**, for the supplied text taken to be bytes `655fcea9…` (I cannot recompute the digest). The changed paragraph closes the missing-output and schema-mismatch access issue. I found no binding blocker in these bytes and have no substantive objection. One binding obligation remains, and it falls on the signature record, not the text: the revision-log entry for r7.

## 1. Does the change close the issue?

Yes. I tried three counterexamples that defeated r6; each now fails.

| Counterexample | Outcome under r7 | Source |
|---|---|---|
| The 7b schema omits the switched-split L, which was unfavourable on development (0.17–0.21). | It is a registered output, so its absence blocks label access. It can no longer be retained as an "additional unapproved field". | C02 §3.3, §4 "Every row is printed"; C06 judgment 4 |
| The gate, or the adapter specification bound at 7b, introduces a threshold on a secondary output (donor entry, companion table). | This is a change to a governing rule and needs a versioned amendment before access. 7b verifies against the frozen rules and cannot author them. | C01 §11.14 "修改另发新版本"; C02 §5 |
| The band-D minimum and maximum are treated as "per-action losses" and kept inside the boundary. | They are registered summaries and are named in the schema-binding sentence. They are released, or access is blocked. | C03 (distribution items) |

The PASS rests on one reading: "frozen reporting and disclosure rules" means C01, C02, C03 and this amendment. A restriction first written in the adapter specification is not such a rule, even though C03 has the adapter carry "站点发布限制". I judge the contrary reading untenable, because the adapter's schema is the object being verified and the third new sentence bars new rules at the gate.

## 2. Three categories

| Category | Meaning | Treatment in r7 |
|---|---|---|
| Undefined registered value | The field is in the schema but its value is not defined, for example L when a seed has no loss, TV with a missing class, or site intervals with misaligned windows. | Emitted as NA with the reason. It is not an omission and does not block access (C02 §2; C03 "未定义量为 null"). |
| Authorized suppression | The value exists but a frozen site small-cell rule covers it. | Field present, reason only (C02 §4). No supplied frozen rule reaches any S2 output, and C01's 30-window/5-day threshold attaches to named host tables. The set is therefore empty at signature. |
| Omitted registered output | The field is absent from the release schema. | Blocks label access. |

After the join, an output that fails is reported unavailable with its reason, under the unchanged failure text (C01 §2.1; C02 §7.4).

## 3. Effect on other obligations

- **Host endpoints.** An S2 schema defect now blocks the host's single join. This is a pre-access precondition and changes no registered host element. It is consistent with C02 §5 (amendment bound at 7b) and C01 §9.9. C02 §7.4 covers computation failure inside the join and is still met by exception isolation. Blocking is the right design, because proceeding would forfeit S2 with no re-read.
- **Protected items.** Raw directions, per-action rows, realized draws and the draw digest are not registered outputs and stay inside the boundary.
- **Seed rule and NA.** These are unaffected. A failed seed leaves its fields in the schema with unavailable values.
- **7b's delegated decisions.** Ledger retention, precision and budget (C01 §9.9) are decisions under the rules, not changes to them. The new third sentence does not reach them.
- **Deleted conflict-resolution step.** No obligation is lost. Rule conflicts now go to a versioned amendment, and "Document any conflict before execution" remains for the C02, C03, C04 chain.
- **Wayformer deadline.** A block can only delay the AutoBot reveal, which is the safe direction for C02 §5.

## 4. Is r7 ready for signature?

Yes.

**Binding, but satisfiable outside the bytes.**
- **Revision log.** C01 §11.14 requires "保留修订日志", and item 1 lists the log as a 7b credential. The in-document history stops at "Revision r6 records this history", and its r5 sentence describes wording that r7 replaced. Each sentence is accurate as history and none certifies a review, but the log is incomplete for these bytes. The freeze record must cite the r6 REVISE opinion, the r6-to-r7 diff and this review, with digests. C07 handled the stale "not frozen" header of C02 the same way.
- **Approval and timestamp.** The owner's approval must name the exact digest, with an external timestamp.

**Editorial choices, non-blocking.**
- **Log location.** Writing the r7 entry into the document instead is acceptable. It creates new bytes and needs a one-line diff check.
- **No-rule sentence.** A plain statement that no frozen small-cell rule covers any S2 output would be cleaner. It is already the binding effect.
- **Item 10.** The "suppression" test is vacuous while no rule exists. Renaming it to NA and unavailable-reason rendering is tidier.
- **Window ordering.** "Canonical window ordering" resolves to C03's CL474 ordering through the stated precedence. It affects only the descriptive donor entry.
- **C12's other clarifications.** These are the two-seed guard note, the consequence of an absent Wayformer timestamp, and anchor step 2 and coordinate-frame rows in the 7b table. The operative text already governs the first, and the rest are 7b evidence.
- **Draft labels.** "Review draft", "Action: read-only" and "Draft disposition" are drafting-time states.

## 5. What I could not verify

- **Hashes.** None was recomputed.
- **Unchanged text.** Full r6 is not supplied. I confirmed that r7's paragraph matches the diff's added line. That nothing else changed rests on the supplied diff and your local check.
- **Other site rules.** If a frozen S2-applicable small-cell rule exists in an unsupplied record, it would apply as an authorized suppression. It could not be created at the gate.
- **v0.10 scientific check.** The receipt for the exact v0.10 bytes is still not supplied. It is provenance to attach at 7b, not a wording defect.
- **Reference code.** `cl240_core.py` and `cl474_run.py` are not supplied, so donor ordering and non-finite-speed behaviour remain unchecked. This affects only the descriptive donor entry.

END OF REVIEW