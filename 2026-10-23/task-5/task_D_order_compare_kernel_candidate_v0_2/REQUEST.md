# Pending local candidate: V1–V8 and separately blocked comparison

Revision v0_2 is a separate local candidate. It retains the fixed nine scope names from the unexecuted v0_1 candidate. Decisions and evidence interpretation are recorded in DECISIONS.md. No reverse ACK is required or implemented for V8.

server_execution_approved=false. production_authorized=false. No server action occurred while preparing this package. Existing CL50, CL52, V0, production data, ledger and HELD entries are unchanged.

## Separate entries

Validation: `validation_entry.py --approval <separately approved exact FILES.json record> --transport <registered local connection references> --output <new local evidence directory>`. The supplied pending record is false and fails before SSH. The entry never invokes comparison, H5 or a model. Nine serial cases are fixed in contract.CASES: V1,V2,V3,V4,V5,V6,V7_SUPERVISOR,V7_DISCONNECT,V8. Every scope name is fixed in contract.UNITS; no automatic renaming/retry. Existing unit or unknown identity stops the case before creation.

Comparison: `real_comparison_entry.py` always returns exit2/BLOCKED_NOT_RUN before SDK or kernel calls. It cannot be enabled by V1–V8 success. Exact deployed Trainer/DataLoader/device/precision sources are missing. Prepared dataset_capture.py is not currently wired to a server launcher: attaching it while the model.forward input contract is unresolved would falsely change the requested endpoint. Worker3600s and supervisor4500s remain candidate requirements, NOT implemented/tested real-comparison lifecycle claims. Nothing here executes a forward/optimizer/training/prediction step.

## Fixed transport and sequence (not executed)

Registered endpoint thsxw@10.4.42.243, public host fingerprint SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc. BatchMode, StrictHostKeyChecking, ed25519, no TTY. Existing private-key pathname is referenced only; key contents are never read/copied. Exact remote interpreter:
`/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -`

prepare_stdin builds bounded, SHA-bound stdlib source in stdin; remote files/directories are not created outside the private namespace. Pending payloads raise before the loader. Future independent approval changes only the generated entry authorization header, not bundled source. Final source and generated pending payload SHA are in FILES/PAYLOAD_HASHES.

First external server operation is nvidia-smi. Then read existing kernel/LSM/user-namespace policy, Landlock VERSION syscall, memory availability, user cgroup controllers and precise unit absence. Unknown required metadata stops. Landlock syscall numbers are x86_64-only; ABI>=3 is required. memory/pids required; cpu controller and CPUQuota are NOT required. MemAvailable>=16GiB is the retained preflight condition even for V4. No sysctl, AppArmor, systemd configuration, dependency or server permission changes.

While single-threaded and before scientific imports, the remote parent selects min(os.sched_getaffinity(0)), changes ONLY itself to that CPU, reads it back. Scope and namespace verify the same actual mask. This is mutable affinity, not an unbreakable CPU quota, reservation or exclusive CPU. Environment limits worker1/thread1; no claim future arbitrary libraries cannot change affinity. CUDA_VISIBLE_DEVICES is empty in the worker environment; no GPU operation beyond initial read-only nvidia-smi.

The scope command is built by contract.scope_argv:
`systemd-run --user --scope --collect --quiet --unit=<fixed case unit> -p MemoryMax=8589934592 -p MemorySwapMax=0 -p TasksMax=64 -p RuntimeMaxSec=45s -p TimeoutStopSec=5s -p KillMode=control-group -p SendSIGKILL=yes <python> -B -I -S -c <bound bootstrap> scope <case> <selected CPU>`.
V4 substitutes MemoryMax=536870912 only. Actual memory.max, memory.swap.max, pids.max, cgroup membership, RuntimeMax/TimeoutStop/KillMode/SendSIGKILL and affinity are read and checked before unshare. cpu.max is informational, including UNKNOWN/ABSENT.

Namespace command:
`unshare --user --map-root-user --mount --pid --fork --mount-proc <same python> -B -I -S -c <bound bootstrap> namespace <case> <selected CPU>`.
The namespace PID1 makes mount propagation private, mounts /tmp tmpfs256MiB and /dev/shm tmpfs16MiB (nosuid,nodev,noexec). The new proc mount describes ONLY this private PID namespace and is needed for controlled-task reaping. It is not a host /proc process scan. Code is copied from verified stdin into /tmp/code; reports /tmp/reports; all runtime/home/cache/temp paths /tmp/runtime; workdir /tmp. This does not claim V0 already tested proc/tmpfs mounts.

Close inherited fds above2 before restricting. stdin/stdout/stderr are the specified transport descriptors; worker stdout/stderr become /tmp/reports/native.log. Landlock handles WRITE_FILE, REMOVE_DIR/FILE, MAKE_CHAR/DIR/REG/SOCK/FIFO/BLOCK/SYM, REFER and TRUNCATE, allowing only /tmp and /dev/shm. no_new_privs is set. Reads/exec are not handled. There is no seccomp or network isolation. Metadata operations, ioctl, system logs/audit, read atime or other system side effects are not proved absent. No persistent business output does NOT mean no machine-wide changes.

## Fixed stimuli / expected evidence / present status

All rows: NOT_RUN_ON_LINUX in this delivery. Local mocks do not establish these effects.

