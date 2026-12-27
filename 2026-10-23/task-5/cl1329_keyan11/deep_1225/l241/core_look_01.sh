# Read-only (research 11, 2026-12-25): who runs on research 11's cores (8 11 15 16 17 18 21 22) of 241 after the deepen
# launch stopped at the idle check (ssh #11951).  Prints owner, cpu share, processor, nice and a short command; writes nothing.
set -u
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
nproc
ps -eo pid,user:12,psr,ni,pcpu,etime,args --sort=-pcpu | awk 'NR==1 || $5>5.0' | cut -c1-170 | head -40
echo "== threads running now on my cores"
ps -eLo pid,user:12,psr,stat,args | awk '($3==8||$3==11||$3==15||$3==16||$3==17||$3==18||$3==21||$3==22) && $4 ~ /^R/' | cut -c1-150 | head -40
echo "== my own processes"
ps -u thsxw -o pid,psr,ni,pcpu,etime,args | grep -F cl1329 | grep -v grep | cut -c1-150
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 10
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "IDLE10 %s %.3f\n", substr($1,4), i/d}' | tr '\n' ' '
echo
date '+DATE %F %T %z'
