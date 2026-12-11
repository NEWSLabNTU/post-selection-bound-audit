# Changes to the WOMD single-read reader specification, v0.1 to v0.2

Line references in this record refer to `SPEC_WOMD_READER_v0_1.md`. Quantity IDs refer to the specification table and remain stable for surviving rows.

## Independent review

| MUST | v0.1 lines | Before | After |
|---|---|---|---|
| 1 | 26 (applies to 216–258) | A five-annotator union implied a fixed panel. | Union all available labeler_results entries for the released scenario ID, with no padding or truncation. Count and exclude unresolved object IDs. |
| 2 | 39 | The investigation threshold could attach to probability error. | Report the probability maximum separately. Investigate a trajectory-coordinate maximum above 0.0001 m, including 0.001 m. |
| 3 | 49–50 | The coordinate read preceded the cached/failed split. | Inspect the 30 SDC validity bits on every pre-native candidate. Extract scoring xy only for cached survivors passing all 30 frames. |
| 4 | 67, 315–320, 414 | The weighted trajectory and weighted loss lacked explicit accumulation rules. | Use y_mix with float64 sum normalization and mode-order accumulation for 12b. Wrapper pw_ade uses math.fsum of stored probability times mode ADE. |
| 5 | 73, 148–149, 487 | Undefined-draw handling was open for H/E and Hcomb/E. | Use ordinary quantiles on all 2,000 quotients. A nonfinite draw makes that band NA. Preserve a finite point and the separate median and top-share reducers. |
| 6 | 77, 168–169, 171–173, 175–176, 178–180 | The general clamp instruction also covered the signed branch. | Keep signed U1 column maxima and U32 draw maxima on the original samples. Floor maxima at zero only for the abstaining branch before averaging and differencing. |
| 7 | 77, 230–231, 250–251, 254–255 | The annotation endpoint winner had no explicit tie order. | Use the first positive maximizing swap in row-major ledger order or the first maximizing slot for a positive legal deletion. Count abstentions otherwise. |
| 8 | 79, 295–298, 301–304 | Empty donor pools could remove scenes from sign and rotation. | Both transforms include all final scenes, including swap zero at L=0. Only the donor numerator omits an empty pool. Pool the resulting seed ratios. |
| 9 | 83, 344–348 | The pre-grid forced-off rule was explicit only for N6. | Build P6 from finite replaceable inner scores. Force off using the arm-specific zero direction/norm before building the grid. N1–N4 otherwise gate on original norm and N5 on longitudinal norm. All inner scenes remain in U and act rate. |
| 10 | 83, 349, 353 | The selected-row increment could be reconstructed by subtracting the baseline from a rounded total. | Use the selected inner N6 row’s stored U* and direct gated correction gains, zero-extended to every inner scene. Use their sample SE and compare U≥U*−SE without tolerance. |
| 11 | 87, 125–127, after 397 | The prose required disclosures without a paper-output row. | Row 270 emits eight ID/text records in source order. The eight frozen English strings are reproduced alongside their source lines. |
| 12 | 123, 374–375, 378, 381, 493 | The categorical rows had no explicit field for the pending ruling. | Open 8 retains only the single binary hit/miss for P9 and P10.1–P12.1. Preserve the observed W2 category and probability and keep the other components independent. |
| 13 | 123, 387–397, 492 | The incomplete-support convention was unnamed in the event and tally fields. | Open 7 retains the status and tally contribution for empty or undecidable support. A finite applicable miss decides the event. Keep all ten entries visible. |
| 14 | 127, 135, 258, after 397 | Final L categories and base population and exposure lacked explicit report entries. | Row 268 counts L=0, L≥2 and L≥32 in the per-seed final census. Row 269 reports raw and retained scenes, exclusions by reason, training targets and optimizer updates from bound receipts. The 36,854 training-ego records are a distinct 12b denominator. |
| 15 | 146–147, 486 | A missing boundary could be excluded or assigned zero. | Use signed and absolute gains only when both CL152 endpoints are identified. Count exclusions including L=0. Compute means and draws on the defined support. |
| 16 | 52, 155, 488 | An optional scaled comparison had no formal reference for seed 20261006. | Retire row 025. Compute each seed’s native error and the paired CV gate. The formal run has no WOMD/nuPlan native-error ratio. |
| 17 | 159–161 | The R² exclusion could also remove the three RMS errors. | Keep interaction, row-only and column-only RMS on every L≥2 table, including computed zeros on constant tables. |
| 18 | 165–166 | Two holdout indicators had counts only. | Add the indicator means and F95 bands over all L≥2 scenes. An unavailable split counts zero for the zero-held-out-SST indicator. |
| 19 | 195 | T4 threshold equality used the unrelated missing boundary-swap rule. | Count exact absolute destination gain equal to m_mm for non-abstaining source winners. An empty selection contributes count zero. |
| 20 | 234, 256, 489 | The signed grade referred generically to an open veto. | Open 4 retains the final grade after a numerical positive: the criterion for enrichment at both extremes awaits adjudication. The numerical test and the independent magnitude grade remain reportable. |
| 21 | 332–338, 368, 491 | The high-speed small-cell rule blocked P3 without settling its literal result. | With ≥2 passers, any passing evaluation or training high-speed cell ≤4 gives NA for the direction reading and P3, with counts. With <2 passers the forecast is 不适用. |
| 22 | 184–185 (source rows), 390, 396 | Two item-7 H Spearmans could supply B1. | Use row 054, H Spearman on L≥1 scenes, for both the B1 interval and the B1 operand of C1. |
| 23 | 405, 418, 494 | Physical legacy diagnostic files remained an open choice. | Recompute the B7, window_cross and CL176 per-window diagnostic views in joint RAM. Persist only the enumerated classes from A:557. |

