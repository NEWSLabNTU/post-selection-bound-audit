nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL739 read-only status of the rehearsal run.  Prints no file under runs/*/readout or selection records.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds; uptime
echo "== run.status"; cat $R/logs/run.status
for f in ids_cache.out ids_syn.out labels.out ref.stderr; do echo "== $f"; tail -5 $R/logs/$f; done
ls -la $R/inputs $R/labels/syn_noise 2>&1 | head -30
echo "== processes"; ps -o pid,stat,etime,args --ppid $(cat $R/run.pid) | cut -c1-170
ps -u thsxw -o pid,etime,args | grep -E "cl162\.(run_planted|driver_planted|run_pipeline|stage0)|unittest" | grep -v grep | cut -c1-170
test -f $R/runs/chain/driver/progress.log && tail -15 $R/runs/chain/driver/progress.log
date -Iseconds
echo === end
