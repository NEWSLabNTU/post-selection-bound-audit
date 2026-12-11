# Read-only status on 133: card, DenseTNT 07 ledger end, the N0 first-hour job, disk. Usage: first_hour_status133.sh <job name>
# Reads files and process lists only; writes nothing; sends no signal.
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
J="$W/n0_20261207/$1"
R7="$W/runtime/full_densetnt_20261007"
nvidia-smi --query-gpu=uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader
echo "DATE $(date -Is)"
echo "== 07 ledger"
for f in exit_code.txt finished_at.txt; do test -e "$R7/$f" && echo "$f $(cat "$R7/$f")" || echo "$f absent"; done
pgrep -a -u thsxw -f predict_ledger_133.py || echo "no predict_ledger_133.py"
echo "== first hour $J"
ls -la "$J" "$J/run" 2>&1
for f in NOT_RUN run_exit.txt RUN_END DONE; do test -e "$J/$f" && echo "$f: $(cat "$J/$f")" || echo "$f absent"; done
test -e "$J/run/timing.jsonl" && echo "timing lines $(wc -l < "$J/run/timing.jsonl")"
for f in job.log run.log; do test -e "$J/$f" && { echo "-- tail $f"; tail -n 25 "$J/$f"; }; done
ps -eo pid,ni,pcpu,rss,etimes,args | grep -F "$J" | grep -v grep
echo "== disk"
df -B1 /mnt/p5plus
