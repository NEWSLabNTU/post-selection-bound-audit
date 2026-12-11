#!/bin/bash
# CL800 local watcher (own tool, reads only the local poll-loop console log): exits with one line when something needs
# attention: a stop/done/judge-error/REPORT_B/traceback line, an overrun NOTE, 10 failed polls in a row (link down),
# the console not updated for 40 min (loop dead), or a 6-hour heartbeat.  Routine NEWEND lines (already written to the
# access log by the loop) do not end it.
F=/d/Codex/2026-10-23/task-5/cl800_cl739_real_run_dispatch/exec/records/poll_loop_r4b_console.log
n0=$(wc -l < "$F"); t0=$(date +%s)
while true; do
  sleep 30
  new=$(tail -n +$((n0+1)) "$F")
  hit=$(echo "$new" | grep -E "STOP|DONE|judge_error|REPORT_B|Traceback|Error|NOTE|section3_over_limit")
  if [ -n "$hit" ]; then echo "EVENT"; echo "$hit"; exit 0; fi
  tailfail=$(echo "$new" | grep -E "VERDICT|ALERT JUDGE poll output incomplete" | tail -n 20 | awk '/incomplete/{c++; next} /VERDICT .*F1_d00/{c=0} END{print c+0}')
  if [ "$tailfail" -ge 10 ]; then echo "LINK_DOWN 10 failed polls in a row"; echo "$new" | tail -n 2; exit 0; fi
  age=$(( $(date +%s) - $(stat -c %Y "$F") ))
  if [ $age -gt 2400 ]; then echo "STALE console not updated for ${age}s (loop may have died)"; exit 0; fi
  if [ $(( $(date +%s) - t0 )) -gt 21600 ]; then echo "HEARTBEAT 6 h"; echo "$new" | grep -c NEWEND | sed 's/^/NEWEND lines: /'; exit 0; fi
done
