nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# 118: how much do my own check processes slow my main rewrite? In tmux cl1187_probe: my n0_checks processes are paused for 180 s and let go for 180 s, three times; at the end (also if the script is stopped) they are always let go. Touches only processes whose command line is under /home/thsxw/dense_checks118_20261214/code/.
set -eu; J=/home/thsxw/dense_checks118_20261214; test -e $J/probe.log && { echo REFUSED; exit 1; }
cat > $J/probe.sh <<'IN'
J=/home/thsxw/dense_checks118_20261214
mine() { for p in $(pgrep -u thsxw -f "$J/code/n0_checks_r6.py"); do tr '\0' ' ' < /proc/$p/cmdline | grep -q "^[^ ]*python -B $J/code/n0_checks_r6.py " && echo $p; done; }
go() { for p in $(mine); do kill -CONT $p; done; echo "$(date +%s) CONT $(mine | wc -l) others $(ps -eo user,pcpu --no-headers | awk '$1 != "thsxw" {s+=$2} END {print s}')" >> $J/probe.log; }
trap go EXIT
for i in 1 2 3; do for p in $(mine); do kill -STOP $p; done; echo "$(date +%s) STOP $(mine | wc -l)" >> $J/probe.log; sleep 180; go; sleep 180; done
IN
tmux new-session -d -s cl1187_probe "bash $J/probe.sh"; sleep 4; cat $J/probe.log; ps -u thsxw -o stat,args | grep 'n0_checks_r6' | grep -v grep | cut -c1-3 | sort | uniq -c
