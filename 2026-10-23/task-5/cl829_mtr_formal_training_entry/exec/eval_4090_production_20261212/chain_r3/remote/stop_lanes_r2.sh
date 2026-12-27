nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# end my own three lanes of chain_r2 through their STOP file; no signal is sent; the released chain_prod.sh of the two ledgers is not touched
set -eu
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
Q=$P/chain_r2
date -Is
ls $P/release
test "$(ls $P/release | grep -c noise || true)" = 0
test "$(ls $Q/state | grep -c 'claim\|done' || true)" = 0
echo "stopped by the owner of these lanes: noise release 83d99431 asks for both zero gates before every amplitude; chain_r3 takes over" > $Q/state/STOP
for i in $(seq 1 30); do
  pgrep -f "chain_r2/tools/chain118.py" > /dev/null || break
  sleep 5
done
pgrep -af "chain_r2/tools/chain118.py" || echo NO_LANE_LEFT
for x in cpu gpu1 gpu0; do tail -n 1 $Q/state/$x.log | cut -c1-120; done
ls $Q/state
tmux ls
pgrep -af "tools/chain_prod.sh" | cut -c1-200
date -Is
