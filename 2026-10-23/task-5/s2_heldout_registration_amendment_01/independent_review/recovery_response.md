# Independent review: S2 Amendment 01 (draft r2), AutoBot nuPlan held-out

## Disposition

**Not ready to freeze; revise and recheck.** The scientific content matches the projection-sign addendum, and I found no change to the host's endpoints, weights, sealing order or single-join rule. Seven wording issues need closing first. Two are material: the status of the governing addendum, and three passages whose alternative readings would change the population or whether a reading is printed. File hashes cannot be recomputed from supplied text; I checked only cross-document consistency.

## Authority, scope and limits of the records

| Record | Authority | Limits |
|---|---|---|
| C01, host registration v1.0 | Frozen 2026-11-20 16:36. Governs population, single join, sealing order and the 7b receipts. | Freezing is not 7b approval (header, §11.14). Ledger retention, budget and the held-out reader are undecided (§9.9). |
| C02, addendum v0.10 | Defines S2's statistics, readings, sentences and donor rule. | Its header says "freeze candidate, not frozen". It binds only after a scientific check, the lead's approval of exact bytes and an external timestamp. |
| C03, implementation spec v1 | Computation order, tolerance, bootstrap and storage, subordinate to C02. | Written for the pre-freeze dry run; held-out adapters are out of its scope. |
| C04, `cl485_core.py` | Executable definition of the counts. | The caller supplies donors, interpretable seeds and release limits; it is not a reader. |
| C05, CL483 survey | Advisory mapping onto the host; carries no ruling. | Written against addendum draft v0.1 (p with 0.75/0.90 lines). It states that the formal held-out reader is undetermined. |
| C06, CL490 gate | Development-set anchor evidence, with comparisons recomputed by the reviewer. | Gate-call counts and "truth not written to disk" are executor self-report. It says nothing about held-out. |

## Obligations for S2

- **Single join.** S2 is computed inside the host's one label join, after policy choices are sealed (C02 §5; C01 §1.5).
- **Versioned amendment.** A separately reviewed and frozen amendment with a revision log, bound at 7b, must add the ledger fields and outputs (C02 §5; C01 §11.14).
- **Population.** The host's eligible windows with all 30 scoring frames valid (C01 §1.1; C02 §1.1).
- **Primary actions.** Every `a_type == 1` row, counted per seed and averaged equally over the three registered seeds (C02 §§1–2).
- **Failure and re-read.** A module failure does not stop host endpoints, and there is no re-read without a ruling (C02 §7.4; C01 §2.1).
- **Reporting.** A separate table, with every site printed (C02 §4).
- **Host unchanged.** No registered host element changes (C02 §0).

## Agreements

1. **Primary action set and estimand.** The "Population" paragraph includes every actual deletion, including windows with no replacement candidate. This matches C02 §1.5 and C05 C1; `L_w ≥ 1` restricts only the companion `legal_delete` cell (C03). Action-count ratios per seed with an equal-seed mean match C02 §2 and C04 `equal_seed_tier`. The draft correctly leaves host endpoints on window, recording and day weights (C01 §1.2).
2. **L, K, p and tiers.** The thresholds, inclusive boundaries, NA rule, seed qualifier and absence of a line for K and p all match C02 §§2–3 and C04 `tier`. D, g, B, ties and zero-error frames are incorporated unambiguously by reference.
3. **One join for three seeds.** C01 §1.5 allows one join. C02 §7.4 says "one authorized label access per site and seed". The draft takes the stricter host reading, which is correct (C05 A1). Add one sentence saying C02 §7.4 does not authorise per-seed accesses at S2.
4. **Two donor systems.** M2 maps stay sealed before labels (C01 §1.5, §11.19). Mechanism donors are ranked by baseline Top-1 error, which needs truth, so they can only be realised inside the join. Binding the algorithm and inputs beforehand matches C02 §5 and C05 A3, and substituting M2 donors would change the comparison.
5. **Empty pools.** They keep their own-window L/K/p and are excluded from both sides of the donor entry (C02 §5; C03; C04 `sign_counts`).
6. **Precedence over C05.** The later addendum should govern where C05's v0.1-based description differs.
7. **7b mapping.** Items 1, 6, 8, 10, 11, 12 and 13 match C05 A5. The draft correctly says it supplies no declaration or approval and designates no development reader as the held-out entry.
8. **Ledger requirement.** The six-mode, six-probability requirement is right. A Top-1-only or scalar store could not support the analysis (C05 A2).

