nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
C=$HOME/cl829_mtr_scoring/site_20261225/chain; R=$C/world
ls -la --time-style=+%T $R | cut -c20-120; ls -la --time-style=+%T $R/runs $R/runs/* | cut -c20-120 | head -60
for r in $R/runs/*; do echo "== $(basename $r)"; tail -n 3 $r/events.jsonl 2>/dev/null | cut -c1-200; done
du -sh $R/labels.h5 $R/oracle $R/cache 2>/dev/null
tail -n 3 $C/chain.log | cut -c1-200
echo C31_END
