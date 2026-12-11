# CL680 — s5 checks: wrapper timeout, reason written before the fix (discipline v4 section E)

Written 2026-11-28 ~11:10 local, before any stop or rerun.

## What happened
- `remote/s5_checks_a.sh` was sent through the original `ssh_log.py` with `--timeout 7200` (receipt #3055, start 09:05:23 server).
  Saved console: `raw/s5_console.txt` (kept as is).
- The receipt and measure sections printed; the `== P1 + U1` section printed its header and nothing else; then `rc=timeout`.
- Read-only status #3057 (11:05:52 server, `raw/s8_console.txt`): `p1_keys.py` pid 961309 (ppid 959987, the session's bash)
  still alive, etimes 7217 s, state DN, nice 19, 0.1 % CPU; `a/p5` does not exist (P5 never started).

## Cause (own tool, not the product)
1. `p1_keys.py` writes to stdout; with stdout on a pipe, Python block-buffers it, so the P1 lines (computed in seconds, set
   comparison) sat in the buffer while U1 ran. When the local wrapper killed ssh at 7200 s the pipe went away; whatever
   P1/U1 print is now undeliverable (EPIPE at flush). The output is lost; the process cannot deliver a result.
2. U1 does 2 x 15,772 random small-dataset reads in two ~31 GB HDF5 files on a shared disk at nice 19 / ionice 7
   (smoke: 219 keys, fast). Its runtime is far beyond the in-session 7200 s budget I chose. I picked the timeout without
   a basis for the full size.
Nothing here is a product failure; no check result exists yet, pass or fail.

## Fix (section E)
- Stop only my own two processes (bash 959987 that would otherwise go on to start P5 with a dead stdout, then
  p1_keys 961309). The stop script first verifies uid, and that the args are `p1_keys.py` / bash with this task's paths;
  it SIGTERMs only if they match. No other process is touched. Nothing is deleted.
- Rerun once, unchanged code (`p1_keys.py` 0cb08c7f..., `p5_count.py` 535c8904..., same arguments, same plan SHA),
  detached (`setsid nohup`, ionice -c2 -n7, nice 19, `python -u`), each check's stdout+stderr to its own file under
  `a/checks_r2/`, rc to a file. Status is read by short read-only polls. No items dropped: P1, U1, P5, U2 all run.
- New file names: `remote/s9_stop_own_checks.sh`, `remote/s10_launch_checks_r2.sh`, `remote/s11_status_checks_r2.sh`.
- Both outputs kept: `raw/s5_console.txt` (first attempt) and the r2 files. Listed separately in the delivery.
