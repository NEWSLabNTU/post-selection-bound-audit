# Round 28 completeness pre-check

The dispatch and all seven specified input hashes matched. All 19 source-manifest hashes also matched; the additional `cl286_runtime.py` hash matched the signed freeze. Paths below are relative to `D:\Codex\2026-10-23\task-5\`; line numbers are one-based.

I read the packet alone before opening its supporting documents. My respondent-view notes were: Q1 needs the populations, permitted outputs and effective admission conditions; Q2 needs the reader's access and the contents of other identifiable records; Q3 needs the products already written, the consequences of each stop and the actual local release. The findings below compare those needs with original documents and source code read as text.

1. **MUST — State the affirmative permission for identifiable scalars and the information already present in scoring files.**

   **Packet:** lines 25, 27, 31, 55 and 57.

   **Evidence:** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md:50`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143`; `cl131_post_seed2_tools/tools/cl131/scoring.py:107–130,147–166`; `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:151–248,436–460`.

   Naming “per-action scoring files” does not tell the respondent that the rule expressly permits their truth-derived ADE scalars. Each action row has window/action/object identifiers, `J_top1_mm`, `D_mm`, `minADE_mm`, `J_at_m0_mm`, mode information and gain-decomposition scalars. Window rows supply native error and headroom. A reader with both sides' scoring files can compute the identified `rho_D`, directional gains and `absdJ0` before any CL168 quantile is written. On admission, `window_cross.csv` directly writes those individual values, as well as headrooms and deletion quantities. This changes both the interpretation of the prohibition and the incremental information attributed to quantiles. Exact derived scalars and truth coordinates cannot be treated as interchangeable prohibited outputs.

   **Smallest wording change:** after line 25 add: “The rule expressly allows standard, identified per-window and per-action ADE scalars on 241. The two sides' scoring files contain action-keyed J and D values and window-keyed native J and headroom; together they suffice to recompute every guarded window statistic. On admission, `window_cross.csv` directly records each window's `rho_D`, `g_st`, `g_ts` and `absdJ0`, among other scalars. The separate prohibition on small-cell quantiles still applies.”

2. **MUST — Identify what CL152 summarizes and what C has already written.**

   **Packet:** lines 29, 45, 47 and 55–57.

   **Evidence:** `cl152_seed2_oracle_descriptives/cl152_desc.py:145–183,233–272,347–354,381–384,422–423,478–482,584–596`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:181–228`; `cl286_noise_controls_execution/amendment01/cl286_truth.py:174–179`.

   The precedent gives two population names without identifying their summarized variables. Its first distribution is the absolute signed gain of the boundary swap, in mm. Its second is the native forecast's largest-minus-second-largest mode probability, selected on a truth-dependent positive winning swap that changes Top-1. Those are different disclosure objects. C also writes `window_quantities.csv`, not merely aggregate “description tables”: identifiers, native errors, headrooms, worst losses, winning-action/switch indicators, probability margins and boundary-swap values are already on disk before the CL168 guard. These facts matter when assessing the precedent and the protection achieved by stopping later. Moreover, successful C requires more than four switching winners; that group is a subset of `ts`, so a comparison reaching CL168 already has `ts >= 5`.

   **Smallest wording change:** expand line 29: “The boundary swap replaces the last native non-ego slot with the nearest candidate having a valid anchor distance, requiring the outgoing distance to be valid; CL152 summarizes its absolute D in mm. For positive winning swaps that change Top-1, it summarizes the native top-two probability gap. Both use the same five type-7 statistics. C also writes an identified `window_quantities.csv` containing these window values, native errors, headrooms, losses and winner/switch information before CL168 runs. Its switching-count guard implies `ts >= 5` at any subsequently reached CL168 guard.”

3. **MUST — Include the documented historical local copies of identifiable window records.**

   **Packet:** lines 25, 31, 35 and 55.

   **Evidence:** `cl183_seed1_cross_seed_and_slices/REPORT_CL183.md:31–34`; `cl168_cross_seed_s2_s3/REPORT_CL168.md:159,184–203`; `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:436–438`; `cl286_noise_controls_execution/amendment01/cl286_analysis.py:255–283`.

   CL183 explicitly records retrieval of `window_cross.csv` for the original pairs; CL168 records retrieval and lists its local per-window file. These are potential auxiliary records for the same windows, with original native errors, headrooms, actions and gains. The present restriction on copying new CL286 individual records does not establish that local readers possess only aggregates. Omitting the historical copies could change a respondent's assessment of linkage and of what a local-report reader already knows. The reports establish historical delivery, not current possession by every reader.

   **Smallest wording change:** after line 25 add: “This is the CL286 delivery restriction. Historical CL168 and CL183 reports record local retrieval of the original pairs' identified `window_cross.csv` files. Those files contain original-side window scalars and action choices and can be joined by window ID; they contain no new retest values. Their present availability to the reader must be stated separately.”