## Discrepancies and uncertainties to resolve before freeze

**1. The addendum is called "frozen" but the supplied text is not.**
- *Passage:* "frozen projection-sign addendum" and "frozen push-59 text"; the claims block cites the `…v0_10_CANDIDATE.md` path.
- *Source:* C02's header and binding conditions. C06 does refer to "冻结的 v0.10" and to post-freeze anchor step 2, so a freeze probably occurred.
- *Gap:* No freeze record, approval, timestamp or frozen-byte digest is supplied. C01's own freeze changed its header, so the frozen bytes may differ from the candidate. "Push-59" appears in no supplied record.
- *Consequence:* The amendment would bind the host join to a non-binding document or the wrong bytes.
- *Fix:* Cite the frozen file, its full SHA-256, the approval and the timestamp. Cite the digests of the spec and module bound at that freeze (C02 §7.5) and confirm that C03 and C04 are those artifacts. C06 mentions seven CL490 scripts whose relation to the `cl488` files is not shown.

**2. "All valid scoring frames 1 through 30" is ambiguous.**
- *Passage:* "Population" paragraph.
- *Source:* C01 §1.1 requires all 30 frames (protocol frames 21–50) valid and excludes partially valid windows. C02 §1.1 says the same.
- *Consequence:* The phrase can be read as "use whichever of frames 1–30 are valid". That would admit partial windows and redefine D, g and B, which are 30-frame means.
- *Fix:* "eligible windows in which all 30 scoring frames are valid; output frames 1–30, first two coordinates".

**3. "Host small-cell suppression" names a rule the host does not define for these quantities.**
- *Passage:* "Emit…" paragraph.
- *Source:* C02 §4 defers to "a site's small-cell rule". C01's 30-window and 5-day threshold attaches to specific tables (§11.5, §11.8, §11.18), and full-set contrasts have none (§1.6).
- *Consequence:* Under one reading nothing is suppressed. Under another, L or the switch split could be withheld by a threshold on windows or days that the action-level statistic never used. That decides whether a confirmatory reading is printed.
- *Fix:* State which S2 cells, if any, are subject to a rule, in what unit, and that the primary L, K and p are not.

**4. Failure scope and seed completeness are under-specified.**
- *Passage:* "A module failure leaves host endpoints under their own rules… mark affected quantities unavailable."
- *Source:* C04 `Seed.add` raises on any non-finite input, duplicate window or bound violation, which aborts that seed. C02 §2 defines S2's interpretable seeds as all three, with no two-of-three rule. C04 `site_summary` would form a mean from two supplied seeds.
- *Consequence:* A single bad window can remove a seed. An adapter passing the survivors would print a two-seed "site" reading that the addendum does not define. An uncaught exception could also interrupt host scoring.
- *Fix:* State that the hook is exception-isolated from host scoring, that fewer than three completed seeds makes the site reading unavailable (seed rows may be printed), and that no window is dropped to rescue a seed.

**5. Outputs are listed by category, not by schema.**
- *Passage:* "Emit…" list; "authorized output boundary"; "registered precision".
- *Source:* C02 §5 requires the amendment to add "the needed ledger fields and outputs". C03's file names are dry-run artifacts. C01 §9.9 leaves retention to 7b.
- *Consequence:* What may leave the protected process is undefined. Examples are the band-D minimum and maximum (single-action values) and the per-seed draw-sequence digest C05 A3 recommends. No precision is "registered" for held-out, and the ±1 mm strict cuts depend on it.
- *Fix:* Incorporate C03's per-seed and site structure by reference as the permitted set, add the draw-sequence digest, and replace "registered precision" with "precision fixed at 7b (item 8)".

**6. Revision log and section mapping are incomplete, and the header conflicts with the body.**
- *Passage:* "sections 1.5, 9.9, 11.14 and 11.21"; "This draft supplies the revision log entry"; header "Tier 1… Action: none".
- *Source:* C01 §11.14 requires a new version with a revision log.
- *Gap:* No section-by-section insertion text is given. Nothing is identified as changing in §11.21, and item 9 is absent from the table. "Action: none" contradicts both Tier 1 and the draft disposition.
- *Fix:* Give the inserted text per section or state "no change to §11.21; S2 uses its key and mask receipts unchanged". Add an explicit sentence that no host endpoint, band, weight, reporting order or sealed item changes. Correct the header.

