#!/bin/bash
# Stop b6 after run 2 (user order 2026-11-20: "I need you to stop after the run2 finished. this is my order.").
# Acts ONLY on our own b6 processes: a run-one of the b6 spec with --index >= 2 whose environment carries the b6
# marker, plus its descendants (same process group). Never touches run index 0/1, the scheduler, the supervisor or
# any other process. The scheduler then classifies that run as a failure and pauses the batch (remaining rows
# NOT_STARTED_PAUSED) and writes its normal result. Exits when the b6 batch process is gone or after 20 h.
MARK='a4_s2e_b99548f5_b6:1:ac1543abfd1e6a006b91533f042fcb2e'
SPEC='/home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b6/task_spec.json'
END=$(( $(date +%s) + 72000 ))
log() { echo "$(date -u +%FT%TZ) $*"; }
cmd() { tr '\0' ' ' < "/proc/$1/cmdline" 2>/dev/null; }
mine() { [ "$(stat -c %U /proc/$1 2>/dev/null)" = "thsxw" ] && grep -qaF "$MARK" "/proc/$1/environ" 2>/dev/null; }
batch_alive() {
  for p in $(pgrep -u thsxw -f 'a4_remote_stage_v20.py batch'); do
    c=$(cmd $p); case "$c" in *"--spec $SPEC "*) mine $p && return 0;; esac
  done
  return 1
}
desc() {  # pid and all descendants (by ppid), computed before any signal
  local all; all=$(ps -e -o pid=,ppid=)
  local list="$1" frontier="$1" next
  while [ -n "$frontier" ]; do
    next=$(echo "$all" | awk -v f=" $frontier " '{ if (index(f, " " $2 " ")) print $1 }' | tr '\n' ' ')
    list="$list $next"; frontier=$(echo $next)
  done
  echo $list
}
log "watcher start pid $$ (marker $MARK)"
while [ "$(date +%s)" -lt "$END" ]; do
  if ! batch_alive; then log "b6 batch process gone; watcher exits"; exit 0; fi
  for p in $(pgrep -u thsxw -f 'a4_remote_stage_v20.py run-one'); do
    c=$(cmd $p)
    case "$c" in *"--spec $SPEC "*) ;; *) continue;; esac
    idx=$(echo "$c" | sed -n 's/.* --index \([0-9][0-9]*\) .*/\1/p')
    [ -n "$idx" ] || continue
    if [ "$idx" -ge 2 ] && mine $p; then
      targets=$(desc $p)
      log "run-one index $idx pid $p found; stopping it and its descendants: $targets"
      log "cmdline: $c"
      kill -TERM $targets 2>/dev/null
      sleep 15
      left=""
      for t in $targets; do [ -d /proc/$t ] && left="$left $t"; done
      if [ -n "$left" ]; then log "still present after TERM: $left; KILL"; kill -KILL $left 2>/dev/null; sleep 2; fi
      for t in $targets; do [ -d /proc/$t ] && log "WARNING pid $t still present"; done
      log "done for index $idx"
    fi
  done
  sleep 5
done
log "20 h limit reached; watcher exits"
