nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# gives the card back, whichever of the two jobs is at work: shards at work are finished and checked, then nothing new is started, also not by the switch. Stops no process.
set -eu
date -Is > /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/YIELD; echo "YIELD $(cat /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/YIELD)"; tail -2 /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/switch_n2_06.log | cut -c1-300
