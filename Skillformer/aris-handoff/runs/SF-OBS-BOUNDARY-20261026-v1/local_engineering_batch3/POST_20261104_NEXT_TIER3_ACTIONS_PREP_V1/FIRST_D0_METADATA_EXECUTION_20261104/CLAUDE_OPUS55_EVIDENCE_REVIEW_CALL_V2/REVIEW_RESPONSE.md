VERDICT: BLOCK
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 1

## Scope Read

**Reviewer identity**
- I am Claude Opus 5.5, from the Anthropic model family. This is a fresh, single-turn, read-only review with no tools.
- I opened no files, recomputed no hashes, ran nothing and connected to nothing.
- Every SHA equality below compares supplied `<sha256>` labels with hash values written inside other supplied documents.

**Scope**
- I covered all eight required checks in `FIRST_D0_METADATA_EVIDENCE_REVIEW_REQUEST_V1.md` (`5a77c175…f5`).
- The scope is complete: every supplied artifact was readable, and every required check was evaluated. The verdict is BLOCK because of one blocking finding, not because of incomplete scope.

**Files read**

All paths below are under `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/`.

- `POST_20261104_CLAUDE_API_B_REVIEWS_V1/CALL08_FIRST_D0_EVIDENCE/REVIEW_RESPONSE.md` (`3e7b4c0a…`)
- `POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1/`:
  - `FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V5_DRAFT.md` (`1df92be5…`)
  - `FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V4_DRAFT.json` (`ce61a516…`)
  - `FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1/001_metadata_receipt.command.json`
  - `FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1/001_metadata_receipt.outcome.json`
  - `FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1/SUMMARY.json`
  - `FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1/parent_receipt.json`
- `POST_20261104_NEXT_TIER3_ACTIONS_PREP_V1/FIRST_D0_METADATA_EXECUTION_20261104/`:
  - `USER_APPROVAL_VERBATIM.txt`
  - `APPROVAL.json`
  - `EXECUTION_METHOD_RECORD.md`
  - `INIT_AUDIT.json`
  - `OPEN_AUDIT.json`
  - `CLOSE_AUDIT.json`
  - `TRANSPORT_STDOUT_NONBASE64_LINES_V1.txt`
  - `FIRST_D0_METADATA_LOCAL_ACCEPTANCE_REPORT_V1.md`

## Blocking Findings

**B-1: The user approval evidence does not support the confirmations recorded in `APPROVAL.json` and claimed in the acceptance report.**

What the approval file says:
- `USER_APPROVAL_VERBATIM.txt` (`ab6a6f19…`) reads: "现在就可以进行，1、2、4条我都确认，第三条我不知道你说的什么意思" ("Go ahead now; I confirm items 1, 2 and 4; I don't know what you mean by item 3"). This is followed by a bare "确认" ("confirm").

What the approval record and report claim:
- `APPROVAL.json` (`7f0515d9…`) records every user-confirmation field as affirmatively confirmed:
  - `vpn_connected_user_confirmed: true`
  - `local_awake_user_confirmed: true`
  - `occupancy_hold_user_guaranteed: true`
  - `other_mainline_server_action_running_user_confirmed: false`
  - `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed: 20`
- Section 1 of `FIRST_D0_METADATA_LOCAL_ACCEPTANCE_REPORT_V1.md` states: "The user confirmed VPN connectivity, local wakefulness, no other-mainline server action, at least 20 minutes before its next preflight/launch, and the occupancy hold."

Why this blocks:
- The primary evidence shows the user explicitly did not understand one of the numbered items.
- The supplied evidence omits three things:
  - the numbered question list that was presented to the user;
  - which `APPROVAL.json` field or fields item 3 corresponds to;
  - any clarification given between the two utterances.
- The trailing "确认" therefore cannot be shown to be an informed confirmation of item 3.
- Request v5 makes these user confirmations gate preconditions. These are the occupancy, VPN, local-wake and ≥20-minute window fields, plus `running=false` with five null coexistence fields.
- Running `record-result PASS` would ratify an action whose authorization record is not substantiated by its own verbatim source.
- The gate accepted the approval file, as shown by `OPEN_AUDIT.json.approval_record_sha256 = 7f0515d9…`. That proves only hash binding, not the fidelity of the record's content.

Closure path (evidence-only, no retry, no server action):
- Supply the verbatim numbered prompt shown to the user.
- Supply the clarification of item 3 and the user's reply.
- Supply local timestamps showing the final "确认" followed the clarification and preceded init at `2026-11-04T05:04:42Z`.
- Supply a mapping from each numbered item to its `APPROVAL.json` field.
- If item 3 was not in fact confirmed, record that disclosure for the user and the policy owner to decide.

