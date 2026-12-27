set -eu
date -Is
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv
tmux list-panes -a -F '#S #{pane_pid} #{pane_dead}'
cd /home/thsxw
for d in dense_main118_20261214 dense_n2zero118_20261214 dense_subset118_20261214 ndp_n1zero118_20261214; do
  echo "$d"
  tail -n 2 "$d/job.log" | cut -c1-165
  if [ -d "$d/done" ];then ls "$d/done" | grep -c '_s' || :;fi
done
test ! -e dense_subset118_20261214/BASELINE && echo BASELINE_ABSENT || echo BASELINE_PRESENT
cd dense_checks118_20261214/round03
test ! -e MISMATCH && echo NO_ROUND03_MISMATCH || echo MISMATCH
grep ' STEP ' job.log | awk '{print $5,$6,$7}' | sort | uniq -c | tail -8
grep 'RATE' job.log | tail -1 | cut -c1-195
ps -p 696232,696391 -o pid,etime,comm
date -Is
