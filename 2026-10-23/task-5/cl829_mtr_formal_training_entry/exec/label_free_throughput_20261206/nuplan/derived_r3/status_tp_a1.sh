nvidia-smi -i 1 --query-gpu=timestamp,uuid,memory.used,utilization.gpu --format=csv
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
A=a1
L=$R/launch_$A
OUT=$R/run_$A
date -u +%Y-%m-%dT%H:%M:%SZ
ls -la "$L" "$OUT" 2>&1
cat "$L/chain.log" 2>&1
for f in tp.rc t_start_unix t_exit_unix t_release_unix t_readback_end_unix release_gpu.csv release_apps.csv CHAIN_DONE.json; do echo "== $f"; cat "$L/$f" 2>&1; done
echo "== EVENTS"
cut -c1-700 "$OUT/EVENTS.jsonl" 2>&1 | tail -40
echo "== tp.stderr tail"
tail -c 3000 "$L/tp.stderr" 2>&1
echo "== readback tail"
tail -c 3000 "$L/readback.stdout" 2>&1
tail -c 1500 "$L/readback.stderr" 2>&1
df -B1 /tmp3
du -sb "$OUT" 2>&1
echo STATUS_DONE
