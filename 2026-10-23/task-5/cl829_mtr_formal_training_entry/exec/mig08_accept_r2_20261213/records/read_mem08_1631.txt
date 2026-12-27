index, memory.used [MiB], utilization.gpu [%]
0, 22222 MiB, [N/A]
1, 33077 MiB, 0 %
2026-12-13T16:31:57+08:00
== numa
Node 0 MemTotal:       522336024 kB;Node 0 MemFree:        59602168 kB;Node 0 Active(file):   183643244 kB;Node 0 Inactive(file): 202381960 kB;Node 0 FilePages:      392295164 kB;
== vm
zone_reclaim_mode 0
min_free_kbytes 91402
watermark_scale_factor 10
swappiness 60
vfs_cache_pressure 100
dirty_ratio 20
== cgroup of the training
0::/user.slice/user-1000090.slice/session-22925.scope
/sys/fs/cgroup/user.slice/user-1000090.slice/session-22925.scope max max high max current 187062980608
/sys/fs/cgroup/user.slice/user-1000090.slice max max high max current 381895475200
/sys/fs/cgroup/user.slice max max high max current 445242499072
Cpus_allowed_list:	0-79
Mems_allowed_list:	0
== vmstat
workingset_refault_file 2394591197 workingset_activate_file 439689781 pgsteal_kswapd 1431746966 pgsteal_direct 7901898459 pgscan_kswapd 1508414294 pgscan_direct 8313661111 pginodesteal 3461307251 kswapd_inodesteal 856891846 drop_pagecache 0 
workingset_refault_file 2394691470 workingset_activate_file 439703747 pgsteal_kswapd 1431746966 pgsteal_direct 7901898459 pgscan_kswapd 1508414294 pgscan_direct 8313661111 pginodesteal 3461307251 kswapd_inodesteal 856891846 drop_pagecache 0 
== disk queue
[mq-deadline] none
1
128
HGST HUS726T6TAL
== other large readers
300111876096 2694963 /home/thsxw/cl464/venv310/bin/python -B /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py --mode train
2026-12-13T16:32:34+08:00

[ssh_log] #2770 host=10.2.15.142 rc=0
