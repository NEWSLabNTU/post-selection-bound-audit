# Round 28 v2 resolution check

The dispatch, all nine listed inputs and all 26 entries in `SOURCES_ROUND28_v2.txt` passed their SHA-256 checks. I also checked two additional source files against the hashes bound by the scoring/CL168 code before reading them: `cl162_policy_pipeline_code/code/inputs/stat_inference.py` = `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`, and `cl100_f3_scorer/ego_scorer.py` = `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5`. The statistical-source copy is byte-identical to the dependency CL168 binds. Source files were read as text, not executed. Paths below are relative to `D:\Codex\2026-10-23\task-5\`; packet references are to v2 unless expressly marked v1.

1. **NOTE — Pre-check finding 1: resolved.**

   **Packet:** lines 31 and 33. Line 31 states, “The rule expressly permits standard, identified per-window and per-action ADE scalars on server 241,” and that a reader can “recompute each window’s `rho_D`, the two directional gains and `absdJ0` before CL168 writes any quantiles.” Line 33 names the directly written columns.

   **Evidence:** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:50`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143`; `cl131_post_seed2_tools/tools/cl131/scoring.py:98–130,147–166`; `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:151–248,436–460`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:234–240`.

   The affirmative permission, action/window identifiers, native errors, gains, modes and components agree with the schema. CL168 reconstructs the action vectors and choices from these same files before computing the three guarded groups. The direct window output and the prohibition retained at line 39 are distinguished.

   **Smallest fix:** none.

2. **NOTE — Pre-check finding 2: resolved; the additional boundary-description clarification is in finding 12 below.**

   **Packet:** lines 41 and 43. Line 41 says CL152 summarizes “the absolute value of this swap’s D, in mm” and “the native forecast’s largest minus second-largest mode probability (unitless).” Line 43 states, “Passing C therefore implies `ts` ≥ 5 at any CL168 guard actually reached.”

   **Evidence:** `cl152_seed2_oracle_descriptives/cl152_desc.py:60,233–272,347–354,381–384,422–423,478–482,584–596`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:181–240`; `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167–185,238–244`; `cl286_noise_controls_execution/amendment01/cl286_truth.py:173–179`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143`.

   Both variables, units, five quantiles, pre-read stop and existing identified C output match the code. The `ts` implication follows directly from the guard, without assuming that recomputation inside CL152 gives bit-identical gains: `description_guard` selects a maximum from the retest scoring file's finite swap `D_mm` values and increments `switched` only when that maximum is strictly positive and the chosen row switches mode. It requires `switched > 4`. `cross_guard` subsequently reads those same scored gains; a positive maximum makes the retest winner non-abstaining and contributes one window to `ts`. Thus `ts >= switched >= 5` whenever that guard is reached. Tie-order differences could affect which winner switches, but cannot invalidate the positive-maximum implication. This is an upstream reachability condition, not CL168 authorization.

   **Smallest fix:** none to the two distribution definitions, existing-output statement or `ts >= 5` claim.

3. **NOTE — Pre-check finding 3: resolved.**

   **Packet:** line 37: “REPORT_CL168.md and REPORT_CL183.md document earlier local retrieval of identified `window_cross.csv` files,” followed by “Historical delivery establishes a possible source of auxiliary information.”

   **Evidence:** `cl168_cross_seed_s2_s3/REPORT_CL168.md:159,184–186,197–203`; `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:31–34`; `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436–438`; `cl286_noise_controls_execution/amendment01/cl286_analysis.py:255–283`.

   The historical delivery and contents are documented, and the current code joins those original-pair records by window ID. The new wording does not claim that a particular present reader possesses them or that they contain the new retest values. Current access remains explicitly unknown.

   **Smallest fix:** none.

