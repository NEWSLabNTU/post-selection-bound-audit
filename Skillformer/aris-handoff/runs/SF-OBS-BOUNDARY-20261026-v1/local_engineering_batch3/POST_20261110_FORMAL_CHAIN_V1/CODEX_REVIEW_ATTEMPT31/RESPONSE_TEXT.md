VERDICT: BLOCK
REVIEWED_INPUT_SHA256: e69460cfc54fbc5ed773ef3751cec59c189bac88f3ea20b116406007bc7c930f

BLOCKING

B1. Section 3.6's bind operation relies on a field absent from the frozen U output.

The design says U_EXTENSION_BINDING.json will use "the view SHA named inside the output's calibration_arm pins". compute_u_v4 does not emit that field. calibration_arm contains per-row classification, attempt identity, retry count and verified evidence/metric fields; neither it nor the report identifies the input bundle or history-view SHA. The report's calibration_plan_sha256 identifies the unchanged plan, not the transformed histories.

Consequently, bind <check> <compute_u output> <report> cannot perform the stated check through that interface. Merely recording the supplied files together would not establish that the output corresponds to the checked view. This matters for ordinary accidental mixing of outputs, not a hostile operator.

Revise section 3.6 to specify an executable verification using the actual frozen interfaces, including how the computed calibration-arm results are checked against the verified view. Keep the original histories, eligibility check and selected later evidence connected throughout the documented workflow. Do not add a field to the frozen output while claiming its contract is unchanged.

Add a regression that pairs a valid extension check with an output/report from a different view or selected attempt and requires refusal. A successful view-to-compute example and writing a binding file do not establish this property.

B2. Extension admission is not restricted to the specific original failure authorized by v6.2.

Section 3.1 checks calibration schema, run_id ucal_out_1001, head, matching failure projection, amendment text and decision text. It does not require the original calibration plan/batch or the original attempt s2_k1_ucal_out_1001 and its accepted failure. Matching a supplied record's attempt ID and failure SHA to a supplied attempt is not the same as limiting the authorization to that original attempt.

The once-per-history condition does not close this gap: a different calibration history with the same row name can receive its first exception, including a timeout that occurred under the new cap. v6.2 authorizes one exception for the existing batch-1 failure; it makes every timeout under 10 hours final.

Restrict the exception to the already identified original plan and accepted failure before it can make a row launchable. Use the existing amendment/attempt/evidence records; no new general authorization mechanism is needed. Also specify where the full eligibility condition is established before launch: the frozen failure projection has no top-level phase field, while v6.2 requires phase=training. Section 3.6 checks that field only later, during U preparation.

Add admission-level refusal tests for another calibration plan with the same row name, another matching timeout attempt, a timeout under the new cap, and missing or contradictory original eligibility evidence. These must fail before training admission, not only before U computation.

NON-BLOCKING

1. Integrity and review scope.

I read the complete input and checked its SHA-256 and all seven listed file hashes; all matched. I also inspected the relevant frozen preparation, ledger, scheduler, classifier and U-input-builder paths locally. This is a design review; no proposed derivative implementation or test result has been validated.

2. The derivative approach and verified-view concept are reasonable.

Separate t-named modules can preserve the frozen 2a/2b/2c files. The rulings channel already reaches continuation validation and ledger reads, so using a distinct extension-record schema there is reasonable. Counting only registered infrastructure-failure dispositions preserves independence from the time-limit exception.

Removing exactly the authorized historical timeout from a separate computation view can let frozen compute_u_v4 apply its unchanged rule to the later attempt. The authoritative ledger must remain intact. The view must preserve every other attempt, identity, request and ruling; no renumbering or selective removal of later failures is permissible.

The unchanged u_approval_check_v2 remains compatible with genuine v4 output. It does not itself validate the extension check or binding. The completed, corrected extension workflow and its disclosures therefore remain prerequisites to presenting U for confirmation.

3. Cap, order and failure semantics.

For the proposed b2 configuration, the generator iterates the registered roster in seed order and forces max_parallel=1. The inherited scheduler consumes that order and pauses remaining runs on a verified failure. The proposed 124,380-second base window is arithmetically correct.

The generic <=21,600-second branch may remain for ordinary calibration configurations, but the authorized v6.2 continuation must use exactly 36,000 seconds for its output rows. Test that the extension cannot accidentally be launched under a smaller cap through that branch. Separate approvals still need adequate expiry, margins and resource allowances.

A later timeout or numerical failure must remain in the view and produce its normal stop. An OOM retry must neither reset nor grant a time-limit exception. Never-started attempts must retain their existing requeue semantics.

4. Complete the U-path regression coverage.

The proposed lifecycle tests cover several important classifier cases, but the view tests principally describe successful U computation and malformed inputs. Exercise the actual view followed by frozen compute_u_v4 for a later timeout, numerical failure, failed learning gate, pending infrastructure retry, exhausted retry, never-started requeue and unresolved evidence. Verify the appropriate stop or refusal and absence of numeric U.

Include tier-B REGISTERED_OOM and NOT_OOM rulings and verify they survive view construction unchanged. Test a view request made before a later accepted attempt exists: build_u_inputs_v1 currently includes the accepted last timeout in runs, so the design's statement that the removed attempt has no runs entry is true only after a later attempt has become the last attempt. Define refusal or another explicit non-numeric outcome for the earlier state.

5. Do not imply that disconnect retry evidence is already implemented.

eng_gates_v2 explicitly has no registered disconnect evidence form; DISCONNECT_EVIDENCE_KINDS is empty. Transport failure or UNKNOWN must retain its existing stop/report handling. The design may preserve the registered rule without inventing a disconnect definition, but tests and documentation should distinguish that from implemented OOM retry eligibility.

6. Preserve provenance and approval boundaries.

The corrected workflow should present the original timeout, v6.2 exception, full history, computation view and existing exposure disclosures together with the eventual U result. Frozen compute_u_v4's built-in report describes v6.1 and does not independently disclose this later resource amendment.

Neither this design review nor confirmation of v6.2 authorizes a server action, approves U, or permits E to begin. Implementation review and the existing per-action approvals remain required.

I performed only local read-only inspection and created only this response file. I executed no SSH, server, training, VPN or network command.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
