# CL849 local diagnostic scope and evidence inventory

The scope scanner extracted 219 direct tool-call inputs from four exact Codex rollouts. The implementation branch recorded 43, the remote-preparation branch 27, the regression branch 56 and HQ 93. The inclusive physical line ranges and timestamps, SHA-256 of each scoped byte interval, and record types are in `coverage.json`. `raw_tool_inputs.json` retains the inputs keyed to role, line and call ID. `literal_path_mentions.json` maps path-like literals to those calls. A literal can be a reference, a string inside a newly authored script, or a command operand. It alone does not establish an open. `command_review_candidates.json` records lexical matches including commands embedded in source text. A match alone does not establish execution.

## Statements and premise files

Relative names below use `cl286_noise_controls_execution/c849` as their base unless prefixed with T5. Each grouped row identifies concrete evidence for the stated observation. The generated literal index supplements these direct bindings with the other named inputs.

| Statement | Role | Files and use |
|---|---|---|
| 1. The original test returned a stopped receipt where the plan required completed. The first streams omitted the complete IPC receipt. | Premise | `LOCAL_UNIT_ACCEPTANCE.md`, `LOCAL_UNIT_PLAN_PIN.txt`, `LOCAL_UNIT.stdout`, `LOCAL_UNIT.stderr`, `C_LOW_RETAINED_PATHS.json`, and the S3 C01-bound `tests/test_capacity_revision12.py` at its status assertion. The pin and streams distinguish the original test from the diagnostic. |
| 2. The diagnostic is a new local observation and retained the stopped inputs. | Premise | `s3_diag_01/PLAN.md`, `PIN_BEFORE.json`, `diagnostic.diff`, `loaded.json`, `before.json`, `after.json`, `operations.json`, `ipc_receipt.json`, `stdout.txt`, `stderr.txt`, `RETURN.json` (all in s3_diag_01). The after comparison covers 585 files. |
| 3. The historical local regression stopped with incomplete coverage. | Premise | `regression/STOP.json`, `regression/records/child_exit_24.result.json`, `regression/records/journal_two_generations.result.json`. The original rev07/old was partial. |
| 4. The historical measurement used two server requests. | Premise | `STAT_REQUEST_BEFORE.json` records the commands and time, `STAT_gpu.stdout` lines 1–30 and `STAT_stat.stdout` line 1 are the saved outputs, with associated .rc and .stderr files. GPU read at 16:18:43 and stat read at 16:18:44 Taipei on 1 December. No server command was needed for S3. |
| 5. The disclosed listing returned two names. | Premise | `MATRIX_TOOL_SCOPE_STOP.json` and implementation rollout physical lines 1221 (call) and 1225 (return), ID `call_c39b6ab215f1412788e63010f87fc5dd`. |
| 6. The diagnostic had a scoped Python audit hook. | Premise | `s3_diag_01/diagnose.py`, `s3_diag_01/instrumentation.py`. See enforcement limits below. |
| 7. R2, S1, S2 and S3 govern the scope and stop condition. | Premise | T5/cl849_cl286_revision12_capacity_resume dispatch r2, S1 Fable supplement, S2 exit rewrite supplement, T5/cl859_cl286_s2_stop_gate/SUPPLEMENT_CL849_S3_LOCAL_DIAGNOSIS.md and its adjacent _2 receipt. |
| Historical implementation scope and measured bounds | Context | `CANDIDATE_REV12_STOP.diff`, `STAT_DERIVATION.json`, original stopped report and refusal, historical branch scope records, original regression plan. |
| Production of new evidence | Tooling | `s3_diag_01/prepare.py`, `diagnose.py`, `run_once.py`, `instrumentation.py`, `preserve.py`, citation-correction scripts and the reviewer gate. `scope/scan_four.py` generated this inventory from four named rollout segments only. |

## Disclosed directory listing

The implementation agent ran `Get-ChildItem -Name -LiteralPath 'cl286_noise_controls_execution/amendment04_revision11_prelaunch' -Filter '*scope*'` while looking for a reusable scope scanner. The listing was nonrecursive, but that prelaunch directory fell outside the named read scope and inherited test dependencies. The command's return directly shows `scope_close` and `scan_cl842_scope.py`. The call issued a filename listing only. The retained agent record reports no content use from either name. A broad workspace filesystem permission allowed the shell listing. The dispatch boundary was checked manually, and the ordinary shell command lacked an enforced per-dispatch root check. The later scanner was retrospective.

The S3 diagnostic binds the candidate module locations explicitly and installs a Python audit hook before importing them. The hook checks string/byte open paths against the diagnostic root, candidate source and interpreter/library locations. It restricts covered mutations to the diagnostic root. It uses absolute path normalization and leaves handle-based access, directory enumeration, external PowerShell, operations before hook installation, and native activity outside its proof. No process-wide operating-system isolation or general prevention of all filename listings can be inferred. The diagnostic's relevant loads and operations were recorded separately.

## Expected but absent and coverage limits

The complete original C_low IPC error was never recorded. The original C1 actual was absent in the retained path inventory. The first inherited matrix case had neither FIRST_RESULT nor PASSED at the stop. The remaining matrix and F4 cases and the main-module witness have no acceptance result here. The S3 diagnostic did not repeat them.

This is a four-rollout direct-call inventory at fixed per-role endpoints. Nested actions inside scripts, subprocess execution, indirect opens, and later calls outside each recorded endpoint are only as observable as their separate records allow. Supplemental matrix files `regression/records/scope_*.jsonl` cover instrumented portions of started matrix processes. The prior auditor's two-branch stop records are partial. The inventory does not certify every indirect historical access, action authorization, or operating-system effect. HQ's subsequent report-gate calls and this agent's final delivery can fall after the snapshot.
