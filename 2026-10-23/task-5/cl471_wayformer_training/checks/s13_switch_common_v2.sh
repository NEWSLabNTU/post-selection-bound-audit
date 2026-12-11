# ---- common part (checks/s13_switch_common_v2.sh), identical in every script of the CL528 package that uses it ----
# Each condition returns non-zero and sets WHY; an unreadable or failing probe counts as "not met".
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf
R=$T/formal_v3_2
L=$T/repack/lzf
MK=$T/repack/markers
XM=$T/xfer/markers
LOGS=$T/formal_logs
PY=/home/thsxw/cl464/venv310/bin/python
REPACK=$T/cl471/code/repack_daemon.sh
HOLD=$MK/HOLD_CL522.running
OLDLOG=$LOGS/formal_daemon_v3_1.log
NEWLOG=$LOGS/formal_daemon_v3_2.log
HOLD_SHA=@HOLD_SHA@
STATE_SHA=@STATE_SHA@
ACC_NAME=@ACC_NAME@
ACC_SHA=@ACC_SHA@
REPACK_SHA=@REPACK_SHA@
TMP3_BASE=@TMP3_BASE@
TMP3_PER_BATCH=@TMP3_PER_BATCH@
WHY=

fail() { WHY="$*"; return 1; }

absent() {
  local p
  for p in "$@"; do
    if [ -e "$p" ] || [ -L "$p" ]; then fail "exists: $p"; return 1; fi
  done
}

same() {  # path, sha: a regular file (not a link) with these bytes
  local h
  if [ ! -f "$1" ] || [ -L "$1" ]; then fail "not a regular file: $1"; return 1; fi
  h=$(sha256sum < "$1" | cut -c1-64) || { fail "cannot read: $1"; return 1; }
  [ "$h" = "$2" ] || fail "other bytes: $1"
}

nprocs() {  # prints how many of our processes match; anything unexpected prints "error"
  local n rc
  n=$(pgrep -u thsxw -fc "$1")
  rc=$?
  if [ "$rc" -le 1 ] && [[ $n =~ ^[0-9]+$ ]]; then echo "$n"; else echo error; fi
}

roots() {  # pattern -> our matching processes whose parent is not itself a match, one per line; "error" if that cannot be read
  local pids rc p pp
  pids=$(pgrep -u thsxw -f "$1")
  rc=$?
  if [ "$rc" -gt 1 ]; then echo error; return; fi
  pids=" $(echo $pids) "
  for p in $pids; do
    pp=$(awk '{print $4}' "/proc/$p/stat" 2> /dev/null)
    if [ -z "$pp" ]; then continue; fi  # gone since it was listed (a short-lived child)
    case "$pids" in
      *" $pp "*) ;;
      *) echo "$p" ;;
    esac
  done
}

no_daemon() {
  local n
  n=$(nprocs '[f]ormal_daemon[^ ]*[.]py')
  [ "$n" = 0 ] || fail "formal daemon processes: $n"
}

no_workers() {
  local p n
  for p in '[m]ake_frozen[^ ]*[.]py' '[m]ake_config[^ ]*[.]py' '[l]aunch_preconditions[^ ]*[.]py' '[e]ntry_launcher[.]py' '[t]rain_entry[.]py'; do
    n=$(nprocs "$p")
    [ "$n" = 0 ] || { fail "freeze, launch or training processes ($p): $n"; return 1; }
  done
}

hold_ok() {
  same "$HOLD" "$HOLD_SHA" || return 1
  absent "$L/SHA256SUMS_LZF.txt" "$L/SHA256SUMS_LZF.txt.part"
}

top_ok() {  # our directory on /tmp3 is still ours and is not a link
  [ -d "$T" ] && [ ! -L "$T" ] || { fail "not a directory: $T"; return 1; }
  [ "$(stat -c %U "$T")" = thsxw ] || { fail "not ours: $T"; return 1; }
  [ "$(stat -c %d "$T")" = "$(stat -c %d /tmp3)" ] || fail "not on the /tmp3 device: $T"
}

