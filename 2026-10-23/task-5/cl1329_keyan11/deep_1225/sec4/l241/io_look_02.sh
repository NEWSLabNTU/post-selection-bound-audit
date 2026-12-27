# Read-only look at the disks behind /home and /mnt/evo on 241 (research 11, 2026-12-25): device, I/O scheduler,
# busy fraction and read/write sectors over 5 s from /proc/diskstats, and the I/O class of research 11's two runs.
set -u
date '+DATE %F %T %z'
df -P /home /mnt/evo | awk 'NR>1{print "DF", $1, $6}'
for d in /sys/block/*; do
  n=$(basename "$d")
  case "$n" in loop*|ram*) continue;; esac
  echo "SCHED $n $(cat "$d/queue/scheduler" 2>/dev/null) rotational=$(cat "$d/queue/rotational" 2>/dev/null)"
done
A="$(awk '{print $3, $6, $10, $13}' /proc/diskstats)"
sleep 5
B="$(awk '{print $3, $6, $10, $13}' /proc/diskstats)"
paste -d' ' <(echo "$A") <(echo "$B") | awk '$1 !~ /^(loop|ram)/ {u=($8-$4)/5000; r=($6-$2)*512/5/1048576; w=($7-$3)*512/5/1048576; if (u>0.01 || r>0.5 || w>0.5) printf "BUSY %s util=%.2f read_MiBps=%.1f write_MiBps=%.1f\n", $1, u, r, w}'
for P in 2993384 2296165; do echo "IONICE $P $(ionice -p $P 2>&1)"; done
date '+DATE %F %T %z'
