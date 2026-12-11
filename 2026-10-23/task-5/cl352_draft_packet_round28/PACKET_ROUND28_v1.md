# Round 28 consultation · Which window counts should permit the cross-seed tables to be written?

**Decision open at 19:16 on 19 November 2026 (UTC+8).** The lead requested outside views before setting three inclusive count ranges for the nuPlan development noise control. No range had been set. Dispatch of the truth stage is waiting for that decision. The signed code freeze records zero real truth-stage accesses.

## What one comparison measures

The three target model seeds are 20261006, 20261007 and 20261008. Each is compared with itself at two perturbation amplitudes, 0.01 m and 0.1 m, giving six comparisons. Within each comparison, s means the original inputs and t the retest inputs. On the retest side, each surrounding object’s valid history positions are shifted together by the specified distance in a sampled direction. The ego vehicle and observed future stay fixed. The same perturbed object histories are used for every action in that window.

Each side has a native forecast (S0) and forecasts after replacing one input object with one outside candidate. A window is replaceable if it has L ≥ 1 outside candidates, giving 14L legal swaps. J is the mean distance between the highest-probability ego forecast and the observed ego positions over the first 30 scored frames, in millimetres. Each swap’s signed gain D equals that side’s native J minus its J after the swap. The two sides use their own native baselines. The hindsight choice on a side is the swap with largest strictly positive D. If none qualifies it abstains. Ties are resolved by outgoing slot and then incoming object ID in byte order.

## What the writer emits

For each nonempty group below the CSV contains five window-equal statistics: minimum, 25th percentile, median, 75th percentile and maximum. Each contributing window supplies one scalar. NumPy linear quantiles (type 7) interpolate between adjacent sorted observations at zero-based position (n − 1)p, where n is the window count and p is 0, 0.25, 0.5, 0.75 or 1. Empty input produces five blank values. The table also reports valid and excluded window and day counts relative to its selection.

| Count checked | Windows and quantity in the five-number summary |
|---|---|
| `rho_D` (Table 2) | Keep replaceable windows with a defined correlation. In each, rank the aligned 14L swap gains separately on s and t, using average ranks for ties, then compute Spearman correlation across the swaps. It is unitless. Fewer than two paired gains or a constant vector on either side gives an undefined correlation. The table also gives the mean of valid correlations, averaging within recordings, then within vehicle-days, then across days. |
| `st` (Table 4) | Keep windows in which s chose a swap. Record t’s signed D in mm for that same swap. A negative destination gain stays in the distribution. Whether t chose a swap has no bearing on admission. |
| `ts` (Table 4) | Keep windows in which t chose a swap. Record s’s signed D in mm for that swap, including a loss. Here the decision to abstain is t’s. |

Table 4 also counts directional gains above +m, within [−m,+m], below −m, and exactly on either boundary (m ≈ 3.24955 mm). It writes no separate quantiles within those classes. Over **all 2,915 scored windows**, including those with no legal swap, it reports the median, window-equal mean and day-equal mean of `absdJ0`, the absolute difference in the two native J values in mm. That median has no separate count guard. Table 1 correlates the sides’ best nonnegative swap gains across windows, on replaceable and all-window supports. Table 3 reports transfer means over all windows with source abstentions at zero, their nominal bands, destination headroom and ratios. Table 4 also reports agreement and joint-abstention counts and deletion-transfer summaries. These all-window transfer means use a different denominator from the `st` and `ts` distributions.

## Where the values go and what the rule protects

The executor runs the writer on server 241. Its standard per-window file has window identifiers, the two native errors, `absdJ0`, correlations, chosen actions and transfer gains. It and the per-action scoring files stay on 241. The writer places its four aggregate tables, window file, checks and band data in staging. After verification the wrapper copies the set and adds provenance. The desktop controller retrieves the approved aggregate report on success or the stop report on failure, and records access acknowledgments. The permitted local experimental values are aggregates only. The individual records and staging tables are not desktop deliverables.

The frozen rule forbids writing truth coordinates, frame-by-frame error vectors or quantiles of cells with very few windows anywhere, including server staging, temporary files, logs and SSH output. Keeping a file on 241 does not exempt it. Entry 39, note 2 of the development truth-access log records four earlier T1 cells with two or four windows. Its words were “这几格的 q10 / q25 / q75 / q90 足以反解出每个窗口在 t = 10、20、30 的 u_x” (“the q10, q25, q75 and q90 of these cells suffice to reconstruct each window’s u_x at t = 10, 20 and 30”). Here u_x was the observed x coordinate minus a label-free extrapolation. The aggregate file existed on 241 and locally. The report omitted those cells’ quantiles, and the note left removal from the files for review.

