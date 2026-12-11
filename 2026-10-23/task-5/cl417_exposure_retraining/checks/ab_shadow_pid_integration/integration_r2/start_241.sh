#!/usr/bin/env bash
# CL417 shared GPU1, shadow only. Staged; separate approval required.
set -u
export LC_ALL=C
ROOT=$CL417_SHADOW_ROOT
[[ "$ROOT" == "/home/thsxw/cl417_exposure/ab_shadow/$CL417_SHADOW_ATTEMPT" &&
   "$CL417_SHADOW_ATTEMPT" =~ ^cl417-ab-rehearsal-[a-z0-9-]+$ ]] || { echo "STOP: shadow root"; exit 3; }
DDIR="$ROOT/mx_shadow/code"
WD="$ROOT/mx_shadow/runtime"
INPUTS="$ROOT/inputs"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SPACE_PATH="$ROOT/mx_shadow"
FLOOR=150000000000
QUOTA=4294967296
echo "=== gpu (checked first)"; nvidia-smi < /dev/null 2>&1 | head -30
echo "=== host"; hostname < /dev/null; date -Is < /dev/null
echo "=== 1 target directories"
if [ -e "$DDIR" ] || [ -e "$WD" ]; then echo "STOP: target directory already exists: $DDIR or $WD"; echo "=== end"; exit 3; fi
echo "=== 2 the card (CL128 co-run rule): free >= 16384 MiB and no MPS, else bound and the job waits"
idx=1; want=00000000:04:00.0
bus=$(nvidia-smi --id=$idx --query-gpu=pci.bus_id --format=csv,noheader < /dev/null | tr -d ' ')
used=$(nvidia-smi --id=$idx --query-gpu=memory.used --format=csv,noheader,nounits < /dev/null | tr -d ' ')
total=$(nvidia-smi --id=$idx --query-gpu=memory.total --format=csv,noheader,nounits < /dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader < /dev/null | grep -c .)
mps=$(nvidia-smi < /dev/null | sed -n '/Processes:/,$p' | grep -cE ' M |nvidia-cuda-mps-server')
if [ "$bus" != "$want" ]; then echo "STOP: card $idx is on bus $bus, not $want"; echo "=== end"; exit 3; fi
if ! [[ "$used" =~ ^[0-9]+$ && "$total" =~ ^[0-9]+$ ]]; then echo "STOP: invalid GPU memory counters"; echo "=== end"; exit 3; fi
free=$((10#$total - 10#$used)); SNAP="min_free_mib=16384 gpu$idx bus=$bus used_mib=$used total_mib=$total free_mib=$free compute_apps=$napps mps=$mps"; echo "$SNAP"
if [ "$free" -ge 16384 ] && [ "$mps" -eq 0 ]; then REASON=qualified; else REASON=none_qualified_bound_first_card_job_waits; fi; SNAP="$SNAP picked_bus=$want reason=$REASON"; echo "reason=$REASON"
echo "=== 3 space on the output disk"; AVAIL=$(df -B1 --output=avail "$SPACE_PATH" < /dev/null | tail -1 | tr -d ' '); echo "avail=$AVAIL floor=$FLOOR quota=$QUOTA"
if [ -z "$AVAIL" ] || [ $((AVAIL - QUOTA)) -lt "$FLOOR" ]; then echo "STOP: space"; echo "=== end"; exit 3; fi
echo "=== 4-7 bound synthetic inputs and verified deployment"
pins=$("$PY" -I -B "$ROOT/control/verify_deploy.py" "$ROOT" "$SNAP") || { echo "STOP: shadow input/deployment binding"; exit 3; }
read -r PAYLOAD_SHA JOB_SHA <<< "$pins"
[[ "$PAYLOAD_SHA" =~ ^[0-9a-f]{64}$ && "$JOB_SHA" =~ ^[0-9a-f]{64}$ ]] || { echo "STOP: missing shadow job digests"; exit 3; }
echo "=== 8 start the job, detached (nohup setsid; stdin /dev/null)"; cd "$DDIR" || exit 3
exec 9< "$ROOT/control/launch_gate.lock" || exit 3
/usr/bin/flock -x 9 || exit 3
if [[ -e "$ROOT/control/launch_hold.json" || -L "$ROOT/control/launch_hold.json" ]]; then
    echo "STOP: shadow launch hold latched"
    exit 3
fi
nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S "$DDIR/job_formal_local.py" "$DDIR/job/job_payload.json" "$PAYLOAD_SHA" "$DDIR/job/job.json" "$JOB_SHA" < /dev/null > "$DDIR/job/job.out" 2> "$DDIR/job/job.err" 9<&- &
JPID=$!; echo "job_pid=$JPID"; echo "$JPID" > "$DDIR/job/job.pid"; exec 9<&-; sleep 10 < /dev/null
ps -o pid,pgid,sid,etime,stat,cmd -u "$(id -un)" < /dev/null | grep -E 'job_formal_local|train_entry|entry_launcher' | grep -v grep; tail -c 4000 "$DDIR/job/job.out"; tail -c 2000 "$DDIR/job/job.err"
echo "=== end"
