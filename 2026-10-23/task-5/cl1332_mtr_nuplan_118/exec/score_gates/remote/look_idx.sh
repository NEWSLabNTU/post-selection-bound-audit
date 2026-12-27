nvidia-smi --query-gpu=index,memory.free,memory.used --format=csv,noheader
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
for k in formal_s06 certificate_s06 formal_s07 certificate_s07; do
  d=$G/view/prod_$k; ls -la $d | tail -n +2 | awk '{print $1,$5,$9,$10,$11}' | tr '\n' ';'; echo
  ls -l $d/index | awk '{print $5,$9}' | tr '\n' ';'; echo
  sha256sum $d/HEADER.json $d/LEDGER.jsonl $d/RESULT.json $d/index/HEADER.json $d/index/INDEX.json 2>/dev/null | sed "s#$G/view/##"
done
df -h /home/thsxw | tail -1
echo IDX_END
