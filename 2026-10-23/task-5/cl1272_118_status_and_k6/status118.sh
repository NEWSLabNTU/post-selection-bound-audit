set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead} #{pane_current_command}' | grep -E '^(dense_n2zero118|dense_subset118|ndp_n1zero118) ' || :
cd /home/thsxw
for d in dense_n2zero118_20261214 dense_subset118_20261214 ndp_n1zero118_20261214
do
  echo "$d"
  sha256sum "$d"/code/*job.sh
  for f in FINISHED_36 WANTS_CARDS BASELINE YIELD; do if [ -e "$d/$f" ];then echo "$f present";else echo "$f absent";fi;done
  if [ -d "$d/done" ];then find "$d/done" -maxdepth 1 -type f -name '*_s*' -printf '%f\n' | awk -F'_s' '{ns[$1]++}END{print "DONE",NR;for(s in ns)print s,ns[s]}';fi
  grep -E ' JOB_START | GATE_V_HIT | STOPPED | JOB_END | LANE_END | CONDITIONS_MET | WAIT_CONDITIONS | SHARD_START | SHARD_FAIL | YIELD ' "$d/job.log" | cut -c1-200 | tail -n 7
  tail -n 2 "$d/job.log" | cut -c1-194
done
date -Is