## Lead dispositions of 2026-11-20

Each former Open item below now has a binding clause and a verbatim ruling under “Dispositions of 2026-11-20”, before the three remaining Open items (v0.1 lines 484–494). Dispatch lines refer to `DISPATCH_CODEX_REVISE_SPEC_WOMD_READER_v0_2b.md`.

| Former Open item | v0.1 lines | Before | After | Dispatch line |
|---|---|---|---|---|
| 1 | 146–147, 486 | Missing boundary endpoints had competing zero/exclusion readings. | Exclude and count missing endpoints. Point and resamples use defined scenes. | 30 |
| 2 | 73, 148–149, 487 | Two percentile reducers were possible. | Use ordinary quantiles on the complete vector of 2,000 H/E or Hcomb/E draws. A nonfinite draw makes the band NA. | 31 |
| 3 | 52, 155, 488 | Formal scope of the probe’s scaled E was open. | Report native E and the CV gate. The diagnostic ratio has no formal row. | 32 |
| 5 | 30, 332–333, 416, 452, 490 | The training computation and cross-seed provenance were unresolved. | Read mean and n at top1_e → P3=high → t30 in the manifest-bound TABLE_12B_<seed>.json (n=19,468). Compute E in seed RAM. Hand off the two means and separate counts, counts only for small cells. Cite the CL429 delivery and the 12:54 ruling. | 33 |
| 6 | 332–338, 368, 491 | The specific NA and general inapplicable status overlapped. | Apply seed census first. Too few passers gives 不适用. With enough passers and any cell ≤4, give NA for direction and P3 and report counts. | 34 |
| 9 | 405, 418, 494 | Persistence of the historical per-window views was unresolved. | Keep the views in joint memory. Reconstruct per-window fits, ranks and decomposition terms from permitted inputs. | 35 |

## Registered outputs and document identifiers

| v0.1 lines | Before | After |
|---|---|---|
| 127 | Quantile fields were described generically. | Attach realized median, Q1 and Q3 to each applicable ordinary CL197 per-scene scalar row. Only the six registered medians receive median bands. |
| 181, 236 | The best-swap comparator and outgoing uniform complement lacked an explicit row binding or endpoint transform. | Reuse H from row 010 and give the outgoing uniform baseline interval as [1−upper, 1−lower]. |
| 123, after 397 | P1′ appeared only in prose. | Row 271 records the historical 0.50 forecast against the superseded baseline, its level and its unscored status. |
| 3, 155, 397, 498 | Version 0.1 had 267 rows. | Version 0.2 has 270. Retire row 025 and append rows 268–271 for the L census, base population/exposure, disclosures and P1′. |

## Full-text comparison

From the output directory, the comparison command was

```powershell
git -c core.autocrlf=false diff --no-index --no-ext-diff --unified=0 -- SPEC_WOMD_READER_v0_1.md SPEC_WOMD_READER_v0_2.md
```

The full-text comparison shows no other difference.
