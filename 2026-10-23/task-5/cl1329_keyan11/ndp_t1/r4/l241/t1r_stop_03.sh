# Stop NDPNet T1 241 rehearsal r01 and keep r02 from starting (research 11, 2026-12-23; supplement 1
# SUPP01_NDP_T1_RUNTIME_20261223.md b26f3df4 section 2 item 2, owner's agreement 20:50 in
# OWNER_FIRST_READ_ANSWERS_20261223.txt bff8a0cd item 4).  Replaces t1r_stop_02.sh (its process match also caught its own awk and stopped before any signal, rc 3) and t1r_stop_01.sh
# refused before any run.  Sent with ssh_log.py --allow-term-own: the only signal form is TERM to "$p".
# Stops only the three processes research 11 started at 11:07:40 through run_t1r_01.sh: the chain shell (first, so
# r02 never starts), then the r01 worker t1_run.py; the r01 outer t1_outer.py then writes admin/exit.json by itself.
# Deletes nothing, writes nothing, touches no S5 file or process.  Prints a last progress readout first (no values),
# then the stop, then the state after, then the per-CPU busy share over 5 s for choosing cores later.
set -u
R1=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r01
R2=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r02
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
echo "STEP before $(date '+%F %T %z')"
ps -eo pid,ppid,user,psr,pcpu,etime,rss,args | grep -F "cl1330_ndp_t1_" | grep -v grep | cut -c1-260
CH=$(ps -eo pid,user,args | awk -v a="bash $R1/launch/chain.sh" '$2=="thsxw" && $3=="bash" && index($0,a)>0 {print $1}')
OU=$(ps -eo pid,user,args | awk -v a="$R1/t1/t1_outer.py" '$2=="thsxw" && $3 ~ /python$/ && index($0,a)>0 {print $1}')
WK=$(ps -eo pid,user,args | awk -v a="$R1/t1/t1_run.py" '$2=="thsxw" && $3 ~ /python$/ && index($0,a)>0 {print $1}')
echo "PIDS chain=[$CH] outer=[$OU] worker=[$WK]"
N1=$(echo $CH | wc -w); N2=$(echo $OU | wc -w); N3=$(echo $WK | wc -w)
if [ "$N1" -ne 1 ] || [ "$N2" -ne 1 ] || [ "$N3" -ne 1 ]; then echo "STOP not exactly one of each"; exit 3; fi
PO=$(ps -o ppid= -p "$OU" | tr -d ' '); PW=$(ps -o ppid= -p "$WK" | tr -d ' ')
echo "PARENTS outer_parent=$PO worker_parent=$PW"
if [ "$PO" != "$CH" ] || [ "$PW" != "$OU" ]; then echo "STOP process tree not chain->outer->worker"; exit 3; fi
grep -E '^(VmHWM|VmRSS|Threads):' "/proc/$WK/status" | tr '\n' ' '; echo
ps -o etime=,time= -p "$WK"
echo "CHILD_LINES $(wc -l < "$R1/admin/child.txt") MTIME $(stat -c %y "$R1/admin/child.txt")"
echo "JOURNAL_R1 $(ls -A "$R1/journal" | tr '\n' ' ')"
echo "JOURNAL_R2 $(ls -A "$R2/journal" | wc -l) EXIT_R2 $( [ -e "$R2/admin/exit.json" ] && echo EXISTS || echo ABSENT )"
echo "STEP stop chain $(date '+%F %T %z')"
p=$CH
kill -TERM "$p"
sleep 3
if [ -d "/proc/$CH" ]; then echo "STOP chain still alive"; exit 6; fi
echo "CHAIN_GONE"
echo "STEP stop worker $(date '+%F %T %z')"
p=$WK
kill -TERM "$p"
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
  sleep 5
  if [ ! -d "/proc/$WK" ] && [ ! -d "/proc/$OU" ]; then break; fi
done
if [ -d "/proc/$WK" ]; then echo "WORKER_ALIVE after TERM"; fi
if [ -d "/proc/$OU" ]; then echo "OUTER_ALIVE"; fi
echo "STEP after $(date '+%F %T %z')"
ps -eo pid,ppid,user,args | grep -F "cl1330_ndp_t1_" | grep -v grep | cut -c1-200
echo "PROCS_LEFT $(ps -eo args | grep -F "cl1330_ndp_t1_" | grep -v grep | wc -l)"
echo "EXIT_R1 $(cat "$R1/admin/exit.json" 2>&1)"
echo "EXIT_R2 $( [ -e "$R2/admin/exit.json" ] && echo EXISTS || echo ABSENT ) JOURNAL_R2 $(ls -A "$R2/journal" | wc -l)"
echo "REAL_ROOT $( [ -e "$RF" ] && echo EXISTS || echo ABSENT )"
echo "R1_BYTES $(du -sb "$R1" | awk '{print $1}') R2_BYTES $(du -sb "$R2" | awk '{print $1}')"
echo "STEP cpus $(nproc)"
A=$(grep -E '^cpu[0-9]+ ' /proc/stat); sleep 5; B=$(grep -E '^cpu[0-9]+ ' /proc/stat)
paste <(echo "$A") <(echo "$B") | awk '{n=NF/2; t1=0;t2=0; for(i=2;i<=n;i++)t1+=$i; for(i=n+2;i<=NF;i++)t2+=$i; i1=$5+$6; i2=$(n+5)+$(n+6); d=t2-t1; printf "%s %.0f%%  ", $1, (d>0?100*(d-(i2-i1))/d:0)} END{print ""}'
ps -eo psr,pcpu,user,comm --sort=-pcpu | awk 'NR==1 || $2>20' | head -30
free -g | head -2
date '+DATE %F %T %z'
