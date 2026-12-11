nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== host"; uname -a; nproc; cat /proc/loadavg; id
lscpu | grep -E 'Model name|^CPU\(s\)|Thread|Core|Socket|NUMA node|Flags' | cut -c1-2000
echo "== memory/swap"; free -b; swapon --show --bytes; grep -E 'Swap|MemTotal|MemAvailable|Mlocked|Unevictable' /proc/meminfo; cat /proc/sys/vm/swappiness
echo "== limits"; ulimit -a; cat /proc/sys/kernel/core_pattern; cat /proc/sys/kernel/core_uses_pid; cat /proc/sys/fs/suid_dumpable
echo "== userns/bwrap"; cat /proc/sys/kernel/unprivileged_userns_clone 2>/dev/null; cat /proc/sys/user/max_user_namespaces; cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns 2>/dev/null; command -v bwrap; bwrap --version; ls -l "$(command -v bwrap)"
echo "== cgroup"; stat -fc %T /sys/fs/cgroup; cat /proc/self/cgroup
U=$(id -u); B=/sys/fs/cgroup/user.slice/user-$U.slice
ls -ld $B $B/user@$U.service 2>&1
for f in cgroup.controllers cgroup.subtree_control; do echo "-- $f"; cat $B/user@$U.service/$f 2>&1; done
ls -l $B/user@$U.service 2>&1 | head -20
stat -c '%U %a %n' $B/user@$U.service/cgroup.procs $B/user@$U.service/cgroup.subtree_control 2>&1
SC=$(cut -d: -f3 /proc/self/cgroup); echo "self cgroup $SC"; ls -ld /sys/fs/cgroup$SC; stat -c '%U %a %n' /sys/fs/cgroup$SC/cgroup.procs /sys/fs/cgroup$SC/memory.max 2>&1; cat /sys/fs/cgroup$SC/memory.max /sys/fs/cgroup$SC/memory.swap.max 2>&1
command -v systemd-run; command -v prlimit; command -v ionice; command -v taskset; command -v chrt
echo "== filesystems"
for p in /home /home/thsxw/cl131 /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints /mnt/evo /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl /tmp; do
  echo "-- $p"; findmnt -no SOURCE,TARGET,FSTYPE,OPTIONS -T "$p"; stat -fc 'fsid=%i type=%T bsize=%S blocks=%b bavail=%a' "$p"; df -B1 "$p" | tail -1; done
test -e /home/thsxw/cl131/cl307_womd_recompute && echo "EXISTS cl307_womd_recompute" || echo "absent cl307_womd_recompute"
echo "== training"
TR=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
ps -o pid,user,ni,etime,pcpu,rss,stat,args -p 588710 | cut -c1-250
ls --full-time $TR/runtime/womd-s20261008-v2/checkpoints | tail -12
ls -la $TR $TR/job 2>&1 | head -40
echo "== our tasks"
ps -u thsxw -o pid,ppid,ni,etime,pcpu,rss,args | grep -E 'cl308|cl286|cl298|cl307' | grep -v grep | cut -c1-220
S=/home/thsxw/cl131/cl308_womd_noise_w1/work/status; cat $S/stages.log 2>&1 | tail -20; ls $S
tail -n 2 $S/monitor.jsonl 2>/dev/null | cut -c1-700
cat /home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/stage.rc 2>&1
echo "== top cpu"; ps -eo user,pid,ni,pcpu,rss,comm --sort=-pcpu | head -15
echo "== python env"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ls -l $PY; sha256sum $(readlink -f $PY)
$PY -I -B -c "
import sys, platform, numpy, importlib.util
print(sys.version); print(platform.machine(), sys.maxsize)
print('numpy', numpy.__version__, numpy.__file__)
for m in ('threadpoolctl','scipy'):
    print(m, importlib.util.find_spec(m) is not None)
numpy.show_config()
" 2>&1 | head -80
echo "== v3 deploy + control"
V=/home/thsxw/cl131/cl298_womd_port/v3; sha256sum $V/deploy_v3.tar; ls -la /home/thsxw/cl131/cl298_womd_port/c_run_v3 | head; ls /home/thsxw/cl131/cl298_womd_port/
date -Ins