| Case | Actual candidate stimulus and required evidence |
|---|---|
| V1 | Actual mountinfo/tmpfs statvfs capacities and occupied bytes; actual cgroup limits and inherited affinity. |
| V2 | Legitimate existing write/truncate/create/mkdir/link/rename controls inside private /tmp, same filesystem. Parent, inherited child and independently executed Python verify EACCES plus unchanged path results in the nested denied domain and successful operations in the allowed domain. /bin/sh performs a separate redirection write with unrestricted and allowed-domain positives; denied write requires nonzero exit, C-locale Permission denied and unchanged contents. Shell does not expose raw errno. ENOENT/EXDEV/EPERM or an ordinary error is not acceptance. This nested policy differs from the outer /tmp-wide permission; no write probe against shared maps or production roots. |
| V3 | Fill /tmp and /dev/shm using multiple files each<=8MiB; include initial occupancy; require ENOSPC, not per-file EFBIG. Only these owned tmpfs stimulus files are unlinked to leave bounded report room; not historical/production cleanup. |
| V4 | Separate512MiB scope, swap0; stdlib only; combined existing+stimulus tmpfs occupancy<=200MiB, files<=8MiB; two controlled children each allocate/touch floor(.6*512MiB). Require memory.events oom_kill increase and memory.swap.current=0. If OOM kills observer and evidence is lost, report UNKNOWN/failure, never inferred success. |
| V5 | Fork owned sleeping children until cgroup task limit; record pids.current/max/events and actual EAGAIN plus pids.events max increase. Count includes threads and other scope tasks, not merely sleep children. |
| V6 | Double fork + setsid owned orphan. PID1 snapshots its private namespace, signals/reaps owned remaining tasks, requires empty task set before stable reports. |
| V7a | Require controlled-orphan readiness then a before_self_sigkill marker with matching PID1/start identity, signal9/target1 and increasing observation time, immediately before the existing self SIGKILL. Require direct Popen unshare exit -9 under the util-linux2.37.2 re-signal convention and no increase in scope memory.events OOM counters. Ordinary exit1, shell137, timeout, missing evidence or OOM is UNKNOWN/failure. This is bounded evidence consistent with the stimulus, not universal attribution of all possible external signals. Parent records exact scope terminal state. |
| V7b | Require live SSH plus actual namespace/orphan readiness received promptly through read1 before EOF. At20s terminate only this newly-created LOCAL SSH handle; no remote manual signal. Remain disconnected until50s, then one bounded read of the exact scope. Query exit must be0 with all four fields LoadState/ActiveState/SubState/ControlGroup consistent: inactive/dead, not-found with empty cgroup, or loaded with empty/exact-unit cgroup. Query failure, missing/duplicate fields, conflicting cgroup or nonterminal state rejects. No stop/kill/reset-failed or retries. |
| V8 | Actual1KiB/1MiB/floor(7.9MiB)=8283750B fixtures. Reap other tasks, fstat/read/fstat stable single-link files, emit content/actual SHA/final inventory while PID1 is still alive, then exit namespace. Local receiver checks actual bytes. There is no application ACK from receiver back to PID1: completion of bounded stdout writes is not proof of receiver acceptance; a lost/truncated transport is failure locally, not success. |

## Lifecycle / budgets / receiving

Each case upper candidate budget60s; parent alarm55s; scope RuntimeMax45s+stop5s; PID1 normal alarm35s, cleanup/report alarm8s; bounded output5s. Whole nine-case round<=600s; no next case after a rejection or uncertain state. Limits are fail-closed: exhausting them may lose a report and is NOT a success. Standard subprocess metadata timeouts are bounded. Parent timeout does not infer cleanup; it performs at most one exact-unit read and reports unknown when necessary. The manager's finite scope cleanup is separate from manual retry/cleanup.

PID1 explicitly handles HUP/TERM/INT/ALRM and CHLD, uses nonblocking wait and bounded output. Before stable report read, it uses only its verified private /proc domain, pidfd+start_ticks checks, TERM/KILL and waitpid to reclaim THIS namespace's tasks. No host-wide name/PID scan; no other user or historical process is touched. Scope termination/absence does not establish absence of arbitrary privileged native escapes; this is the fixed controlled code path under review.

Allowed received reports exactly result.json/checks.json/events.jsonl/native.log; max4, each8MiB, aggregate32MiB. Wire limit48MiB and line96KiB. File lengths and SHA use actual received bytes; final inventory mandatory. Duplicate/path traversal/unknown filename/interleaving/missing final/extra data are rejected. Unknown observation metadata is retained without becoming a success flag. Unknown frame types are retained then rejected. V7 readiness is observational, not final acceptance. Raw stdout/stderr/exit and per-case failures are local evidence; no remote persistent report directory.

Real comparison limits remain512MiB per-side in-memory HDF5,1GiB paired, RLIMIT_AS16GiB (not RSS), existing exact comparator/151pairs/1463targets per model/batch1. Final-model-input equivalence remains BLOCKED; no reinterpretation as dataset-boundary acceptance.

## Candidate stop boundary

No server authorization in this package. No V1–V8 executed, no scientific compatibility import, no real comparison. A future Linux rejection stops; no code edit, new unit, retry, next phase, automatic production, HELD cleanup or service mutation. Do not use local mock results as native acceptance. The parent decision accepts V8 stable sender completion followed by local actual-byte/SHA/final-frame verification; a failed/truncated transmission fails the run. There is no claim that tmpfs survives until receiver acceptance and no reverse ACK.
