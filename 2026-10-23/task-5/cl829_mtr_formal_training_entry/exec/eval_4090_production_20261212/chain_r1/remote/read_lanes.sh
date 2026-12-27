nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: the three lanes of seed 06 on 118
Q=/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r1
date -Is
tmux ls | grep mtr06
for x in gpu1 gpu0 cpu; do echo "== $x"; tail -n 6 $Q/state/$x.log | cut -c1-700; tail -n 2 $Q/state/$x.stdout | cut -c1-400; done
echo "== records"
for f in $Q/state/*.done.json; do test -e "$f" && tr -d '\n' < $f | cut -c1-500 && echo; done
for f in $Q/state/*.out; do test -e "$f" && echo "-- $f" && tail -n 2 $f | cut -c1-500; done
for f in $Q/state/*.err; do test -s "$f" && echo "-- $f" && tail -c 500 $f; done
ls /home/thsxw/mtr_eval_118_20261212/prod_r1/release 2>/dev/null
date -Is
echo READ_LANES_DONE
