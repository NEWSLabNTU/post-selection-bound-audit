import hashlib
import json
from datetime import datetime
from pathlib import Path


EXEC = Path(__file__).resolve().parent
T5 = EXEC.parent.parent
RECORDS = EXEC / "records"


def sha(identifier, path):
    return f"{identifier} | sha | {path.relative_to(T5).as_posix()} | {hashlib.sha256(path.read_bytes()).hexdigest()}"


result = json.loads((RECORDS / "results.json").read_text(encoding="utf-8"))
raw = (RECORDS / "benchmark_read_only_r3_118.txt").read_text(encoding="utf-8").splitlines()
events = [json.loads(line) for line in raw if line.startswith("{")]
terminal = next(event for event in events if event["event"] == "benchmark_complete")
date = datetime.fromisoformat(terminal["time"]).strftime("%Y%m%d")
testrun = EXEC / f"DELIVERY_CL815_LABDRIVE_SPEED_{date}.md"
tables = (RECORDS / "measurement_tables.md").read_text(encoding="utf-8").strip()
preflight = [json.loads(line) for line in (RECORDS / "preflight_118.txt").read_text(encoding="utf-8").splitlines() if line.startswith("{")]
capacity = next(event for event in preflight if event["event"] == "capacity")
processes = next(event for event in events if event["event"] == "telemetry_targets")
target_pid = next(pid for pid, process in processes["pids"].items() if process == "sshfs")
random_reads = sum(phase["requests"] for phase in result["phases"] if phase["mode"] == "random")

