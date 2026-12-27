nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
# read only: where the three jobs of 118 are
date -Is; M=/home/thsxw/dense_main118_20261214; JC=/home/thsxw/dense_checks118_20261214/round03; V=/home/thsxw/dense_n2zero118_20261214; df -B1 --output=avail / | tail -1
echo "MAIN shards done $(ls $M/done | grep -c _s) of 36"; grep -E "SHARD_(RC|START)" $M/job.log | tail -5 | cut -c1-120
echo "CHECKS done $(grep -c ' STEP .* rc=0 PASS ' $JC/job.log) steps; not PASS: $(grep ' STEP ' $JC/job.log | grep -vc ' rc=0 PASS ')"; grep " STEP " $JC/job.log | cut -c1-110 | tail -40; grep -E "RATE|WORKERS" $JC/job.log | tail -5 | cut -c1-200; ls $JC/MISMATCH 2>&1 | tail -1; cat $JC/WORKERS; grep -c SHARD_START $JC/job.log
echo N2; tail -2 $V/job.log | cut -c1-120; tmux ls
