VERDICT: PASS
REVIEWED_INPUT_SHA256: 2d9517efc174bb0aa6546dcab2954173a75bd2b677ca6884167a31575dfaba82

BLOCKING

None for this design revision. Round-2 B1 is closed at design level.

NON-BLOCKING

1. E-det evidence closeout is now correctly separated from training recovery. Transport rereads, pending C7 evidence, the permitted evidence reread and UNKNOWN resolution do not themselves authorize another training attempt. A confirmed failed pair member makes the existing triple INCOMPLETE, including tier-A OOM and Tier-B failures before or after a ruling. The row's factual class and retry eligibility remain recorded, but cannot authorize a same-triple pair repair. Q2 remains blocked at both lane counts, and decision-13 recovery remains a separately approved procedure outside 2b.

2. Whole-pair requeue is acceptable under the stated narrow condition: neither member has ever trained, both are evidenced as never started, and both are requeued together at max_parallel 2 under a new approved action. No decided training result is re-admitted. This preserves DD5's original-identity NOT_STARTED handling and check_edet_batch's composition requirement. It must not be inferred merely from absent evidence, UNKNOWN, or the latest status after an earlier training attempt.

3. Solo requeue and the single registered infrastructure retry are composition-valid. The solo is admitted alone at max_parallel 1, so no completed partner is rerun. Decision 13 specifically identifies incomplete pair-member cases; the proposed solo handling preserves the existing row-level retry rule, requires the Tier-B ruling where applicable, and refuses result-driven or exhausted retries. A successful solo retry still needs both acceptance stages and a valid report before COMPLETE_VALID; disjoint measurement windows remain checked.

4. Preserve the full section-5 rules in the implementation and regression suite, not only the motivating one-failed/one-completed example. In particular, both pair members failing with retry-eligible OOM must remain INCOMPLETE even though each row individually permits a retry and a two-row batch satisfies check_edet_batch. The triple-level rule must reject that same-triple recovery. Also retain tests for evidence-only closeout, whole-pair never-started requeue, solo never-started requeue, solo Tier-B REGISTERED_OOM, and retry exhaustion. These are implementation checks for the accepted design, not requests for additional recovery machinery.

5. The round-2 non-blocking corrections are handled:
   - C10 uses null for a category with no evaluated targets, while keeping unevaluable targets outside the denominator.
   - EVIDENCE_INCOMPLETE_AFTER_REREAD is assigned to its actual class, and H membership uses conditional closeout rather than the STOPS constant alone.
   - The claim about MEMORY_LIKE_USER_RULING being the only mutable stop reason is explicitly limited to Q1's main rows.
   - A Q1c proceed record does not establish coverage completion, remove outstanding work, authorize a retry, or convert missing evidence into a pass. Removing coverage obligations requires an explicit change.

6. The prior design-level closures remain intact: full-V0 C10 counting, both-head H reporting, Q1 Tier-B resolution before first-lock registration, and separation of E-det concurrency release from progression permission. The Q1c roster, version separation from frozen 2a, unchanged U path, joint-row gate, and preserved historical evidence remain consistent with the reviewed boundaries. The broad six-run waiting interpretation remains supported; the document's outstanding user confirmation and per-action approvals are not supplied by this review.

7. Verification: I read the complete 143,726-character input and verified its SHA-256 and all seven source-file hashes against REQUEST_RECORD.json. This is approval of the design only. No new implementation or executed regression results were submitted or approved, and no SSH, server, training, VPN or network command was run.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
