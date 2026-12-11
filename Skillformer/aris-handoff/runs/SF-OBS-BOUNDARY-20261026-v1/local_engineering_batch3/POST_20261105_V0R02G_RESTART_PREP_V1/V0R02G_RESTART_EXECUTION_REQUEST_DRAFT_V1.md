# V0R02G staged restart request draft V1

Status: `LOCAL_PREP_ONLY / CLOCK_REQUIRED / EXACT_BUNDLE_NOT_YET_GENERATED / NOT_APPROVED`

## Scope

- Contract: `SF-OBS-BOUNDARY-20261026-v1`.
- Role: `V0`.
- Parent: `2021.07.23.00.10.00_veh-47` only.
- Proposed batch/attempt: `v0r02g` / `v0r02g-2021.07.23.00.10.00_veh-47`.
- Authoritative ledger remains revision 268 with the parent in `FAILED_PRESERVED`; all prior attempts and evidence remain preserved.
- Fixed requested cutoff: `2026-11-05T20:00:00+08:00`.
- Derived true start deadline: `2026-11-05T20:05:00+08:00`.
- Derived policy expiry: `2026-11-05T20:50:00+08:00`.

## Why this is staged

The existing clock record SHA `444e2530e08867d160a02a16c8c429222a82b28c7316ce4afcf831383da8b88f` was measured on 2026-11-04 and expires before this run's entire control window. It must not be reused. A new exact bundle cannot be generated or validated until a new clock record exists and passes the registered driver formula.

The user supplied a cutoff but did not supply the exact next-other-mainline timestamp. Under the fixed formula, preserving a `20:00` cutoff requires the next other-mainline action to be no earlier than `20:53`. The final approval must provide the actual quiet-window fact; this draft does not assume it.

## Stage A — separately approved clock measurement

Prepared entry: `scaleout_clock_remeasure_v0r02g`.

Future exact runner command, only after separate approval and policy init/open:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py scaleout_clock_remeasure_v0r02g D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_v0r02g clock-measure
```

The remote action is only `date`. It needs a fresh user approval binding current VPN, awake, occupancy and other-mainline facts. One launch only; no retry, cleanup or automatic reconnect. Runner return is followed by close before evidence inspection. A valid result must pass `offset - ceil(round_trip) - 30 >= -300` and remain within 24 hours through `20:50`.

## Stage B — local exact-bundle generation and review

After Stage A PASS, insert the resulting clock path and SHA plus the user-confirmed exact next-mainline timestamp into a new canonical spec, then run the fixed preparer v2 and validator v2. The exact bundle must preserve:

- gate v11, runner v7 and driver v16;
- unchanged load/Mem/I/O PSI gates `24 / 8 GiB / 10 / 5`;
- unchanged 1,800-second control wait and parent limits;
- CPU-only empty `CUDA_VISIBLE_DEVICES=` exactly once;
- path length `<240` and control script `<1 MiB`;
- revision 268, one V0 parent, and `FAILED_PRESERVED` retry semantics;
- all previous attempt evidence without cleanup or overwrite.

The resulting request, init, plan, manifest, sidecar, worker request and validation evidence require one fresh exact-bundle cross-family review. This draft is not that review packet.

## Stage C — separately approved execution

Only after Stage B PASS and a new final user approval may control-upload run once. Batch extraction may run once only after control-upload engineering PASS and result recording. Any failure, cutoff, stale clock, disconnect or unknown state stops, preserves the hold and performs no retry or cleanup.

This draft authorizes none of Stages A–C.
