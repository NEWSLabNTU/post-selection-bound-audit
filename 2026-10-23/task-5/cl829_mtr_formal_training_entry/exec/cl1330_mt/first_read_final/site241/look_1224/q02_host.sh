echo "== host"
uptime -s; uptime; free -g | sed -n '1,3p'; echo "swaps:"; cat /proc/swaps
echo "-- does the host update and start again by itself: the lines in force of its two files"
for f in /etc/apt/apt.conf.d/20auto-upgrades /etc/apt/apt.conf.d/50unattended-upgrades; do echo "[$f]"; grep -vE '^[[:space:]]*(//|#|$)' $f 2>&1; done
echo "[last runs]"; ls -l --time-style=long-iso /var/lib/apt/periodic 2>&1 | tail -n +2
echo "[waiting for a new start]"; ls -l --time-style=long-iso /run 2>/dev/null | grep -i required || echo "nothing waits"
echo "-- who ends processes when memory is short, or at the end of a login"
ps -eo user:20,comm | grep -iE 'oomd|earlyoom|nohang' || echo "no such program runs"
for f in /etc/systemd/oomd.conf /etc/systemd/logind.conf /usr/lib/systemd/system/user@.service.d/10-oomd-user-service-defaults.conf /usr/lib/systemd/system/user-.slice.d/10-defaults.conf; do echo "[$f]"; grep -vE '^[[:space:]]*(#|;|$)' $f 2>&1; done
echo "[linger] $(loginctl show-user $(id -u) -p Linger -p State 2>&1 | tr '\n' ' ')"
g=/sys/fs/cgroup/user.slice/user-$(id -u).slice
for k in memory.max memory.high memory.swap.max pids.max pids.current; do echo "$k: $(cat $g/$k 2>&1)"; done
echo "-- quota"
for p in /home/thsxw /mnt/evo/thsxw; do echo "$p: $(findmnt -no SOURCE,TARGET,FSTYPE,OPTIONS -T $p)"; df -h $p | tail -1; df -i $p | tail -1; done
which quota > /dev/null 2>&1 && quota -s 2>&1 | head -8 || echo "no quota program"
