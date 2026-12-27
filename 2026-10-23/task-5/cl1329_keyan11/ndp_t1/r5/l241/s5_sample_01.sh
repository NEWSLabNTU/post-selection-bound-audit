# Read-only sample (research 11, 2026-12-24), no T1 chain of mine running: for N periods of 20 s, the S5 lanes' mean CPU
# share, the busy and iowait fractions of S5's cores 0, 1 and 3, and who else is runnable: processes of other users at
# nice below 19 (count, and how many sit on cores 0, 1, 3 at the end of the period), and runnable processes of thsxw
# that are not S5 lanes.  For the r06 stop report: whether S5 lanes fall the way they fell at 01:53-01:55 without any
# T1 chain.  Starts, stops and writes nothing.  usage: N fixed below.
set -u
N=27
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
HZ=$(getconf CLK_TCK)
lane() { for p in $(pgrep -f "$S5/code/entry5.py"); do awk '{print $1, $14+$15}' /proc/$p/stat 2>/dev/null; done | sort; }
core() { grep -E '^cpu(0|1|3) ' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9, $6}'; }
date '+SAMPLE %F %T %z'
i=0
while [ "$i" -lt "$N" ]; do
  LA="$(lane)"; CA="$(core)"; sleep 20; LB="$(lane)"; CB="$(core)"
  LM=$(join <(echo "$LA") <(echo "$LB") | awk -v hz="$HZ" '{t+=($3-$2)/hz/20; n++} END {printf "%.3f", (n ? t/n : 0)}')
  CS=$(paste -d' ' <(echo "$CA") <(echo "$CB") | awk '{d=$7-$3; printf "%s:%.2f/%.2f ", substr($1,4), (d>0 ? 1-($6-$2)/d : 0), (d>0 ? ($8-$4)/d : 0)}')
  OT=$(ps -eo user=,ni=,stat=,psr= | awk '$1!="thsxw" && $2<19 && $3 ~ /^R/ {n++; if ($4==0||$4==1||$4==3) c++} END {printf "%d/%d", n+0, c+0}')
  MY=$(ps -eo user=,ni=,stat=,psr=,args= | awk -v s="$S5/code/entry5.py" '$1=="thsxw" && $3 ~ /^R/ && index($0,s)==0 && $0 !~ / ps -eo / {n++; if ($4==0||$4==1||$4==3) c++} END {printf "%d/%d", n+0, c+0}')
  echo "S $(date '+%H:%M:%S') lanes=$LM cores(busy/iowait)=$CS others_runnable(all/on013)=$OT thsxw_nonS5_runnable(all/on013)=$MY load=$(cut -d' ' -f1 /proc/loadavg)"
  i=$((i+1))
done
date '+DATE %F %T %z'
