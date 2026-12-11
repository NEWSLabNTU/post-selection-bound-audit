# CL436, before the probe rehearsal: one-shot, read-only (note 02 r2 clause A1). Writes no file here, sends no signal.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
R=/home/thsxw/cl436_womd_reader
date -Ins
echo "== space"
df -B1 --output=target,size,used,avail /home /mnt/evo
grep -E "^(MemTotal|MemAvailable):" /proc/meminfo
cat /proc/loadavg
echo "== targets of the rehearsal"
for p in $R/tests_s12_rss $R/t33rss_large600; do if test -e $p; then echo "present $p"; else echo "absent $p"; fi; done
echo "== reference run"
for f in config.json run/seed/20261006/ARM_GAINS.csv run/seed/20261006/SEED_AGGREGATES.json run/seed/20261006/PROJECTION_SIGN.json; do
  stat -c '%s %y %n' $R/t33/runs/large600/$f
done
du -s -B1 $R/t33/runs/large600
echo "== margins named in the stored configuration"
grep -n -E '"(task_root|tmp_root|min_free[^"]*|ram_bytes|disk_bytes|capacity[^"]*)"' $R/t33/runs/large600/config.json
echo "== end"
