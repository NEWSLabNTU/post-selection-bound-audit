#!/bin/bash
# CL449 blind-fit launch wrapper.  usage: blindfit_launch.sh CODE_ROOT BINDING RUN_ROOT LAUNCH_ID SYSTEM
# Starts the supervisor detached, lowest normal CPU and I/O priority, core files off, every stream on /dev/null.
# Its only text is one fixed line: "launched LAUNCH_ID" (exit 0) or "refused LAUNCH_ID" (setup failed, exit 2).
exec 2>/dev/null
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
id_ok() { [[ "$1" =~ ^[A-Za-z0-9_-]{1,40}$ ]]; }
if [ "$#" -ne 5 ] || ! id_ok "$4" || ! [[ "$5" =~ ^[0-9]{8}$ ]]; then
    printf 'refused\n'; exit 2
fi
CODE=$1; BINDING=$2; RUN_ROOT=$3; LAUNCH_ID=$4; SYSTEM=$5
ulimit -c 0 && umask 077 && mkdir -p "$RUN_ROOT" && cd / && [ -x "$PY" ] && [ -f "$CODE/cl449/supervisor.py" ] \
    || { printf 'refused %s\n' "$LAUNCH_ID"; exit 2; }
nohup setsid nice -n 19 ionice -c2 -n7 /usr/bin/time -f "WALL_S=%e\nMAX_RSS_KIB=%M\nEXIT=%x" -o "$RUN_ROOT/$LAUNCH_ID.time" "$PY" -I -B "$CODE/cl449/supervisor.py" "$BINDING" "$RUN_ROOT" "$LAUNCH_ID" "$SYSTEM" \
    </dev/null >/dev/null 2>&1 &
printf 'launched %s\n' "$LAUNCH_ID"
