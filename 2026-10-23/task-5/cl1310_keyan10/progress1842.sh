set -eu
date -Is
cd /home/thsxw/cl1286_mtr06_gpu0
tmux list-panes -t cl1310_shared_c06 -F '#{pane_pid} #{pane_current_command}' 2>/dev/null || :
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
tail -c +3203490 verified_inputs.log | awk '/^OK .*inputs_full_s06_20261209\/w\/.*npz /{n++} /^READY |^BUILD /{print substr($0,1,105)} END{print "INPUT_CHECK",n+0}'
sed -n '/^RESUME_CL1310_SHARED /,$p' run.log | awk '/^(RESUME_CL1310_SHARED|ENTER_C|FIRST_NEW|DOWNSTREAM_C_FIRST|F_READBACK_BOUND|C_END|C_VERIFIED|STOP |INTERRUPTED|WAIT_GPU0|Traceback|HIGH )/{print substr($0,1,152)} /^C_PROGRESS /{prev=last;last=$0} END{print prev; print last}'
if test -e EXIT.txt;then cat EXIT.txt;tail -6 run.log | cut -c1-160;fi
for d in commits certificate/w diagnostics;do echo "$d $(ls -1 "$d" |wc -l)";done
date -Is