4. **MUST — Pre-check finding 4: partly resolved; the packet still omits supports and bands visible to the report-only reader.**

   **Packet:** line 35: “Its selected aggregates include day-equal means of valid `rho_D` and all-window `absdJ0`.” Line 71 now asks, “Identify which statistics, counts and identifiers each reader actually sees.”

   **Evidence:** `cl286_noise_controls_execution/amendment01/cl286_truth.py:17–23,109–117,124–132,195–219`; `cl286_noise_controls_execution/amendment01/cl286_analysis.py:337–363`; `cl286_noise_controls_execution/amendment01/cl286_controller.py:92–108`; `cl152_seed2_oracle_descriptives/cl152_desc.py:277–294`.

   The three reader cases, current-access uncertainty and omission of window quantiles are now explicit and accurate. However, the report's `rho_D` object also includes a band when usable, reasons when unavailable, and valid window/day counts for nonempty support; `rho_excluded` supplies the excluded replaceable-window count. For empty support, the point and band are null with a no-eligible-windows reason, and the exclusion count remains available. The `native_abs_change` object likewise includes its band or unavailability reasons and window/day counts. The report also includes replaceable-window headroom Spearman and the same-action numerator, denominator and proportion. These fields are rendered into the report, not merely retained on the server.

   Lines 13 and 25 describe counts and bands in the four CL168 tables; they do not establish which of those or other fields appear in the separate delivered report. A respondent cannot answer the new question about actual visible counts from line 35 alone. For example, a reported one-window correlation mean accompanied by its support count identifies an exact individual statistic even though the five-number distribution is absent. Whether the reader sees that count matters. This example is a property of the output, not a proposed permitted count.

   **Smallest fix:** expand line 35 with: “For nonempty `rho_D` support, the report also gives valid window/day counts, a nominal studentized band when usable and reasons when unavailable; it separately reports excluded replaceable windows. Empty support gives null point/band and a no-eligible-windows reason. The all-window `absdJ0` mean likewise has a band or unavailability reasons and window/day counts. The report includes replaceable-window headroom Spearman and same-action count/support/proportion. These summaries provide no per-window value-to-ID mapping; the two directional non-abstention counts are not separate fields in the success report.” In line 71, change “which statistics, counts and identifiers” to “which of the described statistics, their counts and associated identifiers”. This completes the relevant reader comparison without requiring an inventory of unrelated report quantities.

5. **NOTE — Pre-check finding 5: resolved; the new Table 1–4 definitions and line 25 band method were independently checked.**

   **Packet:** lines 21, 23, 25 and 27. Line 23 says, “H is the larger of zero and the best swap gain D, and is zero when no swap exists.” Line 25 specifies “nominal 98.75% city-stratified, day-level studentized resampling bands.” Line 27 specifies “the source’s best strictly positive D among 14 legal deletions, breaking ties by earliest slot.”

   **Evidence:** `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:84–110,167–193,227–248,304–385,446–451`; `cl152_seed2_oracle_descriptives/cl152_desc.py:277–294`; `cl100_f3_scorer/ego_scorer.py:133–154`; `cl162_policy_pipeline_code/code/inputs/stat_inference.py:25–28,131–149,152–174,177–260`.

   The retained class counts and all-window `absdJ0` mean/median definitions at line 21 agree with the writer. Table 1 ranks H across the specified window sets with average ranks. Table 3 uses each source's choice, keeps destination losses, zero-extends abstentions, performs the stated window/recording/day averaging, and divides by destination mean H. Its ratio returns undefined for a zero denominator. Table 4 uses replaceable-window action agreement, joint abstention and their sum, and the stated deletion choice, positive headroom, all-window means and ratio. At L=0, the policy-legal deletion set used by this calculation is empty and both relevant scalar contributions are zero; this does not assert that the physical ledger has no deletion rows.

   The band call is `Builder.mean(..., band=True)` for the two Table 3 directional means, then `cl152_desc.band`, then the hash-bound `stat_inference.analyze_effect`. Each input row is one vehicle-day with B=1 and D equal to that day's recording-averaged transfer. The statistical code draws 10,000 samples within each city, preserving city day counts, computes a standard error within each resample and forms `t_star=(theta_star-theta)/se_star`. It takes the ordered absolute t statistic at zero-based index `ceil(0.9875*10000)-1 = 9874` and returns `theta ± q*se`. Thus the stated method and nominal level match the implementation. These are not percentile endpoints of individual window values. Unusable bands remain unreported with reasons, as handled at `cl168_cross.py:313–317`. No other CL168 table mean requests a band.

   **Smallest fix:** none to these definitions or the band-method description.

