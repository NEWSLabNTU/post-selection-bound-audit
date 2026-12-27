nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
date -Is
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
for r in r1 r2; do echo "== $r"; tail -n 2 $G/writeback_$r/run.log | cut -c1-300; tail -n 3 $G/writeback_$r/s07.txt | cut -c1-300; ls -la $G/writeback_$r/s07 2>/dev/null | tail -4; done
cat $G/writeback_r2/run.sh | cut -c1-260
echo WBP_END
