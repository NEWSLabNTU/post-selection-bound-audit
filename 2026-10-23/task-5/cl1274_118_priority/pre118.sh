set -eu
date -Is
cd /home/thsxw/dense_subset118_20261214
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
test ! -e /home/thsxw/dense_checks118_20261214/round03/MISMATCH
echo NO_ROUND03_MISMATCH
tmux list-panes -t '=dense_subset118' -F '#S #{pane_pid} #{pane_dead} #{pane_current_command}'
test "$(tmux list-panes -t '=dense_subset118' -F '#{pane_pid} #{pane_dead}')" = "696230 0"
for p in BASELINE WANTS_CARDS YIELD; do test ! -e "$p" && test ! -L "$p" || exit 32; done
test -z "$(ls -A done)"
echo '2bb3ac17adb47fa1825c6af552bc66e99faa04842849d9c6d242cad021a60855  SUMS' | sha256sum -c -
sha256sum -c SUMS
sha256sum code/subset_job.sh
bash code/subset_job.sh check
tail -2 job.log
test ! -e BASELINE && test ! -L BASELINE || exit 34
echo ABSENT
date -Is
