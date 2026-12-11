Model: Codex / GPT-6 (OpenAI) · Reasoning effort: high
Known cross-family review of Claude Opus 5.5 / Anthropic; ongoing, non-fresh session.
REVIEWED_REQUEST_SHA256: f988aa5e319d7aa6c58f20a5bdd73f06663783921f901f65e19337659d9e9019
The supplied design, implementation and named evidence SHAs match. I inspected the code and saved test records without executing the reviewed programs or tests, contacting a server, or changing files.
BLOCKING

1. The fixed batch deadline does not constrain an action’s expiry.
Locations: [common v24, lines 1196–1205 (line 1196)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/a4_action_common_v24.py:1196), and [executor, lines 733–747 (line 733)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/execute_delegated_action_v14.py:733).
`check_batch_approval` checks that the batch has not expired now. However, `validate_approval` bounds the action’s `expires_at` only by the confirmed window and reply + seven days. It never bounds it by the normalized `batch_valid_until_utc`, including the optional fixed `until_utc`.
The executor likewise derives the action expiry without that fixed deadline. Consequently, a batch with ten minutes remaining can admit a 1,800-second readback when its window confirmation and reply-based deadline extend further. The preparatory calls fit within ten minutes, and the runner’s repeated validation still passes because the batch has not expired when SSH starts. The action can then continue beyond its approved fixed deadline. A launch can similarly authorize detached work past that deadline.
This contradicts approved design §3.6, which explicitly requires every action expiry to remain inside batch validity. It affects authorization duration, not an evidence label.
Fix: For batch members, require the action’s local expiry to be no later than the freshly derived batch validity. Make the executor construct a conforming approval or refuse when the unchanged action limits and run projection cannot fit. Preserve the existing clock conversion and margins.
Required regression: Exercise the real approval validator and runner with a still-valid batch whose fixed deadline is earlier than the proposed action expiry. Cover readback and launch, including zero SSH calls on refusal. The current `test_runner_revalidates` only invokes `check_rerun_approval` directly; it does not exercise this action-expiry path.
2. Preparatory calls and monitoring can continue after the readback sequence requires `REPORT_USER`.
Locations: [wrapper `turn`, lines 84–87 (line 84)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/batch_call_v1.py:84), [monitor `authorize`, lines 74–85 (line 74)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/monitor_rerun_v1.py:74), and [the existing predecessor rule (line 510)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/a4_action_common_v24.py:510).
Concrete path:
   * `_r1` closes as `READBACK_FAILED` because envelope validation or evidence writeback failed.
   * Its authenticated failure phase is `other`, so `predecessor_eligible` refuses `_r2` and `amended_state` returns `REPORT_USER`.
   * The target remains active and `_r2` is absent.
   * The wrapper nevertheless allows `_r2`’s probe and clock: those two facts satisfy its entire readback turn check.
   * The monitor also remains callable because the target is active, no readback is open, and `_r3` has not been attempted.
Thus, remote calls remain possible under the batch after approved design §3.9 says `REPORT_USER` ends it. The same shallow turn check permits `_r3`’s preparatory calls before `_r1` exists.
The eventual readback gate still refuses the invalid sequence; this finding concerns the earlier remote calls, not unauthorized training or occupancy release. It is an authorization-boundary issue, not a label issue.
Fix: Before claiming a preparatory-call slot, enforce the applicable readback sequence and predecessor eligibility using the live policy and its bound evidence. For batch monitoring, also refuse continuation when that sequence has reached a user-report stop. Reuse the existing rules; retain occupancy and evidence.
Required regression: Closed `_r1` with validation/writeback failure must yield zero subsequent probe, clock and monitor SSH calls. An out-of-order `_r3` must also be refused. Proven transport failures and the permitted `UNRESOLVED`/`RUNNING_BY_READBACK` continuations must remain allowed.

NON-BLOCKING

* The inventory test does not establish coverage of the original-site subprocess. [Its probe calls `chain_for(READBACK_ORIGINAL)` inside the 241 interpreter (line 45)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_V1/test_batch_calls_v1.py:45), whereas production classification uses `original_in_own_process`. Extend the inventory check to that namespace, or explicitly document its existing classifier-byte equality and original-plan bindings. The current test should not be described as proving the complete cross-process import inventory.
* Correct the stale design-version comments when producing the repair version; several batch functions still name design v2/v3.

The fixed-slot implementation, exclusive claims, retained crash states, executor slot bindings, independent plan reconstruction and 241-only restriction are consistent with the reviewed design. The supplied `wb2` records support the stated second-item progression: one injected probe, clock and action call, followed by close and result registration with occupancy retained. The server logs report 75/75 and 62/62; these were inspected, not independently rerun. The real mixed-site prerequisite remains outstanding as disclosed.
This review does not authorize a server action.
VERDICT: BLOCK
