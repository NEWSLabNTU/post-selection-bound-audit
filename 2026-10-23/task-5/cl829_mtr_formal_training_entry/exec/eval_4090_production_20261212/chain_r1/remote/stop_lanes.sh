nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# end my own three lanes through their STOP file; no signal is sent
set -eu
Q=/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r1
date -Is
test ! -e $Q/../release
echo "stopped by the owner of these lanes: release 5f4bbc7c keeps both ledgers on GPU1" > $Q/state/STOP
for i in $(seq 1 30); do
  pgrep -f "chain_r1/tools/chain118.py" > /dev/null || break
  sleep 5
done
pgrep -af "chain_r1/tools/chain118.py" || echo NO_LANE_LEFT
tail -qn 1 $Q/state/cpu.log $Q/state/gpu1.log $Q/state/gpu0.log | cut -c1-200
ls $Q/state
tmux ls
date -Is
