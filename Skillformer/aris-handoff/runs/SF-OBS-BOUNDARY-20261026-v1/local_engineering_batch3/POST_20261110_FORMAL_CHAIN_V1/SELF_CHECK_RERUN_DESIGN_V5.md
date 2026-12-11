# Self-check: rerun chain design v5

> 中文摘要：v5 送审前的自查。逐项核对第 4 轮的 7 项阻断，新增对抗性用例 99–124，并修订若干旧用例。v2–v4 自查中其余用例仍然适用。

Author: Claude Opus 5.5, 2026-11-10. Design-level check of `RERUN_CHAIN_DESIGN_V5.md`. The cases in the v2–v4 self-checks still apply, except where §3 below revises them.

## 1. Round-4 items

| Item | Closed by (design v5) |
|---|---|
| 1 Prerequisites change the policy SHA | §3.1: the ledger view and its SHA. Precondition 2 compares the view at precheck, and at open and runner with the action's own entry removed. Upload and clock entries are outside the view and are validated directly (preconditions 5 and 6). Test: upload → clock → launch on a policy copy. |
| 2 Exit-5 receipt and the wall clock | §6 step 5: four named checks, including `auth_wall` (T + 600 against the current wall-clock expiry). The record lists `failed_checks` and all values. Acceptance: `failed_checks` is non-empty and equals the set of checks whose values fail. |
| 3 Original-v14 mapping | §4.3: `COMPLETE` is allowed with `CHILD_FAILED` and `TERMINATED_AT_BATCH_DEADLINE`, then evaluated in v5's order (D, then H reached). The zero-admission path uses the certified class, empty admissions and empty maps. Route (二) accepts a zero-byte `diagnostics.jsonl`. |
| 4 Reservation init | §3.2 rule 3 by phase: init requires the exact next index, absent; open and runner require the highest existing index in that phase's state. |
| 5 Readback runner | §5.2: the runner phase checks `OPEN_ONCE`, the exact approval, its re-validation and the later entries, then claims the record once. Walk tests for `_r1` and `_r2`. |
| 6 Transport proof | §5.2: `transport_connect` (exit 255, no stdout, empty helper errors, only fixed OpenSSH connection messages) or `transport_timeout` (the helper's own timeout, no stdout). Everything else is `other`, leading to `REPORT_USER`. A test covers a remote exit with stderr after connecting. |
| 7 Coexistence validation | §5.3: `coexistence_evidence_v2` replaces the v23 validator. A GPU-holding process needs a listed job reply record. A non-GPU process is covered only by the window no-waiter confirmation, never by label. R1 is window-level. The text conflict is resolved: GPU sharing always needs a reply. |

## 2. New adversarial cases

| # | Case | Expected result | Rule |
|---|---|---|---|
| 99 | Approval names upload, launch and readbacks; the upload registers PASS, a clock registers, then the launch precheck runs | the view is unchanged → the launch is allowed with the frozen plan | §3.1 |
| 100 | Between approval and launch, an `a4_dr_lraw1002` entry appears | the view changed → refused | §3.1 |
| 101 | Between approval and launch, the original readback entry changes | the view changed → refused | §3.1 |
| 102 | After init, at open, some other entry inside the view changed | refused (view minus own entry differs) | §3.1 |
| 103 | The clock for the launch is the one registered for the upload | refused: each invocation needs its own measurement | §3.1, §5.2 |
| 104 | Exit 5 with `failed_checks = ["auth_wall"]`, `remaining_auth_wall_s` below T + 600, monotonic values passing | a valid late-spawn refusal | §6 |
| 105 | Exit 5 with `failed_checks = ["elapsed"]` but recorded elapsed 12 s | invalid → (四) | §6 |
| 106 | Exit 5 with `failed_checks = []` | invalid → (四) | §6 |
| 107 | Exit 5 with `failed_checks = ["elapsed"]`, while `remaining_auth_wall_s` also fails | invalid: the list must equal the set of failing checks | §6 |
| 108 | Original: scheduler `CHILD_FAILED`, class `COMPLETE` (completion committed, child killed before exit) | allowed pair; branch 2: pass if the completion checks and §3.4 gates pass | §4.3 |
| 109 | Original: `TERMINATED_AT_BATCH_DEADLINE` with `COMPLETE` | allowed pair; branch 2 before (四) | §4.3 |
| 110 | Original: `CHILD_EXIT0` with `FAILED` | (四) | §4.3 |
| 111 | Original zero-admission `NOT_STARTED_DEADLINE`: certified class, empty admissions, empty maps | (三); no directory claim used | §4.3 |
| 112 | Zero-admission `NOT_STARTED_DEADLINE`, but the terminal lists a child log | (四) | §4.3 |
| 113 | Route (二) with a zero-byte `diagnostics.jsonl`, no truncation marker, budget failure record in `setup`, A and C hold | (二) | §4.3 |
| 114 | Init of `a4_dr_lraw1001` (k = 1) with no prior reservation | allowed | §3.2 |
| 115 | Init of `_k2` while `_k1` is `LOCKED_NOT_STARTED` with no record (proof A) | allowed | §3.2 |
| 116 | Init of `_k3` while `_k2` is absent | refused: not the exact next index | §3.2 |
| 117 | Runner of `_k1` after `_k2` exists | refused: not the highest index | §3.2 |
| 118 | Launch runner whose entry is `OPEN_ONCE` but whose `active_approval` differs from the invocation's | refused | §3.2 |
| 119 | Readback runner for `_r1` with the entry still `LOCKED_NOT_STARTED` (open skipped) | refused | §5.2 |
| 120 | SSH exit 255, no stdout, stderr `ssh: connect to host … port 22: Connection timed out` | `transport_connect`, `_r2` eligible | §5.2 |
| 121 | Remote program exits 255 after connecting, with stderr `Traceback …` | `other`, leading to `REPORT_USER` | §5.2 |
| 122 | Probe shows CL107 on the GPU (listed reply record) and the CL98 production entry with no GPU memory, under a window confirmation naming waiters | covered; R1 true | §5.3 |
| 123 | Probe shows a new `python` other-mainline process with no job key, holding 2 GiB of GPU | refused (GPU-holding, no job key) | §5.3 |
| 124 | Probe shows a new non-GPU other-mainline process, while the quiet answer in force does not name waiters (the 11-08 wording) | refused until the confirmation is refreshed with the waiter wording | §5.3 |

## 3. Revisions to earlier cases

| Earlier # | Revision |
|---|---|
| v4 82 | Now judged by the `failed_checks` rule (cases 105–107). |
| v4 84–86 | The mapping table is extended (cases 108–110). |
| v4 87 | The zero-admission path no longer relies on a directory claim (case 111). |
| v4 91–92 | Rule 3 is now split by phase (cases 114–117). |
| v4 96 | The phase names are now `transport_connect`, `transport_timeout` and `other`. |
| v4 97–98 | Replaced by cases 122–124. Coverage of non-GPU processes now comes from the window confirmation, not from per-job listing. A new non-GPU process is covered only while a waiter-naming confirmation is in force. |

## 4. Residual risks (disclosed)

1. **Exhaustion by GPU contention** (unchanged).
2. **`NOT_STARTED_SPAWN_LATE` and certified terminals without run evidence are class (四)** under the current text (unchanged).
3. **The coverage of non-GPU other-mainline processes rests on the user's window statement** that no waiter exists. That is the same kind of evidence as the existing quiet confirmation.
4. **A launch may be refused at precheck because the view changed.** Each such refusal needs a new manifest and approval. It cannot consume the attempt, because the refusal comes before init.
