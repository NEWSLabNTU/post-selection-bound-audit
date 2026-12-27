# Read-only look on 241 (research 11, 2026-12-25): which processes run on research 11's cores, and per-core idle.
set -u
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
nproc
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "IDLE %s %.3f\n", substr($1,4), i/d}' | tr '\n' ' '; echo
echo "== processes over 20% CPU"
ps -eo pid,user,psr,ni,pcpu,etime,rss,args --sort=-pcpu | awk 'NR==1 || $5>20' | head -40 | cut -c1-220
echo "== affinity of the top processes"
for P in $(ps -eo pid,pcpu --sort=-pcpu | awk 'NR>1 && $2>20{print $1}' | head -20); do
  echo "AFF $P $(taskset -pc $P 2>/dev/null | awk -F': ' '{print $2}') $(ps -o user=,comm= -p $P)"
done
echo "== my own processes"
ps -u thsxw -o pid,psr,ni,pcpu,etime,rss,args | grep -F cl1329 | grep -v grep | cut -c1-200
ps -u thsxw -o pid,psr,ni,pcpu,etime,rss,args | grep -F cl1330_ndp_t1 | grep -v grep | cut -c1-200
date '+DATE %F %T %z'
