nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: arrival times of the last seed-08 replicas and of the seed-07 ones for comparison (names and times only)
L=/home/thsxw/labdrive_home/mtr_formal/nuplan
date -Is
for s in 20261008 20261007; do echo "== $s"; timeout 40 ls -l --time-style=full-iso $L/$s/a0002 2>/dev/null | grep 'ckpt.replica$' | awk '{print $6, substr($7,1,8), $5, $9}' | sort | tail -n 5; done
echo "== who holds the cards"; for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o user:12,pid,lstart -p $p | tail -n 1; done
echo READ_DONE
