# Independent document review: S2 Amendment 01, r4

## 1. Disposition

**REVISE.** The amendment's science is aligned with the governing documents and I found no error in the estimand, denominators, thresholds, join count or sealing order. Two passages need editing before owner signature, and four clarifications should go into the same revision. None of the edits changes the scientific question.

I could not recompute any SHA-256, including the pinned r4 digest 5782c3fc…. The disposition applies to the r4 text as supplied. Any edit produces new bytes, so the final version needs a diff check against r4.

## 2. Evidence: authority, scope and limits

| Record | Authority and scope | Limits |
|---|---|---|
| C01 host registration v1.0 | Governs the held-out population, single join, sealing, reporting and the 7b inventory (§1.1, §1.5, §2.1, §9.9, §11.14, §11.21). | Its cited rulings and source files are not supplied. It says freezing is not 7b approval. |
| C02 addendum v0.10 | Governs S2 science: D, g, B, L, K, p, tiers, donor entry, sentences and read discipline. | Binding needs a scientific check, the lead's approval of exact bytes and an external timestamp. The check record for v0.10 and the push-59 dispatch are not supplied. |
| C03 implementation spec | Numerical order, tolerance, bootstrap, NA handling, site indices. | Written for anchor step 1. Site adapters are explicitly outside it. |
| C04 module | Implements C02 and C03. I read it against both and found no conflict in L, K, p, B, the tier arithmetic or empty-pool handling. | `cl474_core.py`, `cl240_core.py` and `cl474_run.py` are imported or referenced but not supplied. |
| C05 CL483 survey | Advisory description of host integration. | Written against draft v0.1 (p with 0.75/0.90 lines). It states it does not rule. Superseded wherever push 59 differs. |
| C06 anchor step 2 gate | Evidence that the development anchor passed; comparisons A and B were independently recomputed. | Gate-call counts and "truth not written to disk" are executor self-report. Exploratory row only. |
| C07, C08 freeze record and push verification | Identify the frozen bytes and the commit `0da8f33a…` at 15:26:06. | C07's "text approved 14:46" falls inside C02's stated writing window of 14:44–14:47. The operative approval is therefore the dispatch, which is not supplied. |

Cross-citations of digests are mutually consistent: the C01 digest matches in C02 and C05, and the C02, C03 and C04 digests match C07.

## 3. S2 obligations derived from the governing documents

1. **Population.** Host eligible windows with all 30 scoring frames valid; first 30 output frames, xy, float64; heading-aligned frame confirmed in the site release record (C02 §1.1–1.2; C01 §1.1).
2. **Actions and weighting.** Every `a_type == 1` row in every eligible window; action counts per seed, then an equal mean over the three registered seeds (C02 §1.5, §2).
3. **Readings.** L tiers at 0.80 and 0.50 by exact rational arithmetic; L is NA if any seed has no loss; seed qualifier; K and p without lines (C02 §2–3).
4. **Access.** Computed inside the host's single label join after policy choices are sealed; no re-read without a ruling; a mechanism failure does not stop host endpoints (C02 §5, §7.4; C01 §1.5, §2.1).
5. **Donors.** `cl240_core` pools ranked by baseline Top-1 error, 20 draws per window; empty pools stay in L, K and p and are counted (C02 §5).
6. **Reporting.** Separate table, every row printed, sites never pooled; intervals descriptive only (C02 §2, §3.7, §4).
7. **Procedure.** A versioned, independently reviewed amendment bound at 7b that "adds the needed ledger fields and outputs" (C02 §5; C01 §11.14). Anchor step 2 must pass before any site read (C02 §7.3).

## 4. Material agreements

