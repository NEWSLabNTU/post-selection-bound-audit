# CL815 read-only retry after the first run stopped

The first SSH log shows eight completed writes to the authorized directory and a passed buffered/direct control. During the first sequential phase, iputils `ping` sent 39 packets and received zero replies. With `-w`, `-c` governs the reply target during the deadline interval. The second sequential phase placed the I/O alarm and the result-collection deadline 150 ms apart. The parent received four of the eight completion messages and then raised the recorded timeout. [iputils ping manual](https://man7.org/linux/man-pages/man8/ping.8.html)

The owner approved reusing the eight generated files for two read-only rounds, and requested the full script diff and original failure as separate delivery entries. The r2 reader reopens and validates the generated file set. It schedules requests within a 55-second window and records each reader's actual I/O stop time. The parent requires that evidence within the 60-second read bound, then provides up to four seconds for telemetry handoff. The iputils call uses a ten-request count and a reply timeout, and the runner checks the actual transmitted count. The two-round gap remains at least 600 seconds. The same snapshots now carry both `eno1` receive byte and packet counts. Cache, read-length, offset and MB/s checks retain the comparison logic and thresholds in the original acceptance checker.

The raw write events will be sourced from the immutable first SSH record. The completed read events will come from the separately logged r2 invocations. The first attempt's read samples stay in its original log as failure evidence.

- `records/first_failure_excerpt.txt` reproduces the first completed ping output and terminal traceback from the original log.
- `records/read_only_retry_unified.diff` contains the full unified diffs of the producer and SSH launcher.
