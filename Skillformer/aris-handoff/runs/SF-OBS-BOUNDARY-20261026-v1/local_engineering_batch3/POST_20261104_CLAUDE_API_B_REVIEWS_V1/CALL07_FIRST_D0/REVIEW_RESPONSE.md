VERDICT: BLOCK
SCOPE_COMPLETE: no
BLOCKING_COUNT: 1

## Scope Read

**Reviewer identity:**
- Claude, Anthropic model family. This is cross-family relative to the Codex same-family provisional reviewer.
- Fresh, single-turn, read-only session.
- I had no tools. I did not open files, recompute hashes, run tests, or connect to anything.
- All SHA comparisons below match the `<sha256>` labels in the supplied documents against SHAs cited inside other documents. I did not independently hash any bytes.

**Documents actually read (all under `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/` unless noted):**

`POST_20261103_FIRST_D0_IMPORT_PREP_V1/`:
- `USER_WK_ENDED_CONFIRMATION_V3.md`
- `CURRENT_BRANCH_SELECTED_V3.json`
- `FIRST_D0_IMPORT_EXECUTION_REQUEST_V3_DRAFT.md`
- `WK_ENDED_FALSE_APPROVAL_NOT_AUTHORIZED_V1.json`
- `DELIVERY_REPORT_V3.md`
- `MANIFEST_V3.json`
- `OLD_FILES_SHA_BEFORE_WK_SELECTION_V2.json`
- `CURRENT_BRANCH_UNRESOLVED_V1.json`
- `CURRENT_BRANCH_SELECTED_V2.json`
- `FIRST_D0_IMPORT_EXECUTION_REQUEST_V2_DRAFT.md`
- `DELIVERY_REPORT_V2.md`
- `CLAUDE_REVIEW_REQUEST_V2.md`
- `USER_CURRENT_WK_CONFIRMATION_V1.md`
- `WK_RUNNING_TRUE_APPROVAL_NOT_AUTHORIZED_V1.json`
- `INIT_SOURCE_UNEXECUTED_COPY_V1.json`
- `test_first_d0_request_controls_v1.py`

`POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1/`:
- `FIRST_D0_METADATA_RECEIPT_READONLY_REQUEST_V5_DRAFT.md`
- `FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V4_DRAFT.json`

Tools:
- `aris-handoff/tools/update_first_d0_metadata_receipt_gate_v3.py`
- `aris-handoff/tools/first_d0_metadata_receipt_runner_v4.py`

Authoritative request:
- `CLAUDE_CROSS_MODEL_REREVIEW_REQUEST_V3.md`

## Blocking Findings

**B-1 (evidence gap, not a demonstrated package defect): obligation 2, "其他历史文件字节未改", cannot be fully verified.**

`OLD_FILES_SHA_BEFORE_WK_SELECTION_V2.json` pins 10 pre-V2 files. Four of them were not supplied, so their current bytes cannot be compared against the recorded hashes:

| File | Recorded SHA |
|---|---|
| `CLAUDE_REVIEW_REQUEST_V1.md` | `f2be2948…0f00` |
| `DELIVERY_REPORT_V1.md` | `401eeda1…0a52` |
| `FIRST_D0_IMPORT_EXECUTION_REQUEST_V1_DRAFT.md` | `0546e91e…1c91` |
| `MANIFEST_V1.json` | `e39b1a6b…9d0` |

Additional gaps:
- `MANIFEST_V2.json` and `WK_SELECTION_VERIFICATION_V2.json` are cited by V2 materials but not supplied.
- `MANIFEST_V3.json` asserts `"old_v1_v2_preserved": true`, but it lists no hashes for these V1/V2 files.
- `MANIFEST_V3.json` also omits `DELIVERY_REPORT_V2.md` and `CLAUDE_REVIEW_REQUEST_V2.md`.

These files have no execution effect. Under the review rules, however, an unverifiable requested obligation precludes PASS.

**To close B-1, supply either:**
- the bytes of the four V1 files plus `MANIFEST_V2.json` / `WK_SELECTION_VERIFICATION_V2.json`, or
- a manifest whose hashes match the recorded pre-V2 values.

No other blocking defect was found.

