# CL849 S3: retain the first failure and obtain local diagnostic evidence
Tier 1 - A wrong diagnosis could conceal a failed completion path; recover by keeping the stopped candidate and first evidence immutable and withholding candidate acceptance.
Action: run [a new diagnostic copy derived from test_capacity_revision12.py, restricted below] [C01]
Written: 2026-12-01 16:46

Recipient: the session that delivered REPORT_CL849_S2_STOP.md.[C02]
Release discipline: cl635_skills_release_active and current research-core; CL849 r2, S1 and S2 remain governing except for the explicit diagnostic permission below.[C03][C04][C05][C06]
Sending this supplement authorizes the local diagnostic work below. It does not authorize candidate acceptance, remote F4, a full regression retry, release, installation, preflight or development access.[N01]

## Basis and decision

The reported C_low mismatch is verified from the retained streams; candidate acceptance remains withheld.[C07][C08]
The test checks status before emitting the complete IPC receipt. A later execution cannot recover the unsaved original error; it produces new diagnostic evidence.[C09][N01]
The report's two claim-placement flags are independent of that mismatch.[C10]
The scientific purpose is to preserve the registered access count and completion evidence for the noise control. No scientific result is supplied by this diagnosis.[C04][N01]

## Permitted work and immutable inputs

1. Perform step 0: verify the adjacent PASS receipt and this document's digest; identify source-backed contradictions before proceeding. Preserve the delivered candidate, original test, acceptance plan, outputs and failure directory byte-for-byte.[N01]
2. Create a fresh directory `T5\cl286_noise_controls_execution\c849\s3_diag_01`. If it already exists, stop and report. Read the current candidate and saved stop evidence; write diagnostic code and outputs inside that new directory. The source entry is C01; derive the diagnostic copy without editing that entry.[C01][N01]
3. Before execution, save the diagnostic plan and script digests. The plan maps the failure to the unchanged C_low case and identifies loaded module paths/digests, the fixture, and instrumentation. Preserve the original host/interpreter and case semantics. Changes to code-location wiring and error observation belong in the diagnostic copy and must be shown in its diff.[C01][C11][N01]
4. Perform one diagnostic invocation of the C_low case with the stopped candidate. Capture the complete returned IPC receipt before assertions, and the raw exception class, errno/winerror if present, operation and relevant synthetic path when an operation fails. Instrumentation must preserve return values, exceptions and publication behavior; it must not replace hard-link, sync or publication operations with success stubs. Preserve the existing directory-descriptor fixture and identify its limitations explicitly.[C01][N01]
5. Separate observations from hypotheses. A successful diagnostic invocation does not close the first failure. If the error is not reproduced or its origin remains uncertain, report that uncertainty and stop; do not change paths, platform, candidate logic, criteria or inputs to search for a pass.[N01]
6. Deliver the diagnosis and stop. Do not repair the candidate or retry acceptance under this supplement. Propose the minimal repair and its unchanged acceptance coverage once the observed cause is known. A full matrix, F4 and the production-main-module witness remain subsequent work.[C02][N01]

This is a fresh diagnostic authorization after the reported stop, not a claim that the original failure was an expected negative.[C04] The original stopped/completed expectations, capacity bounds, reserve rule, access counting and evidence-retention constraints are unchanged.[C04][C05][C06][C11][N01]
No server connection is needed. No production paths, access logs, protected data or reviewer judgements may be opened. Do not run the production main entry or signal existing processes.[N01]

## Reporting corrections and scope record

Save a new version of the stop report with the two claim tags placed next to their assertions; preserve the delivered report and its REFUSE receipt. This permits a citation-only correction and a commit-gate retry. It does not permit changing results or bypassing an evidence mismatch.[C10][N01]
Supply the main session and agent tool-call coverage, premise/context/tooling rows, and expected-but-absent files.[C13] Explain the disclosed prelaunch-directory listing, why scope control did not stop it, what its returned names were, and how the next diagnostic's allowed roots are enforced. Preserve uncovered regions as explicit limitations.[C12][N01]
Agents/workflows may be used within this same scope. Their conclusions require saved checks with observed and expected values before entering the delivery;[C04] attach tool-call scope records.[C04][N01]

