# Fresh cross-family review request — exact K bounded-bracket read action v1

Review only the proposed one-shot numeric read action. The core K bracket
implementation, fixed spec/plans and operational approval fix already received
fresh Claude Opus 5.5 PASS. This limited review must decide whether the new
exact read request and init draft faithfully bind those reviewed artifacts and
the recorded same-root upload PASS, and whether they preserve fail-closed
authorization and result handling.

Check at least:

1. The request authorizes only fixed D0/A input arrays and cannot reach B,
   targets, DBs, A future data, GPU, A4 or training.
2. The read entry requires the recorded same-root upload PASS, same spec SHA
   and unique remote root.
3. The stated 396-minute minimum quiet window correctly covers the unchanged
   runner budget: 1,800-second gate wait + 21,600-second worker + 60-second
   wrapper allowance + 300-second runner margin.
4. The clock, exact K authorization and policy expiry rules remain fail-closed.
5. Both scientific terminal statuses retain `actual_K_frozen=false`; no result
   can silently freeze K or authorize A4/training.
6. The proposed init remains fully locked and the action remains one-shot with
   close-before-read, no retry, cleanup or automatic reconnect.
7. The upload engineering evidence is sufficient for the gate's same-root
   predecessor check; do not treat upload PASS as numeric-read authorization.

Return exactly:

- `VERDICT: PASS` or `VERDICT: BLOCK`
- `SCOPE_COMPLETE: yes` or `no`
- numbered blocking findings with precise file/field references
- numbered non-blocking findings
- a concise statement of what the verdict does and does not authorize

Do not modify files. Do not infer server permission or user approval from a
PASS. K must remain unfrozen.
