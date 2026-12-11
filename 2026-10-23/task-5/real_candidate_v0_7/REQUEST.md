# v0_7 current local handoff request

This v07 section supersedes the retained historical sections below. Runtime changes
are confined to comparison/compare_worker.py strict report serialization and saved
event counting. See REPORT_CONTRACT.md for the finite accepted types and all outlets.
Comparator, scientific inputs/consumer modules and the 11 common runtime files are
byte-identical to v06/v05. Local NumPy/report tests are not server/SDK validation.

Future command from real_candidate_v0_7, NOT executed in this local handoff:
    C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B -S launch_once.py --mode real --execute

Output: real_candidate_v0_7/execution_real_attempt1 (must not exist).
USER_REAL_APPROVAL.json must be separately bound to v07 FILES/PLAN; none is supplied.
APPROVAL_PENDING_REAL/VALIDATION stay false. Scope names remain unchanged, so the
ordinary exact-scope absence preflight remains required. No validation rerun or
server operation is part of this local task. All old failure evidence remains in v06.

## Retained v06 historical request

The following v0_6 section is current. The v0_5 text below is retained historical
documentation, not an instruction to run validation or to use its old directory.
Only compare_worker selected-package loading and source bindings change. The parent
reviews this local handoff before issuing the already authorized single REAL run.
No USER approval is supplied; both independent pending templates remain false.

Future command, not executed here, from real_candidate_v0_6:
    python -B -S launch_once.py --mode real --execute

USER_REAL_APPROVAL.json must bind the new FILES and COMPARISON_PLAN hashes,
real_comparison entry and REAL case. Output is real_candidate_v0_6/execution_real_attempt1
and must not exist. The prior scope identifier is retained byte-for-byte; live preflight
must establish its absence. Old USER approvals and executions are not copied.

Unchanged scope/namespace/tmpfs/fd/Landlock -> source SHA -> three selected package
shells -> native_memory native imports -> NativeRoute native imports/construction ->
module/class origin audit -> frozen input comparison. Shells are restricted to unitraj,
unitraj.datasets and unitraj.models, with complete spec/search paths and parent attributes.
Preloaded unitraj modules, changed initializer hashes, nonempty target initializers,
or a newly present root initializer reject. Target subpackages and native leaves load
normally; no optional-model stub, registry factory or model/data replacement is supplied.

Pairs, read/model configurations, comparator, native_memory and forward_capture are
byte-identical. CPU32/B1/no-DM, 151 scenes and 1463 targets per model, both-model
current-scene difference stop and forward-before-body endpoint remain unchanged.
Warnings are preserved. Resources, lifetime, reaper and report bounds are unchanged.
SHELL_UNCHANGED.json gives every shared runtime hash versus native-validated v05.

Local checks cover syntax, binding, stdlib package/conflict fixtures and the actual
REAL entry stopped at the transport boundary. SDK/Linux/scene execution is untested
for v06. No full-training import-side-effect equivalence is claimed. Historical
scientific-loop synthetic tests expect the former dependency return tuple and are
not used as evidence for this revision; no simulated Linux suite is added.

# Historical v0_5 request retained for context only

v0_5 revision: LOCAL implementation only. Both new pending approvals remain false;
no USER_*_APPROVAL is included. Old approvals cannot authorize the new manifest.
Local outputs are beneath real_candidate_v0_5 only. All ten exact scope names use
the new identity b5d7e99a4bf847059104b981687549d8, never the old identity.

Only V7_SUPERVISOR changes stimulus: after the existing ready worker/orphan proof,
PID1 emits before_abrupt_exit with its same identity and exit_code=97, then calls
os._exit(97) immediately. This bypasses Python finally/reap/result emission.
Acceptance requires ordered matching ready/stimulus identities, the recorded
orphan in the private responsibility domain, direct unshare child exit exactly97,
no namespace final, no increase of existing OOM counters, and the unchanged exact
scope terminal check. Exit0, unmarked97, other codes, wrong identity or missing
markers reject. Installed unshare propagation remains an untested native condition
for this revision. This is PID1 direct abrupt exit triggering kernel namespace
teardown, NOT a SIGKILL test or evidence for all crash modes. No ancestor PID
tracking or new killing mechanism is introduced. V7_DISCONNECT is unchanged.
Source: https://man7.org/linux/man-pages/man7/pid_namespaces.7.html

