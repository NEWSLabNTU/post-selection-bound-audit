# Local rehearsal of part_end_term.sh on stubs. The signal builtin is replaced by a function in every case: no signal is sent.
# Expected outcomes are written here, before the run.
D=$(cd "$(dirname "$0")" && pwd)
pass=0; fail=0
one() {  # case, expected rc, expected stub-call count, expected marker
  out=$(
    case_name=$1; WP=999999; JOB=1; ENTRY=2; S0=100; sent=0; n=100
    halt() { echo "STOP: $1"; exit "$2"; }
    kill() { echo "STUB_CALL $*"; [ "$case_name" = refused ] && return 1; sent=1; }
    sleep() { [ "$case_name" = steps_stuck ] || n=$((n+1)); }
    watcher_same() { [ "$case_name" != changed ]; }
    watcher_gone() { [ "$case_name" != survives ] && [ "$sent" = 1 ]; }
    mx_same() { [ "$case_name" != mx_died ]; }
    step_count() { echo "$n"; }
    after_report() { echo "stub report"; }
    . "$D/part_end_term.sh"
  )
  rc=$?
  calls=$(printf '%s\n' "$out" | grep -c '^STUB_CALL -TERM 999999$')
  all_calls=$(printf '%s\n' "$out" | grep -c '^STUB_CALL')
  if [ "$rc" = "$2" ] && [ "$calls" = "$3" ] && [ "$all_calls" = "$3" ] && printf '%s\n' "$out" | grep -qF "$4"; then
    pass=$((pass+1)); r=PASS
  else
    fail=$((fail+1)); r=FAIL
  fi
  echo "### case=$1 expected_rc=$2 rc=$rc expected_calls=$3 calls=$all_calls expected_text=$4 result=$r"
  printf '%s\n' "$out"
}
one success     0 1 PAUSE_PASS
one changed     3 0 "nothing sent"
one refused     5 1 "not accepted"
one survives    6 1 "still present"
one mx_died     7 1 "identity changed"
one steps_stuck 8 1 "did not advance"
echo "REHEARSAL pass=$pass fail=$fail"
[ "$fail" = 0 ]
