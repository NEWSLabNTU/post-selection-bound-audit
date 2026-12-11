nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 resume: read-only.  Epoch boundaries from the training console log; CL307 state.
date -Ins
L=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/job/console.log
grep -c "" "$L"
grep -naiE "epoch[ =:]*(5[5-9]|6[0-9])\b|checkpoint|saved|validation|val_" "$L" | grep -vE "it/s\]|s/it\]" | tail -n 40 | cut -c1-260
echo "--- last progress lines"; tail -c 3000 "$L" | tr '\r' '\n' | tail -n 4 | cut -c1-260
echo "--- RUN_LINEAGE tail"; tail -n 3 /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/RUN_LINEAGE.jsonl | cut -c1-400
echo "--- max_epochs"; grep -oE '"max_epochs"[^,]*' /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/config_diff.json | head -3
C=/home/thsxw/cl131/cl307_womd_recompute
echo "--- cl307"; ls -la --time-style=full-iso "$C" | head -30
find "$C" -maxdepth 3 \( -name '*.rc' -o -name 'stages.log' -o -name '*STOP*' -o -name '*YIELD*' -o -name 'status*' \) -printf '%TY-%Tm-%Td %TT %s %p\n' 2>/dev/null | sort | tail -20
for f in $(find "$C" -maxdepth 3 -name 'stages.log' 2>/dev/null); do echo "$f"; tail -n 8 "$f" | cut -c1-200; done
ps -o pid,ni,etimes,pcpu,args -u thsxw --no-headers | grep -E "cl307|cl308" | grep -v grep | cut -c1-200
cat /proc/loadavg
echo === end
