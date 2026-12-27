date -Is
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 1
grep -nE '^F_READBACK_BOUND ' run.log
grep -nE '^(C_PROGRESS|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log | tail -2 | cut -c1-285
if test -f EXIT.txt;then cat EXIT.txt;fi
date -Is
