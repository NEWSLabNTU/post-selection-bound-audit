Model: Codex / GPT-6 (OpenAI) · Reasoning effort: high
Known cross-family review of Claude Opus 5.5 / Anthropic; ongoing, non-fresh session.
REVIEWED_REQUEST_SHA256: 9cbb101d35f525eea912cf29fc6123220cfc7a86ad7141454eeeae06e2e4095e
The supplied design, previous response and four referenced call-site SHAs match. The underlying design and amendment SHAs also remain unchanged. I performed a read-only review: no reviewed programs or tests were executed, no server was contacted, and no files were changed.
The reply-dependent specification problem is closed: §3.2 now fixes only the validity rule, and §3.6 derives the deadline without changing approved bytes. The wrapper also closes the previously missing expiry checks for preparatory calls. However, its proposed claim mechanism leaves one blocking authorization issue.
BLOCKING

1. Single-use labels do not enforce one probe and one clock measurement per authorized action.
Location: [§3.7, wrapper steps 4–6 and executor binding, lines 157–180 (line 157)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_BATCH_APPROVAL_DESIGN_V3.md:157).
The exclusive claim is `BATCH_CALLS/<kind>_<label>/`. This prevents reuse of a label, but allows repeated calls for the same member, action and plan simply by supplying different labels.
A static counterexample is:
   * Call `probe` for the approved launch with label `p1`; it makes one SSH connection.
   * Call it again for the same launch with label `p2`, while validity remains sufficient.
   * Both claim directories and both underlying probe directories are new, so every stated wrapper check passes.
   * The executor can subsequently use `p2`. Nothing in the proposed checks rejects the extra `p1` connection.
The same applies to clock measurements, including replacing a failed measurement with another label. `USED_BY.json` prevents evidence reuse; it does not limit how many remote measurements were made.
This exceeds the unchanged allowance of one probe and one clock measurement per invocation, stated in [the base design §5.1, line 432 (line 432)](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/RERUN_CHAIN_DESIGN_V10_1.md:432). It affects actual remote-call authorization, not merely evidence labels.
Fix: claim a fixed authorization slot for the intended action invocation and call kind—such as `(action entry, attempt number, probe|clock)` in a fixed production ledger. Store the label, member, plan and approval pins inside that claim. Changing the label, bindings directory or member-file path must not create another allowance. Preserve failed or uncertain claims; any additional call must follow an explicitly authorized replacement procedure.
Add refusal tests for:
   * the same action and kind with a different label;
   * repetition after a failed or timed-out call;
   * copied bindings or a relocated member record;
   * concurrent claims using different labels.
Each must demonstrate that only the permitted first call reaches SSH. Distinct authorized actions and readback entries should retain their own slots.

NON-BLOCKING implementation requirements

* The independent reconstruction rules, immutable validity specification, 241-only restriction and later-member walk now address the previous implementation requirements at the design level.
* The code-inventory test must cover lazy and path-loaded dependencies, including the clock measurement helper; importing top-level modules alone may not load all of them.
* Keep the synthetic PASS classification explicitly disclosed. The real mixed-site original-readback verification remains required before first preparation.
* This conclusion concerns the design only. The wrapper, validators and tests still require the announced code review; it authorizes no server action.

VERDICT: BLOCK
