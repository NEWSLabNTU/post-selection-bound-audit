#!/usr/bin/env bash
# CL123 sandbox on 139: segment run s1, detached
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
if [ "$AVAIL" -lt 150000000000 ]; then echo "STOP: /mnt/wd available below 150,000,000,000 B, no new content"; echo "=== end"; exit 3; fi
echo "=== idle card check (used < 1000 MiB and no compute process; 139 has GPU 0 only)"
used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
bus=$(nvidia-smi --id=0 --query-gpu=pci.bus_id --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps bus=$bus uuid=$uuid"
GPU_IDLE=0
if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
echo "gpu_idle=$GPU_IDLE"
RUN=$SBX/runtime/s1
if [ -e "$RUN" ]; then echo "STOP: $RUN already exists"; echo "=== end"; exit 3; fi
if [ "$GPU_IDLE" != 1 ]; then echo "NO_IDLE_GPU"; echo "=== end"; exit 4; fi
echo "cpu_numerics_env='' (diagnostic, recorded here; rev11 passes it through and does not record it)"
OUT=$("$PY" -B -I -S "$D/seg_tool.py" config "$SBX/payload/p_s1_139.json" c0429c7cc849036bb51a0d55a856fdd08e925d7c4c192d64353067b799972fe4 0 < /dev/null)
echo "$OUT"
CFG=$(echo "$OUT" | tail -1 | sed -n 's/.*"config": "\([^"]*\)".*/\1/p')
CSHA=$(echo "$OUT" | tail -1 | sed -n 's/.*"config_sha256": "\([0-9a-f]*\)".*/\1/p')
if [ -z "$CFG" ] || [ -z "$CSHA" ]; then echo "STOP: config not built"; echo "=== end"; exit 3; fi
mkdir "$RUN" || { echo "STOP: mkdir $RUN"; echo "=== end"; exit 3; }
cd "$SBX" || exit 3
nohup setsid env -u CUDA_VISIBLE_DEVICES -u PYTHONPATH -u PYTHONHASHSEED -u CUBLAS_WORKSPACE_CONFIG -u CUDA_DEVICE_ORDER -u ATEN_CPU_CAPABILITY -u MKL_CBWR  "$PY" -B -I -S "$D/entry_launcher.py" --mode segment --config "$CFG" --config-sha256 "$CSHA" < /dev/null > "$RUN/entry.stdout" 2> "$RUN/entry.stderr" &
EPID=$!
echo "entry_pid=$EPID"
echo "$EPID" > "$RUN/entry.pid"
echo "" > "$RUN/cpu_numerics_env.txt"
sleep 5
ps -o pid,ppid,sid,user,lstart,etime,cmd -p "$EPID" || echo "not running after 5 s"
echo "--- child environment (CPU numerics names only)"; tr '\0' '\n' < /proc/$EPID/environ 2>/dev/null | grep -E '^(ATEN_CPU_CAPABILITY|MKL_CBWR|CUDA_VISIBLE_DEVICES|PYTHONHASHSEED)=' || echo "(none of these set, or the process has ended)"
echo "=== end"
