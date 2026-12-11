# Round 28 · Consistency check

Line numbers refer to the packet. Each passage is reproduced with the original for its quantities, rules and decision status. The notes identify mathematical deductions and distinguish the registered reporting target from the frozen writer’s actual output.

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

> The three target model seeds are 20261006, 20261007 and 20261008. Each is compared with itself at two perturbation amplitudes, 0.01 m and 0.1 m, giving six comparisons. Within each comparison, s means the original inputs and t the retest inputs. On the retest side, each surrounding object’s valid history positions are shifted together by the specified distance in a sampled direction. The ego vehicle and observed future stay fixed. The same perturbed object histories are used for every action in that window.

`cl286_noise_controls_execution/amendment01/cl286_analysis.py:148` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:150` · `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:28-32` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:48` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:131` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:136` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:252-266`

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

> Table 4 also counts directional gains above +m, within [−m,+m], below −m, and exactly on either boundary (m ≈ 3.24955 mm). It writes no separate quantiles within those classes. Over **all 2,915 scored windows**, including those with no legal swap, it reports the median, window-equal mean and day-equal mean of `absdJ0`, the absolute difference in the two native J values in mm. That median has no separate count guard. Table 1 correlates the sides’ best nonnegative swap gains across windows, on replaceable and all-window supports. Table 3 reports transfer means over all windows with source abstentions at zero, their nominal bands, destination headroom and ratios. Table 4 also reports agreement and joint-abstention counts and deletion-transfer summaries. These all-window transfer means use a different denominator from the `st` and `ts` distributions.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:45` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:108-110` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:180-193` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:227-246` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:329-385` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:7` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:169` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100` · `cl350_review_cl286_amendment01/REVIEW_CODEX_CL286_AMENDMENT_01.md:107`

The extra median is actually written even though the registered native-error summary emphasizes the day-equal mean.

## Packet line 23

> ## Where the values go and what the rule protects

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:45-50` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:60-62`

## Packet line 25

> The executor runs the writer on server 241. Its standard per-window file has window identifiers, the two native errors, `absdJ0`, correlations, chosen actions and transfer gains. It and the per-action scoring files stay on 241. The writer places its four aggregate tables, window file, checks and band data in staging. After verification the wrapper copies the set and adds provenance. The desktop controller retrieves the approved aggregate report on success or the stop report on failure, and records access acknowledgments. The permitted local experimental values are aggregates only. The individual records and staging tables are not desktop deliverables.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:455-471` · `cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:144-180` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:252-283` · `cl286_noise_controls_execution/amendment01/cl286_controller.py:92-108` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:216-221` · `cl286_noise_controls_execution/SUPPLEMENT_01_SPEC_CL286_v0_3.md:15` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:56-64`

## Packet line 27

> The frozen rule forbids writing truth coordinates, frame-by-frame error vectors or quantiles of cells with very few windows anywhere, including server staging, temporary files, logs and SSH output. Keeping a file on 241 does not exempt it. Entry 39, note 2 of the development truth-access log records four earlier T1 cells with two or four windows. Its words were “这几格的 q10 / q25 / q75 / q90 足以反解出每个窗口在 t = 10、20、30 的 u_x” (“the q10, q25, q75 and q90 of these cells suffice to reconstruct each window’s u_x at t = 10, 20 and 30”). Here u_x was the observed x coordinate minus a label-free extrapolation. The aggregate file existed on 241 and locally. The report omitted those cells’ quantiles, and the note left removal from the files for review.

`cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:45-54` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:337`

Direct excerpt of note 2 with an English translation. It describes past handling of forecast-residual coordinates.

## Packet line 29

> For CL152, a separate description writer, the executor counts two quantile populations in memory: windows with a valid boundary swap, and windows whose best positive swap switches the top-ranked forecast mode. Either count at four or fewer stops the description before writing or opening truth for that role. For CL168, execution specification v0.3, line 143, instead requires an authorized decision before writing if support is barred or its permissibility is uncertain. It expressly forbids the executor from choosing its own small-cell cutoff.

`cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:181-228` · `cl152_seed2_oracle_descriptives/cl152_desc.py:249-256` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:58-64`

## Packet line 31

> Under type 7, extrema are exact observed window statistics for every nonempty group. A singleton yields the same value five times. With odd n the median is also an observed value. With five windows the five reported positions are exactly the five ordered observations. With four, the extrema and interpolated quartiles determine both interior values. With larger groups the five summaries need not determine the entire sorted list, but both extreme values remain exact. Reconstructing a list of values, assigning a value to an identified window, and recovering a coordinate from a derived gain or correlation are distinct disclosures. The quantile rows carry counts and direction. The per-window file on 241 carries identifiers.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84-105` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:285-299` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:320-322` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:44` · `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md:337`

Mathematical implications of the output, not measured window values or a claim that any particular window was identified.

## Packet line 33

> ## Historical counts and the point at which a run stops

`cl168_cross_seed_s2_s3/REPORT_CL168.md:58-67` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-184`

## Packet line 35