4. **MUST — Define the reader cases and distinguish server quantiles from the actual local report.**

   **Packet:** lines 25, 31, 55 and 57.

   **Evidence:** `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:143,216–221`; `cl286_noise_controls_execution/amendment01/cl286_controller.py:76–104`; `cl286_noise_controls_execution/amendment01/cl286_truth.py:109–132,188–219`; `cl286_noise_controls_execution/amendment01/cl286_analysis.py:337–363`.

   Storage locations and the controller's authorized retrieval do not specify who can read the server files, historical local files or prediction records. The source documents do not establish a human/agent access matrix. Q2 nevertheless requires an unconditional account of what “a reader” can recover. Also, the local report is assembled from selected aggregate calculations: it does not reproduce the three five-number distributions or the `absdJ0` median. “Approved aggregate report” leaves that material distinction unstated. Respondents could otherwise assess a local quantile release that the frozen controller never makes.

   **Smallest wording change:** add: “The execution process reads the server scoring records. The controller retrieves `REPORT_CL286.md`, whose selected aggregate results omit the three five-number distributions and the `absdJ0` median; on failure it retrieves `STOP_REPORT_CL286.md`. Other readers' access rights and auxiliary holdings are not established here.” Replace Q2's “a reader” with “a reader having only the delivered report, and separately a reader able to read the identified server records or historical local records; state any additional access assumption.” An unconditional answer would instead require the drafter to supply the actual reader/file permissions.

5. **MUST — Define the other written statistics sufficiently to assess their combined disclosure and loss.**

   **Packet:** line 21 and questions at lines 55–57.

   **Evidence:** `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:180–193,232–248,304–318,329–385`; `cl152_seed2_oracle_descriptives/cl152_desc.py:277–294`; `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:33`.

   “Correlates,” “transfer means,” “headroom and ratios,” “agreement and joint-abstention counts,” and “deletion-transfer summaries” leave relevant computations unspecified. In particular, Table 1 uses window-equal Spearman; Table 3 uses day-equal means and a ratio of those means, not a conditional distribution mean; Table 4 agreement counts use replaceable windows and include a separately written combined same-choice count. Deletion choice has its own positive-gain/abstention rule. These outputs are side information and are also information lost if an entire comparison is withheld. A respondent cannot fully assess them from the generic labels.

   **Smallest wording change:** replace the final four sentences of line 21 with: “Table 1 computes window-equal Spearman of H=max(0,best swap D), with H=0 when no swap exists, separately on replaceable and all windows, using average ranks. Table 3 gives each direction's three-level day-equal mean of destination D at the source winner, zero for source abstention, and the destination's all-window day-equal H mean; its ratio is the former divided by the latter, undefined for a zero denominator. Only the two transfer means have nominal 98.75% city-stratified day-level studentized bands. On replaceable windows, Table 4 counts identical non-abstaining swaps, joint abstention, and their sum. It also reports all-window day-equal deletion-transfer means, destination deletion headroom and their ratios: choose the best strictly positive D among the 14 legal deletions, break ties by slot, otherwise abstain; L=0 contributes zero. These all-window means have different support and weighting from the `st`/`ts` window distributions.”

