nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: chain log, the rank results and any B10 summary
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
grep -v smoke $G/chain.log | cut -c1-600
for s in 06 07; do echo "== rank $s"; sha256sum $G/rank_s$s.json 2>/dev/null; head -c 1500 $G/rank_s$s.json 2>/dev/null; echo; tail -n 3 $G/rank_s$s.json.out 2>/dev/null | cut -c1-900; tail -n 5 $G/rank_s$s.json.err 2>/dev/null | cut -c1-400; done
cat $G/ties_r1/chain.log 2>/dev/null | cut -c1-600
ls -la $G $G/b10_s06 $G/ties_r1 2>/dev/null | tail -n 45
echo READ_DONE