body = f"""# CL815 delivery — lab drive throughput from server 118

Tier 1 - An incorrect read rate could change a later storage decision. Recover from the bound byte counts, timing evidence and synthetic control.
Action: none

## 1. Binding and preflight

The r2 dispatch and its PASS receipt matched. SSH used the pinned CL776 key and dedicated `thsxw` identity, and the first remote command was `nvidia-smi`. The preflight matched the identity of 118 and the three dispatch-listed SSHFS mounts in `/proc/mounts`. The NAS host fingerprint is the observation transcribed in the dispatch. The benchmark connected to 118 and read data through the established mount. [C01][C02][C03][C04][C05]

The synthetic workload used `/home/thsxw/labdrive_home/cl815_readtest`. At preflight the owned `/home` mount had {capacity['available_bytes']:,} bytes available ({capacity['available_bytes'] / 2**40:.2f} TiB) and `thsxw` had write and search access. The task directory was absent in preflight. The first run checked the opened directory descriptors against the live mount ID and performed the exclusive creates. The two read-only retries reopened the generated set under the owner's authorization. [C04][C05][C07][C17][C18][C19]

## 2. Measurements

Read rounds took place on {datetime.fromisoformat(terminal['time']).date().isoformat()}, Taipei time. Write timing includes random generation, transfer and successful `fsync`. Payload rates use decimal MB/s and monotonic elapsed time. The four read patterns ran in the listed order in each round. Each sequential worker made a forward pass at up to 4 MiB per request. The random workers issued 431,518 B app-level reads with independently seeded offsets sampled uniformly with replacement. The 16-reader phase assigned two readers to each of the eight files. Random latency statistics pool successful requests, with p95 taken at the nearest rank. Write measurements come from the first invocation. Read measurements, request traces and RTT observations come from the final invocation. [C05][C06][C07][C17][C20]

{tables}

Observed SSHFS CPU covers PID {target_pid} on 118. The SSH encryption helper could not be separately attributed by the parent relationship, so the SSHFS CPU column is service-process CPU. The eno1 receive columns use interface-wide byte and packet deltas over the recorded meter interval. Background traffic contributes to the interface counters. The actual ping probe counts and original RTT output are preserved per phase. A phase with zero replies has no RTT statistic. [C06][C07][C17][C20]

## 3. Cache verification and retained files

The reader descriptors carried the `O_DIRECT` bit. The capability probe verified a 4 MiB read and the exact unaligned 431,518 B request on the generated file. The same-offset control replayed 144 operations, including sequential and random requests. The two buffered passes reused one descriptor. The direct replay transferred approximately the payload over eno1, while the warm buffered replay had a small receive delta. Verification covers the 118 Linux client page cache. NAS-side cache state was unmeasured. [C06][C07][C17] [Linux kernel FUSE I/O modes](https://docs.kernel.org/filesystems/fuse/fuse-io.html)

The eight files listed in the write table were retained under `/home/thsxw/labdrive_home/cl815_readtest/`. The disk-space footprint represented by the file lengths is 32 GiB. The server write set consists of this directory and those files. The benchmark's SSH stdout and stderr were collected on the PC. [C05][C06][C07][C11][C17][C20]

## 4. Acceptance plan and results

The comparison script and the measurement producer were pinned in `ACCEPTANCE_PLAN_CL815.md`. `records/acceptance_plan_before_run.txt` records the plan hash and script hashes ahead of the benchmark. The positive and single-field mutation cases are in `records/acceptance_fixture_results.txt`. A separate, labeled local fixture rehearsed conversion of the raw event schema into the tables. [C08][C09][C10]

| Property | Result | Evidence |
| --- | --- | --- |
| P1 | PASS | Direct flags for the measured descriptors, matched warm-buffered and direct control, and eno1 receive thresholds during the eight phases. |
| P2 | PASS | {random_reads:,} completed random requests had the registered length and matched a replay of their workers' seeded offsets. |
| P3 | PASS | The exclusive directory and eight file paths matched the approved write set. The pinned command and source audit followed other effects. |
| P4 | PASS | The delivered payload and receive MB/s values matched the recomputation from logged byte counts and elapsed intervals. |

The actual comparison output is `records/measurement_acceptance.txt`. The verified machine-readable measurements are in `records/results.json`. The tables above were inserted from `records/measurement_tables.md`. The derived input combines the original write events with r3 read events, and records both source digests. The assembly output also verifies the physical stop time for each reader and the observed probe count for each ping. [C05][C06][C07][C11][C17][C20][C21]

## 5. First failure output and script revisions

### First failure output

The first run finished the writes and stopped in the eight-reader sequential phase. It retained the files and raw data. The first phase's iputils output logged 39 requests and zero replies, because its deadline option changed the meaning of the requested count. The eight-reader phase observed four completion records before the parent's wait expired. The exact lines below are excerpted from the original SSH log. [C05][C18][C22]

```text
39 packets transmitted, 0 received, 100% packet loss, time 7897ms
TimeoutError: Readers exceeded the 60-second cap
SSH_EXIT=1
```

[First full SSH output](records/benchmark_118.txt) and [line-numbered first failure excerpt](records/first_failure_excerpt.txt). [C05][C22]

The first read-only retry stopped before its first measurement completed. Its wait path passed nanoseconds as seconds. The pinned diagnostic replayed the original expression and the corrected expression on three time values. [C19][C24][C25]

```text
OverflowError: timestamp too large to convert to C _PyTime_t
SSH_EXIT=1
```

[r2 full SSH output](records/benchmark_read_only_r2_118.txt) and [line-numbered r2 failure excerpt](records/r2_failure_excerpt.txt). [C19][C25]

### Exact diffs

- [Original to r2 benchmark and SSH launcher diff](records/read_only_retry_unified.diff). This revision removed the writer for the retry, captured actual reader stop times across a 55-second issue window and 60-second hard read cap, separated result delivery, fixed the ten-packet ping command and recorded eno1 packet counters. [C18][C20][C23]
- [r2 to r3 benchmark and SSH launcher diff](records/wait_unit_fix_unified.diff). The benchmark change converts nanoseconds to seconds at the wait boundary. The launcher points to the new script and log names. [C24][C26]
- [Local AST audit diff](records/local_ast_filter_unified.diff). The first local readback misclassified the pipe-wait set's `pending.remove(connection)` as a file mutation. The source diagnostic located both receivers and their set assignments. The amended comparison recognizes that specific in-memory operation. Both versions used the same stored SSH outputs. [C20][C27][C28][C29]

## 6. Premise files and destructive-command scan

| Role | File or record | Supports |
| --- | --- | --- |
| Premise | r2 dispatch, its matching CLAIMS, bound CL776/CL810/CL722 references and discipline v4 | Section 1 scope and prerequisites, Section 2 read length and Section 4 acceptance properties. Individual hashes and line matches are printed in `records/step0_dispatch.txt`. [C01][C02][C03] |
| Premise | `records/step1_nvidia_smi.txt`, `records/preflight_118.txt` | Section 1 live SSH order, host, mounts, owner, target absence and free bytes. [C04][C12] |
| Premise | `records/benchmark_118.txt`, `records/benchmark_read_only_r2_118.txt`, `records/benchmark_read_only_r3_118.txt` | Sections 1–3 and 5. Original writes and failure, r2 failure, and final cache control, reader and telemetry measurements. [C05][C17][C19] |
| Premise | `records/results.json`, `records/measurement_tables.md`, `records/measurement_acceptance.txt` | Sections 2–4. Measurements rendered from the raw SSH log and checked at the recorded script digests. [C06][C07][C13] |
| Tool | `records/script_sha256_r2.tsv` | Absolute paths and SHA-256 for scripts used or prepared for this survey. [C14] |
| Tool | `records/codex_session_scan.txt` | Raw Codex scan with transcript and SSH record line ranges. [C11] |

The dispatch's owner terminal screenshot was not stored as a file and was not read in this run. Its three mount assertions were verified live. The NAS fingerprint was retained as dispatch provenance. Preflight logged the absence of the task directory before its exclusive creation. [C01][C04][C05]

The scanner uses the Codex transcript from the user-supplied r2 dispatch marker and indexes the SSH record ranges. Wrapper effects and patch contents were manually inspected alongside the scan. Reader and ping cleanup applies to the worker processes started by the benchmark. Technical references were Linux kernel documentation and source for FUSE I/O and the iputils manual for the first ping result. No subagents were used. [C11][C14][C15][C16][C17][C18][C23][C26]
"""

