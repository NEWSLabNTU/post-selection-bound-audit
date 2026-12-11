#!/bin/bash
# CL800 local poll loop r3 (supersedes poll_loop_r2.sh 802c0480): r2 slept `sleep N` and in the background task the
# sleeps overran, so poll starts were 66-68 s apart (#3326-#3336).  r3 waits for a wall-clock deadline with
# tools/wait_until.py (start + period - 0.5 s, 1 s chunks, clock checked after each); everything else as r2.
# Same rule, per ruling RULING_CL800_POLL_AND_START_r2.md (b1577e1e) section 2:
# from the launch until both identity group processes have exited, consecutive polls START at most 60 s apart (the
# wait is 60 s minus the poll's own duration; a poll longer than 60 s is followed at once and written to
# records/poll_overruns.txt for the report).  After the identity phase: start-to-start 1800 s.  Timing: tools/next_sleep.py.
# Judge (tools/judge_poll.py) and poll script (remote/s800_poll.sh) unchanged.
# One read-only remote/s800_poll.sh call per round through the SSH wrapper; new ended tries go to the access log;
# prints one status line per round and ALERT lines; exits 3 on a stop verdict, 4 when driver_rc.txt is 0.
# Never signals anything.  No time limit of its own; an SSH failure is printed as ALERT and retried on the same spacing.
T5=/d/Codex/2026-10-23/task-5
T5W="D:/Codex/2026-10-23/task-5"
X=$T5/cl800_cl739_real_run_dispatch/exec
W=$T5/cl131_post_seed2_tools/phase_b
STATE=$X/records/judge_state.json
OVR=$X/records/poll_overruns.txt
mkdir -p $X/records/judge $X/records/after
nx=60
while true; do
  t0=$(date +%s.%N)
  out=$(cd $W && python ssh_log.py 10.4.42.241 --script "$T5W/cl800_cl739_real_run_dispatch/exec/remote/s800_poll.sh" --timeout 300 2>&1)
  n=$(echo "$out" | grep -o '\[ssh_log\] #[0-9]*' | tail -1 | tr -dc 0-9)
  so=$W/ssh_log/${n}_10.4.42.241/stdout.txt
  if [ -z "$n" ] || [ ! -f "$so" ]; then
    echo "$(date -Iseconds) ALERT POLL_FAILED $(echo "$out" | tail -2 | tr '\n' ' ' | cut -c1-200)"
  else
    python -I -B $X/tools/judge_poll.py $STATE "$so" > $X/records/judge/judge_$n.out 2>&1
    jr=$?
    v=$(tail -1 $X/records/judge/judge_$n.out)
    echo "$(date -Iseconds) #$n $v $(grep -E '^JUDGE F1_d00' $X/records/judge/judge_$n.out | awk '{print $2, "alive", $7, "wd", $9, "now-S", $21}' | tr '\n' ' ')"
    if grep -q '^NEWEND ' $X/records/judge/judge_$n.out; then
      python -I -B $X/tools/make_after_lines.py $X/records/judge/judge_$n.out $n > $X/records/after/after_$n.txt
      python -I -B $X/tools/append_access_log_cl800.py "$T5W" text $X/records/after/after_$n.txt > $X/records/after/append_$n.out 2>&1
      echo "$(date -Iseconds) NEWEND $(grep -c '^NEWEND ' $X/records/judge/judge_$n.out) tries logged, append rc=$?"
    fi
    grep -E '^JUDGE (STOP|REPORT_B)|section3_over_limit|incomplete' $X/records/judge/judge_$n.out | sed 's/^/ALERT /'
    if [ $jr -eq 3 ]; then echo "ALERT STOP_VERDICT #$n $v"; exit 3; fi
    if [ $jr -eq 4 ]; then echo "DONE #$n $v"; exit 4; fi
    if [ $jr -ne 0 ]; then echo "ALERT judge_error rc=$jr #$n"; exit 5; fi
    nx=$(echo "$v" | awk '{print $4}')
  fi
  t1=$(date +%s.%N)
  ns=$(python -I -B $X/tools/wait_until.py "$t0" "${nx:-60}")
  if echo "$ns" | grep -q 'OVERRUN 1'; then
    echo "$(date -Iseconds) poll #$n started $t0 ended $t1 ($ns)" >> $OVR
    echo "$(date -Iseconds) NOTE poll took longer than its period: $ns"
  fi
done
