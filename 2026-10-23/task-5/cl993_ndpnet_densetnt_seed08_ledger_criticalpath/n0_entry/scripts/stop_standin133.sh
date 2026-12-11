# Stop an N0 stand-in job of mine on 133: only processes of user thsxw whose command line contains the job's own
# directory under n0_20261207 are signalled (TERM). Usage: stop_standin133.sh <job name>
set -u
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
J="$W/n0_20261207/$1"
case "$1" in standin_*) ;; *) echo "REFUSED job name $1"; exit 2;; esac
pids=$(ps -u thsxw -o pid=,args= | grep -F "$J" | grep -v grep | awk '{print $1}')
echo "MATCHED $pids"
for p in $pids; do echo "PID $p $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-300)"; done
[ -n "$pids" ] && kill -TERM $pids
sleep 3
ps -u thsxw -o pid=,args= | grep -F "$J" | grep -v grep || echo "NONE_LEFT"
free -g
