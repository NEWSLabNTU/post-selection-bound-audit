date -Is
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 1
ls -1 commits | grep -Ec '^[0-9]{4}\.json$'
grep -nE '^(C_PROGRESS|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log | tail -2 | cut -c1-150
if test -f EXIT.txt; then cat EXIT.txt; fi
ps -p 3892119,2004004 -o pid,comm,etime,stat
free -b
date -Is
