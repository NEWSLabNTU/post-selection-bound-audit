# v0_5 local V7_SUPERVISOR stimulus revision

No SSH, native Linux case, SDK, scene, real comparison, or server operation ran.
Both pending approvals are false. No USER_*_APPROVAL or execution directory exists.
Old candidates and execution evidence were not edited.

## Exact change

The V7_SUPERVISOR PID1 emits before_abrupt_exit, then immediately os._exit(97).
The existing worker completion and orphan-ready sequence stays unchanged.
The shared criterion is now check_abrupt_exit_evidence: matching ordered ready and
stimulus with PID1/start ticks; controlled orphan identity in the ready domain;
operation os._exit and exit97; direct unshare child exactly97; namespace final
absent; unchanged OOM counters. The existing exact scope terminal check remains.
Remote and local consumers call the same criterion. This is not a SIGKILL test.
Installed unshare propagation and kernel teardown must still be observed natively.

Runtime source delta is limited to contract.py, linux_kernel.py, remote.py and
validation_entry.py. REQUEST/CALL_GRAPH and two existing fixture sources are updated.
Scope identity is b5d7e99a4bf847059104b981687549d8 for all ten fixed units.
Output paths are relative to this new package: execution_validation_attempt1 or
execution_real_attempt1. Neither exists. No lifecycle or quota change was made.

## Actual local checks

Command (local only):

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B -S D:\Codex\2026-10-23\task-5\real_candidate_v0_5\basic_checks_v05.py`

Python3.9.13, cp936. 25 Python sources compiled in memory, no pyc.
16 selected checks, failures0/errors0, OS exit0. Raw stdout/stderr and result in
local_basic_01. The checks cover exact97, zero/other exits, absent/duplicate/reordered
markers, identity mismatch, absent namespace final, OOM counters, and actual local
receiver rechecking; plus the two real entry modes and approval/hash rejection.
The V7 tests are pure parser/static fixtures, not simulated Linux execution.

The two actual validation_entry.main paths reached only STOP_BEFORE_SSH with real
local transport config and public ssh-keygen lookup. Temporary approvals were
explicit LOCAL_TEST_FIXTURE_NO_SERVER_PERMISSION. Only the final transport was a
stub; parsing, package checks, payload generation and ssh_argv were real. Audit
records show exactly two read-only ssh-keygen calls; no ssh process/socket/SDK.

Payload evidence (local fixture authorization, NOT an executable approval):

- validation/V1: 332885 bytes, SHA f43e856fa17381db7d5534503968861e7d4817c86c9e8f0df409f269e36ada69
- real/REAL: 332886 bytes, SHA 8c33056d651f1a78fbabd60fd21068fe73265c425a2c2d0a1cf47e06bc95b857

37 frozen files match before/after. Original v0_4 files still match their manifest.
All13 scientific sources/configs/pairs remain byte-identical, including comparison
plan031dbfe300ba48470e052640ccdd07f6dfb97548088ce8e7f5d7afa73f0fbce4.
AST checks show all kernel/remote/entry functions identical after restoring only
their exact V7_SUPERVISOR block. All other contract functions are identical.
cases.py, protocol.py, prepare_stdin.py and launch_once.py are byte-identical.
Thus V7_DISCONNECT, reaper, profiles, resources and scientific algorithm were not
edited. V5/V6 signal15 diagnostics in old runs were not changed or suppressed.

## Unexecuted / applicability

No native assertion about exit97 propagation, namespace teardown, V7/V8 or real
comparison is made. Server execution requires a new independent approval.
Historical broad tests and old build/finalize helpers remain in the copied manifest
but were not run. In particular tests_evidence/test_stimuli_lifecycle_limits_science_unchanged
and tests_null_leaf historical equality checks still target their old versions and
old check_sigkill_evidence name; they are not this revision's acceptance recipe.
The current recipe is basic_checks_v05.py with the recorded exact selected list.
No mock-kernel or pressure suite was added or run to repair those historical tests.

Primary scope reference: https://man7.org/linux/man-pages/man7/pid_namespaces.7.html
Prior actual evidence: ../real_candidate_v0_4/execution_validation_attempt1/READBACK.json
SHA f522799cbdaf038628587a43736feba039bb4be0c61f51b313a212e124427936.

Result: local candidate delivered; server/native effectiveness untested, not approved.