## Non-Blocking Findings

**NB-1: V2 artifacts still describe themselves as current.**
- `CURRENT_BRANCH_SELECTED_V2.json` still carries `"status":"CURRENT_WK_CONFIRMED_LOCAL_DRAFT_NOT_AUTHORIZED"`.
- `CURRENT_BRANCH_SELECTED_V3.json` has no `supersedes` field pointing at V2.
- Precedence currently rests only on the version number and the prose in `FIRST_D0_IMPORT_EXECUTION_REQUEST_V3_DRAFT.md` ("V1/V2、旧 WK=true 选择…保留为历史，不能作为当前事实使用").
- This is acceptable because the gate never reads selection files. An explicit supersession field would still reduce ambiguity for human readers.

**NB-2: The user's false-branch fact is time-bounded.**
- The confirmation reads "今天另一主线暂时不会有服务器动作", recorded 2026-11-04.
- The V3 request does not explicitly say that `running=false` and the ≥20-minute field must be re-confirmed at actual execution time.
- The template keeps that field `null`, so this is not exploitable now. Any future approval must restate current facts.

**NB-3: `MANIFEST_V3.json` status is stale.**
- It reads `WK_ENDED_FALSE_BRANCH_LOCAL_FIX_PENDING_SAME_FAMILY_REREVIEW`.
- It does not list `CLAUDE_CROSS_MODEL_REREVIEW_REQUEST_V3.md` (`ba9c0e51…`).
- This is a bookkeeping issue only.

**NB-4: Supporting files for item 3 were not supplied.**
- `GENERIC_COEXISTENCE_DECISION_FORMAT_V1.md` is the rule document that V5 cites for coexistence fields. It was not supplied, nor were the evidence module, gate v2, or runner v3.
- Item 3 is therefore answered only from supplied text (see Evidence).
- The tool dependencies are SHA-pinned via `_load_exact` in both gate v3 and runner v4, which raises `RuntimeError` on mismatch. Their byte integrity is therefore self-enforcing (fail-closed).

## Evidence

**Item 1: current branch is `running=false` with five null coexistence fields.**
- `USER_WK_ENDED_CONFIRMATION_V3.md` gives the verbatim user text "WK已经在今早5点结束，今天另一主线暂时不会有服务器动作" and the date 2026-11-04. It disclaims any authorization.
- `CURRENT_BRANCH_SELECTED_V3.json` contains:
  - `other_mainline_server_action_running_user_confirmed: false`
  - `coexistence_decision: null`
  - `executable: false`, `server_connected: false`, `policy_operation_performed: false`
  - `selected_approval.sha256 = af5b3385…678`, which equals the supplied SHA of `WK_ENDED_FALSE_APPROVAL_NOT_AUTHORIZED_V1.json`
  - `user_confirmation.sha256 = b01272e9…c93`, which equals the supplied SHA of `USER_WK_ENDED_CONFIRMATION_V3.md`
- `WK_ENDED_FALSE_APPROVAL_NOT_AUTHORIZED_V1.json` sets all five fields to `null`:
  - `coexistence_decision_path`
  - `coexistence_decision_sha256`
  - `coexistence_other_mainline_job_name`
  - `coexistence_other_mainline_reply_sha256`
  - `coexistence_user_decision_verbatim`
- The same template has `other_mainline_server_action_running_user_confirmed: false`.
- This matches the V5 rule "另一主线没有作业运行时，五个共存字段必须全部为 JSON null".
- The V3 request restates the same selection and marks V1/V2 as historical.
- B1 (stale WK=true selection) is closed in the supplied current-branch files.

**Item 2: pinned bytes are unchanged and the template is non-executable.**

Pinned SHAs match across every citing document:

| Artifact | Supplied SHA | Cited in |
|---|---|---|
| Gate v3 | `487d99f6…84c5` | V3 request, V5 request, both templates (via init), `INIT_SOURCE_UNEXECUTED_COPY_V1.json` `approved_gate_sha256` |
| Runner v4 | `48525288…9714` | V3 request, V5 request, both templates `runner_sha256`, init copy |
| V5 request | `1df92be5…c2f8` | V3 request, both templates `request_document_sha256`, init copy |

