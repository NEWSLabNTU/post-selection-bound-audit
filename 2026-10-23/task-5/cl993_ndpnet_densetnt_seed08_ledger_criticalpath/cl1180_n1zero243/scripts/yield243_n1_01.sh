nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243: gives the card back. The shards at work are finished and checked (up to about 1.5 h), then the job ends with 91. Stops no process.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; test -e $J/job_N1.log || { echo "REFUSED: not armed"; exit 1; }; date -Is > $J/YIELD; echo "YIELD $(cat $J/YIELD)"; tail -3 $J/job_N1.log | cut -c1-300
