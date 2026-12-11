#!/usr/bin/env bash
# CL123 sandbox on 139: read the run state of s1
set -u
export LC_ALL=C
SBX=/mnt/wd/thsxw/cl123_sbx
D=$SBX/code_rev11
T=$SBX/tools
PY=/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -30
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ ! -d "$SBX" ]; then echo "STOP: $SBX missing"; echo "=== end"; exit 3; fi
RUN=$SBX/runtime/s1
echo "=== status s1"
EPID=$(cat "$RUN/entry.pid" 2>/dev/null)
echo "entry_pid=$EPID cpu_numerics_env='$(cat "$RUN/cpu_numerics_env.txt" 2>/dev/null)'"
[ -n "$EPID" ] && ps -o pid,user,etime,stat,cmd -p "$EPID"
echo "--- own processes"; ps -o pid,ppid,etime,stat,cmd -u "$(id -un)" | grep -E 'entry_launcher|train_entry|diag_init|order_diag|bench_139|speed_139' | grep -v grep || echo "none"
echo "--- entry stdout (tail)"; tail -c 6000 "$RUN/entry.stdout" 2>/dev/null
echo; echo "--- entry stderr (tail)"; tail -c 3000 "$RUN/entry.stderr" 2>/dev/null
echo; echo "--- run files"
find "$RUN" -type f -printf '%s %p\n' 2>/dev/null | sort -k2 | head -60
for f in $(find "$RUN" -name step_log_rank0.jsonl 2>/dev/null); do echo "step_log=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
for f in $(find "$RUN" -name exposure_rank0.jsonl 2>/dev/null); do echo "exposure=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
for f in $(find "$RUN" -name sample_manifest.jsonl 2>/dev/null); do echo "manifest=$f lines=$(wc -l < "$f") head15744=$(head -n 15744 "$f" | sha256sum | cut -c1-64)"; sha256sum "$f"; done
for f in $(find "$RUN" -name initial_model_state.pt 2>/dev/null); do sha256sum "$f"; done
du -sb "$SBX"
echo "=== end"
