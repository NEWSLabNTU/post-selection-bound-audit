VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I read all supplied artifacts and the authoritative request (`…/CLAUDE_OPUS55_MATERIALITY_REVIEW_REQUEST_V1.md`). The package is:

- **Materiality review package:**
  - `ARIS_LOCAL_RULE_ANALYSIS_V1.md`
  - `READ2_MATERIALITY_AGGREGATE_V1.json`
  - `build_read2_materiality_aggregate_v1.py`
- **Governance sources:**
  - `research_contract.md`
  - `preregistration.json`
  - `AMENDMENT_REQUEST.md`
  - `K_PATH_DECISIONS_DELEGATED_V2.md` and its Codex review response
  - `K_INTERPRETATION_USER_DECISION_20261029.json`
  - `K_INTERPRETATION_DECISION_DRAFT_20261029.md`
  - `EXPERIMENT_PLAN.md`
- **Read2 run evidence:**
  - `READ2_ENGINEERING_RESULT_REPORT_V1.md`
  - `LOCAL_ACCEPTANCE.json`
  - `comparison_action.json`
  - `reason_counts.json`
  - `formal_anchor_rule_compare_v2.py`

`comparison.json` itself was not supplied. I verified its content only through the aggregate, whose `source_pins` SHA matches the run report and `LOCAL_ACCEPTANCE.json`.

All six required assessments can be answered from this evidence. The advisory verdict in the requested format follows.

---

### RECOMMENDATION: B (bounded "bracket" variant, specified below)

### CONFIDENCE: medium

### ARIS_CONTRACT_READING

**What governance permits:**

- The K rule is the preregistered rule, `K_E_K_M_K_N_n_min_and_input_only_selection`:
  - candidates are fixed;
  - parent-cell ARI must be ≥0.8;
  - at least 90% of cells must have ≥30 A records.
- The 2026-10-29 user decision adds:
  - parent-cell ARI is averaged with equal weight across parent cells;
  - k-means runs at most 1000 iterations;
  - each parent cell must have rows/distinct rows strictly greater than K.
- The 2026-11-01 narrowed scheme-one decision says:
  - K occupancy counts only A candidates the stored lidar timeline judges future-complete (item 2);
  - after K freeze, A is rescreened with the full rule, K is not reselected, and both populations plus cells below `n_min` are reported (item 3).
- Bounded diagnostics that do not change the rule are allowed. Examples are the D5 diagnostics in K_PATH V2 and cell-level disclosure.

**What governance forbids:**

- Contract §1: replacing contract rules with ARIS defaults, or silently choosing the interpretation more favourable to a positive result.
- Executor self-declaration that differences are "not obvious" followed by a K freeze. This is forbidden by AMENDMENT scheme-one item 4 ("差异明显就停下来问用户", stop and ask the user if differences are obvious) and K_PATH V2 D3 ("执行者不得自行认定'差异不明显'后冻结 K", the executor may not self-declare differences immaterial and then freeze K).
- Changing K candidates, the 0.8, 90%, or 30 thresholds, or `n_min`.
- Using B data, Y_A before K freeze, or any outcome.

**Threshold versus judgement:**

- No proxy-tolerance or materiality threshold exists anywhere. The prereg K entry, the scheme-one decision and K_PATH V2 all lack one, and `ARIS_LOCAL_RULE_ANALYSIS_V1.md` correctly says so.
- My scientific judgement below is therefore advisory only. It is not a registered threshold, and only the user's explicit decision can authorize a K freeze.

**Why B fits the rules:**

- Option B, as specified below, does not alter how K is chosen. K remains the proxy-occupancy K exactly as registered and decided.
- It adds only a diagnostic whose sole consequence is "freeze as registered" or "return to the user." The executor never reselects K.

### SCIENTIFIC_REASONING

**1. Where the proxy can matter at all.**

- D0 records used for stability and centers are full-rule-accepted extractions (`reason_counts.json`, `records_meaning: FULL_TIME_RULE_ACCEPTED`). The ARI stability criterion is therefore unaffected by the proxy.
- The proxy enters K only through A occupancy.

**2. Direction.**

- In D0/V0, every eligibility difference is full-eligible / proxy-ineligible. The aggregate `eligibility_directions` gives 265 + 296 = 561.
- The proxy-ineligible reasons in those 561 rows sum exactly to the "full None" reason pairs: 269 + 264 + 28 = 561.
- There are zero proxy-eligible / full-ineligible rows.
- There are zero `ANCHOR_TIMESTAMP_DIFFERENT` and zero `MISSING_*` rows. `change_sets` contains only two sets.
- **Consequence, if this transfers to A:** the proxy A population is a subset of the full-rule A population.
  - Per-cell counts under the full rule are ≥ proxy counts.
  - The occupancy fraction is monotone non-decreasing.
  - After the post-freeze full-rule rescreen, no cell should drop below 30 because of the proxy.
