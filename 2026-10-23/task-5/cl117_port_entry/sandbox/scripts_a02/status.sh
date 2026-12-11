#!/usr/bin/env bash
# CL117 sandbox, attempt a02: read the run state
set -u
export LC_ALL=C
DEV=/mnt/evo/thsxw/cl117_dev
D=$DEV/code/rev11_a02
P=$DEV/payload/p_seg_241_a02.json
PSHA=07bdcb18e032b7519162db83eb7565138d5a26c74e93b7210efdf271654b05bf
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== gpu (checked first)"; nvidia-smi 2>&1 | head -40
echo "=== df"; df -B1 /mnt/evo
AVAIL=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
RUN=$DEV/runtime/seg_a02
echo "=== status"
EPID=$(cat "$RUN/entry.pid" 2>/dev/null)
echo "entry_pid=$EPID"
[ -n "$EPID" ] && ps -o pid,user,etime,stat,cmd -p "$EPID"
echo "--- entry stdout (tail)"; tail -c 6000 "$RUN/entry.stdout" 2>/dev/null
echo; echo "--- entry stderr (tail)"; tail -c 4000 "$RUN/entry.stderr" 2>/dev/null
echo; echo "--- run files"
find "$RUN" -type f -printf '%s %p\n' 2>/dev/null | sort -k2 | head -60
for f in $(find "$RUN" -name step_log_rank0.jsonl 2>/dev/null); do echo "step_log=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
for f in $(find "$RUN" -name sample_manifest.jsonl 2>/dev/null); do echo "manifest=$f lines=$(wc -l < "$f")"; sha256sum "$f"; done
du -sb "$DEV"
echo "=== end"
