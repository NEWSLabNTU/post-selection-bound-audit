# CL815 delivery — lab drive throughput from server 118

Tier 1 - An incorrect read rate could change a later storage decision. Recover from the bound byte counts, timing evidence and synthetic control.
Action: none

## 1. Binding and preflight

The r2 dispatch and its PASS receipt matched. SSH used the pinned CL776 key and dedicated `thsxw` identity, and the first remote command was `nvidia-smi`. The preflight matched the identity of 118 and the three dispatch-listed SSHFS mounts in `/proc/mounts`. The NAS host fingerprint is the observation transcribed in the dispatch. The benchmark connected to 118 and read data through the established mount. [C01][C02][C03][C04][C05]

The synthetic workload used `/home/thsxw/labdrive_home/cl815_readtest`. At preflight the owned `/home` mount had 21,232,258,547,712 bytes available (19.31 TiB) and `thsxw` had write and search access. The task directory was absent in preflight. The first run checked the opened directory descriptors against the live mount ID and performed the exclusive creates. The two read-only retries reopened the generated set under the owner's authorization. [C04][C05][C07][C17][C18][C19]

## 2. Measurements

Read rounds took place on 2026-12-01, Taipei time. Write timing includes random generation, transfer and successful `fsync`. Payload rates use decimal MB/s and monotonic elapsed time. The four read patterns ran in the listed order in each round. Each sequential worker made a forward pass at up to 4 MiB per request. The random workers issued 431,518 B app-level reads with independently seeded offsets sampled uniformly with replacement. The 16-reader phase assigned two readers to each of the eight files. Random latency statistics pool successful requests, with p95 taken at the nearest rank. Write measurements come from the first invocation. Read measurements, request traces and RTT observations come from the final invocation. [C05][C06][C07][C17][C20]

### Writes and retained files

| File | Retained bytes | Write s | Write MB/s |
| --- | ---: | ---: | ---: |
| `payload_01.bin` | 4,294,967,296 | 38.180 | 112.49 |
| `payload_02.bin` | 4,294,967,296 | 39.283 | 109.33 |
| `payload_03.bin` | 4,294,967,296 | 38.391 | 111.87 |
| `payload_04.bin` | 4,294,967,296 | 38.240 | 112.32 |
| `payload_05.bin` | 4,294,967,296 | 38.280 | 112.20 |
| `payload_06.bin` | 4,294,967,296 | 40.237 | 106.74 |
| `payload_07.bin` | 4,294,967,296 | 39.449 | 108.88 |
| `payload_08.bin` | 4,294,967,296 | 39.331 | 109.20 |
| Total | 34,359,738,368 | 311.391 | 110.34 |

The write sequence occupied 311.495 s of wall time, including the intervening direct-I/O capability check.

### Read measurements

| Round | Pattern | Readers | Start → recorded end (Taipei) | Useful bytes | Read s | MB/s | Completed requests | Median ms | P95 ms |
| ---: | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | sequential | 1 | 00:14:35.156 → 00:15:16.766 | 4,294,967,296 | 41.608 | 103.23 | 1,024 | — | — |
| 1 | sequential | 8 | 00:15:16.774 → 00:16:12.003 | 6,316,621,824 | 55.227 | 114.38 | 1,506 | — | — |
| 1 | random | 8 | 00:16:12.011 → 00:17:07.221 | 434,970,144 | 55.208 | 7.88 | 1,008 | 401.202 | 680.626 |
| 1 | random | 16 | 00:17:07.234 → 00:18:02.787 | 492,362,038 | 55.550 | 8.86 | 1,141 | 743.529 | 1134.866 |
| 2 | sequential | 1 | 00:28:02.987 → 00:28:41.932 | 4,294,967,296 | 38.943 | 110.29 | 1,024 | — | — |
| 2 | sequential | 8 | 00:28:41.940 → 00:29:37.163 | 6,220,152,832 | 55.220 | 112.64 | 1,483 | — | — |
| 2 | random | 8 | 00:29:37.171 → 00:30:33.119 | 362,043,602 | 55.946 | 6.47 | 839 | 483.929 | 832.210 |
| 2 | random | 16 | 00:30:33.132 → 00:31:28.984 | 324,501,536 | 55.850 | 5.81 | 752 | 1087.422 | 1794.118 |

The second round started 600.060 s after the first round finished.

### Read telemetry

