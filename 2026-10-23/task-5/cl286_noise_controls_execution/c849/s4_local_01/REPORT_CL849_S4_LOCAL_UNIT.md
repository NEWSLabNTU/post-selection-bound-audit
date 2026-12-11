# CL849 S4: approved-context complete local unit attempt
Tier 1 - Incorrect acceptance could conceal loss of completion evidence; retain original failures and limit this conclusion to the tested local coverage.
Action: none
Written: 2026-12-01 17:27

## Result

The complete original local unit suite ran once through its observation copy after the tool-supported permission request succeeded [C01]. It returned 0 with empty stderr, and 66 observed-versus-expected comparisons matched [C02]. The C_low case returned completed; C_over_budget, C_ENOSPC and C_dual_failure returned stopped as required by the unchanged controls [C02]. Six real hard-link operations succeeded [C02].

This closes the S4 local unit attempt, not full candidate acceptance [C03]. The earlier Windows denials remain preserved and their originating policy remains unresolved [C02][N01]. A successful approved-context run does not establish which policy caused the earlier failures [N01].

## Permission and exact invocation

The requested command used the original Windows Python 3.9.13 executable, with sandbox_permissions=require_escalated, targeting run_approved.py in the fresh s4_local_01 directory [C01]. The request identified the earlier hard-link denials and the synthetic write scope [C01]. The tool returned successful execution rather than a denial; its exact call, corresponding returns and entered-run record are retained in PERMISSION.json [C01]. No separate automatic-review rationale was exposed [N01].

The pinned runner verified its file digests and interpreter before invoking the observation copy [C04]. The fixed command, plan, runner, instrumentation and source difference were pinned before that request [C04]. No restricted-context retry preceded it in S4 [C05].

## Preserved semantics and evidence

The comparison script confirms that original function/class ASTs are unchanged after removing the added pre-assertion receipt logger, and the full original main-case body is unchanged after unwrapping the observation context [C02]. The loaded truth and runtime digests match the stopped baseline [C02]. Their original candidate files were not edited [C02].

The observer records complete IPC receipts before each case's status assertion, keeps operation return values/exceptions, and retains real file synchronization and hard links [C06]. The original directory-descriptor fixture remains instrumented; this is not a native directory-durability test [C06]. The low-space reading, capacity bounds, reserve, eligibility rules, evidence-mutation negatives and original completed/stopped expectations remain in the full observation copy [C02][C06].

Before/after comparison covered 623 original files under c849 and the permitted candidate amendment04 subtree, excluding this fresh S4 root; observed differences were empty [C02]. The original failed attempt, S3 diagnosis and earlier refusal receipts therefore remain in the compared evidence [C02]. The authority sibling was outside that comparison's read scope and is not certified by it [N01].

## Evidence index and scope

The pre-report inventory ARTIFACTS.json binds 67 evidence files, including PLAN.md, PIN.json, OBSERVATION.diff, loaded.json, operations.json, four IPC receipts, both streams, RETURN.json, before.json, after.json, VERIFICATION.json and PERMISSION.json [C07]. The report and its gate receipt are later artifacts and are not represented as part of that earlier inventory [N01].

| Role | Evidence | Conclusion or limit |
|---|---|---|
| Premise | S4 and adjacent _2 PASS receipt | Scoped permission request and one complete local attempt [C03] |
| Premise | PIN.json and PERMISSION.json | Fixed inputs and successful supported execution request [C01][C04] |
| Premise | VERIFICATION.json and original/observed source difference | 66 matching observations, unchanged cases and identities, preservation [C02][C07] |
| Context | Reviewer-corrected S3 report and its PASS receipt | Prior denial remains a separate adverse observation [C08] |
| Tooling | prepare.py, instrumentation.py, run_approved.py, preserve.py, check_delivery.py, scan_scope.py | Production and verification of saved local evidence [C07] |

The direct-call inventory in SCOPE.json covers this main session through its stated cutoff; no agents were used for S4 [C05]. Later report/gate calls are outside that snapshot and have their adjacent gate records [N01]. Nested script activity and operating-system effects are not a complete historical access audit [N01]. The process-local hook covers string/byte opens and specified mutations, not directory enumeration, outer PowerShell or all native operations [C06].

Expected but absent from this bounded delivery are full historical regression completion, F4 and the production-main-module witness [C03][N02]. No server connection, candidate repair, ACL/security change, production preflight, release, installation or development-data access was performed in S4 [N02].

## Next boundary

Stop after this delivery as required by S4 [C03]. Subsequent authorization can address the remaining regression, root parity, F4 and main-module witness without treating this local pass as production readiness [N02].

```claims
C01 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\PERMISSION.json | 6fdc30d99f04af1c51e99d00d0569a882939e941571ff90cbf3ba2b005e448e1
C02 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\VERIFICATION.json | 22f8eb36c35a854b836b51121ac36f558d8c36f2329f8b3b883c943797186a48
C03 | sha | T5\cl860_cl286_s3_gate\SUPPLEMENT_CL849_S4_PERMISSION_AND_LOCAL_UNIT.md | 3724ed6d3221e0b4b35f320021c1c97c58b0a28b6592873a9d6bddc01a9ecbb1
C04 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\PIN.json | a60e10c28f52ab83ecc03b285021bae0ade8048c443e3dc585d6c791f09cd749
C05 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\SCOPE.json | 84f0211c0a6ce6043b76bfe0b16dabf7ec4c2c9dfe80f3fe4840f876e9048c4a
C06 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\instrumentation.py | 37e2e359a87d838a860e4eff0d4bbc1f91104ff116d4c27576776046c5270935
C07 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\ARTIFACTS.json | 0dc8dd7086100e245925555adc7ae543db30ba4603f32c3a4a74f2f57823d468
C08 | sha | T5\cl860_cl286_s3_gate\REPORT_CL849_S3_DIAGNOSIS_CITATION_FIXED.md | 5505b041e210db99dc4b57585783f2a6763a3effc2d85d17b0b89af4c2d57aa3
N01 | nocode | Explicit evidentiary limitation; no unobserved permission cause, platform durability or complete audit is asserted.
N02 | nocode | Executor activity boundary and subsequent work, not candidate release authority.
```
