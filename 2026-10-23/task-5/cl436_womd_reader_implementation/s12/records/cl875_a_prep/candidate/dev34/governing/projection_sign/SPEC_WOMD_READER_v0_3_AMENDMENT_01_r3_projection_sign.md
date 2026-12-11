# WOMD reader specification v0.3, amendment 01, revision 3 (draft): projection–sign outputs of site S1

**Draft, not frozen. It supersedes revision 2, `SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md` (SHA-256 `322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c`), which is kept unchanged.** It amends `SPEC_WOMD_READER_v0_3.md` (SHA-256 `6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`) without changing it. It has three parts: new rows, output classes with the closed field list of each file, and the suppression rule with the new fields it covers.

Changes from revision 2, all in section 3:

1. The n of `band_D_mm` and of `B_mm` counts actions, so it is suppressed with its cell: null at 1 to 4 supporting scenes, integer 0 at zero support.
2. The text says where the support of a companion group and of a companion correlation is recorded.

The rows, the output classes, the closed field list and the rule for site fields are those of revision 2.

Definitions come from the frozen projection–sign registration and are not restated here:

| Short name | File | SHA-256 |
|---|---|---|
| FR | `FREEZE_RECORD_PROJECTION_SIGN_v0_10.md` | `3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf` |
| PS | `ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md` | `3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b` |
| IS | `IMPLEMENTATION_SPEC_v1.md` | `fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c` |

Rows 001–272 of v0.3 are unchanged.

## 1 New rows

The population of every row is the final scenes of the seed (PS §1.1). Primary actions are those with `a_type == 1`. Field paths are relative to `seed/<seed>/PROJECTION_SIGN.json` for rows 273–281 and to `joint/PROJECTION_SIGN.json` for rows 282–284. Rows 285 and 286 apply to each file for which section 2 names them. Section 2.1 gives the complete paths of every file.

| ID | Source | Quantity | Fields | Missing rule |
|---|---|---|---|---|
| 273 · S1 · L | PS §2 | Loss-side sign agreement, with numerator and denominator | `point/primary/{L, loss_hits, losses}` | NA with no action below −1 mm; the zero count is kept |
| 274 · S1 · K | PS §3.1 | Bound-certified share, with numerator and denominator | `point/primary/{K, certified, actions}` | NA with a zero denominator |
| 275 · S1 · p | PS §3.2 | Sign agreement on actions with absolute gain above 1 mm | `point/primary/{p, agreement_hits}` | NA with a zero denominator |
| 276 · S1 · Split | PS §3.3 | L, K and p within switched and within not-switched actions | `point/variants/{switch, stay}` | As rows 273–275 |
| 277 · S1 · Top-1 | PS §3.4 | L, K and p with the probability winner | `point/variants/top1` | As rows 273–275 |
| 278 · S1 · Bound | PS §3.1; IS | D in the band, B, the count of g = 0, the count of zero-error (window, time step) pairs, the gain-side check, the largest bound excess | `point/{band_D_mm, B_mm, g_zero, zero_error_time_pairs, gain_side, max_bound_violation_mm, contributing_windows}` | Empty distributions have n = 0 and null statistics |
| 279 · S1 · Donor | PS §3.5, §5 | Three-sign counts, their differences and TV for own and donor directions on the same support; empty-pool count; count of windows | `point/donor`, `point/{empty_pool_windows, windows}` | An empty pool adds nothing to this entry and keeps its actions in rows 273–278; NA with a missing class |
| 280 · S1 · Companion | PS §3.6; IS | `Group.finish` fields for three methods by three action groups | `companion` | Donor fields use supported windows only; a small cell follows section 3 |
| 281 · S1 · Intervals | PS §3.7; IS, `site_index = 1` | Descriptive 95% intervals for L, K, p, TV_own, TV_donor, and the 1,000 aggregate replicate values needed for the site interval | `intervals`, `replicates` | An interval requires every replicate to be defined |
| 282 · S1 · Site value | PS §2, §3, §5 | Equal-seed means over gate passers, intervals averaged by replicate index and whether the seeds' window lists align, the range of seed K, the cells suppressed in any of those seeds | `site/{mean, companion_mean, intervals, windows_aligned, K_seed_range, suppressed}` | At least two passers; NA when a component is NA, suppressed or failed |
| 283 · S1 · Reading | PS §2, §4, §5 | Tier by exact arithmetic, reading text, sentence B clause, seed qualifier, two-of-three label on every combined block, reason for an unavailable reading | `site/{tier, reading_text, sentence_B_clause, seed_qualifier, qualifier_text, label, reason}` and the `label` inside each combined block | No reading below two passers |
| 284 · S1 · Seeds | PS §5, §6 | For each passer, its rows 273–281 without replicates, with its support, suppression record, donor-sequence digests and status; `archived, not interpreted` without values for a failed gate; status and bounded category for a failed analysis; gates, the passers and their number; the added disclosure | `seeds`, `analysis_status`, `gates`, `passing`, `n_passing`, `disclosure` | A gate value of NA is a fail |
| 285 · S1 · Status | PS §5, §7.4 | Completion or failure of this analysis, bounded stage and category, donor-sequence digests recorded by item 12 and by the hook, binding digests, order digests | `status`, `failure`, `donor_sequence`, `bindings`, `order_sha256`, `bootstrap_order_sha256`, as section 2.1 lists for each file | Unequal donor digests or any exception give a failed state for this analysis. The other rows of the reader are not affected. No second read |
| 286 · S1 · Identity | PS §1, §5; IS | Name of the analysis, seed, site index, digest of the final list | `analysis`, `seed`, `site_index`, `final_list_sha256`, as section 2.1 lists for each file | None |