> The unperturbed comparisons below used 2,915 windows, of which 2,455 were replaceable. The counts are numbers of windows, with the first-named seed as s. REPORT_CL183.md gives the three pairs in Table 2 (line 47) and the directional Table 4 supports (lines 71 and 83). REPORT_CL168.md independently lists the last pair at lines 65 and 99–100. These are aggregate source counts, with no estimated interval.

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:29-47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:67-74` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83-85` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:27` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:40-49` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:58-65` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:95-100`

## Packet lines 37–41

> | Original pair (s, t) | `rho_D` | `st` | `ts` |
> |---|---:|---:|---:|
> | 20261006, 20261007 | 2,455 | 2,455 | 2,454 |
> | 20261006, 20261008 | 2,455 | 2,455 | 2,455 |
> | 20261007, 20261008 | 2,455 | 2,454 | 2,455 |

`cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:34` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:45-47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:67-71` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:5` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:65` · `cl168_cross_seed_s2_s3/REPORT_CL168.md:97-100`

Use the support columns on the directional class rows, not the number in any one gain class.

## Packet line 43

> All three new counts are between zero and 2,455 on this roster. The historical source counts bear directly on `st`, because an unchanged original source chooses the same action across both amplitudes when the window and action identities match. The historical pairs used a different destination from the retest. They do not supply the retest-side `ts` or the new paired `rho_D` counts. The frozen guard determines the actual three counts together in memory from the scored inputs, after both truth accesses for that comparison.

`cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167-185` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:211-246` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:234-255` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:259-266` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:135-139` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:169-179` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:34` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:47` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:71` · `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:83`

Logical ceiling from the fixed replaceable population. Original-side invariance is conditional on the verified inputs and identities.

## Packet line 45

> First come A1, A2 and A3, one truth access per seed for the two search controls on 2,455 replaceable windows. Next come the retests in seed order 20261006, 20261007, 20261008, with 0.01 m before 0.1 m within each seed. For each of the six in turn: B scores 2,915 windows, C reads the same 2,915 to produce the description tables, then CL168 checks the three counts before creating any CL168 file for that comparison. CL168 itself makes no additional truth access. The successful sequence uses 15 accesses. At the guard for comparison i, precisely 3 + 2i accesses have already occurred if every preceding role completed: five at the first guard and 15 at the last.

`cl286_noise_controls_execution/amendment01/cl286_truth.py:48-85` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-184` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:55-61` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:131-143` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:148` · `cl286_noise_controls_execution/amendment01/cl286_analysis.py:150`

## Packet line 47

> The current binding supplies one authenticated authority and one [lower, upper] integer range per group, reused for all six comparisons. Both endpoints are included. Missing authority, missing bounds or any count outside its range stops the run before the wrapper starts. The check is all-or-nothing for that comparison. Changing either endpoint changes only admission. A permitted nonempty group still writes all five values, including minimum and maximum. At a CL168 guard stop, the completed B and C accesses and their products already exist. Earlier comparisons are retained, later roles do not run, and the executor records the stop and actual accesses. The truth run has no resume. Separate ranges by comparison would require changing the binding and guard to select them. Omitting or changing statistics would require changing the frozen writing path and a reviewed re-freeze before truth.

`cl286_noise_controls_execution/amendment01/cl286_roles.py:234-266` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:135-139` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:156-184` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:218-224` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:51-64` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:139` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34-41`

Guard failure precedes staging for this comparison. A later reconciliation failure after admission can leave unofficial staging; the wrapper checks output before promotion.

## Packet line 49

> ## Requested decision

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-43`

## Packet line 51

> Use at most **700 words for the complete reply**, including the two standing answers. Give the choices in order. A table is welcome for the bounds. Limit the reason for each choice to five sentences.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-43` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51`

## Packet line 53

> 1. Give inclusive integer lower and upper bounds for each of `rho_D`, `st` and `ts`. Should the same three ranges apply to all six comparisons? If you choose different ranges, specify exactly where each applies. If no count can authorize a particular output under your reading of the rule, say so explicitly.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:20-25` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38-41` · `cl286_noise_controls_execution/amendment01/cl286_roles.py:239-249`

## Packet line 55

> 2. At each boundary you choose, what could a reader recover about an individual window from the five statistics, their population counts and the other files available to that reader? Explain how that supports your choices for the unitless correlations and signed gains.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:28-36` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:39-40` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:51` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:285-299` · `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436-439`

## Packet line 57

> 3. Would a count guard alone meet the disclosure rule for these files? Compare the costs of keeping the frozen writer, stopping under your ranges, and any additional safeguard you propose. Identify what would change in staging or local reporting, what information would be lost, and any review, re-freeze or already-consumed accesses involved.

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34-43` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221` · `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:225` · `cl286_noise_controls_execution/amendment01/cl286_truth.py:169-179` · `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:56-64`

## Packet line 59

> **Standing questions**

`cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:43` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44`

## Packet lines 61–62

> 1. For each choice, which one fact absent from this packet would most change your answer, and how?
> 2. Which facts did you need and fail to find in the packet? List every one, or write “none”.

`cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44` · `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:51` · `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:43`