6. **NOTE — Pre-check finding 6: resolved.**

   **Packet:** line 63: “Withholding authorization before dispatch consumes none of the planned truth accesses and defers the deliverable,” and “partial results cannot substitute for the required all-three-seed readings.”

   **Evidence:** `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:47`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:139,221`; `cl286_noise_controls_execution/amendment01/cl286_truth.py:135–139,156–224`; `cl286_noise_controls_execution/amendment01/cl286_controller.py:100–108`.

   The pre-dispatch, in-run and reporting consequences match the authority and control flow. B and C complete before `roles.cross`; later roles are not reached after its exception. There is no resume path. Completed files are retained, the final success report is assembled after all six comparisons, and the controller fetches the stop report on failure. Access acknowledgments described at line 35 remain separate execution records.

   **Smallest fix:** none.

7. **NOTE — Pre-check finding 7: resolved.**

   **Packet:** line 33: “A reconciliation failure at that point can leave the complete staging set there. It remains unofficial and the run stops.”

   **Evidence:** `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:443–471`; `cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:144–180`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:255–283`.

   The window file precedes table building; reconciliation is computed before table writes, but a false reconciliation result still permits the tables, band data and checks to be written before return code 3. The wrapper retains staging on that return. On success it copies the set and adds provenance; the executor verifies the private output and renames it to the official output. Line 33 describes these paths without treating admission as successful publication.

   **Smallest fix:** none.

8. **NOTE — Pre-check finding 8: resolved.**

   **Packet:** line 61: “The frozen binding schema requires the eventual authorized dispatch to supply one authenticated authority and one [lower, upper] integer range per group”.

   **Evidence:** `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:45,64`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:234–266`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143,225`; `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:34–41,47`.

   The revised sentence describes future required inputs and no longer implies that ranges were already supplied at the line 3 cutoff. The guard compares each count inclusively with its single shared range before invoking the wrapper. It does not change written statistics. Per-comparison range selection and changed statistics require changes to the stated frozen paths.

   **Smallest fix:** none.

9. **NOTE — Pre-check finding 9: resolved.**

   **Packet:** line 7: “Directions are sampled uniformly and independently across objects. For a given window, object and amplitude, the same perturbation is used for all three model seeds.”

   **Evidence:** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:29–30,53`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:45,48`.

   Uniform directions, one draw per object and pairing across seeds are the registered design. The RNG seed tuple omits the model seed. The statement does not assert pairing across amplitudes.

   **Smallest fix:** none.

10. **NOTE — Pre-check finding 10: resolved; the three reader cases can be addressed within 700 words.**

    **Packet:** line 67: “Shared reasons and change-condition facts may be stated once and cross-referenced”; line 71: “Consider a reader with only the delivered report, one with access to the identified server records, and one with the historical local records alongside the report.”

    **Evidence:** `cl352_draft_packet_round28/PACKET_ROUND28_v2.md:67–78`; `cl354_gate_round28_v1/DISPATCH_CODEX_REVISE_ROUND28_v2.md:19–22`; `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38–43`; `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:44,51`.

    The optional cross-reference sentence was added. With the missing factual inventory in finding 4 supplied, a response can allocate approximately 100 words to the bounds/applicability table, 280 to shared boundary reasoning and the three reader cases, 160 to safeguards and costs, and 120 to the two standing answers: 660 words. The reader cases need not be repeated for every seed, amplitude or identical endpoint. The three cases do not themselves make 700 words insufficient. The obstacle is missing information, not the word allowance.

    **Smallest fix:** keep 700 words; apply finding 4's short clarification of line 71's scope.