6. **MUST — Complete the costs of stopping and withholding authorization.**

   **Packet:** lines 3, 25, 47 and 57.

   **Evidence:** `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:47`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:221`; `cl286_noise_controls_execution/amendment01/cl286_truth.py:170–198,218–224`; `cl286_noise_controls_execution/amendment01/cl286_controller.py:100–108`.

   The packet counts consumed accesses and says earlier comparisons remain, but omits the explicit prohibition on using partial results in place of the all-three-seed readings. The successful aggregate report is assembled only after every comparison completes; a guard stop therefore prevents that report even when earlier comparison files survive. Conversely, withholding authorization before dispatch consumes none of the planned truth accesses. Q3 needs these consequences to compare options without equating refusal now with an in-run stop, or assuming retained comparisons provide a partial substitute for the registered conclusion. This is a cost-framing omission, not evidence of an explicitly preferred range.

   **Smallest wording change:** append to line 47: “Withholding authorization before dispatch consumes none of these truth accesses and defers the deliverable. A guard stop returns the stop report; the successful aggregate report has not yet been assembled. Earlier files remain on 241, but partial results may not substitute for the required all-three-seed readings.”

7. **SHOULD — Distinguish a guard stop from a failure after admission.**

   **Packet:** lines 25 and 47.

   **Evidence:** `cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py:443–471`; `cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py:147–161`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:273–283`.

   The pre-write guard description is accurate. A different stop can occur after admission: failed reconciliation still leaves the writer's tables and window file in staging, and the wrapper keeps that staging. “After verification the wrapper copies the set” does not state the retained failure products. This matters when describing the scope of a safeguard, although the packet already says the prohibition covers staging.

   **Smallest wording change:** after the copying sentence in line 25 add: “If reconciliation fails after admission, the writer can already have written the full staging set; the wrapper keeps it unofficial and the run stops.”

8. **SHOULD — Describe the binding schema as a requirement, not an already supplied authorization.**

   **Packet:** line 47, compared with line 3.

   **Evidence:** `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:47`; `cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md:45,64`; `cl286_noise_controls_execution/amendment01/cl286_roles.py:243–249`.

   “The current binding supplies” sounds like populated, authenticated ranges already exist, whereas line 3 says no range was set. The freeze specifies what the subsequent dispatch must supply. This is a status/schema ambiguity and the only conflicting presentation of a rule or status I identified; the different historical directional counts refer to different source seeds.

   **Smallest wording change:** replace “The current binding supplies” with “The frozen binding schema requires the eventual authorized dispatch to supply”.

9. **SHOULD — State that perturbations are paired across the three model seeds.**

   **Packet:** lines 7, 53 and 55.

   **Evidence:** `cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md:29–30,53`; `cl286_noise_controls_execution/SPEC_CL286_v0_3.md:45,48`.

   The packet states reuse across actions, but omits reuse across seeds. The direction is uniform, independently drawn per object, and the corresponding window/object perturbations at a fixed amplitude are shared across the three seeds. This clarifies the relation among the six outputs when discussing common bounds or combinations of available information.

   **Smallest wording change:** add to line 7: “Directions are uniform and independent across objects; at a fixed amplitude, corresponding window/object perturbations are shared across all three model seeds.”

10. **NOTE — Answer format and explicit neutrality.**

    **Packet:** lines 3, 29, 31, 43, 47 and 51–62.

    **Evidence:** `cl352_draft_packet_round28/DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md:38–47`; `cl324_draft_reask_packets/DISPATCH_CODEX_DRAFT_REASK_PACKETS.md:18,44,51`.

    Q1 permits common ranges, differentiated ranges and a determination that no count authorizes an output. Q2 requires the reader clarification in finding 4. Q3 requires the missing output and cost facts above. A complete reply can fit within 700 words using a bounds/applicability table and shared explanations and change-condition facts; no larger word limit is necessary. I found no sentence explicitly recommending a numerical range or a particular option. The four-or-fewer precedent and type-7 examples do not themselves assert a CL168 cutoff; the status ambiguity and material imbalance from omitted permitted outputs, auxiliary records and consequences are identified above.

    **Smallest wording change:** none to the word limit. For clarity, line 51 may add: “Shared reasons and change-condition facts may be stated once and cross-referenced.”

I did not check live server state, filesystem permissions, current possession of historical copies, actual retest values or counts, runtime behavior, or empirical reconstruction of coordinates from derived scalars. I did not run study code or tests, connect to any server, dispatch or contact anyone, or edit the packet. I did not open per-window/per-scene results, scored tables, ledgers, prediction shards or results directories; evidence about their contents came from source code and reports. I did not read, list or search for WOMD evaluation labels. Access-log content inspection was confined to entry 39 and its notes. I opened no file in `cl351_cl286_amendment02/` and no file in `cl350_review_cl286_amendment01/` other than the review. No workflow skill, sub-agent or multi-agent orchestration was used.

6 MUST findings