For CL152, a separate description writer, the executor counts two quantile populations in memory: windows with a valid boundary swap, and windows whose best positive swap switches the top-ranked forecast mode. Either count at four or fewer stops the description before writing or opening truth for that role. For CL168, execution specification v0.3, line 143, instead requires an authorized decision before writing if support is barred or its permissibility is uncertain. It expressly forbids the executor from choosing its own small-cell cutoff.

Under type 7, extrema are exact observed window statistics for every nonempty group. A singleton yields the same value five times. With odd n the median is also an observed value. With five windows the five reported positions are exactly the five ordered observations. With four, the extrema and interpolated quartiles determine both interior values. With larger groups the five summaries need not determine the entire sorted list, but both extreme values remain exact. Reconstructing a list of values, assigning a value to an identified window, and recovering a coordinate from a derived gain or correlation are distinct disclosures. The quantile rows carry counts and direction. The per-window file on 241 carries identifiers.

## Historical counts and the point at which a run stops

The unperturbed comparisons below used 2,915 windows, of which 2,455 were replaceable. The counts are numbers of windows, with the first-named seed as s. REPORT_CL183.md gives the three pairs in Table 2 (line 47) and the directional Table 4 supports (lines 71 and 83). REPORT_CL168.md independently lists the last pair at lines 65 and 99–100. These are aggregate source counts, with no estimated interval.

| Original pair (s, t) | `rho_D` | `st` | `ts` |
|---|---:|---:|---:|
| 20261006, 20261007 | 2,455 | 2,455 | 2,454 |
| 20261006, 20261008 | 2,455 | 2,455 | 2,455 |
| 20261007, 20261008 | 2,455 | 2,454 | 2,455 |

All three new counts are between zero and 2,455 on this roster. The historical source counts bear directly on `st`, because an unchanged original source chooses the same action across both amplitudes when the window and action identities match. The historical pairs used a different destination from the retest. They do not supply the retest-side `ts` or the new paired `rho_D` counts. The frozen guard determines the actual three counts together in memory from the scored inputs, after both truth accesses for that comparison.

First come A1, A2 and A3, one truth access per seed for the two search controls on 2,455 replaceable windows. Next come the retests in seed order 20261006, 20261007, 20261008, with 0.01 m before 0.1 m within each seed. For each of the six in turn: B scores 2,915 windows, C reads the same 2,915 to produce the description tables, then CL168 checks the three counts before creating any CL168 file for that comparison. CL168 itself makes no additional truth access. The successful sequence uses 15 accesses. At the guard for comparison i, precisely 3 + 2i accesses have already occurred if every preceding role completed: five at the first guard and 15 at the last.

The current binding supplies one authenticated authority and one [lower, upper] integer range per group, reused for all six comparisons. Both endpoints are included. Missing authority, missing bounds or any count outside its range stops the run before the wrapper starts. The check is all-or-nothing for that comparison. Changing either endpoint changes only admission. A permitted nonempty group still writes all five values, including minimum and maximum. At a CL168 guard stop, the completed B and C accesses and their products already exist. Earlier comparisons are retained, later roles do not run, and the executor records the stop and actual accesses. The truth run has no resume. Separate ranges by comparison would require changing the binding and guard to select them. Omitting or changing statistics would require changing the frozen writing path and a reviewed re-freeze before truth.

## Requested decision

Use at most **700 words for the complete reply**, including the two standing answers. Give the choices in order. A table is welcome for the bounds. Limit the reason for each choice to five sentences.

1. Give inclusive integer lower and upper bounds for each of `rho_D`, `st` and `ts`. Should the same three ranges apply to all six comparisons? If you choose different ranges, specify exactly where each applies. If no count can authorize a particular output under your reading of the rule, say so explicitly.

2. At each boundary you choose, what could a reader recover about an individual window from the five statistics, their population counts and the other files available to that reader? Explain how that supports your choices for the unitless correlations and signed gains.

3. Would a count guard alone meet the disclosure rule for these files? Compare the costs of keeping the frozen writer, stopping under your ranges, and any additional safeguard you propose. Identify what would change in staging or local reporting, what information would be lost, and any review, re-freeze or already-consumed accesses involved.

**Standing questions**

1. For each choice, which one fact absent from this packet would most change your answer, and how?
2. Which facts did you need and fail to find in the packet? List every one, or write “none”.
