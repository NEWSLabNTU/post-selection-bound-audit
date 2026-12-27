nvidia-smi --query-gpu=index,memory.free,memory.used --format=csv,noheader
date -Is
for p in $(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader); do
  echo "PID $p $(nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader | grep "^$p," | cut -d, -f2) user=$(ps -o user= -p $p) etimes=$(ps -o etimes= -p $p) args=$(ps -o args= -p $p | cut -c1-120)"
done
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
tail -n 4 $G/writeback_r1/run.log $G/writeback_r2/run.log
ls -la $G/writeback_r1 | tail -8
grep -n "need\|MiB\|sleep" $G/writeback_r1/run.sh | cut -c1-200
echo WHO_END