`zero_error_time_pairs` is the serialized name of `zero_error_window_frames` in `cl485_core.py`. It is one aggregate count. The v0.3 serializer reserves the original word for frame-indexed arrays.

`bindings` holds digests only. The coordinate-system confirmation and the stage name are carried by the release identity (PS §1.2), not by these files.

## 2 Output classes

| File | Class | Content | Earliest reader |
|---|---|---|---|
| `seed/<seed>/PROJECTION_SIGN.json` | G, with K | Seed aggregates of rows 273–281, with rows 285–286. The replicate values are seed aggregates under resampling and are G. K covers identities and digests only | Joint consumer on 241, through the seed's digest manifest |
| `seed/<seed>/PROJECTION_SIGN_FAILURE.json` | G, with K | Rows 285–286 only, when the file above cannot be written or the module cannot be imported | Joint consumer on 241 |
| `joint/PROJECTION_SIGN.json` | Cross-seed reading: G, with K and the gate states of class L | Rows 282–286 | Aggregate export, after the joint manifest |
| `joint/PROJECTION_SIGN_FAILURE.json` | Cross-seed reading: G, with K | Rows 285–286 only, when the file above cannot be written or the module cannot be imported | Aggregate export |

None of these files holds a scenario identifier or a value keyed by window or by action. The cross-seed files do not carry replicate values. The replicate values stay on 241.

### 2.1 Closed field list

A path not listed here is not written. Notation:

- a path names a value that is a scalar, null or a list; an empty object also counts as a value. Lists hold scalars, nulls or lists only;
- `{a,b}` is one of the names; `<seed>` is one of the three seeds; `<cell>` is the name of a suppressed cell of section 3;
- `@name` stands for every path of that group, placed under what precedes it. A listed path need not occur in every state.