Until then, keep the hold and do not run `record-result`.

## Non-Blocking Findings

**NB-1: The server clock appears to be skewed, and the report does not disclose it.**
- `parent_receipt.json.recorded_at_utc` is `2026-11-04T05:01:18.197947Z`.
- That is about 4 minutes before local init (`05:04:42Z`) and before the runner window (`05:05:19Z`–`05:05:22Z`, from `EXECUTION_METHOD_RECORD.md`).
- The likely explanation is a server clock about 4 minutes behind local time. The report and method record note only that local timestamps are not server-clock timestamps.
- The receipt's own timestamp contradicts the execution window and should be stated explicitly.
- The receipt reached the local machine through this run's stdout (SHA chain below), so it is tied to this run's transport. However, I cannot verify from the supplied text that it was generated during this run rather than emitted from a pre-existing file. The remote script bytes (`10ed30c2…`) were not supplied.

**NB-2: The pre-execution review bound in the approval is narrowly scoped.**
- `APPROVAL.json.review_response_sha256 = 3e7b4c0a…` is CALL08. CALL08 is a B-1-only rereview of the import-prep package. It explicitly "grants no authorization for any server connection, policy init/open, receipt generation" and says "the v0b04 pre-closeout prohibition remains in force".
- Review206 itself (`7c4ad29a…fb38`) was not supplied.
- From the supplied text, I cannot confirm two things:
  - that review206 plus CALL08 together constitute the required pre-execution review of request v5;
  - that this action falls outside the v0b04 prohibition.
- Request v5's own header still says `NOT_REVIEWED / NOT_APPROVED`, which is a stale status line.

**NB-3: Some policy-entry claims rest on the report alone.**
- `attempts_started=1`, "no result history" and `result_status=EVIDENCE_PENDING_INTERPRETATION` appear only in the report and the method record.
- The policy file (`f20e9869…`) was not supplied.
- `CLOSE_AUDIT.json.execution_started: true` is consistent with these claims but does not prove the attempt count.

**NB-4: Only a derivative of stdout was supplied.**
- `TRANSPORT_STDOUT_NONBASE64_LINES_V1.txt` omits the base64 body.
- Decoded-versus-saved receipt identity therefore rests on hash equality alone. This is the method the request specifies ("by the runner's receipt SHA").
- `RECEIPT_BYTES=13102` and `stdout_bytes=18472` are unverifiable sizes.

## Evidence

**Check 1: hash agreement — pass on binding.**

| Item | Value | Where it appears |
|---|---|---|
| Request v5 | `1df92be5…c2f8` | supplied label; init draft `approved_request_document_sha256`; `APPROVAL.request_document_sha256`; `SUMMARY.request_document_sha256`; report |
| Runner v4 | `48525288…9714` | request v5; init draft; `APPROVAL`; `SUMMARY`; command path in method record |
| Gate v3 | `487d99f6…84c5` | request v5; init draft; `updater_sha256` in all three audits |
| Receipt tool | `7bf5f506…` | init draft; `APPROVAL`; `SUMMARY`; stdout `CONTROL formal_parent_receipt_v2.py` |
| Receipt spec | `ccbff3ab…` | init draft; `APPROVAL`; `SUMMARY`; stdout `CONTROL`; `parent_receipt.spec_sha256` |
| Acceptance decision | `37ac7871…` | init draft; `APPROVAL`; `SUMMARY`; stdout `CONTROL`; `parent_receipt.acceptance_decision_sha256` |
| Init record | `ce61a516…` | supplied init draft label; `INIT_AUDIT.init_record_sha256` |
| Approval | `7f0515d9…` | supplied label; `OPEN_AUDIT.approval_record_sha256` |

Other bindings:
- The target entry `first_d0_metadata_receipt_v3_generic_20261102` and the record directory `FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1` match request v5 and the audits.
- `occupancy_window_id` matches across `APPROVAL`, `OPEN_AUDIT` and `SUMMARY`.

**Check 2: fail-closed policy sequence — pass.**

The policy SHAs form an unbroken chain:
1. Init: `66e30d76` → `19c0c8b1`, with `execution_forbidden_after: true` and switches `[]`.
2. Open: `19c0c8b1` → `5a624b57`, with five switches true and `execution_forbidden_after: false`.
3. Close: `5a624b57` → `f20e9869`, with switches `[]`, `execution_forbidden_after: true` and `execution_started: true`.