- **Estimand.** "Count actions per seed, then average the seed ratios equally" matches C02 §2. The amendment keeps host policy endpoints on window, recording and vehicle-day weights. Day-weighting L would be a different estimand, and r4 excludes it.
- **Primary actions.** "Every actual deletion… including windows without an external replacement candidate" matches C02 §1.5. Restricting to L_w ≥ 1 would give only the companion `legal_delete` cell.
- **Frames.** "Output frames 1 through 30 (protocol frames 21 through 50)" matches C01 §1.1.
- **Definitions and tiers.** D, g, B, ties, zero-error frames, boundaries, NA propagation and the seed qualifier are incorporated unambiguously by reference to C02 §0–2.
- **Join count.** C02 §7.4 says "one authorized label access per site and seed", while C01 §1.5 has one join. r4 resolves this explicitly in favour of one join, as C02 §5 itself specifies for S2. Per-seed access would break the host's read-once boundary.
- **Two donor constructions.** M2 maps stay sealed before labels. Mechanism donors depend on truth through the baseline error ranking, so only the algorithm is bound before access and draws are realised inside the join. This is the only construction that replicates CL474 (C05 A3). It is compatible with C01 §6.9 and §11.4 because nothing sealed depends on it.
- **Empty pools.** Kept in L, K and p; counted; excluded from both sides of the donor comparison (C02 §3.5, §5; C03).
- **Intervals and wording.** Window-cluster bootstrap, not confidence intervals, no effect on the tier; "confirmation" read as a point value on these recordings. This is consistent with C01 §1.3 and §4.1. Bootstrap site index 2 is correct per C03.
- **Failure handling.** Original population kept, affected quantities NA with reason, no re-read, host endpoints proceed (C01 §2.1; C02 §7.4).
- **Supersession.** r4 correctly subordinates C05's earlier statistics to push 59 and designates no development reader as the held-out entry.
- **Freeze facts.** Commit, time and bound files match C07 and C08.

## 5. Changes required before document freeze

### B1. Suppression and display of registered outputs is left to the gate

**Amendment passages.**
- "At 7b match each proposed output to its permitted aggregate and any applicable host restriction before access. Resolve the disposition of every registered field at 7b before access, including any suppression required by a specific governing rule."
- Revision log: "restricted display decisions to the pre-access gate."
- The 7b item 10 test list includes "suppression".

**Source.**
- C02 §4: "Values covered by a site's small-cell rule are suppressed, and dependent sentences give the reason only", and "Every row is printed, whatever its outcome."
- C02 §2: all sites "are reported". C02 §5: the host amendment is what "adds the needed… outputs".
- C01 §11.14: changes are issued as a new version; 7b cites the frozen version and checks credentials.

**Discrepancy.** C02 delegates the small-cell rule to the site. For S2 the only place it can be frozen is this amendment. r4 rules out one thing only: a new 30-window/5-day threshold on "overall L, K, p or their registered variants". It leaves open:
- the donor entry, companion table, band and B distributions and intervals;
- whether any other "governing rule" bites on any field.

**Consequence.**
- A gate is not a versioned registration. Under one reading 7b only checks a schema. Under the other it decides what is shown.
- The second reading allows a registered value, or a sentence depending on it, to be reduced to "reason only" by a decision taken after development results are known. C06 shows the switched-deletion split is unfavourable on development (L 0.17–0.21), so this discretion matters.
- The estimand does not change, but the registered reporting set does. r4 is also internally in tension, since it says "Emit every registered site row" and also treats each field's disposition as unresolved.

**Resolving wording, either of:**
- "No small-cell rule applies to any S2 output registered in C02 §§2–4 and C03; all are released. 7b verifies only that the release schema equals that list."
- The explicit rule, with unit, threshold, the fields covered and its effect on sentences B and K.

The access-blocking clause can then attach to schema mismatch only.

### B2. Revision log asserts a completed independent review

**Amendment passage.** "Revision log r4: incorporated the independent document review." The filename also carries "REVIEWED".

**Source.** C01 §11.14: independent review precedes freeze, and item 1 requires the frozen version, digest and revision log.

**Discrepancy.** No review record, reviewer or digest is supplied, and the statement predates this review of r4's bytes.

**Consequence.** If signed, the frozen text would certify its own review, and the items 1 and 6 credential would be circular.

**Resolution.** Cite the earlier review artefact by name, date and SHA-256 and say which revision it covered. Otherwise delete the phrase. Record the review of the final bytes outside the document.

## 6. Clarifications recommended in the same revision

**S1. "Canonical window ordering" and the stream ordinal.**
- Passage: "Bind the algorithm, population, canonical window ordering and zero-based window ordinal k before access" and "stream ordinal 1/2/3 at 7b".
- Source: C03 fixes the donor ordering as the original CL474 window ordering. It separately uses UTF-8 ID order for the bootstrap.
- Consequence: "canonical" is undefined and could be read as either. A different ordering changes k, the realised draws, TV_donor, the Δ_s values and their intervals. L, K and p are unaffected.
- Wording: "the CL474 window ordering as implemented in the hash-bound `cl474_run.py`", plus the seed-to-ordinal map (20261006→1, 20261007→2, 20261008→3, per C05 A3). I could not check either against the code.

