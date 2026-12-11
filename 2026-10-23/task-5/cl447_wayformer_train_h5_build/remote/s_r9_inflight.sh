# CL447 read-only: in-flight batches, driver log tail, sizes, load, scope processes
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; uptime; grep -E "MemAvailable|SwapFree" /proc/meminfo; cat /proc/pressure/io
L=$(ls -t $S/runtime/driver-run-*.stdout.log | head -1)
grep -v heartbeat $L | tail -14 | cut -c1-330
echo "--- last heartbeats"; grep heartbeat $L | tail -4 | cut -c1-330
ls -la --time-style=+%T $S/h5/ | tail -8
for d in $S/h5/train-s02-batch-0003* $S/h5/train-s02-batch-0004*; do echo "$d"; ls -la --time-style=+%T $d | tail -n +4; done
ps -eo pid,user,etime,pcpu,rss,stat,args --sort=-pcpu | grep -E "run_full_wayformer|expected_set|verify_full_h5_wf|wf_xcheck" | grep -v grep | cut -c1-220
