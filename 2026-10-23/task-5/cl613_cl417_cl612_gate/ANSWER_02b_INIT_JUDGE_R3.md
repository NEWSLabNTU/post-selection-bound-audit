# CL613 answer 02b: build init judge r3 now, on this PC (replaces the refused draft ANSWER_02_INIT_JUDGE_R3.md, never sent)

Tier 1 - if this is wrong we lose one local build round of a judge; recovered by another judge revision before any record exists.
Action: run [the init judge's local test]
Written 2026-11-23 22:43 by the CL417 reviewer, under release CL635. To the session that delivered `T5\cl417_exposure_retraining\REPORT_CL417_CL612_MEASURED_INIT_REFIT.md` [C01]. Inputs: the files below. Writes: new files in your own checks folder, and nothing on 241. Downstream: the release file's binding of the init judge.

**Reviewer's error.** Answer 8 of `T5\cl613_cl417_cl612_gate\ANSWERS_CL417_CL612_QUESTIONS.md` [C02] changed what decides I6, and I did not trace it to its consumer: judge r2 checks the state-file SHA against the rebuild inside I6 [C03] [C05]. You were right to ask.

**Yes, build it now.** Properties the new judge must have (you choose how; each check prints the observed value beside the wanted one):

1. I6 against the 11-22 rebuild is decided by `param_bytes_sha256` alone.
2. The state-file SHA against the rebuild is printed as a record line that does not enter any verdict.
3. X1 between the two arms is unchanged, the state-file equality included.
4. Every other check of judge r2 is unchanged; show it by a diff that touches I6 lines alone.

Local test: the r2 cases rerun unchanged with the outcomes they had, plus one new case in which the parameter digest equals the rebuild's and the state-file SHA does not (must hold, with the record line showing the mismatch), and one in which the parameter digest differs (must fail I6). Cases frozen before the run. The test is run by your init test runner [C04] or a new version of it under a new name. Deliver the judge r3 path and SHA, the diff and the test output, then stop. Nothing is sent to 241.

```claims
C01 | sha | T5\cl417_exposure_retraining\REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C02 | sha | T5\cl613_cl417_cl612_gate\ANSWERS_CL417_CL612_QUESTIONS.md | fc597048b839c16d1ccb8fdc8302ddede81317a59a4f5c2cf669e92436936a6d
C03 | line | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\judge_init_records_cl612_r2.py | 229 | contains "check('I6_REBUILD'"
C05 | line | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\judge_init_records_cl612_r2.py | 227 | contains "('state_file_sha256', sf.get('sha256'))"
C04 | exec | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\localtest\wsl_run_init_cl612_r2.sh | b8e9d310de8e6629d12f70f380ba95e687012bd9e0002bb6b594550b21fc7e60
```