| Round | Pattern | Readers | eno1 RX MB/s | eno1 RX packets/s | SSHFS CPU, % of one core | SSHFS user / system s | Ping replies | RTT min / mean / max / mdev ms |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | sequential | 1 | 108.21 | 71,868.7 | 9.16% | 0.76 / 3.05 | 0/10 | — |
| 1 | sequential | 8 | 120.42 | 79,646.6 | 9.25% | 1.02 / 4.09 | 0/10 | — |
| 1 | random | 8 | 8.34 | 5,693.9 | 1.43% | 0.16 / 0.63 | 0/10 | — |
| 1 | random | 16 | 9.44 | 6,448.0 | 1.64% | 0.16 / 0.75 | 0/10 | — |
| 2 | sequential | 1 | 115.62 | 76,777.9 | 9.71% | 0.73 / 3.05 | 0/10 | — |
| 2 | sequential | 8 | 118.60 | 78,449.0 | 9.14% | 0.98 / 4.07 | 0/10 | — |
| 2 | random | 8 | 6.86 | 4,689.4 | 1.22% | 0.13 / 0.55 | 0/10 | — |
| 2 | random | 16 | 6.23 | 4,259.5 | 1.15% | 0.13 / 0.51 | 0/10 | — |

### Same-offset cache control

| Operation | Useful bytes | Read s | Payload MB/s | eno1 received bytes | RX / payload |
| --- | ---: | ---: | ---: | ---: | ---: |
| buffered prime | 122,343,168 | 1.577 | 77.60 | 100,957,102 | 0.825196 |
| buffered repeat | 122,343,168 | 0.017 | 7195.54 | 0 | 0.000000 |
| direct same offsets | 122,343,168 | 1.458 | 83.94 | 128,309,145 | 1.048764 |

Observed SSHFS CPU covers PID 4188827 on 118. The SSH encryption helper could not be separately attributed by the parent relationship, so the SSHFS CPU column is service-process CPU. The eno1 receive columns use interface-wide byte and packet deltas over the recorded meter interval. Background traffic contributes to the interface counters. The actual ping probe counts and original RTT output are preserved per phase. A phase with zero replies has no RTT statistic. [C06][C07][C17][C20]

## 3. Cache verification and retained files

