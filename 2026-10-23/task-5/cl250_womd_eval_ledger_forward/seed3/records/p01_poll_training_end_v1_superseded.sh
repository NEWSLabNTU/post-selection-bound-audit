nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
# CL250 supplement 04 section 0: read-only poll of the seed-20261008 training end. Leaves nothing on 241.
R=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
L=$R/runtime/womd-s20261008-v2
C=$R/job/console.log
echo "REMOTE_TIME $(date -Ins)"
if ps -p 588710 -o pid= >/dev/null 2>&1; then echo "PID_ALIVE 1"; else echo "PID_ALIVE 0"; fi
if [ -f "$R/job/terminal.json" ]; then echo "TERMINAL_EXISTS 1"; echo "TERMINAL_JSON $(head -c 4000 "$R/job/terminal.json" | tr '\n' ' ')"; else echo "TERMINAL_EXISTS 0"; fi
echo "LATEST_CKPT $(ls "$L/checkpoints" | grep -E '^epoch=[0-9]{3}-' | sort | tail -n 1)"
echo "EPOCH100_CKPT $(ls "$L/checkpoints" | grep -E '^epoch=100-.*\.ckpt$' | tr '\n' ' ')"
python3 -B -c 'import json,sys
rows=[r for r in map(json.loads, open(sys.argv[1])) if r.get("kind")=="checkpoint_complete"]
print("CKPT_COMPLETE", len(rows)); print("LAST_CKPT_EPOCH", rows[-1]["epoch"] if rows else -1)' "$L/RUN_LINEAGE.jsonl"
echo "CONSOLE_OOM $(grep -ciE 'out of memory' "$C")"
echo "CONSOLE_TRACEBACK $(grep -ciE 'Traceback' "$C")"
echo "CONSOLE_NAN $(grep -ciE '\bnan\b' "$C")"
echo "CONSOLE_KILLED $(grep -ciE '\bkilled\b' "$C")"
echo "=== end"
