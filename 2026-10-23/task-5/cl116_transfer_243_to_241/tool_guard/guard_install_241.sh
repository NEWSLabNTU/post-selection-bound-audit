#!/usr/bin/env bash
# CL116 low-space guard on 10.4.42.241. Installs a background watcher that pauses OUR transfer job (and only it)
# if /mnt/evo free space drops below the threshold. One-shot. Writes only inside /mnt/evo/thsxw/cl116_transfer.
set -u
export LC_ALL=C
RUN=/mnt/evo/thsxw/cl116_transfer
JOBPID=1115032
THRESH=50000000000
ME=$(id -u)
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv 2>&1
echo "=== host"; hostname; date -Is
echo "=== precheck"
if [ ! -d "$RUN" ]; then echo "STOP: $RUN missing"; echo "=== end"; exit 3; fi
if [ -e "$RUN/guard.sh" ]; then echo "STOP: guard already installed"; echo "=== end"; exit 3; fi
J=$(ps -o uid=,pgid=,args= -p "$JOBPID" 2>/dev/null)
echo "job: $J"
if ! echo "$J" | awk -v me="$ME" -v pg="$JOBPID" -v run="$RUN/job.sh" '$1==me && $2==pg && $3=="bash" && $4==run {ok=1} END{exit ok?0:1}'; then echo "STOP: job $JOBPID not found or not ours"; echo "=== end"; exit 3; fi
ST=$(cat "$RUN/STATUS" 2>/dev/null)
echo "status=$ST"
if [ "$ST" != "RUNNING" ]; then echo "STOP: job status is not RUNNING"; echo "=== end"; exit 3; fi
df -B1 /mnt/evo
cat > "$RUN/guard.sh" <<'GUARD_EOF'
#!/usr/bin/env bash
set -u
export LC_ALL=C
RUN=/mnt/evo/thsxw/cl116_transfer
JOBPID=1115032
THRESH=50000000000
ME=$(id -u)
log() { echo "$(date -Is) $*" >> "$RUN/events.log"; }
ours() { ps -o uid=,pgid=,args= -p "$JOBPID" 2>/dev/null | awk -v me="$ME" -v pg="$JOBPID" -v run="$RUN/job.sh" '$1==me && $2==pg && $3=="bash" && $4==run {ok=1} END{exit ok?0:1}'; }
log "GUARD start pid=$$ thresh=$THRESH"
i=0
while true; do
  st=$(cat "$RUN/STATUS" 2>/dev/null)
  if [ "$st" != "RUNNING" ]; then log "GUARD exit status=$st"; exit 0; fi
  avail=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
  if [ $((i % 30)) -eq 0 ]; then log "GUARD ok avail=$avail"; fi
  if [ "$avail" -lt "$THRESH" ]; then
    if grep -q ' VERIFY begin' "$RUN/events.log" 2>/dev/null; then
      log "GUARD low space avail=$avail during VERIFY (no more writes by us); not pausing"; exit 0
    fi
    if ours; then
      log "GUARD low space avail=$avail -> SIGTERM to our job process group $JOBPID"
      kill -TERM -- "-$JOBPID"
      sleep 5
      echo "PAUSED_LOW_SPACE avail=$avail" > "$RUN/STATUS"
      log "GUARD paused"
    else
      log "GUARD low space avail=$avail but job $JOBPID not found or not ours; nothing done"
    fi
    exit 0
  fi
  i=$((i + 1))
  sleep 60
done
GUARD_EOF
sha256sum "$RUN/guard.sh"
nohup setsid bash "$RUN/guard.sh" > "$RUN/guard.out" 2>&1 < /dev/null &
echo "guard_pid=$!"
sleep 3
ps -o pid,pgid,etime,stat,args -U "$ME" | grep -E 'guard\.sh|job\.sh' | grep -v grep
tail -3 "$RUN/events.log"
echo "=== end"
