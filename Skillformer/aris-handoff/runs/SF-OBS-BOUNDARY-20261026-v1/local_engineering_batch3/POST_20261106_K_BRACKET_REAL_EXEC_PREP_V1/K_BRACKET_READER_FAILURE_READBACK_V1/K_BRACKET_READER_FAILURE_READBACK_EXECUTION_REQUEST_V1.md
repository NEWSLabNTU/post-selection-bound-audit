# K bracket reader failure evidence readback request V1

Status: `PENDING_FRESH_CROSS_FAMILY_REVIEW / NOT_INITIALIZED / NOT_EXECUTED`

## 1. Purpose and source failure

This request diagnoses the one-shot failed entry `k_bracket_real_v1_read_reapply1` without rerunning it. The fixed local source evidence is:

- failed `SUMMARY.json` SHA-256: `2740e0d37613ec74c589116f2aa3cfa27163e9d5bf2a13582d4fc199fd914ba0`;
- failed `stdout.bin` SHA-256: `c624c2b758e163581487143695f33eb7c946299cb1760b6b4512bc7a01a94b33`;
- source policy status: `FAILED_NO_RETRY`;
- remote primary error: `reader stderr nonempty`; reader exit `2`; reader duration about `0.907` seconds; no report was returned.

The source failure remains preserved. This request does not retry K selection.

## 2. Fixed remote whitelist

Remote root:

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`

The script may only:

1. read `/proc/loadavg`, `/proc/meminfo`, and `/proc/pressure/io` for one unchanged hard-gate sample;
2. read the complete regular, non-symlink `reader.stderr`, capped at 1,048,576 bytes, and return its size, SHA-256, and base64 content;
3. call `stat` on regular, non-symlink `report.json`, require size at most 134,217,728 bytes, and return only its size with marker `CONTENT_NOT_READ`;
4. read the server clock at start and finish.

It must not list any directory, read `report.json` content, read any numeric array, DB, map, target, B, exclusion record, or other file, run loader/K selection/A4/training, use GPU, or write/delete/rename anything on the server.

## 3. Fixed implementation

- shell script SHA-256: `367e1d4c6699f287803ba24f7438520b792b0bd2a37f9cd62d1ea9c67ad98390`;
- runner v1 SHA-256: `ec9f928af770ef0ae1154c63852cc396b61a802979f9b61929722dfa4819f5cb`;
- gate v1 SHA-256: `a2c7b0a6722dac3f08763ba025410aea660d8b7c4ba97ab36773e17aaac211b6`;
- generic coexistence validator SHA-256: `c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75`;
- raw-byte SSH transport SHA-256: `2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`;
- keyed policy writer SHA-256: `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`.

The SSH boundary is `shell=False`, raw script bytes on stdin, nice 19, clean environment, remote timeout 120 seconds, and local timeout 150 seconds.

## 4. Unchanged resource gate and one-shot semantics

Before the whitelisted file read, the script requires:

- `load1 <= 24`;
- `MemAvailable >= 8 GiB`;
- I/O PSI `some avg60 <= 10`;
- I/O PSI `full avg60 <= 5`.

Missing/malformed fields or a threshold failure stop before the target file read. Thresholds are not relaxed. The action is one-shot, with no retry, cleanup, or automatic reconnect. Runner return is followed by policy close before evidence is read; successful or failed evidence is then recorded locally.

## 5. Continuous user authorization and runtime approval

The verbatim continuous authorization is fixed in `USER_CONTINUOUS_AUTHORIZATION_VERBATIM_V1.txt`. Runtime approval must bind this request, runner, script, and the fresh Claude Opus 5.5 PASS response by exact SHA. It must state:

- occupancy window `read2-final-20261105-hold` remains user-guaranteed and unreleased;
- VPN connected and local machine awake;
- K-mainline mutex released;
- no new other-mainline server action while the hold remains active;
- `running=false` with all five generic coexistence fields JSON null, unless a separately bound coexistence decision is supplied.

Only these policy switches may become true: `runner_action_execution_authorized`, `server_connection_authorized`, and `failure_evidence_read_authorized`.

## 6. Exact execution command after PASS

Only the following runner command is authorized by the standing decision, after the final reviewed SHA bindings are placed in the approval JSON:

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\k_bracket_reader_failure_readback_runner_v1.py'
```

The runner may start once. On return, the gate closes before any evidence is read. Failure, disconnect, timeout, or unknown state retains the hold and stops the workflow.

## 7. Acceptance

Engineering PASS requires:

- policy/source/request/tool bindings all match;
- SSH and remote script return zero and transport stderr is empty;
- exactly one complete `reader.stderr` payload is decoded with matching size/SHA;
- `report.json` is only represented by size plus `CONTENT_NOT_READ`;
- no extra payload lines or files;
- policy is fully locked before interpretation;
- the stderr content is reported verbatim and used only to determine the next versioned engineering action.

PASS does not freeze K, start A4/GPU/training, or authorize a new numeric read by itself.
