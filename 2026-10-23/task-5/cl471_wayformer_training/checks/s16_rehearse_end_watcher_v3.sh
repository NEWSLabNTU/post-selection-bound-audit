#!/usr/bin/env bash
# CL543 R5: rehearsal of s16_end_watcher_v3.sh on a local stand-in (a script in a new records directory that sleeps and has a child).
# usage: bash checks/s16_rehearse_end_watcher_v3.sh NEW_DIR_NAME_UNDER_records
# Expectations, fixed here: five wrong identities are refused (3) and end nothing; inspect is 0 and ends nothing; end is 0, ends the
# stand-in and its children, and leaves the bystander alive.  Its processes are only this rehearsal's own.
H="$(cd "$(dirname "$0")/.." && pwd)"
D="$H/records/$1"
mkdir "$D" || exit 2
cat > "$D/standin.sh" <<'EOS'
( sleep 2999; : ) &
while true; do sleep 2998; done
EOS
cd "$D" || exit 2
bash standin.sh launch home > /dev/null 2>&1 < /dev/null &
P=$!
sleep 3000 > /dev/null 2>&1 < /dev/null &
BY=$!
BY_TICKS=$(awk '{print $22}' "/proc/$BY/stat")
sleep 1.5
WIN=$(cat "/proc/$P/winpid")
T0=$(date -Iseconds -d "@$(( $(date +%s) - 1 ))")
LATER=$(date -Iseconds -d "@$(( $(date +%s) + 3600 ))")
E="$H/checks/s16_end_watcher_v3.sh"
bad=0
n=0
check() {  # name, expected rc, expected last word, alive after (yes|no), then the arguments
  local name=$1 rc=$2 word=$3 alive=$4 out got last a b
  shift 4
  out=$(bash "$E" "$@" 2>&1)
  got=$?
  last=$(printf '%s\n' "$out" | tail -n 1)
  a=no
  [ -d "/proc/$P" ] && a=yes
  b=no
  [ -d "/proc/$BY" ] && b=yes
  n=$((n + 1))
  if [ "$got" = "$rc" ] && [ "${last%% *}" = "$word" ] && [ "$a" = "$alive" ] && [ "$b" = yes ]; then r=OK; else r=DIFF; bad=$((bad + 1)); fi
  echo "$r $name rc=$got/$rc alive=$a/$alive bystander=$b | $last"
}
check wrong_winpid 3 REFUSED yes end "$P" 1 standin.sh "launch home" "$T0" "$LATER" "$D"
check wrong_args 3 REFUSED yes end "$P" "$WIN" standin.sh "launch" "$T0" "$LATER" "$D"
check wrong_dir 3 REFUSED yes end "$P" "$WIN" standin.sh "launch home" "$T0" "$LATER" "$H"
check wrong_start 3 REFUSED yes end "$P" "$WIN" standin.sh "launch home" "2026-11-22T10:00:00+08:00" "$LATER" "$D"
check after_limit 3 REFUSED yes end "$P" "$WIN" standin.sh "launch home" "$T0" "2026-11-22T10:00:00+08:00" "$D"
check inspect 0 IDENTITY_OK yes inspect "$P" "$WIN" standin.sh "launch home" "$T0" "$LATER" "$D"
kids=$(for d in /proc/[0-9]*; do [ "$(cat "$d/ppid" 2> /dev/null)" = "$P" ] && echo "${d##*/}"; done)
check end 0 ENDED no end "$P" "$WIN" standin.sh "launch home" "$T0" "$LATER" "$D"
n=$((n + 1))
left=
for k in $kids; do [ -d "/proc/$k" ] && left="$left $k"; done
if [ "$(printf '%s\n' "$kids" | grep -c .)" -ge 2 ] && [ -z "$left" ]; then echo "OK children_gone children=[$(echo $kids)]"; else echo "DIFF children_gone children=[$(echo $kids)] left=[$left]"; bad=$((bad + 1)); fi
[ -d "/proc/$BY" ] && [ "$(awk '{print $22}' "/proc/$BY/stat")" = "$BY_TICKS" ] && kill -TERM "$BY"
echo "END_WATCHER_REHEARSAL items=$n differences=$bad"
[ "$bad" = 0 ]
