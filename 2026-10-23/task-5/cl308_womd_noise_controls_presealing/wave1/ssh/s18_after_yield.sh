nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r1: after the operator-side YIELD (training latest two epochs 76,77 mean 48.48 > 41.92). Read-only:
# wait (bounded) for the K worker to leave at its window boundary, then record the state.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
date -Ins; cat "$S/YIELD"
for i in $(seq 1 40); do [ -e "$S/k.rc" ] && break; echo "hb $(date +%H:%M:%S)"; sleep 30; done
date -Ins
tail -n 6 "$S/stages.log"; ls "$S"; cat "$S/k.rc" 2>/dev/null; cat "$S/chain_A2.out"
tail -n 6 "$T/work/logs/k.log" | cut -c1-400
ls "$T/work/gates"
du -sb "$T/work/ktest"
for d in $(find "$T/work/ktest" -name INDEX.jsonl | sort); do echo "$d $(wc -l < "$d")"; done
ls -la --time-style=full-iso /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints | tail -16
ps -o pid,args -u thsxw --no-headers | grep -E "cl308" | grep -v grep | cut -c1-120
python3 "$T/code/admission.py" entry probe_after_yield2 cpu 0
df -B1 /home | tail -1
date -Ins
echo === end