space_ok() {
  local n left have need
  n=$(LC_ALL=C ls -A "$MK" | grep -c '[.]ok$')
  [[ $n =~ ^[0-9]+$ ]] || { fail "cannot count .ok"; return 1; }
  left=$(( n < 20 ? 20 - n : 0 ))
  need=$(( TMP3_BASE + left * TMP3_PER_BATCH ))
  have=$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')
  [[ $have =~ ^[0-9]+$ ]] || { fail "cannot read the space of /tmp3"; return 1; }
  [ "$have" -ge "$need" ] || fail "/tmp3 has $have, the line is $need"
}

code_pins() {
  sha256sum --quiet --strict -c > /dev/null 2>&1 <<'PINS_CODE' || { fail "a pinned file under /home differs"; return 1; }
@PINS_CODE@
PINS_CODE
}

old_untouched() {  # nothing of a freeze or launch exists at the old place
  local f names
  code_pins || return 1
  same "$W/daemon_state.json" "$STATE_SHA" || return 1
  same "$W/frozen/$ACC_NAME" "$ACC_SHA" || return 1
  for f in "$W"/frozen/acceptance_*; do
    [ "$f" = "$W/frozen/$ACC_NAME" ] || { fail "another acceptance file: $f"; return 1; }
  done
  absent "$T/train" "$W/frozen/frozen_h_manifest_f20.jsonl" "$W/frozen/frozen_roots_f20.json" "$W/frozen/train_roots_f20.json" \
    "$W/frozen/FREEZE_RECORD_f20.json" || return 1
  names=$(LC_ALL=C ls -A "$W/configs" "$W/control" "$W/logs") || { fail "cannot list configs, control, logs"; return 1; }
  if [[ $names == *formal-s* ]]; then fail "files of a formal launch under $W"; return 1; fi
}

old_log_clean() {
  local rc
  [ -f "$OLDLOG" ] || { fail "no v3.1 log"; return 1; }
  grep -qF 'daemon start; state' "$OLDLOG" || { fail "v3.1 log has no start line"; return 1; }
  grep -qE 'A\(lzf sums\)=True|make_frozen|ALERT|launched|preconditions ok' "$OLDLOG"
  rc=$?
  [ "$rc" = 1 ] || fail "v3.1 log shows a freeze, launch or alert (or is unreadable)"
}

the_daemon() {  # script relative to its root, root, log -> PID; exactly one formal daemon, and it is that one
  local n list
  PID=
  list=$(roots '[f]ormal_daemon[^ ]*[.]py')
  if [ "$list" = error ]; then fail "cannot count formal daemons"; return 1; fi
  n=$(printf '%s' "$list" | grep -c .)
  [ "$n" = 1 ] || { fail "formal daemon processes: $n"; return 1; }
  PID=$list
  [[ $PID =~ ^[0-9]+$ ]] || { fail "daemon pid [$PID]"; return 1; }
  [ "$(stat -c %U "/proc/$PID")" = thsxw ] || { fail "pid $PID is not ours"; return 1; }
  [ "$(tr '\0' ' ' < "/proc/$PID/cmdline")" = "$PY -B $1 " ] || { fail "command line of $PID"; return 1; }
  [ "$(readlink "/proc/$PID/cwd")" = "$(readlink -f "$2")" ] || { fail "working directory of $PID"; return 1; }
  [ "$(readlink "/proc/$PID/fd/1")" = "$(readlink -f "$3")" ] || fail "log of $PID"
}

last_line_waiting() {  # log
  local last
  last=$(tail -n 1 "$1") || { fail "cannot read $1"; return 1; }
  case "$last" in
    *" conditions A(lzf sums)=False B(gate1)=True") ;;
    *" loop error OSError(28, "*) ;;
    *) fail "the newest log line is not that of waiting"; return 1 ;;
  esac
}

