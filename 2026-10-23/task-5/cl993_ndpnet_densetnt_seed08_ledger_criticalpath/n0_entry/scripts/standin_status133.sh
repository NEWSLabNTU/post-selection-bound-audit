# Read-only status of an N0 stand-in job on 133. Usage: standin_status133.sh <job name>
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
J="$W/n0_20261207/$1"
echo "DATE $(date -Is)"
uptime
cat "$J/steps.txt" 2>/dev/null
ls -la "$J"
tail -c 6000 "$J/run.log"
test -e "$J/DONE" && echo "DONE $(cat "$J/DONE")" || echo "NOT_DONE"
ps -eo pid,ni,pcpu,rss,etimes,args | grep -F "$J" | grep -v grep
