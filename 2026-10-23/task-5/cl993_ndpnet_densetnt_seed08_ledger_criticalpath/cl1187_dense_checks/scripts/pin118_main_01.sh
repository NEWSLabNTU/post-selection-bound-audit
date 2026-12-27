nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# 118: the main rewrite's own job shells and their four entry processes (mine) get the first half of the physical cores, the checks have the second half since 14:19:55. Affinity only: no signal, no restart, nothing written. Then prints where they run and the clock there.
set -eu; date -Is
for p in $(pgrep -u thsxw -f '/home/thsxw/dense_main118_20261214/code/'); do c=$(tr '\0' ' ' < /proc/$p/cmdline); case "$c" in *dense_main118_20261214/code/main_job.sh*|*dense_main118_20261214/code/n0_ledger_r4.py*) taskset -apc 0-11,24-35 $p | tail -1 ;; esac; done
sleep 60; for p in $(pgrep -u thsxw -f 'python -B /home/thsxw/dense_main118_20261214/code/n0_ledger_r4.py'); do q=$(ps -o psr= -p $p | tr -d ' '); echo "main pid $p cpu $q kHz $(cat /sys/devices/system/cpu/cpu$q/cpufreq/scaling_cur_freq)"; done
for p in $(pgrep -u thsxw -f 'dense_checks118_20261214/code/n0_checks'); do q=$(ps -o psr= -p $p | tr -d ' '); echo "check pid $p cpu $q kHz $(cat /sys/devices/system/cpu/cpu$q/cpufreq/scaling_cur_freq)"; done
for i in 0 1; do nvidia-smi -i $i --query-gpu=clocks.sm,clocks_throttle_reasons.active,temperature.gpu,power.draw,pstate --format=csv,noheader; done; cat /proc/loadavg
