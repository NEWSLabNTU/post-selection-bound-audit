# STOP — CL680 (CL678 MTR pilot build), 2026-11-28 ~11:15 local

Stopped under supplement 01: the 243 wrapper refused a command because of a word on its deny list. I am reporting; I did
not rewrite the command to get past the check. Nothing has been sent to 243 since the refusal.

## State
- **A build (243): finished, exit 0.** Ran 08:12:03–09:04:28 server time.
  - 15,772 records from 1,416 scenes, all reads SHA-verified.
  - h5 `0f8c1149…` (31,018,435,554 B); file_list `9947dcbd…`.
  - Wall time 3,144.5 s, below the 3 h limit. nice 19 / ionice best-effort 7, 1 process.
  - P3 PASS (`records/p3_a.txt`). P2 PASS (`records/p2_out.txt`).
- **P1 + U1, P5 + U2: no result yet, pass or fail.**
  - The check run (`remote/s5_checks_a.sh`, #3055) hit my own 7200 s wrapper timeout during U1.
  - The P1 lines were stuck in Python's stdout buffer and are lost.
  - P5 never started.
  - Cause and planned fix: `records/s5_timeout_reason.md`, written before any action.
- **My orphaned processes on 243**, from read-only #3057 at 11:05:52 server time (`raw/s8_console.txt`):
  - `p1_keys.py` pid 961309, state DN, nice 19, 0.1 % CPU, about 300 MB RSS.
  - Its parent, bash pid 959987.
  - Both have lost their stdout, so they cannot deliver a result. They still do slow random reads on /mnt/disk1.
  - They are my own processes. No one else's process is involved.
- **The refused command:** `remote/s9_stop_own_checks.sh` (sha `7de237f6…`).
  - It checks uid and args first, then sends SIGTERM to 959987 and 961309 only.
  - `ssh_log.py` line 10 `DENY` matches `kill` → `REFUSED: denied word`, rc 2, nothing sent.
- **B (142): unchanged and blocked.**
  - Wayformer formal training was running at #39.
  - There is no owner statement for building on 142.
  - Nothing has been written on 142.

## Decision needed (owner)
1. **Allow stopping my two processes, and say by which route.** The wrapper cannot do it. Afterwards I would:
   - run `remote/s10_launch_checks_r2.sh` once: same code and arguments, detached, outputs to files under `a/checks_r2/`;
   - poll it with short read-only status calls.
2. **Leave them running and launch the r2 checks now.** Two readers would share the disk until the orphan ends.
3. **Leave them running and wait for them to end.** No end time can be estimated. Then launch r2.

Option 1 is my pick: the orphan can never deliver a result.

The r2 scripts are not written yet. I will write them and save their SHAs before sending, after the ruling.

## Files on 243 (unchanged since #3057)
`/mnt/disk1/thsxw/cl680_mtr_pilot/` contains `a/`, `cache/`, `code/`, `inputs/`, `payload.tar`, `selftest/`, `smoke/`, `tmp/`.

The full list with sizes will go in the stage report. Nothing has been deleted.