Supporting details:
- `non_target_entries_equal: true` with a count of 92 in every audit.
- `server_connection_performed: false` in every gate step.
- `SUMMARY.policy_sha256 = 5a624b57`, which is the open state, as expected during the run.
- The local time order is init `05:04:42Z` < open `05:04:51Z` < runner `05:05:19Z`–`05:05:22Z` < close `05:05:32Z`.
- The close hash equals the method record's close audit `81708d2a…`.

**Check 3: transport — pass.**
- `command.json` has a single `ssh.exe` argv and `shell: false`. It sets `BatchMode=yes` and `StrictHostKeyChecking=yes`. The remote `timeout -k 5 2520` and local `limit_seconds: 2580` match request v5.
- The outcome and `SUMMARY.step` record `returncode 0`, `timed_out false`, `retry_performed false`, `transport_error null` and `stderr_bytes 0`.
- The report's stderr hash `e3b0c442…` is the SHA-256 of empty input.
- `SUMMARY` records `ssh_connections: 1` and `cleanup_performed: false`.
- The method record shows one runner start with `APPROVED_ONCE`.
- The stdout derivative ends with `STREAM_COMPLETE`.

**Check 4: resource preflight — pass.**

| Metric | Measured | Threshold |
|---|---|---|
| load1 | 11.32 | ≤ 24 |
| MemAvailable | 47,040,868 KiB | ≥ 8,388,608 KiB (8 GiB) |
| I/O PSI some avg60 | 3.21 | ≤ 10 |
| I/O PSI full avg60 | 2.87 | ≤ 5 |

- `PREFLIGHT_PASS` appears on sample 1, before the `CONTROL` lines and the tool's return.

**Check 5: receipt consistency — pass, by SHA.**

SHA identity:
- Stdout `RECEIPT_SHA256`, `SUMMARY.receipt_sha256` and the `parent_receipt.json` label all equal `a93bf387…`.
- The derivative's source SHA `4f5e05a5…` equals the report's stdout hash.

Receipt fields:
- `status: ENGINEERING_ACCEPTED`
- `parent_log`: `2021.05.14.00.01.18_veh-30`
- `role: D0`
- `records: 239`
- `exclusion_count: 10`, which equals `exclusions.count: 10`
- Inputs and targets manifests are pinned by path and SHA.
- `summary_sha256` equals `evidence_sha256.stdout` (`40041f20…`).
- `stderr.sha256` equals `evidence_sha256.stderr` (`d9467a5e…`).

Resource arithmetic (all checked by hand):
- `read_bytes`: 808,964,096 + 4,096 = 808,968,192.
- `rchar`: 2,350,213,471 + 836,843 = 2,351,050,314.
- Ratios: 0.23541, 0.41301 and 0.60992 match their limits.
- Per-record values: 9,837,030.60 and 3,384,804.15 match the totals divided by 239.
- `max_rss` of 995,028 KiB is consistent across GNU time and `wait4`.
- The report's resource table matches the receipt.

**Check 6: no array-content validation — pass.**
- The receipt records `numeric_arrays_read_by_receipt: false` and `arrays_checked: false`.
- Each of the 16 `numeric_artifacts` entries has `content_rehashed_by_receipt: false`, with lstat fields and a `content_sha256_from_manifest`.
- `SUMMARY.numeric_arrays_read_by_receipt: false`.
- Report section 4 states lstat-only use with reused manifest hashes. It does not claim content validation.

**Check 7: report limits — pass on scope.**
- The report discloses that arrays were not inspected and the loader was not run.
- It discloses the historical stderr as nonempty and `REVIEWED_NONFATAL`, and states `scientific_conclusion=false`.
- Its conclusion is limited to "receipt-consistent, engineering-accepted metadata record".
- However, its section 1 approval claim is contradicted by the verbatim source (see B-1).

**Check 8: sufficiency for `record-result PASS` and hold release — not sufficient.**
- The technical execution evidence (checks 1–7) is internally consistent.
- The authorization record does not substantiate the user confirmations (B-1).
- This review does not state that `record-result` or release may proceed.
- Under the request's own terms, a BLOCK verdict does not release the hold and does not authorize a retry.

## Limits

- I recomputed no hashes or sizes. All equalities rely on supplied labels and quoted values.
- The following were not supplied:
  - the remote script bytes;
  - the raw stdout or base64 body;
  - the post-close policy file;
  - review206;
  - the gate, runner and receipt tool sources.
- The policy-entry counters and the generation time of the receipt are therefore documentary claims only.
- I have not proposed any new scientific scope or server action. The closure path for B-1 is local evidence supply only.
- This review grants no authorization for:
  - `record-result`;
  - releasing the occupancy hold;
  - a retry;
  - import, K, A4, GPU use or training.