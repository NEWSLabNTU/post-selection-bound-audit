nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 item 2 on 118: my own check processes (scheduler of tmux cl1187_checks and its children) get the second half of the physical cores, so the main rewrite keeps the first half and its caches. Changes nothing else; later starts inherit it.
set -eu; date -Is; lscpu -e=CPU,CORE,SOCKET,CACHE | sed -n '1,3p;13,15p;25,27p;37,39p'
S=$(pgrep -u thsxw -f 'run_checks.py /home/thsxw/dense_checks118_20261214/config.json' | tr '\n' ' '); echo "scheduler [$S]"
for p in $S $(pgrep -u thsxw -f '/home/thsxw/dense_checks118_20261214/code/'); do c=$(tr '\0' ' ' < /proc/$p/cmdline); case "$c" in *dense_checks118_20261214/code/*) taskset -apc 12-23,36-47 $p | tail -1 ;; esac; done
for p in $(pgrep -u thsxw -f 'dense_main118_20261214/code/n0_ledger_r4.py'); do taskset -pc $p; done; sleep 2; ps -u thsxw -o pid,psr,pcpu,args --sort=-pcpu | head -18 | cut -c1-110
