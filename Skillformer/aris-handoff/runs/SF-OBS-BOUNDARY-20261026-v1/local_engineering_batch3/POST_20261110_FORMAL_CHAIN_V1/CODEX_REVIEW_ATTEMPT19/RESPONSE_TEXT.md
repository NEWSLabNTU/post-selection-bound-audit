VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 09bded083981f48869defcbb1123a05abe64f75da661a94e744d698623686168

BLOCKING

B1. Section 5 still promises an E-det recovery path that conflicts with decision 13 and the frozen pair-composition rule.
The new PENDING definition includes a tier-A OOM retry, and a Tier-B row awaiting a ruling, as closeouts that can finish the triple without a new identity. Consider pair_a failing with an accepted OOM while pair_b completes. The approved classifier correctly makes pair_a INFRA_RETRY_ONCE, but that row-level retry eligibility does not make the E-det triple recoverable under its existing identity. e_roster_v1.check_edet_batch requires both pair roles together at max_parallel 2; stage v19 enforces that composition and continuation eligibility. Retrying pair_a alone is refused; including the completed pair_b requires re-admitting a decided row. ENGINEERING_DECISIONS_V1 decision 13 explicitly requires a new user-approved identity when a pair member fails. A Tier-B ruling of REGISTERED_OOM reaches the same conflict.

The separation of progression from concurrency closes the original release-1 bypass, but this PENDING branch leaves the design internally inconsistent with its own INCOMPLETE/restart branch.

Required correction: distinguish recoverable evidence closeout from a training retry that cannot preserve the E-det triple. An unresolved Tier-B classification may wait for its ruling, but do not promise that a resulting row-level retry can complete the existing pair. When a pair member is confirmed failed, retain the classifier's factual retry eligibility while routing triple recovery through decision 13's separately approved new-identity procedure, outside 2b. Do not re-admit the completed partner or weaken the pair-composition rule. Add cases for one accepted tier-A OOM plus a completed partner, and Tier-B followed by REGISTERED_OOM plus a completed partner. Both must block Q2 at either lane count and must not offer an impossible same-triple continuation.

NON-BLOCKING

1. Original B1 is closed at design level. Section 8 now specifies a separate full-V0 counting loop, excludes ADE arithmetic from the criterion, visits the final partial batch, checks completeness, separates unevaluable targets, and defines per-target and pooled category counts. The frozen training fail-stop remains unchanged. Clarify that a category with zero evaluated targets has an undefined/null proportion, not zero or a division by zero. Implementation review must verify the actual loading and inference path; no implementation is approved here.

2. Original B2 is closed. The decision table now carries H rows from either head, and the ruling check independently requires both H and the unresolved set to be empty. The same-head and opposite-head examples and ruling-refusal checks address the identified class of error.

3. Original B3 is closed for Q1 at design level. MEMORY_LIKE_USER_RULING remains unresolved until the ruling and any lawful resulting closeout complete. Registration therefore cannot prematurely eliminate the registered Tier-B retry path.

   The intended partition covers all 12 approved STOP_REASONS for its stated Q1 scope:
   - NUMERIC and GATES belong to F.
   - MEMORY_LIKE_USER_RULING belongs to W.
   - INFRA_RETRY_SPENT, MEMORY_LIKE_RULED_NOT_OOM, TIME_LIMIT, CONFIGURATION and OTHER_FAILURE belong to H.
   - EVIDENCE_INCOMPLETE_AFTER_REREAD also belongs to H, through closeout == STOP.
   - LOW_END_CLEARLY_NOT_LEARNING, REFERENCE_DID_NOT_PASS and REFERENCE_UNAVAILABLE cannot occur on Q1's main rows.

   Correct section 4.1's explanatory parenthesis: EVIDENCE_INCOMPLETE_AFTER_REREAD accompanies class EVIDENCE_INCOMPLETE, not OTHER_STOP_REPORT. The broad definition of closed stops and the explicit inclusion of this reason convey the intended behavior, but implementation must use the conditional closeout result rather than membership in the STOPS constant alone. Test rereads_used == 0 as O and the exhausted reread as H. The claim that only one stop reason can change through a registered event is valid for Q1, not for arbitrary low-end rows whose reference can later resolve.

4. Original B4's main admission defect is closed: release 1 no longer authorizes progression, and a failed or incomplete triple blocks Q2. A valid completed triple missing a concurrency criterion can still proceed serially. The remaining recovery inconsistency is B1 above.

5. The Q1c stage-2 gate is acceptable as an explicit user-controlled progression decision. It checks every non-passing row, binds the decision to the current history, and preserves the row's class and evidence. A proceed record must reflect an actual decision addressing that unresolved row; it does not establish coverage completion, discharge remaining Q1c work, authorize a retry, or turn missing evidence into a passing result. Any decision to remove the six requested coverage runs would require an explicit change to that obligation, rather than being inferred from PROCEED_TO_STAGE2.

6. The Q1c roster, separate plan schema, unchanged U path, separately versioned E chain, first-lock registration, and row-level joint gate remain consistent with the reviewed design boundaries. The joint wording is now aligned. The broad six-run waiting interpretation remains supported; the document's outstanding user confirmation and all per-action approvals remain separate from this review.

7. I read the complete 185,070-character input and verified its SHA-256 and all ten source hashes in REQUEST_RECORD.json. I checked the frozen classifier, roster and stage interfaces and the cited decision-13 text locally. No SSH, server, training, VPN or network command was run. This is a design review, not approval to deploy or execute.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
