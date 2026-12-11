# CL574 query rehearsal: why r2 (written before r2 exists or runs)

First output: `records\rehearsal_01_wsl_output.txt` (every case rc 1) and `records\rehearsal_01\*.sandbox_stderr.txt`: `world_cl574.py` line 120,
`mount -o remount,ro /home` exits 32 ("mount point not mounted or bad option"), before any query runs. No query byte ran; no judge ran.

Diagnostic: `rehearsal\diag_world_cl574.sh`, raw output `records\diag_world_01\output.txt` (values only):
- `remount_ro_rc=32`, `remount_bind_ro_rc=0`, then the mount shows `ro` and `touch` gets "Read-only file system".
- `ns_last_pid_write_rc=0`, `child_pid=3011940`: the PID placement works; `/proc/PID/task/PID/children` lists children.
- the venv stand-in imports its torch under `-B -I`: `2.11.0+cu128 AVX2 /mnt/v /usr/bin/python3.10`, rc 0.
- from a nested uid-1000 user namespace: `stat_uid=1000`, `owned=yes`, but `/proc/3011940/environ: Permission denied`.

Causes:
1. On this kernel a tmpfs mounted inside a user namespace cannot be remounted with `remount,ro` (the superblock remount); only the
   per-mount flag (`remount,bind,ro`) can be set. The driver already uses `remount,bind,ro` for `/` and `/mnt/harness`.
2. A process in a nested user namespace cannot read the environ of a process that belongs to the outer user namespace, although the
   owner matches. On 241 there is no user namespace between the query and M_X (the collector of 02:55, ssh_log #1897, read
   `/proc/3011940/environ`: `mx_shape.stdout.txt` line `ENV_READ|3011940|read`). So this is the harness's own artefact.

Fix, in new files only (`world_cl574_r2.py`, `wsl_run_cl574_r2.sh`; rehearsal_01 and its files stay):
- line 120: `remount,ro` becomes `remount,bind,ro`;
- the query runs as the stand-ins' own namespace root (`/bin/bash --noprofile --norc -s`, no nested `unshare --user`). Then `id -un` is
  `root` there instead of `thsxw`; the query uses `id -un` only for its own `pgrep -u`, which then counts this namespace's processes, as
  on 241 it counts the account's. `stat -c %u` shows 0 instead of 1000 (a record, not judged).
- the docstring says so; the driver names the r2 files, the r2 frozen list and the record `rehearsal_02` only.

Unchanged: the query bytes (`ce081ac3...`), the judge, the 18 cases and every expected failing item, the Windows-side case judge.
Nothing compared is dropped. One run only (`rehearsal_02`); if it shows any mismatch, I stop and report.
