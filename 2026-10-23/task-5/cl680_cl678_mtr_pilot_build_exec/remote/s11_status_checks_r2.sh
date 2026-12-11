nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
R=/mnt/disk1/thsxw/cl680_mtr_pilot
D=$R/a/checks_r2
ME=$(id -u)
echo "CLOCK $(date -Iseconds) LOADAVG $(cat /proc/loadavg)"
P=$(cat "$D/chain.pid")
if [ -d /proc/$P ]; then
  U=$(stat -c %u /proc/$P); A=$(tr '\0' ' ' < /proc/$P/cmdline)
  if [ "$U" = "$ME" ] && echo "$A" | grep -q "$D/chain.sh"; then echo "CHAIN_ALIVE_OWN $P"; else echo "PID_NOT_MINE $P uid=$U"; fi
else
  echo "CHAIN_ENDED $P"
fi
ps -u "$(id -un)" -o pid,ppid,etimes,ni,stat,pcpu,rss,args | grep -E 'chain.sh|p1_keys|p5_count' | grep -v grep | cut -c1-200
echo '== timeline'; cat "$D/timeline.txt"
for f in p5_rc.txt p1_rc.txt; do [ -e "$D/$f" ] && echo "RC $f $(cat $D/$f)"; done
echo '== p5_stdout'; cat "$D/p5_stdout.txt"
echo '== p5_stderr tail'; tail -n 5 "$D/p5_stderr.txt" | cut -c1-300
if [ -e "$D/p1_stdout.txt" ]; then echo '== p1_stdout'; cat "$D/p1_stdout.txt"; echo '== p1_stderr tail'; tail -n 5 "$D/p1_stderr.txt" | cut -c1-300; fi
ls -la "$D" "$R/a/p5" 2>&1
echo "CLOCK_END $(date -Iseconds)"
