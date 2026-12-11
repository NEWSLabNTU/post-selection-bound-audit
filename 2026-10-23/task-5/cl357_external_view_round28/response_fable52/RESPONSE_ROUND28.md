## 1. Ranges

Inclusive, and the same three ranges for all six comparisons, as the frozen binding requires.

| Group | Lower | Upper |
|---|---:|---:|
| `rho_D` | 20 | 2,455 |
| `st` | 20 | 2,455 |
| `ts` | 20 | 2,455 |

The upper bound is the roster maximum, so a higher count means a broken roster. Type 7 output reveals the whole sorted list at n ≤ 5, so C's "five or more" is not enough for `ts`; above that, n − 5 values stay free. At 20, fifteen stay free and all three interior positions (4.75, 9.5, 14.25) are interpolated. I did not tighten `st` to its known 2,455/2,454/2,455, because a one-window drift would end the run after 5–15 accesses with no disclosure gain. No count removes the exact minimum and maximum; I read the rule as allowing them because the same values, identified, are permitted on 241.

## 2. What each reader recovers

| Reader | Sees | At 2,455 | At 20 |
|---|---|---|---|
| Report only | Day-equal `rho_D` and `absdJ0` means, bands, `rho_D` valid and excluded counts, headroom correlation, same-action count. No five-number rows, no `st`/`ts` counts, no identifiers. | Nothing individual | Nothing individual; only that 2,435 replaceable windows lacked a defined correlation |
| Server records | All quantile rows with counts and direction, plus identified `rho_D`, `g_st`, `g_ts`, `absdJ0` | Every window's exact value | Same |
| Historical local copies plus report | Identified original-side errors, headrooms and choices, so `st` membership; the report's aggregates | No retest-side individual value | Same |

The server reader needs both sides' files and can then recompute everything before CL168 writes, so the quantile rows add nothing at either boundary. I assume the historical reader has no 241 access. If they saw the quantile rows without `window_cross.csv`, they could tie the extremes to known windows by rank, approximately at 0.01 m. I treat correlations and gains alike: both derive from 30-frame mean errors, so neither yields a coordinate, unlike entry 39's per-frame u_x. The correlation, being bounded and rank-based, carries less.

## 3. Is a count guard enough?

Yes for the small-cell quantile clause, and only that; the extrema and the identified `window_cross.csv` rest on the ADE-scalar permission instead. Keeping the frozen writer costs no re-freeze, loses no information and leaves staging and the report unchanged. A stop under my ranges forfeits 3 + 2i accesses (5 to 15), creates no CL168 file for that comparison, returns only the stop report and loses the all-three-seed deliverable. Dropping the extrema would need a reviewed re-freeze (possible now at zero accesses) and would lose table values that remain identified on 241. My one addition is that the authority confirm in writing, before dispatch, that the four derived scalars fall under that permission.

## Standing question 1

- **Choice 1:** the rule's numeric meaning of "very few windows". A stated cutoff N would replace 20 with N + 1; if exact extrema count as barred, no count authorizes the tables.
- **Choice 2:** who can read 241 and the local copies today. Overlap between those readers would make the historical row equal the server row.
- **Choice 3:** whether "standard ADE scalars" covers `rho_D` and the signed gains. If not, I would withhold dispatch for a re-freeze.

## Standing question 2: needed and not found

- The rule's cutoff for "very few windows", and whether exact extrema of large cells are barred.
- Whether `rho_D`, `g_st`, `g_ts` and `absdJ0` are permitted identified scalars.
- Any estimate of the retest-side `ts` and new `rho_D` counts.
- Whether the original side is re-scored and bitwise reproducible, so that `st` matches history.
- Who can read 241 staging, the published tables, the local copies and the predictions.
- The remaining truth-access budget, and whether a stopped run may be repeated.
- The outcome of the entry 39 file-removal review.
- Windows per day and city, for small-count day-equal means.
- The duration of a re-freeze review.