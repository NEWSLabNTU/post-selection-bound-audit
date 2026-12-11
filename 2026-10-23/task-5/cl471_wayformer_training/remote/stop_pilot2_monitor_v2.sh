# CL528 package, R4: let our own leftover CL465 monitor end by its own design.  NOT to be sent before the reviewer approves this file's SHA.
#   python remote/ssh142.py 10.2.15.142 --script remote/stop_pilot2_monitor_v2.sh --timeout 120
# Sends no signal.  Creates one file, the script's own stop file; the monitor loop tests it every 30 s and returns, then the parent
# touches that file, appends ALL_DONE_DUAL to its own log and exits (run_dual.sh lines 7, 16-18).
# Read the printed word and the logged remote rc:
#   0 PILOT_MONITOR_ENDED  3 PILOT_STOP_REFUSED (nothing changed)  4 PILOT_STOP_UNCONFIRMED (file created; look read-only)
P=/tmp3/thsxw_wf/pilot2
S=$P/code/run_dual.sh
S_SHA=164ab73c56b2c4f0a60182be991edebe71a6080c75f886fb0dd2d6421d1edb7b
MAIN_PID=2562641
LOOP_PID=2562650
STOP=$P/stop_mon_dual

refuse() { echo "PILOT_STOP_REFUSED $*"; exit 3; }
unconfirmed() { echo "PILOT_STOP_UNCONFIRMED $*"; exit 4; }

roots() {  # pattern -> matches whose parent is not itself a match (the loop's short-lived subshells share its command line)
  local pids p pp
  pids=" $(echo $(pgrep -u thsxw -f "$1")) "
  for p in $pids; do
    pp=$(awk '{print $4}' "/proc/$p/stat" 2> /dev/null)
    if [ -z "$pp" ]; then continue; fi
    case "$pids" in
      *" $pp "*) ;;
      *) echo "$p" ;;
    esac
  done
}

main() {
  set -u -o pipefail -C
  nvidia-smi -L > /dev/null || refuse "nvidia-smi"
  echo "PILOT_STOP_STEP $(date -Iseconds)"
  local pid i
  [ -f "$S" ] && [ "$(sha256sum < "$S" | cut -c1-64)" = "$S_SHA" ] || refuse "the script's bytes differ"
  [ "$(roots '[p]ilot2/code/run_dual[.]sh')" = "$MAIN_PID" ] && test -d "/proc/$LOOP_PID" || refuse "not exactly the recorded script and its loop"
  for pid in "$MAIN_PID" "$LOOP_PID"; do
    [ "$(stat -c %U "/proc/$pid")" = thsxw ] || refuse "pid $pid is not ours"
    [ "$(tr '\0' ' ' < "/proc/$pid/cmdline")" = "bash $S " ] || refuse "command line of $pid"
    [ "$(readlink "/proc/$pid/cwd")" = "$(readlink -f "$P")" ] || refuse "working directory of $pid"
    [ "$(readlink "/proc/$pid/fd/1")" = "$(readlink -f "$P/run_dual.log")" ] || refuse "log of $pid"
  done
  [ "$(awk '{print $4}' "/proc/$LOOP_PID/stat")" = "$MAIN_PID" ] || refuse "the loop is not the child of the script"
  [ "$(pgrep -P "$MAIN_PID")" = "$LOOP_PID" ] || refuse "the script has other children"
  [ "$(pgrep -u thsxw -fc '[p]ilot_wf2[.]py')" = 0 ] || refuse "a pilot training process exists"
  [ "$(grep -c '^=== D[12]_.* end rc=0 ' "$P/run_dual.log")" = 2 ] || refuse "the two pilot runs are not both recorded as ended with rc 0"
  if [ -e "$STOP" ] || [ -L "$STOP" ]; then refuse "the stop file exists"; fi
  echo "CHECKS_OK"

  { echo "CL528 R4 $(date -Iseconds)" > "$STOP"; } || unconfirmed "the stop file could not be written"
  for i in {1..50}; do
    if ! test -d "/proc/$MAIN_PID" && ! test -d "/proc/$LOOP_PID"; then break; fi
    sleep 1
  done
  if test -d "/proc/$MAIN_PID" || test -d "/proc/$LOOP_PID"; then unconfirmed "still there after 50 s"; fi
  [ "$(tail -n 1 "$P/run_dual.log")" = ALL_DONE_DUAL ] || unconfirmed "the log does not end with ALL_DONE_DUAL"
  echo "PILOT_MONITOR_ENDED $(date -Iseconds)"
}

main "$@"
