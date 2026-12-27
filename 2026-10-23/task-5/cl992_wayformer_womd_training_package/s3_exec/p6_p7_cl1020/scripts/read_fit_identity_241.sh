# read-only: whose process holds GPU1, and whether the file both waiters wait for is still the fit's exit record
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date '+%F %T %z'
for q in 1498207 3628197; do
  echo "== $q"; x=$q
  while [ -n "$x" ] && [ "$x" != 1 ] && [ -d /proc/$x ]; do ps -o pid=,ppid=,user:20=,lstart=,etimes=,args= -p $x | cut -c1-420; x=$(ps -o ppid= -p $x | tr -d ' '); done
done
echo "== tmux pane of the fit"; tmux list-panes -s -t wf31_cl1019_a01 -F '#{pane_pid} #{pane_current_command}'
F=/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01
echo "== $F"; ls -l --time-style=full-iso $F | tail -40
date '+%F %T %z'
