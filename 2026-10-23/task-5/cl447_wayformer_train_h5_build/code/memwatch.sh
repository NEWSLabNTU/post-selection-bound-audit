#!/bin/bash
# CL447 memory sampler v2 (supplement 09 item 2): every 30 s, our account's processes (pid, rss KiB, etime, cmd) and swap.
# Read-only on the system; appends to <runtime>/memwatch/memwatch-<date>.log; stops after 48 h.
D=/mnt/disk1/thsxw/cl447_wayformer_h5/runtime/memwatch
mkdir -p $D
end=$(( $(date +%s) + 172800 ))
while [ $(date +%s) -lt $end ]; do
  f=$D/memwatch-$(date +%F).log
  {
    echo "=== $(date -Iseconds)"
    grep -E "MemAvailable|SwapTotal|SwapFree" /proc/meminfo | tr -s ' ' | tr '\n' ' '; echo
    cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/memory.pressure 2>/dev/null | tr '\n' ' '; echo
    U=$(id -u); ps -eo uid=,pid=,rss=,etime=,args= --sort=-rss | awk -v u=$U '$1==u' | head -15 | cut -c1-180
    for c in /sys/fs/cgroup/user.slice/user-$U.slice/user@$U.service/app.slice/h5-*.scope; do [ -d "$c" ] && echo "scope ${c##*/} current=$(cat $c/memory.current) $(grep -E '^(anon|file) ' $c/memory.stat | tr '
' ' ')"; done
  } >> $f
  sleep 30
done
