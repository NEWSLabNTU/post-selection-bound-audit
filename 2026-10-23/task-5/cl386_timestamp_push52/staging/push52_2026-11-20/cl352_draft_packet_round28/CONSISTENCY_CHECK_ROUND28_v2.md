# Round 28 v2 · Consistency check

One-based line numbers refer to PACKET_ROUND28_v2.md. Each passage below is paired with its sources. Notes distinguish observed counts, consequences of the code, and permissions that the source records do not establish.

## Packet line 1

> # Round 28 consultation · Which window counts should permit the cross-seed tables to be written?

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:18-25` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-43`

## Packet line 3

> **Decision open at 19:16 on 19 November 2026 (UTC+8).** The lead requested outside views before setting three inclusive count ranges for the nuPlan development noise control. No range had been set. Dispatch of the truth stage is waiting for that decision. The signed code freeze records zero real truth-stage accesses.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:45-47` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:3` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:185`

## Packet line 5

> ## What one comparison measures

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:5-7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:48`

## Packet line 7

> The three target model seeds are 20261006, 20261007 and 20261008. Each is compared with itself at two perturbation amplitudes, 0.01 m and 0.1 m, giving six comparisons. Within each comparison, s means the original inputs and t the retest inputs. On the retest side, each surrounding object’s valid history positions are shifted together by the specified distance in a sampled direction. The ego vehicle and observed future stay fixed. The same perturbed object histories are used for every action in that window. Directions are sampled uniformly and independently across objects. For a given window, object and amplitude, the same perturbation is used for all three model seeds.

`cl286_noise_controls_execution/amendment01/cl286_analysis.py:148` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:150` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-32` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:48` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:131` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:136` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:252-266` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:53` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:45`

## Packet line 9

> Each side has a native forecast (S0) and forecasts after replacing one input object with one outside candidate. A window is replaceable if it has L ≥ 1 outside candidates, giving 14L legal swaps. J is the mean distance between the highest-probability ego forecast and the observed ego positions over the first 30 scored frames, in millimetres. Each swap’s signed gain D equals that side’s native J minus its J after the swap. The two sides use their own native baselines. The hindsight choice on a side is the swap with largest strictly positive D. If none qualifies it abstains. Ties are resolved by outgoing slot and then incoming object ID in byte order.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:32` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:135-141` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:162-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:211-236` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:5` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-44` · `cl131_post_seed2_tools/tools/cl131/scoring.py:69-99`

The two directional counts use the choice on the source side only. The source action is chosen using the observed future.

## Packet line 11

> ## What the writer emits

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:285-322` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:329-385`

## Packet line 13

> For each nonempty group below the CSV contains five window-equal statistics: minimum, 25th percentile, median, 75th percentile and maximum. Each contributing window supplies one scalar. NumPy linear quantiles (type 7) interpolate between adjacent sorted observations at zero-based position (n − 1)p, where n is the window count and p is 0, 0.25, 0.5, 0.75 or 1. Empty input produces five blank values. The table also reports valid and excluded window and day counts relative to its selection.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:103-105` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:294-299` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:320-322` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:420-433` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49`

The formula describes the linear/type-7 rule named in the report. Empty inputs become None, formatted as empty CSV fields.

## Packet lines 15–19

> | Count checked | Windows and quantity in the five-number summary |
> |---|---|
> | `rho_D` (Table 2) | Keep replaceable windows with a defined correlation. In each, rank the aligned 14L swap gains separately on s and t, using average ranks for ties, then compute Spearman correlation across the swaps. It is unitless. Fewer than two paired gains or a constant vector on either side gives an undefined correlation. The table also gives the mean of valid correlations, averaging within recordings, then within vehicle-days, then across days. |
> | `st` (Table 4) | Keep windows in which s chose a swap. Record t’s signed D in mm for that same swap. A negative destination gain stays in the distribution. Whether t chose a swap has no bearing on admission. |
> | `ts` (Table 4) | Keep windows in which t chose a swap. Record s’s signed D in mm for that swap, including a loss. Here the decision to abstain is t’s. |

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84-100` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:211-246` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:304-308` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:329-351` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:358-368` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-240` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-44`

## Packet line 21

> Table 4 also counts directional gains above +m, within [−m,+m], below −m, and exactly on either boundary (m ≈ 3.24955 mm). It writes no separate quantiles within those classes. Over **all 2,915 scored windows**, including those with no legal swap, it reports the median, window-equal mean and day-equal mean of `absdJ0`, the absolute difference in the two native J values in mm. That median has no separate count guard.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:45` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:108-110` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:227-229` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:360-368` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:376-381` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:169` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100` · `cl350_review_cl286_amendment01/REVIEW_CODEX_CL286_AMENDMENT_01.md:107`

