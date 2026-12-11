# Clock measurement execution method V1

Approved entry: `scaleout_clock_remeasure_v0r02d`.

Exact argument values recorded before launch:

1. interpreter: `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
2. isolation flags: `-I -B`
3. runner: `D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py`
4. entry: `scaleout_clock_remeasure_v0r02d`
5. record root: `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_v0r02d`
6. action: `clock-measure`

Only this exact runner command is eligible for elevated host-network execution. The runner permits one SSH action whose remote command is `/usr/bin/date -u +%s.%N`; it performs no data read, GPU action, retry, cleanup or automatic reconnect. The runner return will be followed immediately by local gate close before any evidence is interpreted.

Execution result:

- runner exit: 0;
- local SSH interval reconstructed from the recorded local start and elapsed time: `2026-11-04T17:31:36.331283+08:00` through approximately `2026-11-04T17:31:37.409283+08:00`;
- remote server output: `1793784453.316934061`, corresponding to server clock `2026-11-04T09:27:33.316934+00:00`;
- round trip: `1.0780000000377186` seconds;
- stderr: 0 bytes;
- retries, cleanup and reconnects: none;
- the gate was closed before evidence interpretation.
