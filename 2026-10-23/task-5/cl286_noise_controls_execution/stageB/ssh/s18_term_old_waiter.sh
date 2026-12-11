# CL286 s18: user-approved (2026-11-18) SIGTERM of this task's own old s14 waiter PID 519902 only, after identity check.
date -Ins
p=519902
ps -o pid=,user=,lstart=,args= -p $p; ps -o pid=,etime=,args= --ppid $p
if [ "$(ps -o user= -p $p | tr -d ' ')" = "thsxw" ] && [ "$(ps -o args= -p $p)" = "bash --noprofile --norc -s" ] \
   && tr '\0' '\n' < /proc/$p/environ 2>/dev/null | grep -q '^SSH_CONNECTION=192.168.42.2 54502 10.4.42.241 22$'; then
  kill -TERM "$p"; echo "TERM sent $(date -Ins)"
else
  echo "STOP: identity check failed, nothing sent"; exit 5
fi
i=0; while [ $i -lt 30 ]; do ps -p $p > /dev/null || break; sleep 1; i=$((i+1)); done
ps -p $p > /dev/null && echo "still alive after ${i}s" || echo "gone after ${i}s $(date -Ins)"
ls -la $HOME/cl131/cl286_noise_controls_execution/stageB/rinv; cat $HOME/cl131/cl286_noise_controls_execution/stageB/rinv/rinv.rc
ps -eo pid,etime,args | grep -E "rinv_run|cl286_" | grep -v grep | cut -c1-140
echo === end