The extra median is actually written even though the registered native-error summary emphasizes the day-equal mean.

## Packet line 23

> Table 1 computes a window-equal Spearman correlation between the two sides’ swap headrooms H, first on replaceable windows and again on all windows. H is the larger of zero and the best swap gain D, and is zero when no swap exists. Ties receive average ranks.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84-100` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:329-339`

## Packet line 25

> For each direction, Table 3 averages the destination D at the source’s winning swap over all windows, assigning zero when the source abstains. It averages windows within each recording, recordings within each vehicle-day, and days equally. It gives the destination’s mean H on the same support and the transfer mean divided by that mean H. A zero denominator makes the ratio undefined. In the four CL168 tables, only the two directional transfer means receive nominal 98.75% city-stratified, day-level studentized resampling bands.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:232-237` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:304-318` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:325-326` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:345-351` · `cl152_seed2_oracle_descriptives/cl152_desc.py:277-294` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49`

## Packet line 27

> On replaceable windows, Table 4 counts identical non-abstaining swaps, joint abstentions, and the sum of those counts. Its deletion comparison selects the source’s best strictly positive D among 14 legal deletions, breaking ties by earliest slot. If no deletion qualifies, the source abstains. The table gives the all-window day-equal mean of destination D at that deletion, the destination’s mean deletion headroom (best deletion gain floored at zero), and their ratio, undefined for a zero denominator. A source abstention contributes zero transfer, and windows with L = 0 contribute zero to both means. These all-window means use different support and weighting from the `st` and `ts` distributions.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-193` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:227-248` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:304-308` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:325-326` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:352-375` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:382-385` · `cl152_seed2_oracle_descriptives/cl152_desc.py:277-284`

## Packet line 29

> ## Where the values go and what the rule protects

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:45-50` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:60-62`

## Packet line 31

> The rule expressly permits standard, identified per-window and per-action ADE scalars on server 241. The execution process reads both sides’ scoring records. Each action row links its window and action identifiers to J and D in mm, mode information and gain components. Each window row includes native J and swap headroom. A reader with both sides’ files can match the actions and recompute each window’s `rho_D`, the two directional gains and `absdJ0` before CL168 writes any quantiles.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:50` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl131_post_seed2_tools/tools/cl131/scoring.py:107-130` · `cl131_post_seed2_tools/tools/cl131/scoring.py:147-166` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-240` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:151-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:211-246`

## Packet line 33

> After admission, CL168 writes those individual quantities directly in `window_cross.csv` as `rho_D`, `g_st`, `g_ts` and `absdJ0`, alongside identifiers, headrooms, action choices and deletion quantities. That file, the four tables, band data and checks are written in staging on 241. A reconciliation failure at that point can leave the complete staging set there. It remains unofficial and the run stops. After successful checks, the wrapper copies the set, adds provenance and the execution process publishes the verified output on 241.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:455-471` · `cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:144-180` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:252-283` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:60-62`

## Packet line 35

