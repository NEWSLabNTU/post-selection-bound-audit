#!/usr/bin/env bash
# CL116 stop on 10.4.42.241: send one SIGTERM to OUR transfer job's process group (1115032) only, mark STATUS, keep all copied data.
set -u
export LC_ALL=C
RUN=/mnt/evo/thsxw/cl116_transfer
DEST=/mnt/evo/thsxw/unitraj_av2_v1
JOBPID=1115032
ME=$(id -u)
log() { echo "$(date -Is) $*" >> "$RUN/events.log"; }
ours() { ps -o uid=,pgid=,args= -p "$JOBPID" 2>/dev/null | awk -v me="$ME" -v pg="$JOBPID" -v run="$RUN/job.sh" '$1==me && $2==pg && $3=="bash" && $4==run {ok=1} END{exit ok?0:1}'; }
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv 2>&1
echo "=== host"; hostname; date -Is
echo "=== precheck"
if [ ! -d "$RUN" ]; then echo "STOP: $RUN missing"; echo "=== end"; exit 3; fi
ST=$(cat "$RUN/STATUS" 2>/dev/null); echo "status_before=$ST"
if [ "$ST" != "RUNNING" ]; then echo "STOP: status is not RUNNING, nothing to stop"; echo "=== end"; exit 3; fi
echo "job: $(ps -o uid=,pgid=,args= -p "$JOBPID" 2>/dev/null)"
if ! ours; then echo "STOP: job $JOBPID not found or not ours"; echo "=== end"; exit 3; fi
LAST=$(grep ' BEGIN ' "$RUN/events.log" | tail -1 | awk '{print $3}')
echo "current_item=$LAST"
echo "=== stop"
log "STOP_BY_USER requested (ruling 2026-11-10 00:17); current item $LAST"
kill -TERM -- "-$JOBPID"
sleep 5
echo "remaining processes in group $JOBPID (expected none):"
ps -o pid=,pgid=,args= -U "$ME" | awk -v pg="$JOBPID" '$2==pg'
echo "STOPPED_BY_USER incomplete=$LAST" > "$RUN/STATUS"
log "STOPPED_BY_USER incomplete=$LAST"
cat "$RUN/STATUS"
echo "=== completed items (END rc=0)"; grep ' END .* rc=0' "$RUN/events.log"
echo "=== incomplete item listing"; ls -la "$DEST/$LAST" 2>&1
echo "=== dest sizes"; du -sb "$DEST"/data/h5_trainorder/* "$DEST/env" "$DEST/repos" "$DEST/isolation" "$DEST/code" 2>/dev/null
echo "=== evo df"; df -B1 /mnt/evo
echo "=== wait for guard to notice (65 s)"; sleep 65; grep ' GUARD ' "$RUN/events.log" | tail -2
ps -o pid=,args= -U "$ME" | grep 'cl116_transfer/guard.sh' | grep -v grep || echo "guard.sh not running"
echo "=== end"
