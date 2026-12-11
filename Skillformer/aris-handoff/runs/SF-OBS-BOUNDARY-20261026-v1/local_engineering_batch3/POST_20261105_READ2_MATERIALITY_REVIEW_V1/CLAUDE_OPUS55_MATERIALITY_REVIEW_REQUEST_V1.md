# Fresh Claude Opus 5.5 review request: read2 discrepancy and K-freeze decision

Contract: `SF-OBS-BOUNDARY-20261026-v1`.

Act as a senior ML methodology and preregistration reviewer. This is a fresh, read-only advisory review. Do not rewrite the contract, invent a post-hoc threshold, authorize server actions, or claim that your opinion itself freezes K.

## Question

The preregistered workflow compares a lidar-timeline proxy filter with the full production time-validity rule before K is frozen. The comparison completed:

- D0/V0: 307 parents and 167,476 grid rows per side.
- 28,770 rows differ (17.1786%).
- 28,209 are reason-label-only differences.
- 561 rows (0.3350%) differ in eligibility, across 188 parents.
- Every eligibility difference is one-sided: full-time-rule accepts, lidar proxy rejects (D0 265, V0 296).
- The largest reason mapping is `missing_anchor_grid` to `lidar_anchor_in_gap` (25,238).
- K selection uses parent-cell stability plus A input-only occupancy: at least 90% of cells must have at least `n_min=30` A records. No proxy-tolerance threshold was preregistered.
- Existing decisions say lidar proxy is used for K occupancy; after K freeze, A is rescreened by the full rule, K is not reselected, and both populations plus low-occupancy cells are reported. They also say any comparison result goes to the user and the executor may not self-declare it immaterial.

The user says they cannot judge this and asks for your objective recommendation after consulting the ARIS/contract rules.

## Required assessment

1. State what ARIS/contract governance permits and forbids here. Distinguish the absence of a preregistered materiality threshold from your scientific judgement.
2. Decide which course is methodologically strongest without changing the registered K rule:
   - **A:** accept the one-sided proxy conservatism, proceed to K freeze exactly as already registered, then full-rule A rescreen and disclosure without reselecting K;
   - **B:** before K freeze, run a bounded sensitivity analysis using only already authorized/local metadata to test whether plausible/full-rule corrections change candidate-K qualification or cell occupancy threshold crossings; proceed only if K choice is invariant;
   - **C:** treat the proxy mismatch as blocking, revise the filter or protocol through a formal amendment before K.
   You may recommend a more precise variant only if it is strictly within existing rules and does not add outcome-driven tuning.
3. Explain how the low aggregate eligibility rate (0.335%), broad parent spread (188/307), one-sided direction, and cell-level `90%/30` threshold affect your recommendation.
4. Specify the minimum additional evidence, if any, needed before K freeze. It must not use B, GPU, model outcomes, or change K candidates/thresholds.
5. Say whether the 28,209 reason-label-only differences are scientifically material or primarily a taxonomy/reporting limitation, while preserving their disclosure.
6. Give an explicit recommendation to the user, with confidence and the exact stop/go condition.

## Verdict format

Return:

- `RECOMMENDATION: A | B | C | OTHER`
- `CONFIDENCE: high | medium | low`
- `ARIS_CONTRACT_READING`
- `SCIENTIFIC_REASONING`
- `MINIMUM_REQUIRED_CHECKS`
- `STOP_GO_RULE`
- `NON_BINDING_NOTE`

This is advisory only. The executor will preserve `K_frozen=false` until the user makes an explicit decision.