The two pidfd calls in verified private-PID1 reaping now use ctypes libc.syscall:
434 for pidfd_open, 424 for pidfd_send_signal. Linux/x86_64 and 64-bit pointers
are required; c_long return, explicit typed arguments, NULL siginfo and flags=0.
Errno errors propagate without fallback. Existing open -> start-ticks recheck ->
pidfd signal -> finally close -> wait order is preserved. No raw PID fallback.
Only syntax, binding, a few pure acceptance checks and the two actual entry modes
stopped before sending are performed in this revision. Prior v0_4 recorded V1-V6
accepted and V7_SUPERVISOR rejected actual exit0; those files remain historical
evidence, not v0_5 native acceptance. The pidfd implementation is unchanged.
Sources: https://github.com/torvalds/linux/blob/v6.8/arch/x86/entry/syscalls/syscall_64.tbl
https://man7.org/linux/man-pages/man2/pidfd_open.2.html
https://man7.org/linux/man-pages/man2/pidfd_send_signal.2.html
Read-only deployment evidence: ../readonly_pidfd_binding_20261026/stdout.json,
SHA256 3c258af65700b3514121e9271f1beba3163541fd6d9db6333f0e857115a72778.

This revision preserves observed child identity (or explicit unknown), exit,
timing, received stream lengths and hashes before protocol feed/finish. Capture
errors and protocol errors have separate fields. No new signals, waits, SSH
connections, files on the server or scientific operations are added for evidence.
Failed/incomplete relays use the existing result.json/checks.json/native.log names
and existing chunked framing with report_origin=outer_failure_diagnostic and
status=FAILED_DIAGNOSTIC. Such a final frame is transport-complete failure evidence,
never a complete scientific report. Normal complete native files remain byte-identical.
On another outer parse failure, any complete received diagnostic result is linked
as upstream_diagnostic, and received raw stream/report fragments are preserved.
Fragments retain offsets, available length/hash and truncation flags; the full
actually-received stream length/hash is separate. Unread output is unknown.
Whole available buffers are preserved when they fit the existing native.log
file cap after base64 and JSON overhead. Stderr and complete received files have
priority over duplicate wire bytes. If capacity is insufficient, retained head
and tail fragments are each at most 64KiB; omission is explicit. Existing stream,
file, aggregate and 96KiB frame caps stay unchanged; oversized final observations
are refused before writing and represented as explicit failed diagnostic files.
No cleanup completion is inferred from SIGKILL/OOM or missing inner reports.
Actual heap exhaustion can still prevent diagnostics; outer observations remain
the evidence in that case. Local pipe threads may be incomplete after a failure;
the snapshot cutoff and completion uncertainty are explicit, without new cleanup.

The common landlock() function adds exactly one fixed existing /dev/null leaf:
O_PATH|O_NOFOLLOW|O_CLOEXEC, same-fd fstat, character device Linux 1:3, only
WRITE_FILE. Its identity is reported. Both outer and V2 nested restrictions use
this function; neither /dev nor TRUNCATE/REFER/create permissions are added for
the leaf. Directory WRITE_MASK and all resource/lifecycle/acceptance rules stay
the same. The DEVNULL conflict is a source-supported explanation, not a runtime
finding: the failed run did not contain a traceback proving that cause.

Errors now retain bounded stages, exception type, errno/filenames and at most
32 stack-frame locations (no locals or source-line loading). Diagnostic truncation
is explicit and remains failure; scientific difference output is never truncated
to claim success. Existing four report files and all byte limits are unchanged.
This revision requires fresh explicit execution approval after review.

This package is NOT approved for server execution. No mode chains into the other.
No server launch is performed by preparation or local checks.

## Exact future entry

Local interpreter: C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe (3.9.13, cp936).

`python.exe -B -S launch_once.py --mode validation --execute`

or, under a separately approved exact real manifest and comparison-plan hash:

`python.exe -B -S launch_once.py --mode real --execute`

The wrapper checks USER_VALIDATION_APPROVAL.json or USER_REAL_APPROVAL.json before creating output. Neither file is supplied. Pending templates remain false. The one actual entry is validation_entry.py with mandatory --mode. real_comparison_entry.py is only a compatibility import, not another implementation. The entry rechecks mode, FILES.json, every file, plan SHA and public host identity before any SSH. LOCAL_TEST_FIXTURE cannot reach the actual transport.

Fresh local output: execution_validation_attempt1 or execution_real_attempt1. Existing output rejects; no resume/retry. Transport config is ASCII escaped, JSON object preserved, private key is referenced by path only. ssh-ed25519 fingerprint stays SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc, StrictHostKeyChecking=yes, BatchMode=yes. Normal RSA/ECDSA records do not participate in the selected ED set; missing/conflicting ED, malformed key or markers reject.

## Shared remote boundary

The SSH command is the registered unitraj_cu128 Python `-B -I -S -`. All code/config/pairs arrive through stdin. Only standard library shell modules are loaded outside the guarded worker. nvidia-smi is the first external command. Current metadata, exact unique scope absence, memory/pids controls and minimum allowed own CPU affinity are checked. No shared setting is changed.

