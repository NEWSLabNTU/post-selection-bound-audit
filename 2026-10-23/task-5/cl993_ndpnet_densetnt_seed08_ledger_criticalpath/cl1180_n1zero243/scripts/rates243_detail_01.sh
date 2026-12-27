nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: per shard, rows and seconds of forwards and of everything, split at the trial borders; no predictions
date -Is; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; grep -E " TRIAL | RATE | SHARD_START | SHARD_RC | WAIT " $J/job_N1.log | cut -c1-230; ls $J/runs | head; for r in $J/runs/*/; do echo "RUN $r $(wc -l < $r/timing.jsonl)"; head -2 $r/timing.jsonl | cut -c1-300; tail -1 $r/timing.jsonl | cut -c1-300; done
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid,user,etime,pcpu,args -p $p | tail -1 | cut -c1-150; done; nproc; uptime
