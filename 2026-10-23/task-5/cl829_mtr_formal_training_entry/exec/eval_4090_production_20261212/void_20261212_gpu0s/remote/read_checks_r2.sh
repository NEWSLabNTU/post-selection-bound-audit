nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
date -Is
for s in checks_gpu1 checks_gpu0s; do
  test -d $P/log/$s || continue
  echo "== $s"; cat $P/log/$s/chain.log; test -f $P/log/$s/CHAIN_DONE && echo CHAIN_DONE_$s
  for f in $P/log/$s/*.out; do grep -h '^RESULT ' "$f"; tail -n 1 "$f" | grep -v '^RESULT' | cut -c1-300; done
  for f in $P/log/$s/*.err $P/log/$s/cmp/*.err; do test -s "$f" && { echo "ERR $f"; tail -c 500 "$f"; }; done
  cat $P/log/$s/cmp/*.out 2>/dev/null
done
grep -h lab_drive_wait $P/ctl/*/worker_*.out 2>/dev/null | tail -n 5
$PY -B $P/tools/print_heads.py $O
du -sb $O | cut -f1
df -B1 --output=avail /home/thsxw | tail -1
echo READ_CHECKS_DONE