- **The only failure mode is under-selection:** a larger candidate K fails occupancy under the proxy but would pass under the full rule, so a smaller K gets picked.
  - This is conservative with respect to the 30-record floor.
  - It is still a possible change in K choice.

**3. Magnitude.**

- 0.335% is computed over all grid rows. The relevant denominator for occupancy is accepted records:
  - D0: 265 / 60,830 = 0.44%
  - V0: 296 / 78,437 = 0.38%
  - pooled: about 0.40%
- If A behaves similarly (~17.2k records), roughly 70 records would be undercounted, spread thin.
  - The maximum per parent in D0/V0 is 14; the mean is ~3.0 across 188 parents.
- A cell near threshold (e.g., 29 records) would gain about 0.1 expected records. Single crossings are unlikely but possible.

**4. The 90%/30 rule amplifies small effects.**

- At the largest N level (16·4·3 = 192 cells), passing requires ≥173 qualifying cells.
- A single cell crossing 30 can flip candidate qualification when the fraction sits at the boundary.
- The global 0.335% therefore cannot by itself establish K invariance. `ARIS_LOCAL_RULE_ANALYSIS_V1.md` says the same.

**5. Parent spread (188/307).**

- The errors are diffuse rather than concentrated. This is good for unbiasedness at the parent level.
- It also means the error will touch many cells, so it cannot be dismissed by excluding a few parents.
- The proxy rejections are boundary cases (`lidar_future_incomplete`, `lidar_history_incomplete`, `lidar_future_beyond_recording`). This implies mild non-random selection of near-gap and near-end windows, not random noise.

**6. Why not A.**

- A is defensible under the registered procedure. However, it accepts an unquantified chance that K differs from what the same rule gives on the population that will actually be used.
- A cheap, outcome-blind check can remove that uncertainty.

**7. Why not C.**

- The direction is one-sided and conservative, the rate is small, and the existing decisions already handle the post-freeze rescreen and disclosure.
- Nothing in the evidence shows a protocol defect requiring an amendment. Revising the filter now would be a change motivated by seeing the comparison.

**8. Transfer caveats (why confidence is medium, not high).**

- The D0/V0 subset relation is empirical and may not transfer to A. A involves different parents, and the input-only path did not perform future pose checks.
- The missing-`ego_pose` count required before K freeze (AMENDMENT 2026-11-01 decision; K_PATH V2 D4) could reveal cases where the full rule removes proxy-accepted A records.
- Zero anchor differences on excluded grids are partly by construction: both sides use the D2 reconstruction. Codex review V2 non-blocking #2 flags exactly this. Only success-record anchors constitute an independent check.

### MINIMUM_REQUIRED_CHECKS

None of these checks use B, GPU, model outcomes, Y_A, future pose reads, or changes to candidates or thresholds.

1. **Bracket sensitivity inside the same separately approved K computation.** This adds tabulation only and no new data sources.
   - For every candidate K at every level, compute A occupancy, the cell pass fraction, and qualification under two populations:
     - **(i)** the registered proxy population (stored-lidar future-complete A candidates);
     - **(ii)** the full input-only candidate superset (`reason_counts.json`: A records 17,620).
   - Population (ii) is a valid upper bound for any full-rule A set, because the full rule additionally requires future validity, so it can only remove input-only candidates.
   - **Reading the result:**
     - If the selected K at E, M and N is identical under (i) and (ii), no full-rule correction can change K.
     - Under the D0/V0-observed direction, the full-rule A set lies between (i) and (ii).
   - Report per-cell counts for both populations, and the number of cells within ±k records of 30 for small k (e.g., 1–3).
2. **Missing-pose precondition.** Confirm that the read-one missing-`ego_pose` count over the 352 D0/V0/A parents has been executed and is either zero or was resolved by the user (K_PATH V2 D4; AMENDMENT §"A input-only 缺 ego_pose 行"). The supplied evidence does not show this result, so it must be confirmed before freeze.
3. **Optional, recommended concentration check.** Using frozen D0 cell assignments (D0 inputs only), tabulate the 265 D0 proxy-rejected rows by candidate cell. This shows whether boundary-window rejection concentrates in particular input contexts. It is diagnostic only.
4. **Carry-forward disclosures:**
   - the 561 eligibility differences by parent (already in the aggregate);
   - the 28,209 label-only differences;
   - the transfer assumption from D0/V0 to A;
   - the post-freeze two-population and below-`n_min` report.

### STOP_GO_RULE

