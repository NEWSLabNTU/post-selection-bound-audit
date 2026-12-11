# Read2 discrepancy materiality advisory record

Contract: `SF-OBS-BOUNDARY-20261026-v1`

## Status before review

- Read2 engineering comparison completed successfully.
- D0/V0: 307 parents; 167,476 rows per rule.
- Total differences: 28,770 (17.1786%).
- Reason-label-only differences: 28,209.
- Eligibility differences: 561 (0.3350% of all grid rows), spanning 188 parents.
- All 561 eligibility differences are one-sided: full time rule accepts while the lidar proxy rejects.
- `K_frozen=false`; the comparison status is `COMPARISON_REQUIRES_USER`.
- `read2-final-20261105-hold` remains active.

## ARIS / contract reading

The contract, preregistration, adopted amendment and delegated K decisions do not define a proxy-discrepancy materiality threshold. They require all differences to be reported and forbid the executor from declaring a difference immaterial and freezing K on its own. Therefore the observed comparison cannot mechanically produce either GO or STOP. A user decision is required.

## External advisory review

- Provider/model: Anthropic `claude-opus-5-5`.
- Family/independence: Claude, cross-family relative to Codex.
- Session: fresh, single-turn, read-only.
- Result: `PASS`, scope complete, zero blocking findings.
- Recommendation: **B**, a bounded bracket sensitivity diagnostic before any K freeze.
- Confidence: medium.
- Response SHA-256: `807c937b78db9d2817cffd6a485b170da94d928c31322aedc14174d2180ed345`.
- Raw response SHA-256: `5155ebc91b74ee5f98d867dc6b3a560238417c746d18a20e3edc6553a58868cc`.
- Request id: `req_011CgjzWPfDknsnsZTEUbuUZ`.
- No retry was performed.
- Usage: 145,985 input tokens; 10,761 output tokens, including 4,832 thinking tokens.
- Charge estimate at the project rate of US$4/M input and US$20/M output: US$0.799160.

## Recommended bounded check

Without changing candidates, thresholds, seeds, K selection rules or data roles, tabulate every candidate K under two A occupancy populations:

1. the registered stored-lidar future-complete proxy population; and
2. the full A input-only candidate superset.

This is a diagnostic bracket only. K must still be selected and, if authorized, frozen using the registered proxy population. The second population is not substituted into the selection rule.

Recommended GO conditions:

- the selected K at E, M and N is identical under both occupancy populations;
- the real missing-`ego_pose` count is zero, or every nonzero case has been explicitly resolved by the user; and
- no candidate becomes invalid for a reason outside the registered rules.

Recommended STOP conditions:

- any E/M/N K differs between the two occupancy populations; or
- the missing-pose count is nonzero and unresolved.

On STOP, the executor must not reselect K or silently switch populations. The result returns to the user for an explicit choice between freezing the registered proxy K with disclosure or making a formal amendment.

## Items to reconcile before the bracket check

- The A input-only candidate count in the supplied reason-count evidence is 17,620, while an earlier future-complete figure plus the reported future-incomplete estimate totals about 17,501. The approximately 119-record gap must be reconciled before treating the input-only population as an exact bracket endpoint.
- Confirm the previously required missing-`ego_pose` enumeration result; it was not present in the supplied advisory package.
- Report both discrepancy denominators: 0.3350% of all grid rows and approximately 0.40% relative to accepted records.

## Reason-label-only differences

The reviewer judges the 28,209 eligibility-preserving differences primarily a taxonomy/reporting limitation, not a K-materiality issue. They remain part of the disclosed difference total and must not be discarded.

## Authority boundary

This advisory PASS means the requested review was complete; it is not an execution authorization or scientific conclusion. It does not freeze K, authorize a sensitivity run, release the hold, start A4, use GPU, connect to the server or start training. An explicit user decision is still required.
