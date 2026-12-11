nvidia-smi
# CL308 resume, section 1: read-only.  Training epochs, three facts, own tasks.  Changes nothing.
date -Ins
R=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
echo "=== training process"; ps -o pid,user,etimes,stat,args -p 588710 --no-headers | cut -c1-200 || echo "PID 588710 not present"
echo "=== job dir"; ls -la --time-style=full-iso "$R" "$R/job" 2>&1 | head -60
echo "=== log files"; find "$R" -maxdepth 4 \( -name '*.log' -o -name '*.txt' -o -name '*.jsonl' -o -name '*.out' -o -name '*.err' \) -printf '%TY-%Tm-%Td %TT %s %p\n' 2>/dev/null | sort | tail -30
echo "=== checkpoint dir (listing only)"; ls -la --time-style=full-iso "$R/runtime/womd-s20261008-v2/checkpoints"
echo "=== /home device and scheduler"; df -P /home; findmnt -no SOURCE,FSTYPE /home
D=$(basename "$(findmnt -no SOURCE /home)"); B=$(echo "$D" | sed -E 's/p?[0-9]+$//'); echo "dev=$D base=$B"
for x in /sys/block/$B/queue/scheduler /sys/block/sd*/queue/scheduler /sys/block/nvme*/queue/scheduler; do [ -e "$x" ] && echo "$x: $(cat $x)"; done
lsblk -o NAME,TYPE,SIZE,ROTA,MOUNTPOINT 2>/dev/null | head -30
echo "=== /proc/588710/io read 1 at $(date -Ins)"; cat /proc/588710/io
sleep 60
echo "=== /proc/588710/io read 2 at $(date -Ins)"; cat /proc/588710/io
echo "=== own tasks"; ls -la --time-style=full-iso /home/thsxw/cl131/ | tail -40
ps -o pid,ni,etimes,pcpu,args -u thsxw --no-headers | grep -E "cl30[0-9]|cl286|cl131|bwrap|systemd-run" | grep -v grep | cut -c1-200
for d in /home/thsxw/cl131/cl307*; do [ -e "$d" ] && { echo "--- $d"; find "$d" -maxdepth 3 -newermt '2026-11-19 00:00' -printf '%TY-%Tm-%Td %TT %s %p\n' | sort | tail -20; }; done
T=/home/thsxw/cl131/cl308_womd_noise_w1
echo "=== cl308 state"; ls "$T/work/status"; cat "$T/work/status/YIELD"; du -sb "$T/work/ktest"
df -B1 /home | tail -1
date -Ins
echo === end
