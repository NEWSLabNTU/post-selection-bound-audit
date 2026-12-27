nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: how many shards of the main rewrite are done, how far the running ones are
date -Is; M=/home/thsxw/dense_main118_20261214; echo "main shards done $(ls $M/done | grep -c _s)"; cat $M/done/*_s*; for k in 02 03 04 05; do d=$(ls -d $M/runs/20261006_s${k}_*_a1 | head -1); echo "s$k windows done $(grep -c window_setup $d/timing.jsonl) of $(wc -l < /home/thsxw/dense_n1zero118_20261213/shards/s$k.txt)"; done; df -B1 --output=avail / | tail -1; tail -2 $M/job.log | cut -c1-200
