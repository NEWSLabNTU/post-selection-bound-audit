#!/bin/bash
# CL800 local poll loop (dispatch r2 section 3 step 4).  One read-only remote/s800_poll.sh call per round through the
# SSH wrapper, judged locally by tools/judge_poll.py; new ended tries go to the access log; prints one status line per
# round and ALERT lines; exits 3 on a stop verdict, 4 when driver_rc.txt is 0.  Never signals anything.
# Interval: judge's NEXT (60 s in the attended identity phase from the second `system` mark, else 300 s; 1800 s after
# the identity phase), counted after a poll finishes, so polls are never closer than 60 s ("至多每 60 s 一次").
# No time limit of its own: it runs until a stop or done verdict; an SSH failure is retried after 60 s and printed.
T5=/d/Codex/2026-10-23/task-5
T5W="D:/Codex/2026-10-23/task-5"
X=$T5/cl800_cl739_real_run_dispatch/exec
W=$T5/cl131_post_seed2_tools/phase_b
STATE=$X/records/judge_state.json
mkdir -p $X/records/judge $X/records/after
while true; do
  out=$(cd $W && python ssh_log.py 10.4.42.241 --script "$T5W/cl800_cl739_real_run_dispatch/exec/remote/s800_poll.sh" --timeout 300 2>&1)
  n=$(echo "$out" | grep -o '\[ssh_log\] #[0-9]*' | tail -1 | tr -dc 0-9)
  so=$W/ssh_log/${n}_10.4.42.241/stdout.txt
  if [ -z "$n" ] || [ ! -f "$so" ]; then
    echo "$(date -Iseconds) POLL_FAILED $(echo "$out" | tail -2 | tr '\n' ' ' | cut -c1-200); retry in 60 s"
    sleep 60
    continue
  fi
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
  sleep "${nx:-60}"
done
