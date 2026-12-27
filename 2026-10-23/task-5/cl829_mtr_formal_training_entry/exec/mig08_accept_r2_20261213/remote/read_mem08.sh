nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
echo "== numa"; for n in /sys/devices/system/node/node[0-9]*; do grep -E "MemTotal|MemFree|FilePages|Active\(file\)|Inactive\(file\)" $n/meminfo | tr '\n' ';'; echo; done
echo "== vm"; for k in zone_reclaim_mode min_free_kbytes watermark_scale_factor swappiness vfs_cache_pressure dirty_ratio; do echo "$k $(cat /proc/sys/vm/$k)"; done
echo "== cgroup of the training"; P=2694963; cat /proc/$P/cgroup; G=/sys/fs/cgroup$(cut -d: -f3 /proc/$P/cgroup); while [ "$G" != /sys/fs/cgroup ] && [ -n "$G" ]; do echo "$G max $(cat $G/memory.max 2>/dev/null) high $(cat $G/memory.high 2>/dev/null) current $(cat $G/memory.current 2>/dev/null)"; G=$(dirname $G); done
grep -E "Cpus_allowed_list|Mems_allowed_list" /proc/$P/status
echo "== vmstat"; A=$(grep -E "^(pgscan_kswapd|pgsteal_kswapd|pgscan_direct|pgsteal_direct|workingset_refault_file|workingset_activate_file|drop_pagecache|pginodesteal|kswapd_inodesteal) " /proc/vmstat | tr '\n' ' '); sleep 30; echo "$A"; grep -E "^(pgscan_kswapd|pgsteal_kswapd|pgscan_direct|pgsteal_direct|workingset_refault_file|workingset_activate_file|drop_pagecache|pginodesteal|kswapd_inodesteal) " /proc/vmstat | tr '\n' ' '; echo
echo "== disk queue"; cat /sys/block/sdc/queue/scheduler /sys/block/sdc/queue/rotational /sys/block/sdc/queue/read_ahead_kb; cat /sys/block/sdc/device/model
echo "== other large readers"; for p in $(ls /proc | grep -E '^[0-9]+$'); do r=$(awk '/^read_bytes/{print $2}' /proc/$p/io 2>/dev/null); [ -n "$r" ] && [ "$r" -gt 50000000000 ] && echo "$r $p $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-120)"; done
date -Is
