nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read-only: state of the label-free gates
W=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
grep -v "smoke rank" $W/chain.log | cut -c1-1700
for f in $W/index_*.out $W/rank_s0?.json.out $W/packing_s0?.out $W/b10_s0?.out; do [ -s "$f" ] && echo "$(basename $f): $(tail -n 1 $f | cut -c1-900)"; done
for f in $W/*.err; do [ -s "$f" ] && echo "ERR $(basename $f): $(tail -n 3 $f | cut -c1-500)"; done
ls -l $W/packing_s0? 2>/dev/null
free -g | sed -n 2p
ls -l --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002 2>/dev/null | grep 'ckpt.replica$' | awk '{print $6, substr($7,1,8), $9}' | sort | tail -n 1
echo READ_DONE