> For CL286, per-window and per-action files stay on 241. On success the desktop controller retrieves `REPORT_CL286.md` and records access acknowledgments during the run. Its selected aggregates include day-equal means of valid `rho_D` and all-window `absdJ0`. It omits the three five-number distributions and the `absdJ0` median. On failure the controller retrieves `STOP_REPORT_CL286.md`.

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:216-221` · `cl286_noise_controls_execution/amendment01/cl286_controller.py:92-108` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:109-132` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:185-219` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:337-363` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:116-129`

The local-report conclusion follows from the quantities selected, rendered and fetched. The analysis helper also uses quantiles for resampled band endpoints (lines 116–129).

## Packet line 37

> For the original seed pairs, REPORT_CL168.md and REPORT_CL183.md document earlier local retrieval of identified `window_cross.csv` files. They contain original-window errors, headrooms, action choices and gains that can be joined by window ID. They predate the new retests. Historical delivery establishes a possible source of auxiliary information. Which readers can access those local copies today, the server records or any predictions is unknown.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:31-34` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:159` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:184-186` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:197-203` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:255-283`

The reports document historical delivery. They do not identify present-day readers or permissions.

## Packet line 39

> The frozen rule forbids writing truth coordinates, frame-by-frame error vectors or quantiles of cells with very few windows anywhere, including server staging, temporary files, logs and SSH output. Keeping a file on 241 does not exempt it. Entry 39, note 2 of the development truth-access log records four earlier T1 cells with two or four windows. Its words were “这几格的 q10 / q25 / q75 / q90 足以反解出每个窗口在 t = 10、20、30 的 u_x” (“the q10, q25, q75 and q90 of these cells suffice to reconstruct each window’s u_x at t = 10, 20 and 30”). Here u_x was the observed x coordinate minus a label-free extrapolation. The aggregate file existed on 241 and locally. The report omitted those cells’ quantiles, and the note left removal from the files for review.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:45-54` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:337`

Direct excerpt of note 2 with an English translation. It describes past handling of forecast-residual coordinates.

## Packet line 41

> After role B scores a retest, role C runs the CL152 description writer. It checks two groups before opening truth for C. The boundary swap replaces the last native non-ego slot with the nearest outside candidate having a valid anchor distance, provided the outgoing object’s anchor distance is also valid. CL152 summarizes the absolute value of this swap’s D, in mm. For windows where a best positive swap changes the top-ranked forecast mode, it summarizes the native forecast’s largest minus second-largest mode probability (unitless). Both distributions use the same five type-7 statistics. If either count is four or fewer, C stops before its truth read and description write.

`cl152_seed2_oracle_descriptives/cl152_desc.py:145-183` · `cl152_seed2_oracle_descriptives/cl152_desc.py:249-272` · `cl152_seed2_oracle_descriptives/cl152_desc.py:347-354` · `cl152_seed2_oracle_descriptives/cl152_desc.py:381-384` · `cl152_seed2_oracle_descriptives/cl152_desc.py:422-423` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:181-228` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:58-60` · `cl152_seed2_oracle_descriptives/cl152_desc.py:60` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:173-179`

The probability gap comes from the native forecast. Admission to that group depends on a positive gain measured against truth.

## Packet line 43

> By the time CL168 checks a comparison, C has also written the retest side’s identified `window_quantities.csv`, including native errors, headrooms, worst losses, winner and mode-switch indicators, probability margins and boundary-swap values. Every switching winner counted by C has a positive retest-side swap, so it is a member of `ts`. Passing C therefore implies `ts` ≥ 5 at any CL168 guard actually reached. CL168 still needs its own permission. Execution specification v0.3, line 143, requires a stop before writing if the group is barred or permission is uncertain, and forbids the executor from setting its own small-cell cutoff.

`cl152_seed2_oracle_descriptives/cl152_desc.py:249-272` · `cl152_seed2_oracle_descriptives/cl152_desc.py:422-423` · `cl152_seed2_oracle_descriptives/cl152_desc.py:478-482` · `cl152_seed2_oracle_descriptives/cl152_desc.py:584-596` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:201-228` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-249` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:173-179` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143`

This is a prerequisite imposed by the earlier description role, independent of the pending CL168 decision.

## Packet line 45

> Under type 7, extrema are exact observed window statistics for every nonempty group. A singleton yields the same value five times. With odd n the median is also an observed value. With five windows the five reported positions are exactly the five ordered observations. With four, the extrema and interpolated quartiles determine both interior values. With larger groups the five summaries need not determine the entire sorted list, but both extreme values remain exact. Reconstructing a list of values, assigning a value to an identified window, and recovering a coordinate from a derived gain or correlation are distinct disclosures. The quantile rows carry counts and direction. The per-window file on 241 carries identifiers.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84-105` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:285-299` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:320-322` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:44` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:337`