quiet() {  # pid: asleep and without a child; waits up to 20 s for such a moment
  local i s kids rc
  for i in {1..20}; do
    s=$(awk '{print $3}' "/proc/$1/stat" 2>/dev/null)
    kids=$(pgrep -P "$1")
    rc=$?
    if [ "$s" = S ] && [ "$rc" = 1 ] && [ -z "$kids" ]; then return 0; fi
    sleep 1
  done
  fail "pid $1 was never asleep without a child"
}

term_ends_it() {  # pid: SIGTERM (15) is neither ignored nor caught, so the process ends at once
  local ign cgt
  ign=$(awk '/^SigIgn:/{print $2}' "/proc/$1/status")
  cgt=$(awk '/^SigCgt:/{print $2}' "/proc/$1/status")
  [[ $ign =~ ^[0-9a-f]{16}$ && $cgt =~ ^[0-9a-f]{16}$ ]] || { fail "cannot read the signal dispositions"; return 1; }
  (( ((16#$ign | 16#$cgt) >> 14) & 1 )) && { fail "SIGTERM is ignored or caught by $1"; return 1; }
  return 0
}

new_pins() {  # dir
  ( cd "$1" 2> /dev/null && sha256sum --quiet --strict -c > /dev/null 2>&1 <<'PINS_NEW'
@PINS_NEW@
PINS_NEW
  ) || fail "a file of the new root differs: $1"
}

listing() { LC_ALL=C ls -A "$1" | grep -vx 'daemon_state.json.part' | tr '\n' ' '; }

new_root_ok() {  # dir: only the verified copies, three empty directories, all ours and closed to others
  local d
  [ -d "$1" ] && [ ! -L "$1" ] || { fail "no new root: $1"; return 1; }
  [ "$(listing "$1")" = "GATES_PASSED.json configs control daemon_state.json frozen logs refs tools " ] || { fail "unexpected entries in $1"; return 1; }
  [ "$(listing "$1/configs")" = "approved_env_exceptions_142.json gate2b_s1_pin.json " ] || { fail "unexpected entries in $1/configs"; return 1; }
  [ "$(listing "$1/refs")" = "autobot_formal-s20261007-v1.json " ] || { fail "unexpected entries in $1/refs"; return 1; }
  [ "$(listing "$1/tools")" = "formal_daemon_v3_2.py make_config_v2.py " ] || { fail "unexpected entries in $1/tools"; return 1; }
  for d in control frozen logs; do
    [ -z "$(LC_ALL=C ls -A "$1/$d")" ] || { fail "not empty: $1/$d"; return 1; }
  done
  for d in "$1" "$1/configs" "$1/control" "$1/frozen" "$1/logs" "$1/refs" "$1/tools"; do
    [ ! -L "$d" ] && [ "$(stat -c '%U %a' "$d")" = "thsxw 700" ] || { fail "owner or mode of $d"; return 1; }
  done
  new_pins "$1"
}

# The three groups of conditions of REPORT_CL471_HOME_RULING_20261122.md section 3, with the hold of CL528 added to each.
group1() {  # before TERM
  top_ok || return 1
  the_daemon tools/formal_daemon_v3_1.py "$W" "$OLDLOG" || return 1
  no_workers || return 1
  hold_ok || return 1
  old_untouched || return 1
  old_log_clean || return 1
  last_line_waiting "$OLDLOG" || return 1
  term_ends_it "$PID" || return 1
  quiet "$PID"
}

group2() {  # after the exit is confirmed
  top_ok || return 1
  no_daemon || return 1
  no_workers || return 1
  hold_ok || return 1
  old_untouched || return 1
  old_log_clean
}

group3() {  # before v3.2 starts
  group2 || return 1
  new_root_ok "$R" || return 1
  absent "$R/daemon_state.json.part" "$NEWLOG" || return 1
  space_ok
}
# ---- end of the common part ----
