# v0_4 local pidfd interface adaptation

Status: local candidate delivered; server execution approved=false, production=false.
No USER_*_APPROVAL file is supplied. No SSH, Linux syscall execution, SDK import,
scene access or scientific run occurred in this revision.

Source: real_candidate_v0_3, FILES SHA256
d47c0da5f302509f06e29c7019e37905ab765b14b7a3801b1d0cf58c3d21f1b6.
Final FILES SHA256:
05cdc847ea2d4e884b2683440c51045b7849fa4f01ef4b209e92a0ec7023bd11.
Scientific plan remains
031dbfe300ba48470e052640ccdd07f6dfb97548088ce8e7f5d7afa73f0fbce4.

Only linux_kernel.py runtime interface code changes: two typed libc.syscall
adapters and the two original call substitutions. Linux/x86_64/64-bit pointers
are mandatory. Open=434 returns fd>=0. Send=424 uses NULL info and flags0 and
must return0. Each -1 reads ctypes errno immediately and raises OSError;
Python's ESRCH subclass remains ProcessLookupError. No PID fallback is added.
Private-PID1 domain, start-ticks recheck, existing finally close, signals,
waits, deadlines, resources, Landlock, V5 and scientific logic are retained.

Other manifest changes are contract.py's unique scope identity and REQUEST.md /
CALL_GRAPH.json documentation. New identity: 3488507d4ccd4f7c8dc8c106ec52a07b.
Outputs resolve under this new directory as execution_validation_attempt1 and
execution_real_attempt1; neither exists. launch_once.py is byte-identical.
Both pending approvals were rebound to the final manifest and remain false.

Basis: readonly_pidfd_binding_20261026/stdout.json SHA256
3c258af65700b3514121e9271f1beba3163541fd6d9db6333f0e857115a72778.
The installed Python/libc do not expose the two wrappers; libc syscall exists.
This observation is not a kernel feature execution test.
ABI references checked for this edit:
https://github.com/torvalds/linux/blob/v6.8/arch/x86/entry/syscalls/syscall_64.tbl
https://man7.org/linux/man-pages/man2/pidfd_open.2.html
https://man7.org/linux/man-pages/man2/pidfd_send_signal.2.html

Local command (executed once):
`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B -S basic_checks.py`
25 Python files compiled in memory. Python 3.9.13 / cp936; 44 selected existing
basic checks, 0 failures, 0 errors, OS exit0. No new kernel mocks were written or
run. Existing public-key, ASCII/Chinese approval, protocol, scope-terminal and
count verdict checks were reused. This is not the whole historic suite or native
pidfd/cleanup acceptance. The original exact scientific comparator is unchanged;
NumPy/scientific selftests were not rerun locally.

The actual validation_entry.main ran for both explicit modes using current
manifest/plan/config and the real local known_hosts lookup; only outer transport
was replaced with STOP_BEFORE_SSH. Both reached that boundary exactly once.
False/missing approval, wrong mode/manifest/plan were rejected before sending.
The temporary approved records are explicit LOCAL_TEST_FIXTURE objects and are
not user approval. Only two external commands occurred, both public ssh-keygen.
Raw records: local_basic_01/stdout.txt, stderr.txt and RESULT.json.

Static evidence: existing linux_kernel functions are unchanged after normalizing
only the two approved calls. No old direct Python pidfd call remains in package
Python files. All 13 comparison files are byte-identical to v0_3; cases.py and
all resource/lifecycle/authorization functions are unchanged. 37 manifest files
have equal before/after hashes. 40 original source files remain unchanged.

Historic test applicability, not failures executed in this round:
- tests_null_leaf.DiagnosticsTests.test_v3_to_v8_and_cleanup_functions_unchanged
  and tests_evidence.LocalArchiveTests.test_stimuli_lifecycle_limits_science_unchanged
  assert the old reap_namespace AST literally; the two authorized call changes
  require a normalized comparison, which basic_checks performs statically.
- tests_null_leaf.DiagnosticsTests.test_pending_false_and_scope_names_new pins
  the old scope suffix; the new fixed suffix is checked by basic_checks.
These historical tests were preserved, not modified or claimed to pass.
The inherited build_candidate.py, finalize_revision.py and local_verify.py are
historical utilities, retained byte-for-byte and not invoked in this revision.
They are not the v0_4 freeze/check recipe; v0_4 uses the recorded mechanical
hash rebinding plus basic_checks.py. Runtime launch uses launch_once.py only.

Remaining native checks: actual pidfd_open/send syscall availability and errno;
V5 and later cases under the real deployment Python and private namespace;
real comparison remains unexecuted. ENOSYS/EPERM/missing syscall propagate to
the existing failure evidence path. No new permission or fallback is assumed.