Mathematical implications of the output, not measured window values or a claim that any particular window was identified.

## Packet line 47

> ## Historical counts and the point at which a run stops

`cl168_cross_seed_s2_s3/REPORT_CL168.md:58-67` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-184`

## Packet line 49

> The unperturbed comparisons below used 2,915 windows, of which 2,455 were replaceable. The counts are numbers of windows, with the first-named seed as s. REPORT_CL183.md gives the three pairs in Table 2 (line 47) and the directional Table 4 supports (lines 71 and 83). REPORT_CL168.md independently lists the last pair at lines 65 and 99–100. These are aggregate source counts, with no estimated interval.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:29-47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:67-74` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83-85` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:27` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:58-65` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100`

## Packet lines 51–55

> | Original pair (s, t) | `rho_D` | `st` | `ts` |
> |---|---:|---:|---:|
> | 20261006, 20261007 | 2,455 | 2,455 | 2,454 |
> | 20261006, 20261008 | 2,455 | 2,455 | 2,455 |
> | 20261007, 20261008 | 2,455 | 2,454 | 2,455 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:34` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:45-47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:67-71` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:5` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:65` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:97-100`

Use the support columns on the directional class rows, not the number in any one gain class.

## Packet line 57

> As source, 20261006 chose a swap in 2,455 windows, 20261007 in 2,454, and 20261008 in 2,455 (REPORT_CL183.md, lines 71 and 83). In each new comparison, `st` counts the target seed’s own original-side choices. With the same original inputs and matched identities, these choices are the same at both retest amplitudes. The roster contains at most 2,455 windows for each of the three groups. The historical pairs give neither the retest-side `ts` count nor the new `rho_D` count. After B and C complete for a comparison, the frozen guard counts all three groups together from the scored inputs.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:34` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:71` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:65` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:97-100` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-240` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:252-266` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:211-246` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:169-179`

Read the selected-population counts by the arrow’s source. The gain-class count in the value column is a different quantity.

## Packet line 59

> First come A1, A2 and A3, one truth access per seed for the two search controls on 2,455 replaceable windows. Next come the retests in seed order 20261006, 20261007, 20261008, with 0.01 m before 0.1 m within each seed. For each of the six in turn: B scores 2,915 windows, C reads the same 2,915 to produce the description tables, then CL168 checks the three counts before creating any CL168 file for that comparison. CL168 itself makes no additional truth access. The successful sequence uses 15 accesses. At the guard for comparison i, precisely 3 + 2i accesses have already occurred if every preceding role completed: five at the first guard and 15 at the last.

`cl286_noise_controls_execution/amendment01/cl286_truth.py:48-85` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-184` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:55-61` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:131-143` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:148` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:150`

## Packet line 61

> The frozen binding schema requires the eventual authorized dispatch to supply one authenticated authority and one [lower, upper] integer range per group, reused for all six comparisons. Both endpoints are included. Missing authority, missing bounds or any count outside its range stops the run before the wrapper starts. The check is all-or-nothing for that comparison. Changing either endpoint changes only admission. A permitted nonempty group still writes all five values, including minimum and maximum. Separate ranges by comparison would require changing the binding and guard to select them. Omitting or changing statistics would require changing the frozen writing path and a reviewed re-freeze before truth.

`cl286_noise_controls_execution/amendment01/cl286_roles.py:234-266` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:45` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:60-64` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34-41` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:45-47`

The schema defines required inputs. The 19:16 status records that the lead had set no production ranges.

## Packet line 63

