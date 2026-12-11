nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 resume-2 section 0: read-only poll of the seed-20261008 training end (four items). Leaves nothing on 241.
R=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
echo "REMOTE_TIME $(date -Ins)"
if ps -p 588710 -o pid= >/dev/null 2>&1; then echo "PID_ALIVE 1"; else echo "PID_ALIVE 0"; fi
if [ -f "$R/job/terminal.json" ]; then echo "TERMINAL_EXISTS 1"; echo "TERMINAL_JSON $(head -c 4000 "$R/job/terminal.json" | tr '\n' ' ')"; else echo "TERMINAL_EXISTS 0"; fi
echo "LATEST_CKPT $(ls "$R/runtime/womd-s20261008-v2/checkpoints" | grep -E '^epoch=[0-9]{3}-' | sort | tail -n 1)"
echo "EPOCH100_CKPT $(ls "$R/runtime/womd-s20261008-v2/checkpoints" | grep -E '^epoch=100-.*\.ckpt$' | tr '\n' ' ')"
echo "CKPT_COMPLETE $(grep -c '"kind":"checkpoint_complete"' "$R/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl")"
echo "=== end"
