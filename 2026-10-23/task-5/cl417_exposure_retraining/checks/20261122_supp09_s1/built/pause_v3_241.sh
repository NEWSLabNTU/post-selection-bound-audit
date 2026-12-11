# CL417 supplement 09 section 1: the checks shared by the precheck and the pause. This part changes and signals nothing.
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
export LC_ALL=C
H=/home/thsxw/cl417_exposure
W=$H/ctl/watch3
X=$H/mx_r2
WANT_SHA=4fa3c8299af0c74cd893be96c2b504538cd8339a3a7f7191d6cec1d2c85664b8
JOB=3011940
ENTRY=3012027

halt() { echo "STOP: $1"; echo "=== end"; exit "$2"; }
# fields after "pid (comm) ": 1 state, 2 ppid, 3 pgrp, 4 session, 20 starttime
pf() { sed 's/^.*) //' "/proc/$1/stat" 2>/dev/null | cut -d' ' -f"$2"; }
arg_is() { tr '\0' '\n' < "/proc/$1/cmdline" 2>/dev/null | grep -qx "$2"; }

echo "=== 1 watcher identity"
[ "$(grep -c '"event": "watch_start"' $W/watch.log)" = 1 ] || halt "watch.log does not hold exactly one watch_start" 3
WP=$(grep '"event": "watch_start"' $W/watch.log | sed -n 's/.*"pid": \([0-9][0-9]*\).*/\1/p')
case "$WP" in ''|*[!0-9]*) halt "no PID in watch.log" 3;; esac
echo "pid_from_log=$WP pid_from_file=$(cat $W/watch.pid)"
[ "$WP" = "$(cat $W/watch.pid)" ] || halt "the log and watch.pid disagree" 3
[ -d /proc/$WP ] || halt "watcher process not present" 3
echo "cmdline=$(tr '\0' ' ' < /proc/$WP/cmdline)"
echo "owner=$(stat -c %U /proc/$WP)"
[ "$(stat -c %U /proc/$WP)" = thsxw ] || halt "owner is not thsxw" 3
arg_is $WP "$W/watch_241_v3.py" || halt "command line does not name watch_241_v3.py" 3
got=$(sha256sum < $W/watch_241_v3.py | cut -c1-64)
echo "watcher_sha=$got"
[ "$got" = "$WANT_SHA" ] || halt "watcher SHA differs" 3
WST=$(pf $WP 20); WPG=$(pf $WP 3); WSID=$(pf $WP 4)
echo "watcher ppid=$(pf $WP 2) pgrp=$WPG session=$WSID starttime=$WST"
grep -E '^Sig(Ign|Cgt|Blk)' /proc/$WP/status

echo "=== 2 M_X does not depend on the watcher"
[ "$(stat -c %U /proc/$JOB 2>/dev/null)" = thsxw ] && arg_is $JOB "$X/code/job_formal_local.py" || halt "M_X job identity" 3
[ "$(stat -c %U /proc/$ENTRY 2>/dev/null)" = thsxw ] && arg_is $ENTRY "$X/code/train_entry.py" || halt "M_X entry identity" 3
JST=$(pf $JOB 20); EST=$(pf $ENTRY 20)
n=0
for q in $(printf '%s\n' $JOB $ENTRY $(pgrep -u thsxw -f "$X/code") | sort -un); do
  if [ ! -d /proc/$q ]; then
    case $q in $JOB|$ENTRY) halt "M_X main process $q vanished during the check" 3;; *) continue;; esac
  fi
  g=$(pf $q 3); s=$(pf $q 4); chain=$q; a=$q
  while :; do
    a=$(pf $a 2)
    case "$a" in ''|0) break;; esac
    chain="$chain<-$a"
    [ "$a" = "$WP" ] && halt "process $q descends from the watcher ($chain)" 4
    [ "$a" = 1 ] && break
  done
  echo "mx pid=$q pgrp=$g session=$s starttime=$(pf $q 20) ancestry=$chain"
  [ "$g" = "$WPG" ] && halt "process $q is in the watcher's process group" 4
  [ "$s" = "$WSID" ] && halt "process $q is in the watcher's session" 4
  n=$((n+1))
done
echo "mx_processes_compared=$n"
kids=$(pgrep -P $WP | wc -l)
echo "watcher_children=$kids"
echo "watcher_group_members=$(pgrep -g $WPG | tr '\n' ' ')"
echo "watcher_session_members=$(pgrep -s $WSID | tr '\n' ' ')"
[ "$kids" = 0 ] || halt "the watcher has children; stopping it could leave a run unattended" 4
grep -q '"phase": "waiting_mx_end"' $W/state.json || halt "the watcher is no longer waiting for M_X" 4
[ ! -e $X/code/job/terminal.json ] || halt "M_X already has an end record" 4
SL=$(find $X/runtime -name step_log_rank0.jsonl | head -n 1)
S0=$(wc -l < "$SL")
echo "steps_before=$S0 step_log_age_s=$(( $(date +%s) - $(stat -c %Y "$SL") ))"

watcher_same() { [ "$(stat -c %U /proc/$WP 2>/dev/null)" = thsxw ] && [ "$(pf $WP 20)" = "$WST" ] && arg_is $WP "$W/watch_241_v3.py"; }
watcher_gone() { [ ! -d /proc/$WP ] || [ "$(pf $WP 20)" != "$WST" ]; }
mx_same() { [ "$(pf $JOB 20)" = "$JST" ] && [ "$(pf $ENTRY 20)" = "$EST" ] && [ ! -e $X/code/job/terminal.json ]; }
step_count() { wc -l < "$SL"; }
after_report() {
  echo "watch_processes_left=$(pgrep -u thsxw -f 'watch_241' | wc -l)"
  echo "crontab_lines_naming_cl417_or_watcher=$(crontab -l 2>/dev/null | grep -cE 'cl417|watch_241')"
  echo "alerts=$(find $W -maxdepth 1 -name 'ALERT*' | wc -l)"
  echo "my_r2_entries=$(ls $H/my_r2 | tr '\n' ' ')"
  echo "smoke_entries=$(ls $H/smoke | tr '\n' ' ')"
  cat $W/state.json; echo
  cat $W/watch.log
}
echo "=== 3 one TERM to the watcher PID only"
watcher_same || halt "watcher changed before the TERM; nothing sent" 3
p=$WP
echo "term_at=$(date -Iseconds) pid=$p"
kill -TERM "$p" || halt "the TERM was not accepted" 5
echo "term_sent=1"
i=0
while ! watcher_gone; do
  i=$((i+1))
  [ $i -ge 30 ] && halt "watcher still present 30 s after the TERM; nothing more sent" 6
  sleep 1
done
echo "watcher_gone=1 after_s=$i at=$(date -Iseconds)"
echo "=== 4 M_X after the TERM"
mx_same || halt "M_X identity changed or an end record appeared" 7
S1=$(step_count)
i=0
while :; do
  sleep 5
  S2=$(step_count)
  [ "$S2" -gt "$S1" ] && break
  i=$((i+1))
  [ $i -ge 48 ] && halt "step log did not advance in 240 s" 8
done
mx_same || halt "M_X identity changed while the step log was read" 7
echo "mx_alive=1 steps_before=$S0 steps_after_term=$S1 steps_later=$S2 at=$(date -Iseconds)"
after_report
echo "PAUSE_PASS"
echo "=== end"
