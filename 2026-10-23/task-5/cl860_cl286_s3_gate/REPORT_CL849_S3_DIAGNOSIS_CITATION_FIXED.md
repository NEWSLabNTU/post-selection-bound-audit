# CL849 S3: one local diagnostic invocation
Tier 1 - Misattributing a publication failure could conceal lost completion evidence; retain the adverse evidence and withhold candidate acceptance.
Action: none
Written: 2026-12-01 17:02

## Finding and disposition

The authorized diagnostic reproduced the C_low status mismatch and captured its immediate cause: two real `os.link` calls raised `PermissionError`, errno 13, WinError 5 [C01]. The destinations were the synthetic DATA continuation payload and the synthetic C1 actual receipt [C01]. The complete IPC receipt was saved before the unchanged completed-status assertion; it records the continuation failure in `error` and the later actual-publication failure in `actual_error` [C02].

This establishes the failing operation in the new diagnostic, not the unsaved error of the original invocation [C03]. The precise source of the Windows access denial (sandbox policy, filesystem permissions, or another operating-system restriction) is unresolved [N01]. There is no basis here to certify the candidate or to attribute the denial specifically to the candidate's capacity arithmetic [N01].

The diagnostic exit code is 1, from the unchanged stopped-versus-completed assertion; it is retained as adverse evidence, not converted into an acceptance pass [C01]. Candidate repair, another diagnostic, full regression, F4 and the main-module witness were not executed under this supplement [N02].

## Identity, semantics and preservation

The host remained Windows and the interpreter remained the Python 3.9.13 executable recorded in `loaded.json` [C04]. The loaded truth and runtime source digests equal their pre-diagnostic saved digests [C01]. Before/after comparison of 585 files under the existing c849 evidence root and candidate amendment04 subtree found zero differences [C05]. The authority sibling is outside this comparison's read scope; no preservation claim from that comparison extends to it [N03].

The original C_low fixture body, low-space reading, capacity floor, bound and completed-status expectation were retained in the derived source [C10]. Changes consist of import-location wiring, additional observation and selecting the single authorized case instead of the full acceptance entry [C10]. The original directory-descriptor fixture remains: it supplies a sentinel descriptor and records directory synchronization without proving native directory durability [C10]. File synchronization and hard-link publication remained real operations [C06]. Observation wrappers call the saved operation once, preserve its return value, and re-raise its exception unchanged [C06].

The plan and script hashes were recorded before the subprocess invocation in `PIN_BEFORE.json` [C07]. Complete streams, operation events, IPC receipt, loaded identities, source difference and preservation inventories are retained in this directory [C01][C02][C04][C05][C06][C07].

## Scope and incident accounting

The Python audit hook constrains file opens and specified mutation operations to declared roots; it is not a global operating-system access monitor [C06]. It does not intercept directory-listing events or outer PowerShell commands [C06]. The diagnostic uses fixed input paths; the separate preservation recorder traverses the two named original roots and excludes the fresh diagnostic directory [N03]. This limitation must not be presented as complete prevention of out-of-scope enumeration [N03].

The previous implementation agent listed the old revision11 prelaunch directory while looking for an audit utility, returning `scope_close` and `scan_cl842_scope.py` [C08]; it reported no content reads or use of those names [C08]. The instruction boundary existed, but no preventive wrapper checked that shell enumeration against an allowlist [N03]. The failure was a scope-control lapse during tooling discovery, not authorization to reuse that directory [N03]. This diagnosis introduces fixed paths and a process-local open/mutation hook [C06]; the shell and enumeration limitations above remain explicit [C06][N03]. Main and agent tool coverage is supplied in scope/SCOPE.md, scope/coverage.json and scope/raw_tool_inputs.json, with cutoff and indirect-execution limitations [C11].

## Stop-report citation correction

