# CL286 s15: clock offset sample + read-only listing of this account's ssh_log shells (to find the s14 waiter).
date -Ins
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
for p in $(pgrep -u thsxw -f '^bash --noprofile --norc -s$'); do
  echo "pid=$p ppid=$(ps -o ppid= -p $p | tr -d ' ') start=$(ps -o lstart= -p $p) conn=$(tr '\0' '\n' < /proc/$p/environ 2>/dev/null | grep '^SSH_CONNECTION=' | cut -d= -f2)"
  ps -o pid=,etime=,args= --ppid $p | cut -c1-160
done
cat /home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/stage.rc
date -Ins
echo === end
