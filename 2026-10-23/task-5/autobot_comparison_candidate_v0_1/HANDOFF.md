# AutoBot comparison v0.1 — local handoff only

Runtime manifest: `12e63900e7657ddb17edf5e629ef6430aaa1fed31b1aa0ee3e58140391a1030f`

Comparison plan: `f345c0b5bf806f429a4e73ce3e3b1d487775fe2d3b58ccd3f48e8028a0d9120c`

Pending real approval: `158ac97aa0af78be7a37f5c0ba872ddf27e32ce1cab7537f4acc32cb2b98ec65`.
All three approval flags are false; no USER approval was generated.

Fixed scope is `[autobot]`, 151 frozen scene pairs / 1463 target pairs. Frozen pairs
SHA remains `4257fc06a7eeabd2d42f75abd4c1227bd5b07c2d4dcbcbeac1d24a4364362d31`.
No first-scene observer was copied. No SSH, Linux probe, scientific SDK, scene,
production H5, training or prediction was executed in this turn.

## Local final results

`local_run/EXIT.json`: exit 0, stdout 15973 bytes, stderr 0 bytes.
Python 3.9.13 / cp936; preinstalled NumPy 2.0.2. 18 source files compile.
Five actual loop/report fixture cases and 16 rejection checks meet independent
expectations. These are synthetic SDK interfaces, NOT native experiment results.

| Fixture | Saved targets | Scenes | Result | Local consumer |
|---|---:|---:|---|---|
| AutoBot equal | AB 1463 | 151 | EXACT_MATCH_ALL; dual=false | accepts |
| AutoBot difference | AB 10 | 1 | DIFFERENCES_BRANCH_3; dual=false | accepts difference |
| AutoBot event error | AB 0 | 0 | STOPPED | rejects |
| Original dual equal | AB 1463 / WF 1463 | 151 | EXACT_MATCH_ALL; dual=true | accepts |
| Original dual difference | AB 10 / WF 10 | 1 | DIFFERENCES_BRANCH_3 | accepts difference |

Rejected: missing target, missing scene, wrong model scope, extra model count,
wrong expected count profile, identity not closed, dual success claim on AutoBot,
unsupported/duplicated model lists, incomplete frozen pair/target sets, dual scope
missing WF, pending approval, wrong approval scope, wrong manifest, wrong mode.

Actual REAL entry used Chinese approval/config paths, real transport parameters,
real public ssh-keygen validation, actual manifest checks and payload generation.
Only its outer transport was replaced; it stopped at STOP_BEFORE_SSH. Payload
352203 bytes, SHA `59133881cf1074b93de0a681a501e13abf321a2335283fa6690f3a08b353b4ff`.
One external command: public `ssh-keygen -F`; no private key read, no SSH process.
All 32 frozen files have identical before/after hashes in local_checks/RESULT.json.

Two earlier local test-instrumentation failures are preserved in local_run_01/02
and assembly_history; see LOCAL_CHECK_NOTE.md. Neither changed runtime code or
the scientific plan; final tests cover the same final runtime implementation.

## Changes and boundaries

Full diff: FINAL.diff. Seven runtime files changed: contract, prepare_stdin,
launch_once, validation_entry, remote, compare_worker, forward_capture. Changes are
fixed scope/count/binding propagation plus selection of the native model import.
No resource, write-domain, process, recovery, timing or scientific predicate change.

Whole files byte-identical: protocol, linux_kernel, cases, v0_basis, wrapper
real_comparison_entry, transport config, exact_inputs, native_memory,
single_directory, both read/model configs, pairs, legacy plan, consumer bindings.
SAFETY_EQUIVALENCE.json also records 37 unchanged function/class source bodies
inside changed modules, including all host transport and scope/process functions.

native_memory retains its original top-level Wayformer dataset class import, but
no Wayformer dataset processing/instance, model construction/capture or comparison
is invoked by this plan. NativeRoute imports only the selected model. Unused WF
source hashes remain checked as unchanged provenance, not a WF result.

## Future command — NOT executed

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B -S D:\Codex\2026-10-23\task-5\autobot_comparison_candidate_v0_1\launch_once.py --mode real --execute`

Requires a separate real USER_REAL_APPROVAL matching this manifest, plan, model
scope and counts. New output must be execution_real_attempt1 under this candidate.
The existing fixed REAL scope name is unchanged and must pass the original live
absence check. This handoff is not server execution approval or H5/training release.

Remaining untested: the new single-model selection in deployed native SDK/runtime
and actual 151/1463 science result. Prior native safety evidence is not a claim of
a new native validation in this local turn. Parent reviews and decides next action.
