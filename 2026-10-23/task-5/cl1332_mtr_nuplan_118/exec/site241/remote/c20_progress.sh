nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W0=/home/thsxw/cl829_mtr_scoring
f=$W0/rehearsal_s06/r3_full/packing/DIFFERENCES.jsonl
a=$(stat -c %s $f); sleep 20; b=$(stat -c %s $f)
echo "s06 comparison bytes $b, per second $(( (b-a)/20 ))"
ls -l --time-style=+%T $W0/rehearsal_s06/r3_full/packing $W0/rehearsal_s07/r3_full | cut -c20-140
tail -n 3 $W0/site_20261225/chain/chain.log | cut -c1-160
ls -l /tmp/cl829_s1_* /tmp/cl829_s2_* 2>/dev/null
free -g | sed -n 2p; df -h /home | tail -1
echo C20_END
