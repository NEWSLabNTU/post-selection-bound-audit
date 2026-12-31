nvidia-smi -i 1 --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=$P/log/held31_gpu1
date -Is
echo "== chain"; cat $L/chain.log
tmux list-panes -t mtr_held31_gpu1 -F "SESSION_PID #{pane_pid}" 2>/dev/null || :
for J in held31_formal_s07 held31_formal_s08; do
  [ -f $L/$J.out ] || continue
  echo "== $J"
  tail -n 3 "$L/$J.out" | cut -c1-220
  if [ -f $L/$J.rc ]; then echo "rc $(cat $L/$J.rc)"; fi
  for f in "$P/ctl/$J"/rows_*.jsonl; do if [ -f "$f" ]; then wc -l "$f"; fi; done
done
echo READ_END
