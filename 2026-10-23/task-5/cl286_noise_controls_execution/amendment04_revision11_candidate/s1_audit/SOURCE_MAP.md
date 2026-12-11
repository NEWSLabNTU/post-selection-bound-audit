# CL827 S1 scope and source map
Root for relative execution records: cl286_noise_controls_execution/. For the raw tool-input inventory and lexical screening use the latest named snapshot and its summary.json cutoff. Review tool_inputs.jsonl at the exact role/line index of any lexical match before classifying it.

| Statement | Premise or tooling | Paths or locator |
| --- | --- | --- |
| P1. Bounded task and frozen unit predicates | Premise | cl827_cl286_revision11_exit_evidence/s1/SUPPLEMENT_CL827_S1_FIXTURE_FIX_RESUME.md and its adjacent receipt under workspace root; cl827_unit_s1/pre_run_plan.json and pre_run_plan.sha256 |
| P2. Candidate bytes and scope against revision 10 | Premise | amendment04_revision11_candidate/CANDIDATE_S1.diff, CANDIDATE_SHA256SUMS_S1.txt, SCOPE_DIFF_S1.txt; bound cl286_truth.py and tests/test_exit_evidence_revision11.py |
| P3. Local check outcomes with old and new implementations | Premise | cl827_unit_s1/{old_checks.stdout,old_checks.rc,new_checks.stdout,new_checks.rc}, private four-case journal JSON; amendment04_revision11_candidate/UNIT_S1_READBACK.jsonl |
| P4. Registered matrix results | Premise when present | cl827_matrix_s1/TEST_PLAN.json and its records/ outputs; matrix-specific audit_matrix_scope.py and final captured receipts |
| P5. Live attempt, native continuation and completed end state | Premise only after actual delivery | c827/run_f3.py, cl827_witness.py, cl827_hooks.py, verify_f3.py and outputs from the exact F3 attempt; bind actual remote SSH receipt names and line ranges in the executor report. Preparatory source alone does not establish P5. |
| First attempt and reasons for new artifacts | Context | cl827_unit/STOP.json, amendment04_revision11_candidate/REPORT_CL827_REVISION11_FIRST_STOP.md, first S1 unit diff |
| Cross-thread coordination, checksums, WSL and audit capture | Tooling | Per-call inputs in snapshot; cl827_unit_s1/run.sh, cl827_unit_s1/scope.json, matrix and remote harnesses, scan_cl827_s1.py. A single path may also be a scientific premise when its digest binds an actual executed result. |

Missing/uncovered: there is no system-call or unrelated-process monitor in this scan. No extrapolation from tool input to execution result. Prior CL827 r2 activity is recorded separately in the first-stop report. For missing F3 or matrix prerequisites/receipts, name the particular path and observation time in the final report. The local unit negative removes only the child_exitcode field in the private synthetic actual.json. The unit runner and test output directories are fresh. Platform-generated temporary paths and processes are outside this project-path inventory.
