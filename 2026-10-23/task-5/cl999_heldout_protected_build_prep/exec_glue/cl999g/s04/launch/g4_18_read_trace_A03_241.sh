set -u
umask 077
# CL999G supplement 04/05, g4_18: read-only. Failure trace of stand-in case A (third run; exit 2, before any label read)
# and its event list.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
G=/home/thsxw/cl999_glue_rehearsal/join_build/g4_03/priv/A
ls -la "$G"
grep -o '"trace":"[^"]*"' "$G/failure.json" | sed 's/\n/\n/g'
echo "== events"; cat "$G/events.jsonl"
echo "== end $(date '+%F %T %z')"
