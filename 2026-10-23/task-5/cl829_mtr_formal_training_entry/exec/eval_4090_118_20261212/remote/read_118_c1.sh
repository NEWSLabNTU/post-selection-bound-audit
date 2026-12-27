nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
E=/home/thsxw/mtr_eval_118_20261212
L=$E/launch_c1
O=$E/run_c1
date -Is
ls -la "$L" 2>&1
for f in t_start_unix t_exit_unix t_release_unix sup.rc CHAIN_DONE.json; do echo "$f: $(cat "$L/$f" 2>&1)"; done
cat "$L/chain.log" 2>&1
cat "$O/EVENTS.jsonl" 2>&1
tail -c 1500 "$L/sup.stderr" 2>&1
cat "$L/release_gpu.csv" "$L/release_apps.csv" 2>&1
for f in "$O"/worker_*.err; do if [ -s "$f" ]; then echo "== $f"; tail -c 600 "$f"; fi; done
echo "== compare"
cat "$L/compare.stdout" 2>&1
tail -c 800 "$L/compare.stderr" 2>&1
echo "== write speed"
cat "$L/write_speed.txt" 2>&1
df -B1 / /mnt/renegade | tail -2
echo "== SUMMARY_MIG.json"
cat "$O/SUMMARY_MIG.json" 2>&1; echo
echo READ_118_C1_DONE
