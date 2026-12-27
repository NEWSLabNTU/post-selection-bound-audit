# my own input-gate processes only (parent 4092098 and its children): bound to 4 cores; then the fit's waiting time again
nvidia-smi -i 1 --query-gpu=memory.used,utilization.gpu --format=csv,noheader
date '+%F %T %z'
s() { cat /proc/3628197/task/*/schedstat | awk '{r+=$1;w+=$2} END {printf "%.0f %.0f\n", r/1e6, w/1e6}'; }
m() { read r0 w0 < <(s); sleep 30; read r1 w1 < <(s); echo "$1 FIT_30S run_ms $((r1-r0)) wait_ms $((w1-w0))"; }
m before
grep -q noise_wf.py /proc/4092098/cmdline || { echo "GATES NOT RUNNING"; tail -n 20 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/input_gates_console.txt; exit 0; }
for p in 4092098 $(ps --ppid 4092098 -o pid=); do grep -q code_p7f/noise_wf.py /proc/$p/cmdline && [ "$(stat -c %U /proc/$p)" = thsxw ] && taskset -cp 20-23 $p; done
sleep 5
m after
tail -n 1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/input_gates_console.txt
uptime
