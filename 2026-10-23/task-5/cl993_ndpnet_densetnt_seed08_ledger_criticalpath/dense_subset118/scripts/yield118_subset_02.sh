nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# gives both cards back at the next shard end (a shard takes about half an hour to an hour); what runs is finished first
set -eu
date -Is > /home/thsxw/dense_subset118_20261214/YIELD; tail -3 /home/thsxw/dense_subset118_20261214/job.log | cut -c1-300
