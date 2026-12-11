#!/usr/bin/env bash
# CL117 sandbox, attempt a01: segment run, detached
set -u
export LC_ALL=C
DEV=/mnt/evo/thsxw/cl117_dev
D=$DEV/code/rev11_a01
P=$DEV/payload/p_seg_241_a01.json
PSHA=cd2753b0810dde3d4e3ab02960bf2a4fc60c5c12be0f30550c492c25317884d0
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -40
echo "=== df"; df -B1 /mnt/evo
AVAIL=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
if [ "$AVAIL" -lt 50000000000 ]; then echo "STOP: /mnt/evo available below 50 GB, no new content"; echo "=== end"; exit 3; fi
RUN=$DEV/runtime/seg_a01
if [ -e "$RUN" ]; then echo "STOP: $RUN already exists"; echo "=== end"; exit 3; fi
echo "=== pick an idle card (used < 1000 MiB and no compute process; GPU1 first, then GPU0)"
PICK=""
for idx in 1 0; do
  used=$(nvidia-smi --id="$idx" --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
  uuid=$(nvidia-smi --id="$idx" --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
  bus=$(nvidia-smi --id="$idx" --query-gpu=pci.bus_id --format=csv,noheader 2>/dev/null | tr -d ' ')
  napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
  echo "gpu$idx used_mib=$used compute_apps=$napps bus=$bus uuid=$uuid"
  if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then PICK=$idx; break; fi
done
if [ -z "$PICK" ]; then echo "NO_IDLE_GPU"; echo "=== end"; exit 4; fi
echo "picked_gpu=$PICK"
OUT=$("$PY" -B -I -S "$D/seg_tool.py" config "$P" "$PSHA" "$PICK" < /dev/null)
echo "$OUT"
CFG=$(echo "$OUT" | tail -1 | sed -n 's/.*"config": "\([^"]*\)".*/\1/p')
CSHA=$(echo "$OUT" | tail -1 | sed -n 's/.*"config_sha256": "\([0-9a-f]*\)".*/\1/p')
if [ -z "$CFG" ] || [ -z "$CSHA" ]; then echo "STOP: config not built"; echo "=== end"; exit 3; fi
mkdir "$RUN" || { echo "STOP: mkdir $RUN"; echo "=== end"; exit 3; }
cd "$DEV" || exit 3
setsid nohup env -u CUDA_VISIBLE_DEVICES -u PYTHONPATH -u PYTHONHASHSEED -u CUBLAS_WORKSPACE_CONFIG -u CUDA_DEVICE_ORDER "$PY" -B -I -S "$D/entry_launcher.py" --mode segment --config "$CFG" --config-sha256 "$CSHA" < /dev/null > "$RUN/entry.stdout" 2> "$RUN/entry.stderr" &
EPID=$!
echo "entry_pid=$EPID"
echo "$EPID" > "$RUN/entry.pid"
sleep 5
ps -o pid,ppid,sid,user,lstart,etime,cmd -p "$EPID" || echo "not running after 5 s"
echo "=== end"
