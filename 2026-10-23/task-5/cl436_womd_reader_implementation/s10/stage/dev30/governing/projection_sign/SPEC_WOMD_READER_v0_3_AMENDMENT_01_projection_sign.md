# WOMD reader specification v0.3, amendment 01 (draft): projection–sign outputs of site S1

**Draft, not frozen.** This file amends `SPEC_WOMD_READER_v0_3.md` (SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`) without changing it. It has three parts: new rows, output classes, and the suppression rule with the new fields it covers.

Definitions come from the frozen projection–sign registration and are not restated here:

| Short name | File | SHA-256 |
|---|---|---|
| FR | `FREEZE_RECORD_PROJECTION_SIGN_v0_10.md` | `3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf` |
| PS | `ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md` | `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` |
| IS | `IMPLEMENTATION_SPEC_v1.md` | `fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c` |

Rows 001–272 of v0.3 are unchanged.

## 1 New rows

The population of every row is the final scenes of the seed (PS §1.1). Primary actions are those with `a_type == 1`. Field paths are relative to `seed/<seed>/PROJECTION_SIGN.json` for rows 273–281 and 285, and to `joint/PROJECTION_SIGN.json` for rows 282–284.

| ID | Source | Quantity | Fields | Missing rule |
|---|---|---|---|---|
| 273 · S1 · L | PS §2 | Loss-side sign agreement, with numerator and denominator | `point/primary/{L, loss_hits, losses}` | NA with no action below −1 mm; the zero count is kept |
| 274 · S1 · K | PS §3.1 | Bound-certified share, with numerator and denominator | `point/primary/{K, certified, actions}` | NA with a zero denominator |
| 275 · S1 · p | PS §3.2 | Sign agreement on actions with absolute gain above 1 mm | `point/primary/{p, agreement_hits}` | NA with a zero denominator |
| 276 · S1 · Split | PS §3.3 | L, K and p within switched and within not-switched actions | `point/variants/{switch, stay}` | As rows 273–275 |
| 277 · S1 · Top-1 | PS §3.4 | L, K and p with the probability winner | `point/variants/top1` | As rows 273–275 |
| 278 · S1 · Bound | PS §3.1; IS | D in the band, B, the count of g = 0, the count of zero-error (window, time step) pairs, the gain-side check, the largest bound excess | `point/{band_D_mm, B_mm, g_zero, zero_error_time_pairs, gain_side, max_bound_violation_mm, contributing_windows}` | Empty distributions have n = 0 and null statistics |
| 279 · S1 · Donor | PS §3.5, §5 | Three-sign counts, their differences and TV for own and donor directions on the same support; empty-pool count; count of windows | `point/donor`, `point/{empty_pool_windows, windows}` | An empty pool adds nothing to this entry and keeps its actions in rows 273–278; NA with a missing class |
| 280 · S1 · Companion | PS §3.6; IS | `Group.finish` fields for three methods by three action groups | `companion` | Donor fields use supported windows only |
| 281 · S1 · Intervals | PS §3.7; IS, `site_index = 1` | Descriptive 95% intervals for L, K, p, TV_own, TV_donor, and the 1,000 aggregate replicate values needed for the site interval | `intervals`, `replicates` | An interval requires every replicate to be defined |
| 282 · S1 · Site value | PS §2, §3, §5 | Equal-seed means over gate passers, intervals averaged by replicate index, and the range of seed K | `site/{mean, companion_mean, intervals, K_seed_range}` | At least two passers; NA when a component is NA, suppressed or failed |
| 283 · S1 · Reading | PS §2, §4, §5 | Tier by exact arithmetic, reading text, sentence B clause, seed qualifier, two-of-three label, reason for an unavailable reading | `site/{tier, reading_text, sentence_B_clause, seed_qualifier, qualifier_text, label, reason}` | No reading below two passers |
| 284 · S1 · Seeds | PS §5, §6 | Each passer's rows 273–281 without replicates; `archived, not interpreted` without values for a failed gate; the added disclosure | `seeds`, `analysis_status`, `gates`, `passing`, `disclosure` | A gate value of NA is a fail |
| 285 · S1 · Status | PS §5, §7.4 | Completion or failure of this analysis, bounded stage and category, donor-sequence digests recorded by item 12 and by the hook, binding digests | `status`, `failure`, `donor_sequence`, `bindings`, `order_sha256`, `bootstrap_order_sha256` | Unequal donor digests or any exception give a failed state for this analysis. The other rows of the reader are not affected. No second read |

`zero_error_time_pairs` is the serialized name of `zero_error_window_frames` in `cl485_core.py`. It is one aggregate count. The v0.3 serializer reserves the original word for frame-indexed arrays.

## 2 Output classes

| File | Class | Content | Earliest reader |
|---|---|---|---|
| `seed/<seed>/PROJECTION_SIGN.json` | G, with K | Seed aggregates of rows 273–281 and 285. The replicate values are seed aggregates under resampling and are G. K covers digests only | Joint consumer on 241, through the seed's digest manifest |
| `seed/<seed>/PROJECTION_SIGN_FAILURE.json` | G, with K | Row 285 only, when the file above cannot be written | Joint consumer on 241 |
| `joint/PROJECTION_SIGN.json` | Cross-seed reading: G, with K and the gate states of class L | Rows 282–285 | Aggregate export, after the joint manifest |
| `joint/PROJECTION_SIGN_FAILURE.json` | Cross-seed reading: G, with K | Row 285 only, when the file above cannot be written | Aggregate export |

None of these files holds a scenario identifier or a value keyed by window or by action. The cross-seed files do not carry replicate values. The replicate values stay on 241.

## 3 Suppression

The rule is that of v0.3 (Files written, "Forbidden"), unchanged: count distinct supporting scenes before any writer; at 4 or fewer, a report cell keeps only identifying and suppression metadata and its count. For a support of zero, integer zero counts are kept, as IS requires. The support of each new field is recorded under `support`, and each suppressed cell under `suppressed`.

| New fields | Distinct supporting scenes |
|---|---|
| L, `loss_hits`, `losses`; interval and replicates of L | Scenes with a primary action below −1 mm in that cell (all, switched, not switched, Top-1) |
| K, p, `certified`, `actions`, `agreement_hits`; their intervals and replicates | Scenes with a primary action of absolute gain above 1 mm in that cell |
| `band_D_mm` statistics; its n is kept | Scenes with an action in the band |
| `B_mm` statistics (its n is kept), `g_zero`, `zero_error_time_pairs` | Scenes contributing a primary action of absolute gain above 1 mm |
| `gain_side` | Scenes with a primary action above 1 mm |
| `max_bound_violation_mm` | Scenes with a deletion |
| Sign counts of each gain or loss class, own and donor | Donor-supported scenes with an action of that class |
| Δ and TV, own and donor; their intervals and replicates | The smaller support of the two classes |
| Companion `switch_rate`, `top_agreement`, `pooled`, `magnitude_motion`, `sign_motion` | Scenes with an action in the group |
| Companion correlation means and quantiles; their counts are kept | Scenes with a defined correlation |
| Companion `hit` and `majority` | Scenes in that sign cell |
| Companion `donor` | Donor-supported scenes in that sign cell |
| Every site field | Suppressed when the same field is suppressed for any seed in the mean. Seeds are never counted as scenes. A dependent reading gives the reason only |