## Acceptance properties for this diagnostic delivery

| Property | Protected constraint | Must-fail condition |
|---|---|---|
| First failure and stopped candidate retained | Prevent a successful retry from replacing adverse evidence | Any changed original candidate/test/plan/output byte |
| Complete new error provenance precedes assertions | Separate candidate, fixture and platform causes | A root-cause claim supported merely by stopped status or missing actual |
| Same C_low semantics and candidate identity | Preserve the preregistered test expectation | Changed expectation, substituted success operation, or different loaded candidate |
| Scope coverage and uncertainty explicit | Avoid asserting unobserved activity | Missing main/agent coverage presented as a complete audit |

These are diagnostic-delivery properties, not a revised acceptance plan for the candidate.[N01]
Deliver: plan and pre-execution pins; diagnostic source and diff; loaded source identities; both streams and return code; complete new IPC/error evidence; before/after preservation check; scope record; English report and adjacent PASS claims receipt. Stop after delivery.[N01]
Check discipline: apply the full text below the separator in C13. The single diagnostic invocation and citation-only correction above are the explicitly authorized exceptions to the existing stop; other stop classes still apply.[C13][N01]

```access
READ | pc | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04
READ | pc | T5\cl286_noise_controls_execution\c849
READ | pc | T5\cl849_cl286_revision12_capacity_resume
READ | pc | T5\cl859_cl286_s2_stop_gate
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
WRITE | pc | T5\cl286_noise_controls_execution\c849\s3_diag_01
RUN | pc | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\tests\test_capacity_revision12.py
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl846s_cl286_rev11_release_judgement
FORBID | pc | T5\cl851s_cl286_fable_rev12_judgement
FORBID | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01
```

The RUN entry identifies the read source of the derived diagnostic; do not execute its full acceptance entry unchanged. This supplement grants no write permission to the candidate or original evidence. Source imports of standard libraries and the candidate's unchanged local modules are allowed; production data/configuration loading remains prohibited.[C01][N01]

```claims
C01 | exec | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\tests\test_capacity_revision12.py | 359fef8413b5f5ec1d402b90ffcfb5634d45d2033c81bc293119e24526886027
C02 | sha | T5\cl286_noise_controls_execution\c849\REPORT_CL849_S2_STOP.md | 40cdf4d0f99e11f7404376475f7d84c543dd2b155e5d3c2a47380f65f191a41d
C03 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C05 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
C06 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
C07 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT.stdout | e34fd2d2af057b6be051ef9682a0173c461d79821f8546b53568061b8f7673d4
C08 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT.stderr | 0c746084241dda937e0bf69891999aba44eef929f2088174496946b5e1d1e549
C09 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\tests\test_capacity_revision12.py | 188 | contains "observe(case +"
C10 | sha | T5\cl286_noise_controls_execution\c849\CLAIMS_REPORT_CL849_S2_STOP.txt | 27bf2a33dcbf3b628d9286e6f74c3eeb52473be5545a3e6220bd39f43f4d33b2
C11 | sha | T5\cl286_noise_controls_execution\c849\LOCAL_UNIT_ACCEPTANCE.md | 1f92d26dd86c46ce5efdcae7afbfa116a652ac55f7d64ff6a293e9db51776ebc
C12 | sha | T5\cl286_noise_controls_execution\c849\MATRIX_TOOL_SCOPE_STOP.json | f5626990e160d8ac8f6edd9889e7e6d9ef67c31dbcb86950205c8bbfe18240ca
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Scope, authorization, preservation requirements and requested diagnostic properties; not an assertion that unexecuted diagnostics pass or that the candidate is accepted
```
