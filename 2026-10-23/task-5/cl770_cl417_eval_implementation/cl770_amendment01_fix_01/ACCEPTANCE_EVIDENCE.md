# R1 and R2 evidence acceptance

The supplement is SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md at SHA-256 b2ad6b8f300cca7d356558cc224b1e292878584388fb8a7a6dd1ffaedce2e55f. The governing review is GATE_CL770_IMPLEMENTATION_r2.md at SHA-256 7522ca1b3ed5efbb11a0982f35f32224805f8df3fe10dc9e222a6ed6acba0c14.

| Requirement | Check | Positive case | Required refusal or pending case |
| --- | --- | --- | --- |
| R1 integrity priority | verify_pair scans current present records for both arms, validates each artifact and receipt, then aggregates integrity before pending. | Complete, consistent six-stage chains for both arms give ready. | An identity receipt missing on one arm cannot hide a changed seal pin on the other, in either arm order. |
| R1 lawful F3 failure | verify_stage derives each comparison's lawful acceptance from the original mean and upper-bound signs, checks its overall gate flag and receipt status, then returns pass or fail. | Scientific F3 failure with consistent complete artifacts gives pending and no append bit. | Legitimate failure mixed with opposite-arm corruption gives integrity. A status fail with passing comparisons, malformed values or contradictory sub-flags remains integrity. |
| R2 registered pair role | verify_pair accepts keyword expected_seed, default 20261007, and checks both native candidates. | An explicit expected_seed=20261008 accepts the second pair. | Using seed08 in the default first-pair role fails, as does seed07 in the second role. |
| R2 actual process order | verify_process_order compares current raw_process.started_at to the prerequisite raw_process.ended_at and its receipt.created_at. The scanner checks all currently known ordered stages, including across a missing intermediate stage. Equality is allowed for a shared clock tick. | A later stage starts after the previous process ended and its receipt was established. | With every SHA and chain rebound correctly, a scoring start before F3 ended or before its receipt was established fails. Each of the other five stage transitions is also challenged. |
| R1 malformed evidence | Independent artifact decoding preserves integrity failures independently of scientific status. | A lawful noncomputable F3 comparison with an explicit reason remains a scientific failure. | A malformed process object or malformed F3 comparison is integrity. Known later-stage evidence after failed F3 is also integrity. |

These tests generate only local unit fixtures under records/evidence_fix_01. Their synthetic process timestamps express fixture event relations and do not claim real provider process timing. The parent integrates the same verifier with its actual local synthetic process witnesses. The tests do not invoke old audit scripts or existing runtime roots.

Bindings before the first run

- amendment01/evidence.py at d3b367a0c45b9acdae78a45a8264d94af1741bd1e22ad09b54d760626531f021.
- tests/test_fix_evidence.py at fc05431f30ddf19e25387401154c92d77f70e8a900cba001f1812b5998355279.

The retained API is VerifiedPair(state, references, inputs_sha256, detail), check_candidate, verify_stage and verify_pair. verify_stage returns pass or a consistent F3 fail and raises IntegrityError for inconsistent records. verify_process_order is shared with the parent's pre-consumption admission path. verify_pair accepts expected_seed as a keyword-only role selector.