bindings = (
    ("C01", EXEC.parent / "DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md"),
    ("C02", EXEC.parent / "CLAIMS_DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.txt"),
    ("C03", RECORDS / "step0_dispatch.txt"),
    ("C04", RECORDS / "preflight_118.txt"),
    ("C05", RECORDS / "benchmark_118.txt"),
    ("C06", RECORDS / "results.json"),
    ("C07", RECORDS / "measurement_acceptance.txt"),
    ("C08", EXEC / "ACCEPTANCE_PLAN_CL815.md"),
    ("C09", RECORDS / "acceptance_plan_before_run.txt"),
    ("C10", RECORDS / "acceptance_fixture_results.txt"),
    ("C11", RECORDS / "codex_session_scan.txt"),
    ("C12", RECORDS / "step1_nvidia_smi.txt"),
    ("C13", RECORDS / "measurement_tables.md"),
    ("C14", RECORDS / "script_sha256_r2.tsv"),
    ("C15", EXEC / "benchmark_118.py"),
    ("C16", EXEC / "run_118.ps1"),
    ("C17", RECORDS / "benchmark_read_only_r3_118.txt"),
    ("C18", EXEC / "RETRY_CL815_READ_ONLY.md"),
    ("C19", RECORDS / "benchmark_read_only_r2_118.txt"),
    ("C20", RECORDS / "readback_assembly_r2.txt"),
    ("C21", RECORDS / "combined_acceptance_input.txt"),
    ("C22", RECORDS / "first_failure_excerpt.txt"),
    ("C23", RECORDS / "read_only_retry_unified.diff"),
    ("C24", RECORDS / "wait_units_before_run.txt"),
    ("C25", RECORDS / "r2_failure_excerpt.txt"),
    ("C26", RECORDS / "wait_unit_fix_unified.diff"),
    ("C27", RECORDS / "readback_assembly.txt"),
    ("C28", RECORDS / "local_ast_diagnostic.txt"),
    ("C29", RECORDS / "local_ast_filter_unified.diff"),
)
with testrun.open("x", encoding="utf-8", newline="\n") as stream:
    stream.write(body + "\n```claims\n" + "\n".join(sha(identifier, path) for identifier, path in bindings) + "\n```\n")
print(testrun, hashlib.sha256(testrun.read_bytes()).hexdigest())
