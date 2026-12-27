set -eu
date -Is
cd /home/thsxw/dense_subset118_20261214
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
test ! -e /home/thsxw/dense_checks118_20261214/round03/MISMATCH
echo NO_ROUND03_MISMATCH
tmux list-panes -t '=dense_subset118' -F '#S #{pane_pid} #{pane_dead} #{pane_current_command}'
echo "BASELINE=$(cat BASELINE)"
sha256sum BASELINE
tail -n 16 job.log | cut -c1-365
for f in sessions/*/same_gpu?.log; do if test -f "$f";then tail -n 2 "$f" | cut -c1-360;fi;done
date -Is
