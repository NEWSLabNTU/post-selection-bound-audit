nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# start the three lanes in tmux; without a noise release only K4 (after the completion receipt of DenseTNT 08) and the read-backs of the two released ledgers can run
set -eu
umask 077
Q=/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r3
S=9c74972d61bf1ef7c3b5267d275e8da136fa60f6c85a3b1f28c9f3b885ab01e5
cd $Q
date -Is
echo "$S  QUEUE_S06.json" | sha256sum -c
sha256sum -c --quiet SHA256SUMS && echo PACKAGE_OK
test ! -e state
ls ../release 2>/dev/null || echo "no release folder"
mkdir state
for x in cpu gpu1 gpu0; do
  tmux new-session -d -s mtr06_$x "nice -n $([ $x = cpu ] && echo 10 || echo 0) python3 -B $Q/tools/chain118.py $Q/QUEUE_S06.json $S $x >> $Q/state/$x.stdout 2>&1"
done
sleep 20
tmux ls
ps -u thsxw -o pid,lstart,ni,args | grep chain118 | grep -v grep | cut -c1-200
for x in cpu gpu1 gpu0; do echo "== $x"; cat state/$x.log state/$x.stdout; done
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
echo LANES_ARMED