Further matches:
- `INIT_SOURCE_UNEXECUTED_COPY_V1.json` and `FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V4_DRAFT.json` both have SHA `ce61a516…523`.
- Historical files with supplied bytes match `OLD_FILES_SHA_BEFORE_WK_SELECTION_V2.json`:
  - `CURRENT_BRANCH_UNRESOLVED_V1.json` (`296916a8…`)
  - `USER_CURRENT_WK_CONFIRMATION_V1.md` (`17b08cca…`)
  - both templates (`a0d62bb7…`, `af5b3385…`)
  - `test_first_d0_request_controls_v1.py` (`e68f9eec…`)
  - init copy (`ce61a516…`)
- V2 files with supplied bytes match `MANIFEST_V3.json`:
  - `CURRENT_BRANCH_SELECTED_V2.json` (`4ddd3d40…`)
  - `FIRST_D0_IMPORT_EXECUTION_REQUEST_V2_DRAFT.md` (`e9f50e02…`)

The template is fail-closed:
- The false template has `review_status: "NOT_REVIEWED"`, with `user_approval_verbatim`, `review_response_sha256` and `occupancy_window_id` all `null`, and `vpn/awake/hold: false`.
- In gate v3, `read_approval` first requires `isinstance(value["user_approval_verbatim"], str)`, then later `value["review_status"] == "PASS"` and `valid_sha(review_response_sha256)`. The template therefore raises `Refused`.
- In runner v4, `validate_policy` independently requires a policy entry `status == "GATE_OPEN_SINGLE_EXECUTION"` with an `active_approval` meeting the same facts. No such entry exists, since the init is an unexecuted copy.

**Item 3: the clock-start/stop requirement is limited to the WK=true branch.**
- Its only textual source is the WK decision verbatim in `WK_RUNNING_TRUE_APPROVAL_NOT_AUTHORIZED_V1.json` ("…并提供每次服务器动作的服务器时钟起止时间").
- That text is bound only via `coexistence_user_decision_verbatim` and decision SHA `b6610756…`.
- The false branch references neither, because both fields are null.
- In the supplied V5 request, the null-case rule lists only occupancy, VPN, local-awake and the ≥20-minute window as remaining requirements ("其余…门槛不变"). It contains no server-clock start/stop requirement.
- Neither gate v3 `read_approval` nor runner v4 `validate_policy` checks any clock field.
- The V3 request and `DELIVERY_REPORT_V3.md` preserve the limitation as historical and branch-specific. They also state that future requests must state whatever timing-record requirements apply.
- Within the supplied evidence, B2 is correctly not inherited by the false branch. The caveat in NB-4 still applies.

**Item 4: no server, real-data, GPU or policy actions, and the gaps remain open.**
- `DELIVERY_REPORT_V3.md` states no server connection, no real data/arrays/DB/maps, no GPU, and no policy write or init/open/import.
- `CURRENT_BRANCH_SELECTED_V3.json` and `MANIFEST_V3.json` carry `server_connected: false` and `policy_operation_performed: false`.
- The V3 request states the first-D0 receipt is not generated, accepted or imported, and that the 读取二 catalog entry remains empty.
- No supplied artifact contradicts these statements. They are self-reported and cannot be independently confirmed from a document set.

**Tests:** no code changed, so not re-running the unchanged test is consistent with scope.

## Limits

- I recomputed no hashes. All SHA equalities rely on the supplied labels.
- The following were not supplied:
  - the four V1 files listed in B-1
  - `MANIFEST_V2.json` and `WK_SELECTION_VERIFICATION_V2.json`
  - `CODEX_REREVIEW_REQUEST_V3.md`
  - the prior blocking review defining B1/B2 (I inferred B1/B2 from the authoritative request items 1 and 3)
  - `GENERIC_COEXISTENCE_DECISION_FORMAT_V1.md`
  - `generic_coexistence_evidence_v1.py`, gate v2, runner v3
- Absence of server, GPU or policy actions is verified only as documentary consistency.
- This review grants no authorization for any server connection, policy init/open, receipt import, K, A4 or training. The same-family PASS and this review are both non-authorizing. The v0b04 pre-closeout prohibition remains in force.