#!/usr/bin/env bash
# CL447 watch v8: every command of RUNBOOK_v4b, with literal paths and new output files (review: ruling-9..12, critic-01, -02).
#   release   <watch output> <S>                 the one release attempt for EVENT poll S
#   second    <watch output> <S>                 CL545: the one query, then the one second attempt
#   start     <S of the release | second:S>      first start and every restart
#   poststart <S of the release | second:S> <S before this start> <v8 output>   checks on the first judged poll of this start
#   receipts  <S> <S of the last round checked> [<saved fetch of 0020>]         every PASS new between the two polls
#   exit2     <S>                                the two judgements the watch skips at DRIVER_GONE
set -u
set -C
B=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N32/t/b
T5=D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/records/watch_v8/t5/N32/t
GITBASH="C:/Program Files/Git/usr/bin/bash.exe"
R=$B/records/watch_v8
C=$B/code/watch_v8
PINS=$R/pins_v3.sha256
RAW=$B/raw/watch_v3g_v7
CLLOG=$T5/cl471_wayformer_training/raw/pipeline_local.log
cd "$B" || exit 8
NOW_PINS=$(sha256sum < "$PINS" | cut -d' ' -f1)
grep -qxF "ENABLED $NOW_PINS" "$R/pins_v3.enabled" 2>/dev/null || { echo "STEP_REFUSED pins_v3 is not enabled"; exit 8; }
rec() { case "$1" in second:*) echo "$R/event2_${1#second:}" ;; *) echo "$R/event_$1" ;; esac; }
case "${1:?}" in
release)
  OUT=$R/event_${3:?}.txt
  [ -e "$OUT" ] && { echo "STEP_REFUSED $OUT exists"; exit 8; }
  python -B "$C/release_v8_v3.py" "$B" "$T5" "$GITBASH" "${2:?}" "$PINS" "$R/event_$3" > "$OUT" 2>&1
  RC=$?; echo "release rc=$RC $OUT"; tail -1 "$OUT"; exit $RC ;;
second)
  W=${2:?}; S=${3:?}; G=$R/second_gate_$S.txt; Q=$R/query2_$S; OUT=$R/event2_$S.txt
  for f in "$G" "$Q.txt" "$Q.err" "$OUT"; do [ -e "$f" ] && { echo "STEP_REFUSED $f exists"; exit 8; }; done
  python -B "$C/second_gate_v2.py" "$B" "$S" "$PINS" > "$G" 2>&1 || { echo "SECOND_REFUSED before the query $G"; tail -1 "$G"; exit 1; }
  python -B "$B/substitute_query.py" 10.4.42.243 --script "$C/d243_write_to_expect_v2.sh" --timeout 120 > "$Q.txt" 2> "$Q.err"
  python -B "$C/release_v8_v4b.py" "$B" "$T5" "$GITBASH" "$W" "$PINS" "$R/event2_$S" > "$OUT" 2>&1
  RC=$?; echo "second rc=$RC $OUT"; tail -1 "$OUT"; exit $RC ;;
start)
  E=$(rec "${2:?}")
  bash "$C/start_v8_v2.sh" "$B" "$E.txt" "$E/release.sha256" "$PINS"; exit $? ;;
poststart)
  E=$(rec "${2:?}"); AFTER=${3:?}; W=${4:?}
  ENDED=$(tr -d '\r' < "$W" | sed -n 's/^exit \([0-9][0-9]*\)$/\1/p' | tail -1)
  P=; LAST=
  for f in "$RAW"/state_*.source; do
    s=${f%.source}; t=${s##*/state_}
    if [[ "$t" > "$AFTER" ]]; then
      [ -n "$P" ] && continue
      grep -q ' rc=0 ' "$f" || { echo "ROUND_NOT_JUDGED $t"; continue; }
      grep -q '=== progress' "$s.txt" 2>/dev/null || continue
      if [ -e "$s.cases_new" ] || [ -n "$ENDED" ]; then P=$s; fi
    elif [ -e "$s.cases_new" ]; then
      LAST=$s
    fi
  done
  [ -n "$P" ] && [ -n "$LAST" ] || { echo "NOT_READY_YET no judged poll after $AFTER"; exit 3; }
  T=${P##*/state_}
  python -B "$C/check_start_v5.py" "$B" "$T5" "$PINS" "$E/release.sha256" "$E.txt" "$P" "$W" > "$R/poststart_${T}_check.txt" 2>&1
  A=$?
  python -B "$C/first_poll_v3.py" "$P" "$LAST" "$CLLOG" "${ENDED:-running}" "$B/code/watch_v6/relay_cases_v1.py" > "$R/poststart_${T}_first_poll.txt" 2>&1
  Z=$?
  echo "poststart poll=$T check_rc=$A first_poll_rc=$Z"
  [ "$A" = 0 ] && [ "$Z" = 0 ]; exit $? ;;
receipts)
  S=${2:?}; PREV=${3:?}; EXTRA=${4:-}; N=$R/receipts_$S
  [ -n "$EXTRA" ] && N=${N}_extra
  [ -e "$N.txt" ] && { echo "STEP_REFUSED $N.txt exists"; exit 8; }
  if [ -n "$EXTRA" ]; then
    python -B "$C/check_receipts_v2.py" "$B" "$RAW/state_$S" "$RAW/state_$PREV" "$N" "$EXTRA" > "$N.txt" 2>&1
  else
    python -B "$C/check_receipts_v2.py" "$B" "$RAW/state_$S" "$RAW/state_$PREV" "$N" > "$N.txt" 2>&1
  fi
  RC=$?; echo "receipts rc=$RC $N.txt"; tail -1 "$N.txt"; exit $RC ;;
exit2)
  S=${2:?}; N=$R/exit2_$S
  python -B "$B/code/watch_flags_v2.py" "$RAW/state_$S.txt" > "${N}_flags.txt" || exit 1
  python -B "$B/code/watch_v6/relay_cases_v1.py" "$RAW/state_$S.txt" "$RAW/state_$S.b64" "$CLLOG" > "${N}_cases.txt" || exit 1
  echo "computed after the poll, by the unchanged scripts: ${N}_flags.txt ${N}_cases.txt"; exit 0 ;;
*)
  echo "STEP_REFUSED unknown step"; exit 8 ;;
esac
