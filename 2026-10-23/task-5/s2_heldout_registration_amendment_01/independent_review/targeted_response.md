# Re-review: S2 Amendment 01 (draft r3), AutoBot nuPlan held-out

## Disposition

**Freeze after four wording edits and a diff check; no further scientific review is needed.** r3 closes the two material issues from the earlier review (addendum status and the 30-frame population) and most of the others. I found no new error in the statistics, thresholds, population, donor rule or sealing order. One new clause on withholding outputs is a material defect, and a few smaller items persist.

## New records

| Record | Authority | Limits |
|---|---|---|
| C07, freeze record | Lists the bytes frozen at push 59: addendum v0.10, spec v1, `cl485_core.py`, its test file, and the imported `cl474_core.py` and `cl240_core.py`. Records the lead's approval and that anchor step 1 passed. | Takes effect only on publication. It cites no scientific check of the v0.10 bytes. It says each site adapter must be bound in that site's release record before the read. |
| C08, push-59 completion | Reviewer-verified commit `0da8f33a…`, 2026-11-22 15:26:06 +0800, 12/12 checksums OK. | It checks the push contents, not the science. |

## Earlier issues

| # | Earlier issue | Status in r3 |
|---|---|---|
| 1 | Addendum called frozen without evidence | **Resolved.** The digests r3 claims for C02, C03 and C04 match C07, and C07's digest prefix matches C08. The frozen bytes are the candidate bytes, so the "not frozen" header in C02 is a drafting-time state. C06's reads (15:35 onward) follow the freeze. |
| 2 | "All valid scoring frames 1 through 30" | **Resolved.** r3 requires all 30 frames valid per window and names protocol frames 21–50 (C01 §1.1; C02 §1.1). |
| 3 | Undefined "host small-cell suppression" | **Resolved in substance.** No 30-window/5-day threshold applies to L, K, p or their registered variants, and §11.5 is confined to host tables. One plain sentence that S2 has no small-cell rule would be cleaner. |
| 4 | Failure scope and seed completeness | **Resolved.** The hook is exception-isolated, fewer than three seeds makes the site reading unavailable, and no window is dropped or seeds recombined. This overrides the two-seed mean that C04 `site_summary` would form. |
| 5 | Outputs by category, "registered precision" | **Mostly resolved.** The schema is tied to C02 §§2–4 and C03, precision moves to 7b item 8, and the draw digest is retained. See the new defect below. |
| 6 | Revision log, section mapping, header | **Partly persists.** §11.21 is now stated as unchanged. The header still says "Action: none" beside a Tier 1 instruction to resolve before freeze. The no-change sentence covers endpoints, reporting order and policy choices but not bands, weights or sealed items. No per-section insertion text is given. |
| 7 | Interval and "p" labelling | **Resolved.** Intervals are descriptive, p is a proportion with the fixed caveat, and confirmation is a point-value reading on these recordings. Adding "not confidence intervals and not day-clustered" would match C01 §4.1 exactly. |
| – | Non-finite speed | **Deferred acceptably.** r3 uses the hash-bound `cl240_core` functions verbatim and tests the edge case at 7b. The behaviour cannot be checked here because that file is not supplied. It affects only the descriptive donor entry, not L, K or p. |
| – | Precedence among C02, C03, C04 | **Persists.** The three are named as normative without an order. State that C02 governs, then C03, then C04. |
| – | System-to-seed mapping | **Resolved**, by binding at 7b with stream ordinals 1/2/3 (consistent with C05 A3). |
| – | S3/S4 timestamp deadline | **Resolved**, by attaching it to host item 5. Replace "reconcile… against" with C02 §5's "time-stamped before the earlier of". |
| – | 12:31 ruling | **Still not supplied.** C07 repeats the citation. This is a gap in the evidence, not an amendment defect. |

## Newly introduced material defect

**The withholding clause conflicts with the addendum's reporting obligation.**
- *Passage:* "Withhold any field whose release is unresolved and record why."
- *Source:* C02 §4 requires every site row to be printed whatever its outcome, and C02 §2 says all sites are reported.
- *Consequence:* As written, the clause is not limited to before access. A primary L, K or p whose release was left "unresolved" could be withheld after the join. That would turn a registered confirmatory reading into a discretionary one, despite the guard against using observed values.
- *Fix:* Require that release of every registered C02 §§2–4 output be resolved in the 7b approval. Make an unresolved registered field a bar to access, not a ground for withholding. Limit withholding to fields beyond the registered set.

## Smaller new points

- **C02 §7.4.** r3 says §7.4 "gives no separate per-seed access at S2". The literal text is "one authorized label access per site and seed". Reword as: the host's single join (C01 §1.5; C02 §5) governs at S2, and §7.4 authorises no additional access.
- **"Taipei time".** The records say UTC+08:00. Use that.
- **Donor stream index.** The draw stream is indexed by window order k (C05 A3). Add the held-out window sort order to the pre-access bindings.
- **Bootstrap index.** C03 fixes the bootstrap site index for S2 as 2. Incorporate it by reference, or list it in item 10.
- **Disclosure section.** The disclosure is in C02 §6, not §4.

## Residual uncertainties

- **Scientific check of v0.10.** C02 makes binding conditional on a scientific check. The supplied records show the check of v0.8 and its corrections, but no check receipt for the v0.10 bytes. C07 also records approval at 14:46 while C02 was written 14:44–14:47; the push-59 dispatch approval covers the exact bytes. A one-line citation of the check receipt would close this.
- **Hashes.** None can be recomputed from supplied text. Only cross-record consistency is verified. The digests r3 claims for C05 and C06 have no second source.
- **CL490 scripts.** C06's seven scripts are still not tied to the `cl488` files.

## Changes before freeze

1. Fix the withholding clause as above.
2. Correct the header ("Action: none") and extend the no-change sentence to bands, weights and sealed items.
3. State the precedence order C02, then C03, then C04.
4. Reword the §7.4 sentence and the item-5 timing, and replace "Taipei time".

## Evidence for the 7b gate

The earlier list stands, with these additions:
- **Item 8.** The resolved release schema, with every registered field cleared.
- **Item 10.** The S2 adapter and its specification bound in the site's release record, as C07 requires. Synthetic evidence should also cover the non-finite speed case under the verbatim `cl240_core` code, held-out window ordering for the donor stream, and site index 2.
- **Item 5.** The Wayformer revision's freeze timestamp, shown to precede the join.
- **Addendum status.** The check receipt for v0.10, if not already cited at freeze.

END OF REVIEW