**7. Interval and "p" labelling against the host's wording regime.**
- *Passage:* "window-cluster intervals"; "L/K/p".
- *Source:* C01 §4.1 closes formal inference, forbids p-values and does not call bands confidence intervals. C01 §1.3 limits claims to these recordings. C02 §3.7 makes the intervals descriptive, with no effect on readings. C05 A4 judged compatibility on the premise of no new intervals, which v0.10 has superseded.
- *Consequence:* An unlabelled 95% interval resampled over windows, ignoring vehicle-day and vehicle-ID dependence, could be read as inferential and as stronger than the host's bands. An unlabelled "p" could be read as a p-value.
- *Fix:* State that the intervals are descriptive window-resampling percentiles, not confidence intervals and not day-clustered. State that p is a proportion printed with C02's fixed caveat, and that "confirmed" is a point-value reading on these recordings only.

**Smaller points:**
- **Non-finite speed.** The supplied records do not say how a window with non-finite anchor speed (C01 §11.8) enters `speed_tier` and the mechanism pool. Declare it an empty pool or cite the bound code.
- **Precedence.** State the order C02, then C03, then C04, with C02 §1 reference files governing definitions.
- **Seed identities.** C01 names systems only by order. The three seed numbers are stated for AutoBot nuPlan only in C02 §0. Bind the system-to-seed mapping and the `seed_no` used by `cl240_core.stream`.
- **Unsupplied ruling.** The 12:31 ruling approving the anchor reads is cited (C02 §7.3) but not supplied.

## Execution-order consequence

C02 §5 requires the Wayformer plan revision for S3 and S4 to be timestamped before the earlier of the AutoBot held-out reveal and the first Wayformer label. The S2 join is therefore a deadline for another site's pre-registration. Add a 7b check that this revision is frozen, or record explicitly that S3 will lose that status.

## What the supplied evidence can verify

- **Verifiable now.**
  - The draft's statistics and tiers agree with C02 and C04.
  - C02 cites the host digest `7393…de87`, consistent with the draft and C05.
  - C06 shows anchor step 2 passed: 2,744 scalars identical, integer L checks, zero bound violations, and three logged reads.
- **Not verifiable.**
  - All file hashes.
  - The freeze of C02.
  - The identity of the bound spec and module.
  - Gate-call counts and the truth-not-persisted claim.
  - Any held-out ledger, reader or coordinate-frame record (C02 §8 lists these as unverified).

C06 also shows two things that bear on reading S2:
- With no g = 0, TV_own equals L identically, so it is not independent evidence.
- Development L is driven by non-switching deletions (about 94% of actions, L ≈ 0.96–0.97, against 0.17–0.21 when the best mode switches). The switch share is the first quantity to inspect at S2. It is already a registered output.

## Evidence for the later 7b gate (not a freeze blocker)

- **Item 8.** The chosen ledger format (`full`, or six-mode xy30 plus six probabilities), dtype, mode order, action keys including replacement rows and `L_w`, storage and protected-memory measurements, and the release record confirming the heading-aligned frame (C02 §1.2).
- **Item 10.** Identity and digests of the actual held-out reader, hook, donor adapter and aggregator. Synthetic end-to-end evidence through that entry with three ledgers should cover:
  - a non-finite window and a bound-violation raise;
  - a failed seed and a seed with zero losses;
  - g = 0 and g = B edges, and exact D = ±1 mm;
  - empty pools and non-finite speed;
  - misaligned window IDs (interval null);
  - exception isolation and no automatic re-read.

  The frozen addendum's anchor step 1 and step 2 receipts should be attached as separate development evidence.
- **Item 11.** A sequence record showing M2 maps sealed before the join and mechanism draws generated inside it, with a post-join draw digest. It should also show that no mechanism output feeds policy, strata or support.
- **Items 12–13.** The no-read and no-list declaration, and approval naming the exact digest set, including the frozen amendment and the frozen addendum.

END OF REVIEW