# CL1166 r2 section 3: ends three tmux sessions started by this task on 241 (seed 06's first two waiters, the GPU1 recorder).  Only if name, owner, pid and command are the ones read at 11:16.  No file is touched.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+NOW %F %T %z'
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
end() {   # session, pid, a string its command must hold, its work folder
  P=$(tmux list-panes -s -t "=$1" -F '#{pane_pid}'); C=$(tr '\0' ' ' < /proc/$2/cmdline)
  if [ "$P" != "$2" ] || [ "$(stat -c %U /proc/$2)" != "$(id -un)" ] || [ "${C#*$3}" = "$C" ]; then echo "STOP $1: not the program that was read"; return; fi
  if [ "$5" != none ] && [ -e "$W/RELEASE/$5" ]; then echo "STOP $1: its release file is there"; return; fi
  N=$(ls -A $4 | wc -l)
  tmux kill-session -t "=$1"; sleep 2
  [ -d /proc/$2 ] && echo "STILL THERE $1 $2" || echo "ENDED $1 pid $2, files in its folder before $N after $(ls -A $4 | wc -l)"
}
end wfp7_s06 260014 $W/waiter_s06.json $W/waiter_s06 RELEASE_P7_S06.json
end wfp7_s06_r2 1168751 $W/waiter_s06_r2.json $W/waiter_s06_r2 RELEASE_P7_S06.json
end wfobs_gpu1 3151314 $W/observer_gpu1_a01/gpu1_recorder.sh $W/observer_gpu1_a01 none
tail -n 1 $W/observer_gpu1_a01/gpu1_readings.log | cut -c1-200
echo "sessions left:"; tmux ls -F '#{session_name} #{session_created_string}' 
date '+NOW %F %T %z'; echo DONE