```fields
[group bindings]
{freeze_record_sha256,addendum_sha256,implementation_spec_sha256,reader_spec_amendment_sha256}
core_sha256/{frozen/cl485_core.py,frozen/cl474_core.py,cl298/cl240_core.py}
adapter_sha256/{womdr/projection_sign.py,womdr/projection_sign_joint.py}

[group donor_sequence]
{item12_sha256,hook_sha256,equal,draws}

[group point]
{primary,variants/switch,variants/stay,variants/top1}/{L,K,p,loss_hits,losses,certified,actions,agreement_hits}
donor/{own,donor}/{gain_sign_counts,loss_sign_counts,delta,TV}
{empty_pool_windows,windows,max_bound_violation_mm,g_zero,zero_error_time_pairs,contributing_windows}
gain_side/{hits,gains}
{band_D_mm,B_mm}/{n,min,q05,q25,median,mean,q75,q95,max}

[group companion]
{top1,min6,fixed6}/{replace,delete,legal_delete}/{actions,windows,top_windows,top_agreement,switch_rate,pooled,magnitude_motion,sign_motion}
{top1,min6,fixed6}/{replace,delete,legal_delete}/{pearson,spearman}/{mean,median,q05,q25,q75,q95,n,excluded,too_few,constant}
{top1,min6,fixed6}/{replace,delete,legal_delete}/sign/{0,1}/{all,stay,switch}/{actions,windows}
{top1,min6,fixed6}/{replace,delete,legal_delete}/sign/{0,1}/{all,stay,switch}/{action,window}/{hit,majority,donor}

[group intervals]
{L,K,p,TV_own,TV_donor}/{valid,na,interval,suppressed_small_cell}

[group support]
{primary_L,primary_Kp,gain,band,donor_gain,donor_loss,switch_L,switch_Kp,stay_L,stay_Kp,top1_L,top1_Kp,deletion}
companion/{top1,min6,fixed6}/{replace,delete,legal_delete}/{0,1}/{all,stay,switch}/{windows,donor_windows}

[file seed/<seed>/PROJECTION_SIGN.json]
{analysis,seed,site_index,status,failure,order_sha256,bootstrap_order_sha256,replicates,suppressed}
failure/{stage,category}
suppressed/<cell>
bindings/@bindings
donor_sequence/@donor_sequence
point/@point
companion/@companion
intervals/@intervals
support/@support

[file seed/<seed>/PROJECTION_SIGN_FAILURE.json]
{analysis,seed,status}
failure/{stage,category}

[file joint/PROJECTION_SIGN.json]
{analysis,status,passing,n_passing,disclosure,final_list_sha256}
gates/<seed>
analysis_status/<seed>/{status,category}
bindings/@bindings
seeds/<seed>/{status,category,suppressed}
seeds/<seed>/suppressed/<cell>
seeds/<seed>/donor_sequence/@donor_sequence
seeds/<seed>/point/@point
seeds/<seed>/companion/@companion
seeds/<seed>/intervals/@intervals
seeds/<seed>/support/@support
site/{mean,companion_mean,intervals,K_seed_range,tier,reading_text,sentence_B_clause,seed_qualifier,qualifier_text,label,reason,suppressed,windows_aligned}
site/mean/label
site/mean/@point
site/companion_mean/label
site/companion_mean/@companion
site/intervals/@intervals
site/intervals/{L,K,p,TV_own,TV_donor}/label
site/K_seed_range/{min,max,label}

[file joint/PROJECTION_SIGN_FAILURE.json]
{analysis,status}
failure/{stage,category}
```

## 3 Suppression

The rule is that of v0.3 (Files written, "Forbidden"), as the reader implements it for addendum cells (`writers.addendum_cell`), and never looser: count distinct supporting scenes before any writer; at 4 or fewer, a report cell keeps only identifying and suppression metadata and its count of supporting scenes. For a support of zero, integer zero-denominator counts are kept, as IS requires. The support of each new field is recorded under `support`, except that of a companion group and of a companion correlation: that is the count the companion table already keeps (`top_windows`, and the correlation's `n`). Each suppressed cell is recorded under `suppressed`. A suppressed leaf is null, so that a mean over it is null.

| New fields | Distinct supporting scenes |
|---|---|
| L, `loss_hits`, `losses`; interval and replicates of L | Scenes with a primary action below −1 mm in that cell (all, switched, not switched, Top-1) |
| K, p, `certified`, `actions`, `agreement_hits`; their intervals and replicates | Scenes with a primary action of absolute gain above 1 mm in that cell |
| `band_D_mm` statistics and its n, which counts actions: null at 1 to 4 scenes, 0 at zero | Scenes with an action in the band |
| `B_mm` statistics and its n (which counts actions: null at 1 to 4 scenes, 0 at zero), `g_zero`, `zero_error_time_pairs` | Scenes contributing a primary action of absolute gain above 1 mm |
| `gain_side` | Scenes with a primary action above 1 mm |
| `max_bound_violation_mm` | Scenes with a deletion |
| Sign counts of each gain or loss class, own and donor | Donor-supported scenes with an action of that class |
| Δ and TV, own and donor; their intervals and replicates | The smaller support of the two classes |
| Companion group: `actions`, `switch_rate`, `top_agreement`, `pooled`, `magnitude_motion`, `sign_motion`; also `windows`, which is withheld at zero support as well. Only `top_windows` remains, the group's count of supporting scenes | `top_windows`: scenes with an action in the group |
| Companion correlation: `mean`, `median`, all quantiles; also `excluded`, `too_few`, `constant`, which are withheld at zero support as well. Only `n` remains, the correlation's count of supporting scenes | `n`: scenes with a defined correlation |
| Companion sign cell: `actions`, `hit`, `majority`, `donor`. Only `windows` remains, the cell's count of supporting scenes | `windows`: scenes in that sign cell |
| Companion sign cell: `donor`, also where the cell itself is not small | Donor-supported scenes in that sign cell |
| Every site field | Suppressed when the same field is suppressed for any seed in the mean. Seeds are never counted as scenes. A dependent reading gives the reason only |
