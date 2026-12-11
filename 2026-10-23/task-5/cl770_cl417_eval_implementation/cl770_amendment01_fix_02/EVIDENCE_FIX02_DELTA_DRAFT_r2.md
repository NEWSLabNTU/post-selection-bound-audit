# CL417 EVIDENCE second-pair F3 disposition delta

Tier 1 - The local implementation and synthetic evidence can be corrected before authorised real access.
Action: none
Written 2026-12-01 23:20

EVIDENCE_FIX01_DELTA_DRAFT_r2.md previously described all required dispositions as covered.[C08] Fix01 originally evidenced five classes of normal scenarios and did not test the second-pair scientific F3 failure end to end. This delta records that formerly missing branch with its own input and output pins.[C02][C05][C08][C20][C28]

| Case | Actual saved result | Evidence boundary |
| --- | --- | --- |
| Baseline reproduction | Exact fix01 code emits acceptance and provisional for all Q after a consistent native second M_X F3 failure.[C14][C15][C20] The recorded registered expectation is unavailable.[C01][C03][C20] | Pre-run, ordinary CLI, exact code and first mismatch remain indexed.[C13][C14][C15][C20] |
| Science failure | Second M_X and M_Y each fail in separate actual runs. A third run removes common scoring frames. All three paths emit the registered unavailability sentence for J, H and Hdel with arm and comparison reasons. | Accepted source evidence and scored-absent purpose records accompany each report.[C16][C17][C18][C20][C21][C22] |
| Control branches | Both arms pass, a bound repeat waits, a failed result coexists with a damaged opposite identity, and the first pair legally fails. | Passing shows its applicable per-Q outcomes, waiting stays provisional, mixed damage stops and first-pair failure remains pending.[C17][C18][C19][C20] |
| Trigger and access | Verified trigger references the actual first pair in each repeat scenario. Raw registry evidence confirms F3 consumption and refusal to claim again. | Shared first intervals match byte for byte in these fixtures.[C18][C20] |

The verifier and consumer are the only changed implementation modules.[C09][C10][C27] Fix01 evidence is inherited for numerical estimates and the independent engineering checks outside the changed branch, with the active evidence verifier rerun as 28 regression checks. Final local coverage is seven normal CLI scenarios and 210 assertions, together with that 28-check regression.[C02][C09][C10][C17][C18][C19][C27]

The local adapter supplies synthetic targets, a synthetic comparison distribution and assembled inputs to the native CL149 truth join. Real scene reading and validation, real CL100 output, runtime identity and fixed registry remain future release premises.[C01][C26][N01]

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_02.md | a8aefcffb47ee37749e4c3e42aaf215fa8a92c0717c703994ad2c7b7dc9f6697
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/GATE_CL770_FIX01.md | 34af219cd77a2bb4c378011662bde6389f453f337df6969e6fbb3e002965d978
C03 | sha | cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C04 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C05 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/REPORT_FIX01_r2.md | da8948088b7cc575022d426e839fdabe7c248639879f6d3cac666601083f3071
C06 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/DESIGN_FIX01_DELTA_DRAFT_r2.md | 0caa334dde152290ef2e5cd26a67a0ec2fee66e41c701a6f096d9b432bfce9e6
C07 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/WALK_FIX01_DELTA_DRAFT.md | d675537b4bde1bbcea47f71ba18827564e3cdbf57d7acc600438892fe8db6de2
C08 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_01/EVIDENCE_FIX01_DELTA_DRAFT_r2.md | 22b8991f2de43348023561448fee35aed33121367c532d24e85e8bbae8078118
C09 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/IMPLEMENTATION_LOCK_FIX02.json | f485913694d73841a48d863a5a67f7eaf901990c390e26971f41ff28a0b46c13
C10 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/IMPLEMENTATION_FIX02.diff | 89fd149c85f8ca097c32b53e1362785bed2608d63b186f3eb112ff9714736d44
C11 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/ACCEPTANCE_FIX02.md | 1004f5a8dba411e9b3601e16c9a3c0806e29f1bdcf6fcf2e5c8475d223a961d2
C12 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/input_bindings.json | 9541f8215737022af99205327867704ab453b1bb21a3f059311394e2b41f7d26
C13 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/baseline_01/pre_run.json | 073e185af808a5f28b1f08c08814bb0951442498889d3b4abca06f9383b5f1f8
C14 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/baseline_01/RESULTS.json | 398685f4a9ee51f26c71cbf728068c2ca51ad4ed288726292a6ff9f41db92b50
C15 | output | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/baseline_01/00.stdout.txt | regex ^BASELINE_DEFECT_REPRODUCED 31$ | exactly 1
C16 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/acceptance_01/pre_run.json | 130cb5c91b3be7fee2f2c51b3e13ec90d592cb1ac563957165a56d201914fe25
C17 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/acceptance_01/RESULTS.json | 57553cf8d8dec730a105c6d9309df9d3bf5d972b17fa60287eedd61736012a8c
C18 | output | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/acceptance_01/00.stdout.txt | regex ^FIX02_NORMAL_ENTRY_PASS 210$ | exactly 1
C19 | output | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/acceptance_01/01.stdout.txt | regex ^EVIDENCE_FIX_PASS | exactly 1
C20 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/EXECUTION_EVIDENCE.json | 72d89485d0def0b3fac5d4562fc3615a806b061daf4add8aa1691397267bdcdc
C21 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/amendment01/evidence.py | 279 | contains "f3_failures[arm] = f3_failure"
C22 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/amendment01/workflow.py | 318 | contains "elif checked.f3_failures:"
C23 | exec | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/entry.py | ae06ca9ed3da632bbcf7678f045f7f2f7ac3843ab2b8cbb2bd5985c25860b10c
C24 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/SCOPE_AUDIT.json | 4a6050536cc4ff36662b790c4a5e08cf2a3d2f006f6bb2e156e99520432ffecc
C25 | output | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/step0.stdout.txt | regex ^STEP0_PASS 9 3 6 30 38$ | exactly 1
C26 | exec | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/synthetic/provider_fix02.py | 160b501ed13107dbc85d028ec17850aaa9f33e6438e1a3d8ff5fb952858a25f9
C27 | output | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/records/finalize.stdout.txt | regex ^FIX02_ASSETS_PASS 7 210 28 17 38$ | exactly 1
C28 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_fix01/AUDIT_RESULT_UTF8_v2.json | da290d157d87d05d004fcf0b0f5ba6183bc282c5277ccc875b86dc9c8e7c0b43
C29 | line | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/amendment01/evidence.py | 284 | contains "if damaged:"
C30 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C31 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Local scope, engineering decisions, evidence boundaries and future release prerequisites.
```
