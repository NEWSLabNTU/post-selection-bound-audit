nvidia-smi --query-gpu=index,memory.free,utilization.gpu,utilization.memory --format=csv,noheader
# CL308 RESUME7: read-only bottleneck readings for the running positive partition, then raise its I/O class from idle
# to best-effort 4 (unprivileged; RESUME7 ruling 2).  nice cannot be lowered unprivileged and is left.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status; L=$T/ctl/IONICE_w1r5.log
date -Ins; nproc; cat /proc/loadavg
WP=""; for p in $(pgrep -u thsxw -f "python -I -B $T/code/cl308_gpu.py pos"); do case "$(cat /proc/$p/comm)" in python*) WP=$p;; esac; done
echo "worker $WP $(ps -o ni=,stat=,etimes=,time=,pcpu= -p $WP)"; ionice -p $WP
I=$T/work/data/20261006/N1/a0/INDEX.jsonl
u0=$(awk '{print $14+$15}' /proc/$WP/stat); r0=$(awk '/read_bytes/{print $2}' /proc/$WP/io); w0=$(awk '/^wchar/{print $2}' /proc/$WP/io); n0=$(wc -l < $I); d0=$(grep -E ' (sdb|nvme0n1|nvme1n1) ' /proc/diskstats)
nvidia-smi pmon -c 1 -i 0 2>/dev/null | head -12
vmstat 2 6
sleep 18
u1=$(awk '{print $14+$15}' /proc/$WP/stat); r1=$(awk '/read_bytes/{print $2}' /proc/$WP/io); w1=$(awk '/^wchar/{print $2}' /proc/$WP/io); n1=$(wc -l < $I); d1=$(grep -E ' (sdb|nvme0n1|nvme1n1) ' /proc/diskstats)
echo "over 30 s: worker cpu ticks $((u1-u0)) (100/s = one core), read_bytes $((r1-r0)), wchar $((w1-w0)), windows $n0 -> $n1"
echo "$d0"; echo "$d1"
nvidia-smi --query-gpu=index,utilization.gpu,utilization.memory,memory.used --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do echo "app $p $(ps -o user=,ni=,pcpu= -p $p) $(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-110)"; done
ps -o pid,user,etimes,args -p 3634792 --no-headers | cut -c1-150 || echo "smoke 3634792 gone"
top -b -n 1 -o %CPU | head -22 | cut -c1-120
echo "--- I/O class change of the running worker"
B=$(ionice -p $WP); ionice -c2 -n4 -p $WP; RC=$?; A=$(ionice -p $WP)
echo "$(date -Ins) pid $WP (pos_20261006_N1_0) before [$B] rc $RC after [$A] (RESUME7 ruling 2)" | tee -a $L
cat $S/STOP_cl417card 2>/dev/null; ls $S | grep -E "STOP|YIELD"
date -Ins
echo === end
