# Read-only pre-check 2 on 241 for NDPNet S5 p00/p01 (research 11, 2026-12-22, after release 3b9c7a55).
# Writes nothing, starts nothing. GPU first (rule F); disk, memory; both new roots must be absent; the a02 process tree
# with each process's allowed CPUs and current CPU; per-core idle share over 5 s from /proc/stat; interpreter digest.
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
echo "NPROC $(nproc)"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
df -h /home /mnt/evo | tail -n +2
for R in /home/thsxw/cl1330_ndp_s5_E9-S5-125705-p00 /home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01; do
  if [ -e "$R" ]; then echo "ROOT PRESENT $R"; else echo "ROOT ABSENT $R"; fi
done
for p in 457032 $(ps -o pid= --ppid 457032); do
  if [ -r /proc/$p/status ]; then
    echo "A02 $p $(ps -o ppid=,psr=,pcpu=,etime=,comm= -p $p) allowed=$(grep Cpus_allowed_list /proc/$p/status | awk '{print $2}')"
  fi
done
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "IDLE %s %.3f\n", $1, i/d}'
ps -eo pid,user,psr,pcpu,etime,comm --sort=-pcpu | head -12
sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date '+DATE %F %T %z'
