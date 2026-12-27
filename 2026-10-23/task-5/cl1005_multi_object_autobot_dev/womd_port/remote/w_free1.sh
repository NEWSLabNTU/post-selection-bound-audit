set -u
W=/home/thsxw/cl131/cl1005_multiobj/womd; V=$W/v1
date -Iseconds; uptime
gpu() { nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader -i 0; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0 | while IFS=, read p m; do echo "  pid=$p mem=$m $(ps -o user=,etime=,args= -p $p 2>/dev/null | cut -c1-120)"; done; }
gpu
test -e $W/free_v1 && { echo "STOP: free_v1 exists"; exit 3; }
. $V/env.sh
cd $V && nice -n 19 python -B wmo_build_config.py $W/cfg_free_v1 || { echo "STOP: config"; exit 4; }
SHA=$(sha256sum $W/cfg_free_v1/config_free.json | cut -c1-64)
cat > $W/run_free_v1.sh <<RUN
. $V/env.sh
cd $V
# wait (read-only) while the card has < 8 GiB free or another user's latency measurement is running on it; at most 2 h
for i in \$(seq 1 240); do
  F=\$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
  L=\$(for p in \$(nvidia-smi --query-compute-apps=pid --format=csv,noheader -i 0); do ps -o args= -p \$p; done | grep -c 'lat_measure')
  [ "\$F" -ge 8192 ] && [ "\$L" = 0 ] && break
  sleep 30
done
date -Iseconds; echo "start free_mib=\$F latency_jobs=\$L waited_rounds=\$i"
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0
ionice -c2 -n7 nice -n 19 python -B wmo_free.py --config $W/cfg_free_v1/config_free.json --config-sha $SHA --out $W/free_v1; echo "rc=\$?"
date -Iseconds; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader -i 0
RUN
nohup setsid bash $W/run_free_v1.sh > $W/run_free_v1.log 2>&1 < /dev/null &
sleep 75; cat $W/run_free_v1.log; tail -3 $W/free_v1/child.err 2>/dev/null
echo === end
