# CL286 s27: read-only host load snapshot and CL286 job CPU stats.
date -Ins; nproc; uptime; free -g | head -2
echo "=== top cpu"; ps -eo user,pid,ni,pcpu,pmem,etime,comm --sort=-pcpu | head -25
echo "=== cpu by user"; ps -eo user,pcpu --no-headers | awk '{a[$1]+=$2} END{for(u in a) printf "%s %.0f\n",u,a[u]}' | sort -k2 -nr | head
W=/home/thsxw/cl131/cl286_noise_controls_execution/stageB/logs
for f in $W/k.time $W/r_20261006.time $W/pos_20261006_N1_0.time $W/pos_20261006_N1b_0.time $W/pos_20261007_N1_0.time; do echo "== $f"; grep -E 'Elapsed|Percent of CPU|Maximum resident|File system (inputs|outputs)' $f; done
echo "=== mnt/evo io (diskstats nvme1n1)"; grep -E ' nvme1n1 ' /proc/diskstats; sleep 5; grep -E ' nvme1n1 ' /proc/diskstats
echo "=== sdb"; grep -E ' sdb ' /proc/diskstats
echo === end
