I explicitly approve `a4_raw_task_20261107_v1` ATTEMPT1 for one launch under final plan SHA-256 `3fd885f220b99b8a4e08dcf0814721c1e66ffe40a43aee62c9b61df883aa4c6b`, bound to the Claude raw rerun delivery review SHA-256 `4cce64457c4acf4382ff073885fef6661e5453c43e12a435d74970db9baf2333`, the registered upload acceptance SHA-256 `c372196d3e9796ce5776df322f6ef9fbaee2055546693fc8814bb33714a39f85`, and the `scaleout_clock_remeasure_raw1107b` clock measurement SHA-256 `b91c136310cd8797db8c3c7433264dfaf713c86077fa1fbda04449d34aa2f09a`. I approve the task projection expiry of 2026-11-08 02:57:20 UTC+08:00 on the server clock and the launch window ending strictly before 2026-11-07 16:50:25 Taipei. No retry, no cleanup, no automatic reconnect. Keep `read2-final-20261105-hold` in effect.

read /proc/<pid>/cmdline only for signal candidates; never signal unitraj_av2_v1

retain only pid, comm, ppid and starttime for unknown processes

R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the launch and task window.
