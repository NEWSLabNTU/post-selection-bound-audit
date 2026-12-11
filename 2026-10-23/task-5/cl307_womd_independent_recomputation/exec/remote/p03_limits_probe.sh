nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
echo "XDG=$XDG_RUNTIME_DIR DBUS=$DBUS_SESSION_BUS_ADDRESS"; ls -l /run/user/$(id -u)/bus 2>&1
export XDG_RUNTIME_DIR=${XDG_RUNTIME_DIR:-/run/user/$(id -u)}
# harmless transient unit: 300 MB cap, no swap, no core, nice 19, idle IO, 120 s wall; prints its own limits then exits
systemd-run --user --wait --pipe --quiet --collect -p MemoryMax=300000000 -p MemorySwapMax=0 -p LimitCORE=0 -p Nice=19 \
  -p IOSchedulingClass=idle -p TasksMax=64 -p RuntimeMaxSec=120 -p CPUAffinity=20-23 \
  bash -c 'G=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup); echo "cg=$G"; cat $G/memory.max $G/memory.swap.max $G/pids.max; ls $G | grep -E "memory.peak|memory.events$"; ulimit -c; nice; ionice; taskset -pc $$; cat /proc/sys/kernel/core_pattern' 2>&1
echo "rc=$?"
# bwrap inside the unit: empty root with one file mount; check view of /proc/1 and inherited fds
systemd-run --user --wait --pipe --quiet --collect -p MemoryMax=300000000 -p MemorySwapMax=0 -p RuntimeMaxSec=60 \
  bwrap --unshare-all --new-session --die-with-parent --cap-drop ALL --clearenv --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib64 /lib64 --symlink usr/bin /bin \
  --proc /proc --dev /dev --tmpfs /data --ro-bind /etc/hostname /data/x/only_file \
  /bin/bash -c 'echo pid=$$; ls -la /data /data/x; ls /proc | grep -E "^[0-9]+$" | tr "\n" " "; echo; ls -l /proc/self/fd; cat /home/thsxw/.bashrc 2>&1 | head -1; ls /mnt 2>&1' 2>&1
echo "rc=$?"
date -Ins
