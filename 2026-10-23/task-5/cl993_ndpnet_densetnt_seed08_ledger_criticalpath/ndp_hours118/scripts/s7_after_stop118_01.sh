nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only record of what the stopped S7 job left (12-11, after s7_stop118_01). Writes nothing.
J=/home/thsxw/ndp_hours118_20261211
echo "NOW $(date -Is)"
echo "--- smoke.log"; cat "$J/smoke.log" | cut -c1-400
echo "--- smoke_check.json"; cat "$J/smoke_check.json"; echo
echo "--- smoke/timing.jsonl"; cat "$J/smoke/timing.jsonl" | cut -c1-260
echo "--- run listing"; ls -la --time-style=full-iso "$J/run"
echo "RUN_WINDOW_SETUP_LINES $(grep -c window_setup "$J/run/timing.jsonl" 2>/dev/null)"
echo "RUN_ARM_LINES $(grep -vc window_setup "$J/run/timing.jsonl" 2>/dev/null)"
echo "--- run/timing.jsonl"; cut -c1-260 "$J/run/timing.jsonl"
test -e "$J/run_exit.txt" && echo "RUN_EXIT_FILE $(cat "$J/run_exit.txt")" || echo "RUN_EXIT_FILE absent"
for f in RUN_END DONE NOT_RUN; do test -e "$J/$f" && echo "MARK $f present" || echo "MARK $f absent"; done
echo "SAMPLES_LINES $(wc -l < "$J/samples.txt")"; grep '^APP\|^GPU' "$J/samples.txt" | sort | uniq -c | sort -rn | head -12
du -sb "$J" "$J/run" "$J/smoke"
df -B1 /home /mnt/renegade
echo "END $(date -Is)"