> Withholding authorization before dispatch consumes none of the planned truth accesses and defers the deliverable. At a CL168 guard stop, B and C have already consumed their accesses and written their products. The run ends without resuming. Earlier comparison files remain on 241, but partial results cannot substitute for the required all-three-seed readings. The executor records the stop and actual accesses. Only the stop report is returned at this point because the success report is assembled after all six comparisons finish.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:45-47` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:135-139` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-198` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:218-224` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:139` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221` · `cl286_noise_controls_execution/amendment01/cl286_controller.py:100-108`

## Packet line 65

> ## Requested decision

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-43`

## Packet line 67

> Use at most **700 words for the complete reply**, including the two standing answers. Give the choices in order. A table is welcome for the bounds. Limit the reason for each choice to five sentences. Shared reasons and change-condition facts may be stated once and cross-referenced.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-43` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl354_gate_round28_v1/DISPATCH_CODEX_REVISE_ROUND28_v2.md:19` · `cl354_gate_round28_v1/DISPATCH_CODEX_REVISE_ROUND28_v2.md:22`

## Packet line 69

> 1. Give inclusive integer lower and upper bounds for each of `rho_D`, `st` and `ts`. Should the same three ranges apply to all six comparisons? If you choose different ranges, specify exactly where each applies. If no count can authorize a particular output under your reading of the rule, say so explicitly.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:20-25` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-41` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:239-249`

## Packet line 71

> 2. At each boundary, what could someone recover about an individual window in each of three cases? Consider a reader with only the delivered report, one with access to the identified server records, and one with the historical local records alongside the report. Identify which statistics, counts and identifiers each reader actually sees. State any additional access or linkage assumption and explain your choices for the unitless correlations and signed gains.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:28-36` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:39-40` · `cl354_gate_round28_v1/DISPATCH_CODEX_REVISE_ROUND28_v2.md:18` · `cl353_precheck_round28/PRECHECK_ROUND28_v1.md:37-45` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:216-221` · `cl286_noise_controls_execution/amendment01/cl286_controller.py:100-108` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:31-34` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:159` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:197-203`

## Packet line 73

> 3. Would a count guard alone meet the disclosure rule for these files? Compare the costs of keeping the frozen writer, stopping under your ranges, and any additional safeguard you propose. Identify what would change in staging or local reporting, what information would be lost, and any review, re-freeze or already-consumed accesses involved.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34-43` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:169-179` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:56-64`

## Packet line 75

> **Standing questions**

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:43` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44`

## Packet lines 77–78

> 1. For each choice, which one fact absent from this packet would most change your answer, and how?
> 2. Which facts did you need and fail to find in the packet? List every one, or write “none”.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:43`

## Detailed checks of the other written statistics

| v2 line | Quantity verified | Original |
|---|---|---|
| 21 | T4 class support is the non-abstaining source. The absolute native-error difference uses every scored window and has its own median and two means. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:227-228` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:358-368` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:376-381` |
| 23 | H is the nonnegative maximum, including zero for no swaps. T1 calls the same average-rank Spearman on two different window sets. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84-100` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:329-339` |
| 25 | Both T3 directions look up the destination gain at the source action and write zero at abstention. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:232-236` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:345-349` |
| 25 | Each mean uses the window/recording/day hierarchy. The denominator is destination mean H, and division by zero is undefined. | `cl152_seed2_oracle_descriptives/cl152_desc.py:277-284` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:304-308` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:325-326` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:349-351` |
| 25 | Only the two transfer means request a band in CL168. The city-stratified day-level method and nominal level are recorded explicitly. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:309-317` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:341-351` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33` |
| 27 | Exact action-key agreement requires two choices. Joint abstentions are counted separately. Their sum is another row. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:238-247` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:352-357` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:382-384` |
| 27 | Deletion choices are ordered by slot. The first strictly positive maximum wins. Hdel is clipped at zero and illegal deletions are excluded when L = 0. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-193` |
| 27 | For each direction the destination deletion gain is evaluated at the source deletion. All-window means, target Hdel and ratio use the same aggregation and zero-denominator convention. | `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:232-237` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:304-308` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:325-326` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:369-375` |