The reader descriptors carried the `O_DIRECT` bit. The capability probe verified a 4 MiB read and the exact unaligned 431,518 B request on the generated file. The same-offset control replayed 144 operations, including sequential and random requests. The two buffered passes reused one descriptor. The direct replay transferred approximately the payload over eno1, while the warm buffered replay had a small receive delta. Verification covers the 118 Linux client page cache. NAS-side cache state was unmeasured. [C06][C07][C17] [Linux kernel FUSE I/O modes](https://docs.kernel.org/filesystems/fuse/fuse-io.html)

The eight files listed in the write table were retained under `/home/thsxw/labdrive_home/cl815_readtest/`. The disk-space footprint represented by the file lengths is 32 GiB. The server write set consists of this directory and those files. The benchmark's SSH stdout and stderr were collected on the PC. [C05][C06][C07][C11][C17][C20]

## 4. Acceptance plan and results

The comparison script and the measurement producer were pinned in `ACCEPTANCE_PLAN_CL815.md`. `records/acceptance_plan_before_run.txt` records the plan hash and script hashes ahead of the benchmark. The positive and single-field mutation cases are in `records/acceptance_fixture_results.txt`. A separate, labeled local fixture rehearsed conversion of the raw event schema into the tables. [C08][C09][C10]

| Property | Result | Evidence |
| --- | --- | --- |
| P1 | PASS | Direct flags for the measured descriptors, matched warm-buffered and direct control, and eno1 receive thresholds during the eight phases. |
| P2 | PASS | 3,740 completed random requests had the registered length and matched a replay of their workers' seeded offsets. |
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

```claims
C01 | sha | cl815_labdrive_speed/DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md | 9bccda88208246ac1639d95388741b15598ce88b4e55ff71d531383a6cb6cabe
C02 | sha | cl815_labdrive_speed/CLAIMS_DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.txt | 2e2cc72391281472d0058cf454eba4262dbf63c2fe73a0e40b89e30e6e40b0f8
C03 | sha | cl815_labdrive_speed/exec/records/step0_dispatch.txt | f9e28eaa5a844c64ee65dedf852064209a6b4153059b54be0beb300957e1e3a5
C04 | sha | cl815_labdrive_speed/exec/records/preflight_118.txt | 92c3c2990b5285156a753bfd2b49979fd6bdd9c2ecf64b1caf6f1aad3859b520
C05 | sha | cl815_labdrive_speed/exec/records/benchmark_118.txt | a0e419717ec82bdea5a5b7f4614391b1836cf55e3c796365b21ffc1637b96559
C06 | sha | cl815_labdrive_speed/exec/records/results.json | 7eae54e97d53a3b493b3aba344aa05c4bea07d471a42ce4495b3ed680cacfa9e
C07 | sha | cl815_labdrive_speed/exec/records/measurement_acceptance.txt | 77cd0487f57d42b4a0a9fd1f3911df21755e88928b161e99bae40f453dac3ae6
C08 | sha | cl815_labdrive_speed/exec/ACCEPTANCE_PLAN_CL815.md | 22ea71420c4e1b0c6b2b1ab94b0168b0b37218359154d7df62eff7113b606963
C09 | sha | cl815_labdrive_speed/exec/records/acceptance_plan_before_run.txt | 580bad2df415dc7aa2c54fefd5bd1f0bada95e0aba4cd70affdb9cfd3e59a8e8
C10 | sha | cl815_labdrive_speed/exec/records/acceptance_fixture_results.txt | 4e256d68a9893decd06c135a89d6ba732d49c28eeb55ae9f38b3a01517b6bc96
C11 | sha | cl815_labdrive_speed/exec/records/codex_session_scan.txt | e3bc4beccd65ddd7084327b9c837276c59ef70329272a9b7433f22fde188a99c
C12 | sha | cl815_labdrive_speed/exec/records/step1_nvidia_smi.txt | 2a9103257964e68c3e1b96ce2a9e485272ef945615e79b77e3361f9bf8e267bb
C13 | sha | cl815_labdrive_speed/exec/records/measurement_tables.md | f03787d03db916a2f1f6071e6acb4cb892f72e7897af47c0a98e43a5e6fdafc9
C14 | sha | cl815_labdrive_speed/exec/records/script_sha256_r2.tsv | ff1a16e41ad62225a834e36f17300a086bbd55185aa4d71eda7a0ad069b5da11
C15 | sha | cl815_labdrive_speed/exec/benchmark_118.py | 5657f9c0816a20f76a03d1a720aecbc795533f2bc0e0f5d55ee7a75e9c7bee11
C16 | sha | cl815_labdrive_speed/exec/run_118.ps1 | 88becf7a5201d65cd9cd2add4422c445ac8fc92cf50d44e228d075a4dbfa45fb
C17 | sha | cl815_labdrive_speed/exec/records/benchmark_read_only_r3_118.txt | 02008efc149b7a5f1c94c774723ac5a0a97fbda31fe5ca5f4195904bb5e0d055
C18 | sha | cl815_labdrive_speed/exec/RETRY_CL815_READ_ONLY.md | 640a7d471e6b97c1c4fe6d57923fd26e7382def5c623d480530a164a4f652988
C19 | sha | cl815_labdrive_speed/exec/records/benchmark_read_only_r2_118.txt | c49a8c2cecffcaf31ec884f85a012bfc4b250ad1e0b134390722d25545bafb8c
C20 | sha | cl815_labdrive_speed/exec/records/readback_assembly_r2.txt | b892ff898ff6399ae6e1de79f7d898df1662c95fd8993dcab1e24ded13586fc4
C21 | sha | cl815_labdrive_speed/exec/records/combined_acceptance_input.txt | 31094d3ff7941757b2dc5282102d024c5e421ae0675a423dc1202f11e5534fc8
C22 | sha | cl815_labdrive_speed/exec/records/first_failure_excerpt.txt | 51068f66830eae1045b0b37b4478610e615c82887d2eda3d46fc3b0c067d9373
C23 | sha | cl815_labdrive_speed/exec/records/read_only_retry_unified.diff | 88c5f4c9ac6a0182c13814990074eaf03ded5c115d719198aad64e15303d5067
C24 | sha | cl815_labdrive_speed/exec/records/wait_units_before_run.txt | d908ef780302eaf88cd0e101a3797a512ad93c4aa7de36b57a78e51324a88ddd
C25 | sha | cl815_labdrive_speed/exec/records/r2_failure_excerpt.txt | 2c123dbf92b2a576f4c11433c321bd0cafaa11d28129c515bff474568b6a162c
C26 | sha | cl815_labdrive_speed/exec/records/wait_unit_fix_unified.diff | 82e12b8cd867c3310928aeec5653e68bccd89f0e4cd254d05cfc93f9f33bb72e
C27 | sha | cl815_labdrive_speed/exec/records/readback_assembly.txt | 58a462bf88d8ed513797d51aef806729556a57c933c9b48860fa3928c3c06267
C28 | sha | cl815_labdrive_speed/exec/records/local_ast_diagnostic.txt | 65c7f0c6fc83c8864d859310b3f300cf4a74018bd626a49861d2d79a99ddef8e
C29 | sha | cl815_labdrive_speed/exec/records/local_ast_filter_unified.diff | 20f091d3f63bfd91573ad1f4e00606d3039c0593af03aa4c0e9f596f5a56afb7
```