11. **NOTE — Gate's added per-seed count point: resolved.**

    **Packet:** line 57: “As source, 20261006 chose a swap in 2,455 windows, 20261007 in 2,454, and 20261008 in 2,455,” and “`st` counts the target seed’s own original-side choices.”

    **Evidence:** `cl354_gate_round28_v1/GATE_RECORD_ROUND28_v1.md:32–36`; `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:34,71,83`; `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:167–185,211–246`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:234–266`; `cl286_noise_controls_execution/amendment01/cl286_truth.py:173–179`.

    The numbers come from support columns, using the source indicated by each arrow, rather than from the gain-class values. The unchanged original scoring inputs determine the source winner for both amplitudes. The roster ceiling, absence of a historical retest `ts`/paired `rho_D` count and the placement of the actual guard after B/C agree with the code. The historical table itself is unchanged.

    **Smallest fix:** none.

12. **SHOULD — New boundary-swap wording leaves the distance source and distance-tie rule implicit.**

    **Packet:** line 41: “the nearest outside candidate having a valid anchor distance, provided the outgoing object’s anchor distance is also valid.”

    **Evidence:** `cl152_seed2_oracle_descriptives/cl152_desc.py:126–137,145–183`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:185–205`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:46,48`.

    The last native non-ego slot and valid-candidate minimum are correct. The distances and validity flags come from the original cache's `feat_dist_t0_m` and `feat_cur_valid`, which remain unchanged under the perturbation. The code does not rank candidates by newly perturbed distances. Exact distance ties choose the first candidate in ledger order. Since line 41 is introduced as a retest description, “nearest” alone leaves this distinction ambiguous. It is unlikely to change the count-range decision, but it changes which action the described gain belongs to.

    **Smallest fix:** append to the boundary-swap sentence: “Distances and validity flags come from the unchanged original cache; exact distance ties use candidate ledger order.”

13. **NOTE — No change outside the change table's stated scope.**

    **Packet:** changed nonblank lines are 7, 21, 23, 25, 27, 31, 33, 35, 37, 41, 43, 57, 61, 63, 67 and 71. Representative changed text is line 61's “The frozen binding schema requires”.

    **Evidence:** direct text comparison of `cl352_draft_packet_round28/PACKET_ROUND28_v1.md` and `cl352_draft_packet_round28/PACKET_ROUND28_v2.md`, checked against `cl352_draft_packet_round28/CHANGES_ROUND28_v1_to_v2.md:7–17`.

    | v1 changed line | v2 replacement lines | Change-table entries |
    |---|---|---|
    | 7 | 7 | Finding 9 |
    | 21 | 21–27 | Finding 5 |
    | 25 | 31–37 | Findings 1, 3, 4, 7 |
    | 29 | 41–43 | Finding 2 |
    | 43 | 57 | Gate addition |
    | 47 | 61–63 | Findings 6, 8 |
    | 51 | 67 | Finding 10 |
    | 55 | 71 | Finding 4 |

    All remaining lines, including the historical table, access-order paragraph, quotation, type-7 examples, decision cutoff and other questions, match exactly after the stated line shifts. Both files are UTF-8 without a BOM, use LF line endings and end with a newline; there is no additional global line-ending change. Every added or changed sentence lies in these eight replacement blocks and was covered by findings 1–12 above. The change table's statement that all findings were applied describes the edits made; it does not resolve the remaining completeness problem in finding 4.

    **Smallest fix:** none to the change map.

14. **NOTE — No new preferred range or option was identified.**

    **Packet:** line 43: “CL168 still needs its own permission”; line 61's future-authorization wording; line 63's separate pre-dispatch and in-run consequences; lines 69–73's choices and three reader cases.

    **Evidence:** `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:18`; `cl354_gate_round28_v1/DISPATCH_CODEX_REVISE_ROUND28_v2.md:21`; `cl352_draft_packet_round28/PACKET_ROUND28_v2.md:31–43,57–73`; the source and control-flow evidence cited in findings 1–11.

    The reachable-state floor `ts >= 5` and historical source counts are presented as facts, without treating either as permission or a preferred range. The binding is now stated as a future requirement. The text presents permitted scalar writes, prohibited small-cell writes, retained staging, consumed accesses and loss of the successful deliverable. Question 2 distinguishes assumptions about access rather than choosing a preferred reader model. The incomplete description of local-report information in finding 4 remains material to the disclosure comparison; no additional directional framing was found.

    **Smallest fix:** none beyond findings 4 and 12.

I did not run study code or tests, connect to a server, inspect live permissions, verify present possession of historical copies, read actual retest results, attempt empirical coordinate reconstruction, dispatch or contact anyone. I did not open per-window/per-scene result files, scored tables, ledgers, prediction shards or results directories. I did not read, list or search for WOMD evaluation labels. The unchanged access-log quotation was not reopened in this resolution turn; the earlier entry-39-only restriction was retained. I opened no file in `cl351_cl286_amendment02/` and no new file in `cl350_review_cl286_amendment01/`; its listed review was only hashed this turn. No workflow skill or sub-agent was used. Existing documents, including both packet versions, were left unchanged. Only this report was created.

1 MUST finding
