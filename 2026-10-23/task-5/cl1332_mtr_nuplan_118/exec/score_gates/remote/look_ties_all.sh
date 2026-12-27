nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
date -Is
W=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/map_ties_r1
tail -n 2 $W/run.out | cut -c1-2600; tail -n 3 $W/run.err
ls /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/b10_s06 /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/b10_s07 | tr '\n' ' '
echo LOOK_END