The old stop report and its REFUSE receipt remain intact in the preserved original root [C05]. The first correction still placed tags after sentence-ending punctuation, so the gate repeated its two citation flags [N04]. A new citation-only version moves those tags before punctuation and passes the gate [C09]. Its conclusions are unchanged; the text difference and both new receipts are retained [N04]. This correction does not confer candidate acceptance [N02].

## Minimal proposed next step, not performed

The smallest justified tooling repair is to retain complete IPC and raw publication errors before assertions in future acceptance runs [N05]. Do not replace hard-link publication with a success stub or weaken the completed-status expectation [N05]. Before resuming acceptance, separately authorize and verify a host/filesystem that can perform the unchanged atomic publication operations; the existing local Linux environment is a candidate, not a verified remedy from this diagnostic [N05]. Only then should unchanged boundary, inherited-regression and durability coverage resume [C03][N05]. No candidate-logic repair is justified solely by this Windows denial [N05].

## Premises and open evidence

Closed premises: S3 authorization; original local test and stopped source; pre-execution plan/pins; complete new operation/IPC records; loaded module identities; before/after preservation; citation-correction PASS [C01][C02][C03][C04][C05][C06][C07][C09]. Context: earlier stop report and previous agent scope incident [C08][C09]. Tooling: preparation, instrumentation, runner, preservation and saved-output summarization scripts [N03].

Expected but absent: the original unsaved IPC error [C03]; successful C_low actual/continuation publications; complete regression and F4 results; direct proof of which system policy denied the hard links [C01][C03][N01][N02]. Protected production data, access logs and judgement material were not inputs to this diagnostic [N02].

```claims
C01 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\SUMMARY.json | d272826ba6f62c4b2b79e30665756c4812d85e9b90ca3cc4641cf1dbff4d6c9c
C02 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\ipc_receipt.json | 0ca2f801b296e458930db0b3a71f551780fdf670c30ec4e6d903498e937a8884
C03 | sha | T5\cl859_cl286_s2_stop_gate\SUPPLEMENT_CL849_S3_LOCAL_DIAGNOSIS.md | 7f711d43160098d38e878cc25fe4b917d3e4a7c7e059b52f00ce212cb0c9509e
C04 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\loaded.json | 1d225c08eede2a1ddbb77cba2d253431a433f8e3750b5f97c9b37514bdfec0b0
C05 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\after.json | fdc21f9eb15522dcfa3cc5d5f43fd1a8ea4e6a5fc7c55bef04b5bcc5bb36b2e7
C06 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\instrumentation.py | 4b1c3751753414e02ec41c0ea73427bf763e6ed942fbab160e1a2def013dd3ca
C07 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\PIN_BEFORE.json | d4b04788b1b25982ec8188957e7ffb3c920e275263dd4104878fa4f2d3ec43b9
C08 | sha | T5\cl286_noise_controls_execution\c849\MATRIX_TOOL_SCOPE_STOP.json | f5626990e160d8ac8f6edd9889e7e6d9ef67c31dbcb86950205c8bbfe18240ca
C09 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\REPORT_CL849_S2_STOP_r3.md | fe91cb2640d4386d9c960d8cf5ae5a6ce955eff29b1ed3f6e136075aca401c98
C10 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\diagnostic.diff | 6a620abbfb71be10355a6c4ceb3ff47b49d88f9c4b91a3ec8aeb98226c867934
C11 | sha | T5\cl286_noise_controls_execution\c849\s3_diag_01\scope\coverage.json | c6ffd360825164d9dafb0ef99ca7ceae1a704f6acfd4f3228b493ef76e7371c0
N01 | nocode | Evidentiary limit: immediate operation is observed; originating policy and original unsaved exception are not established.
N02 | nocode | Executor activity and authorization boundary, not an acceptance assertion.
N03 | nocode | Explicit scope and audit limitations, plus process-control interpretation of the disclosed prior incident.
N04 | nocode | Citation-only editing history; results and original evidence remain unchanged.
N05 | nocode | Unexecuted recovery recommendation preserving candidate acceptance criteria.
```
