# read-only: how long the nuPlan fit's threads waited for a core in 30 s (schedstat: run ns, wait ns), and my gates' progress
nvidia-smi -i 1 --query-gpu=memory.used,utilization.gpu --format=csv,noheader
s() { cat /proc/3628197/task/*/schedstat | awk '{r+=$1;w+=$2} END {printf "%.0f %.0f\n", r/1e6, w/1e6}'; }
read r0 w0 < <(s); sleep 30; read r1 w1 < <(s)
echo "FIT_30S run_ms $((r1-r0)) wait_ms $((w1-w0))"
awk '{printf "FIT_LIFETIME main thread run_s %.0f wait_s %.0f\n", $1/1e9, $2/1e9}' /proc/3628197/schedstat
uptime; tail -n 1 /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/input_gates_console.txt