Both modes use the same scope → unshare user/mount/PID namespace → PID1 → private tmpfs → inherited-fd closure → Landlock → worker → own-namespace reaping → stable reports → bounded stdout route. Science source/config is materialized only in /tmp/code/comparison and is not imported before Landlock. After guard, the scientific worker adds only explicit bound project/site/MetaDrive/ScenarioNet roots; it does not run site.main, .pth or sitecustomize.

Resources: memory.max 8 GiB, memory.swap.max 0, pids.max 64 including threads; mutable single-logical-CPU affinity selected from current allowed mask, not cgroup CPU quota or CPU reservation. One scientific worker process, native chunk worker=1, internal threads=1, DataLoader num_workers=0 (same process; no extra loader processes), batch=1. Private /tmp 256 MiB and /dev/shm 16 MiB. Per-side memory HDF5 ≤512 MiB, paired ≤1 GiB; no H5 disk file. RLIMIT_AS 16 GiB is not RSS. No production ledger or persistent business directory.

Validation has the existing nine cases V1,V2,V3,V4,V5,V6,V7_SUPERVISOR,V7_DISCONNECT,V8, only V7_SUPERVISOR changes as specified above; V4 has its own 512 MiB scope. Each case ≤60 s, round ≤600 s, PID1 35 s, scope45/stop5,parent55. Its tests use private synthetic tmpfs only. V7 local SSH disconnect is confined to its newly created handle. No host-wide process cleanup.

Real profile: worker alarm3600 s, PID1 supervisor4500 s, cleanup/report alarm8 s, scope4520 s + stop5 s, scope-controller4518 s, namespace-I/O4516 s, collector scope-wait4526 s, collector4540 s, local transport4545 s/wait4548 s, local wrapper4560 s. These are candidate ceilings, not time estimates. Scope/profile binding is checked; validation45 s cannot leak into real mode. Memory peak, worker ru_maxrss, buffer peaks and actual timings are observations, not assumed limit usage.

## Real scientific endpoint

CPU, native precision32-true, one device, no DataModule. Frozen151 pairs, AutoBot1463 and Wayformer1463 target pairs; no slot sorting. Model architecture derives from the retrieved repository templates, explicitly comparison-only. Native model constructors run on CPU; no checkpoint, optimizer construction, Trainer loop, forward body, predictions, metrics or external logger. A Trainer object with explicit CPU/32-true/logger=False establishes the native strategy, precision and hook selector; no fit/validate/test/predict loop is called.

For each scenario: old/new SHA before deserialization → original native process_data_chunk → existing bounded in-memory HDF5 fileobj adapter → native DataLoader/getitem/collate → native Precision.convert_input → native before hook → native Strategy.batch_to_device, transfer and after hooks → native inherited BaseModel.predict → instance forward-boundary capture raises BEFORE the model body → unchanged exact_inputs comparator. The capture restores the original forward immediately. Calling BaseModel.predict here does not return a prediction; the first forward invocation is intercepted.

Scalar starting_frame keeps the previously fixed single-directory interpretation. HDF5 key enumeration is native. Targets are paired by frozen identity; agent/map slots are not aligned/reordered. Full final input object, dtype/shape/metadata are compared. Non-NaN float bits including signed zero are exact; colocated NaNs ignore payload/sign, one-sided NaN differs. Unknown types stop.

Differences finish both model configurations of that scenario, then stop as DIFFERENCES_BRANCH_3 (exit3). Exceptions/import errors/unknown identity/resource failures stop; no next scene. Only151 fully closed scenes and1463+1463 pairs can yield EXACT_MATCH_ALL (exit0). This concerns this CPU32/B1/no-DM input route only, not predictions, general training or unrestricted cross-directory loading.

## Reports and limitations

Fixed filenames result.json/checks.json/events.jsonl/native.log; max4, each8 MiB, total32 MiB. Own namespace tasks are reaped before stable report reading. Receiver checks actual bytes, SHA and final frame; no reverse ACK. Sending then exiting does not claim tmpfs remains until local acknowledgement. Transport/timeout/incomplete evidence is a failure or unknown state, never an inferred pass. No automatic remote cleanup beyond the fixed own-scope lifecycle, retries or new scope names.

Landlock ABI≥3 must handle REFER/TRUNCATE. Existing write classes are constrained to tmpfs; metadata/ioctl/network/system logs are not a claim of absolute zero host changes. No new seccomp/network restrictions or C RuntimeGuard exceptions are added. The first scientific import is untested in this new kernel envelope. Registered primary source hashes are frozen; this is not complete byte-level closure of every transitive installed dependency. Any import or resource incompatibility stops, not patched during execution.

This local task runs only syntax, stdlib/synthetic-interface fixtures and actual final main through public ssh-keygen to an outer STOP_BEFORE_SSH stub, separately for both modes. It does not run Linux cases, science, scene reads, H5, forward bodies or server transport. Local results are not native acceptance. Execution remains separately pending.