**GO** (proceed to the user's explicit freeze decision with K = the registered proxy-occupancy result) only if all of the following hold:

- (a) The selected K at all three levels is identical under populations (i) and (ii).
- (b) The missing-pose count is 0, or has been resolved by explicit user decision.
- (c) No candidate is invalidated for a reason other than those already registered.

**STOP and return to the user** if K differs between (i) and (ii) at any level. In that case:

- The executor does not reselect K and does not switch populations.
- The user chooses between:
  - freezing the registered proxy K with explicit disclosure that the proxy changed K (effectively option A with known impact); or
  - a formal amendment (option C).

**STOP** also if the missing-pose count is nonzero and unresolved.

Even on GO, `K_frozen` remains false until the user explicitly freezes.

### NON_BINDING_NOTE

**On question 5, the 28,209 label-only differences:**

- These are primarily a taxonomy and reporting limitation, not a scientific-materiality issue for K. Both sides exclude the row, eligibility is identical, and anchors match.
- The dominant pair `missing_anchor_grid` ↔ `lidar_anchor_in_gap` (25,238) is effectively a synonym mapping.
- The cross-category pairs show that the two rules attribute a different first-failing check:
  - `missing_future_grid` → `lidar_anchor_in_gap`: 510
  - `missing_history_grid` → `lidar_anchor_in_gap`: 263
- Those cross-category pairs matter only for exclusion-reason reporting. They must stay disclosed and must not be subtracted from the difference total, as `ARIS_LOCAL_RULE_ANALYSIS_V1.md` correctly states.

This opinion is advisory. It does not freeze K, authorize the K run, or authorize any server action.

## Blocking Findings

None. The package's arithmetic and governance reading are consistent with the sources:

- 28,209 + 561 = 28,770.
- The reason pairs sum to 28,770.
- D0: 60,830 + 14,851 = 75,681. V0: 78,437 + 13,358 = 91,795.
- The `source_pins` in `READ2_MATERIALITY_AGGREGATE_V1.json` match the SHAs in `READ2_ENGINEERING_RESULT_REPORT_V1.md` and `LOCAL_ACCEPTANCE.json`.
- `materiality_decision_made=false` and `K_frozen=false` are preserved.

## Non-Blocking Findings

1. **Denominator.** `ARIS_LOCAL_RULE_ANALYSIS_V1.md` cites 0.335% against all grid rows. For occupancy, the accepted-record denominator (~0.40%; D0 0.44%) is the relevant rate. Report both.
2. **Line-range inconsistency.** The analysis cites preregistration lines 441–470, while the K decision records cite 441–469. This is cosmetic.
3. **A candidate count gap.** The A input-only candidate count of 17,620 in `reason_counts.json` differs from the earlier 17,245 future-complete figure plus ~256 future-incomplete (sum 17,501). The ~119-record gap is unexplained in the supplied text. Reconcile it before the bracket check, because population (ii) depends on it.
4. **Anchor-equality caveat.** Zero `ANCHOR_TIMESTAMP_DIFFERENT` on excluded grids is not independent evidence, since both sides use the D2 reconstruction. Disclose this.
5. **Unchecked script assumptions.** `build_read2_materiality_aggregate_v1.py` re-hashes its sources but does not check `comparison["comparison_complete"]` or `spec_sha256`. It also assumes the `full_time_rule` and `lidar_proxy` sub-objects are non-null. That assumption holds here only because there are no `MISSING_*` rows; it would raise on such rows. This is harmless for this run.

## Evidence

- **Aggregate** (`READ2_MATERIALITY_AGGREGATE_V1.json`):
  - `comparison.change_sets`: only `[REASON_DIFFERENT]` 28,209 and `[ELIGIBILITY_DIFFERENT, REASON_DIFFERENT]` 561.
  - `eligibility_directions`: all rows have `full_time_rule_eligible: true` and `lidar_proxy_eligible: false`.
  - `eligibility_difference_parent_count`: 188.
  - `reason_pairs`: as listed above.
  - `exclusion_diagnostics.by_role`: as listed above.
- **Comparator** (`formal_anchor_rule_compare_v2.py::compare`): emits `MISSING_*`, `ANCHOR_TIMESTAMP_DIFFERENT`, `ELIGIBILITY_DIFFERENT` and `REASON_DIFFERENT` per row, and fixes `materiality_decision_made: False`.
- **Preregistration** (`preregistration.json` → `K_E_K_M_K_N_n_min_and_input_only_selection.decision.selection` and `n_min: 30`): no tolerance field.
- **K interpretation decision** (`K_INTERPRETATION_USER_DECISION_20261029.json.decision`): parent-cell ARI averaged with equal weight, threshold 0.8, k-means max 1000 iterations, minimum rows and distinct rows strictly greater than K.
- **AMENDMENT_REQUEST.md**, "采用方案一的收窄版" (narrowed scheme one), items 2–4.
- **K_PATH_DECISIONS_DELEGATED_V2.md**: D1, D3, D4, D5.
- **research_contract.md**: §1 (no favourable silent choice) and §6 (K only from input structure and pre-test occupancy).

## Limits

- `comparison.json` was not supplied; I relied on the pinned aggregate.
- No A feature or cell data exists in the evidence, so actual near-threshold cell counts cannot be assessed.
- The missing-pose count result is not in the supplied documents.
- The D0/V0 → A transfer of the one-sided direction is an assumption, which the bracket check is designed to neutralize.
- I ran no code and opened no files beyond the supplied text.