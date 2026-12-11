Model: Codex / GPT-6 (OpenAI) · Reasoning effort: high
Known cross-family review of Claude Opus 5.5 / Anthropic; ongoing, non-fresh session.
REVIEWED_REQUEST_SHA256: 59afea1f74cb3bd930000112824d305fc03b507a2ebd45d672b15a334a786534
The request, design and referenced context SHAs match. I performed a read-only review; no reviewed programs or tests were executed, no server was contacted, and no files were changed.
One approval for a fixed, conditional batch is a sound approach. It need not require advance approval of every future byte sequence, provided the approved specification fixes the permitted derivation and every execution boundary enforces it. This draft does not yet establish that completely. Five blocking findings remain.

1. The roster rule conflicts with the first-item requirement when L is already out.
Location: [§1 item 1 and §3.1, lines 18 and 41 (line 41)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md:41).
The specification must contain every run whose state is `pending`, ordered L then Q, while its first item must equal the live `NEXT_ATTEMPT`.
These conditions are not always compatible. For example:
   * `lraw1001` has a definitive failure;
   * other L runs remain individually `pending`;
   * Q is pending.
The reviewed `amended_state` retains those individual L states but selects the next Q run because L is out. The proposed roster starts with a pending L run instead, so specification construction cannot succeed.
Fix: distinguish individually pending runs from eligible future work. Exclude runs belonging to an already-out or stopped candidate, preserving the original skip reasons. Include potentially needed Q work conditionally when L remains pending. Specify this mechanically and test L-out/Q-pending, L-pending/Q-out, and both-pending cases.
2. The new review contract neither covers later bindings through the existing executor nor pins all code entrusted with deriving them.
Locations: [§3.1–§3.4 (line 38)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md:38), [executor review checks (line 662)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/execute_delegated_action_v14.py:662), and [current chain pin set (line 77)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/a4_action_common_v24.py:77).
The executor currently requires the reviewed request record to contain the exact current plan, request document, manifest and amended-state output SHAs. Item 2’s artifacts do not exist when the batch is reviewed. Changing only `check_rerun_approval` therefore leaves item 2 refused by `check_review`.
Conversely, merely relaxing that check would remove a necessary boundary. The proposed `chain_sha256 = chain_pins()` does not include `prepare_rerun_v1`, `amended_state_v1`, `classify_attempt_v1`, or the executor. The approved batch would therefore not itself pin all code entrusted with generating plans and deciding which approved item may run next.
Fix: define the replacement batch-review contract explicitly:
   * pin the specification and complete relevant generator/controller/validator closure, including the site profile;
   * verify those pins at preparation and execution;
   * distinguish review-covered fixed inputs from mechanically derived member artifacts;
   * preserve reviewer-originated request association;
   * update the executor’s review-coverage check accordingly, without pretending the original review listed future plan SHAs.
Test changed generator/controller bytes and a later member that passes under the unchanged batch review through the real executor.
3. “Plan within spec” leaves unapproved degrees of freedom in later plans.
Location: [§3.4 items 3–4, lines 71–79 (line 71)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md:71).
Existing `validate_plan` checks do not fix every limit to the preparer’s output. For example, the preparer generates readbacks with `action_seconds=1800`, but the validator accepts any integer from 1 through 3600. Launch return limits also admit a range.
For later items, a member record can bind a modified plan’s SHA to itself. The listed batch checks would accept a 3600-second readback targeting the correct launch, even though the approved derivation produced 1800 seconds. Self-consistent member pins do not establish authorization.
Fix: specify exact per-action limits and templates, either directly in the batch specification or through an approved deterministic derivation that validators independently compare against. Explicitly enumerate the dynamic fields allowed to differ—such as authenticated ledger evidence and resulting pins. Add refusal tests for changed readback duration, return caps and other non-enumerated fields.
4. The approved window is not connected to each invocation’s evidence, and batch expiry is underspecified.
Locations: [§3.1 `window` (line 46)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md:46) and [§3.5 (line 84)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md:84).
The specification pins a window confirmation, but §3.4 never requires an invocation’s `coexistence.window_confirmation` to match it. Existing validation checks whichever window the invocation supplies; it does not establish this new batch-specific equality.
There is also no batch `expires_at` field in §3.2’s exact schema, although §3.5 relies on one. `auth_expires_at` is the projected run authorization, whereas the existing executor separately derives action expiries. The monitor currently checks its seven-day bound and active target, not the batch’s pinned quiet-window end.
Fix: define the distinct expiry meanings and their clock domains. Require each invocation to use the approved window bytes and covered job/reply records. Define and enforce the batch validity boundary for upload, launch, readbacks and monitoring, preserving the existing margins and seven-day maximum. Refreshing or extending the window must follow the explicitly approved replacement process. Test substituted windows and monitoring/readback after batch expiry.
5. The planned two-item walk cannot reach item 2 under the unchanged exhaustion rule.
Location: [§4, line 99 (line 99)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V1.md:99).
The walk proposes stopping item 1 at its admission guard, accepting its terminal result, and then obtaining `NEXT_ATTEMPT` for item 2.
A guard deadline stop produces `NOT_STARTED_DEADLINE`, class (三). For an extra attempt, that means exhausted. The candidate stops, and `amended_state` returns `STOPPED_EXHAUSTED`, as k8 already demonstrated. It cannot advance to item 2.
Fix: retain the guard-stop case as a negative test proving that no later member launches. Use a separately identified synthetic, authenticated passing terminal fixture for the positive two-item progression test, without mocking `amended_state`’s decision. Also test a definitive L failure that skips remaining L work and conditionally advances to eligible Q work.

Non-blocking implementation notes:

* Define the validator’s normalized return contract: current executor, gate and monitor callers consume approval text, reply time and review pins that the proposed member record does not contain directly.
* Clarify that `k` is a reservation index. Separate approval for a higher reservation must not imply permission for another possibly-started training attempt.
* Keep the real original-readback mixed-site verification as a prerequisite; the batch amendment does not remove it.

The intended amendment can preserve v5’s scientific rules while changing approval granularity. The current draft needs the authorization and sequencing gaps above resolved before implementation.
VERDICT: BLOCK
