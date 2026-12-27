nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
cut -c1-420 $W/n6/n6.log
for r in $W/n6/world/runs/*; do echo "$(basename $r) $(tail -n 1 $r/events.jsonl | cut -c1-160)"; done 2>/dev/null
for f in $W/full_s06.log $W/full_s07.log; do echo "$(basename $f) $(grep -c PASS $f) | $(tail -n 1 $f | cut -c1-160)"; done
tail -n 1 $W/chain/chain.log | cut -c1-160
free -g | sed -n 2p; df -h /home | tail -1
echo C32_END
