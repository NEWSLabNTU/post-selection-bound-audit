nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# start the three lanes in tmux; without a release only K4 can run, after the completion receipt of DenseTNT 08
set -eu
umask 077
Q=/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r1
S=32d35eb679bafaa134e1c526cb68bd40a228c100eb5088998bb89c492577d9b0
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