**S2. Partial seeds versus the generic module.**
- Passage: "report available completed seed rows and mark the three-seed S2 reading unavailable… Never… combine surviving seeds".
- Source: this is the faithful reading of C02 §2, where S2's interpretable seeds are the three registered ones. But C03 says two or more seeds form a combined row, and C04 `site_summary` returns a mean and tier for two points.
- Consequence: an adapter that passes two seeds would produce a site L that C02 does not define.
- Wording: r4 already says "Document any conflict before execution", so document this one: "for S2 the adapter emits a null site row, tier and site intervals unless all three seeds complete."

**S3. Wayformer row (host item 5).**
- Passage: "verify that its external timestamp precedes the earlier of the AutoBot held-out reveal and the first formal Wayformer label".
- Source: C02 §5 (S3, S4); C01 §9.6.
- Consequence: at 7b neither event has occurred, so the check is really "timestamp exists and no formal Wayformer label has been produced". r4 does not say whether absence blocks AutoBot access or forfeits the pre-registered status of S3 and S4. That is an execution-order decision for the owner and should be stated.

**S4. Preconditions missing from the 7b table.**
- C02 §7.3 makes anchor step 2 a block on all site reads. r4 calls C06 only "separate evidence".
- C02 §1.2 requires the release record to confirm the coordinate frame. r4 says "document" it but does not list it as 7b evidence.
- C02's binding conditions (the scientific check of v0.10, the approval dispatch) are not listed.
- Add all three to the table.

Two minor points:
- State that the v1.0 bytes are unchanged and that 7b binds the pair of the v1.0 digest and the Amendment 01 digest as the "last frozen version".
- Add one sentence that mechanism donors feed nothing back into host selections, strata or supports.

## 7. Evidence needed at the later site gate (not document blockers)

r4 correctly defers these. They cannot be judged now.

1. **Amendment identity.** Final digest, timestamp, revision log, the r4-to-final diff and the review record (items 1, 6).
2. **Ledger.** Six modes in native order, six probabilities, action keys, L_w, stored precision, a tested float64 conversion, and the storage and protected-memory budget for holding directions until donors are matched (item 8). A Top-1-only or scalar store makes S2 uncomputable, as r4 notes.
3. **Entry points.** The actual held-out reader, hook, adapter and specification with digests, in the site release record. Record the runtime versions; C03 fixes Python 3.10.22 and NumPy 2.2.6 for the anchor only (item 10).
4. **Synthetic end-to-end run on the real entry with three ledgers.** It should cover:
   - shared target reuse;
   - empty pools;
   - zero denominators;
   - a non-finite input and a bound failure, both of which raise in C04 and fail the whole seed;
   - the two-seed guard in S2;
   - isolation of host endpoints;
   - no automatic re-read;
   - the non-finite-speed behaviour of `speed_tier`.
5. **Donor bindings.** Pool population (all eligible windows, per C05), ordering, k, ordinals, and where the draw-sequence digest is kept.
6. **Sequence record.** Policy seals, M2 maps and their digests before the join; mechanism draws inside it (item 11).
7. **Anchor step 2.** The C06 gate record plus the gate-call and access JSON it left unopened.
8. **Wayformer revision.** Version, digest and external timestamp (item 5).
9. **Declarations and approval.** Pre-access declarations and the approval with the exact digest set (items 12, 13).

## 8. What the supplied evidence cannot settle

- All SHA-256 values, including r4's.
- The content of the hash-bound reference code: the tie rule, `donor_pools`, `stream`, sampling with replacement, the CL474 ordering and non-finite speed handling. r4's descriptions agree with C02 and C05 but are unverified against the code.
- The Wayformer plan and the host rulings.
- Whether C02's scientific-check condition was met for v0.10's exact bytes.
- The held-out ledger format and reader, which C02 §8 itself lists as not verified.

None of these alters the disposition. They are gate evidence or provenance, not wording defects in r4.

END OF REVIEW