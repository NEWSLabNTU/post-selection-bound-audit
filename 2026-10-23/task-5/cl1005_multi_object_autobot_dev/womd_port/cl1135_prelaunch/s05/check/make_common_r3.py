"""src/wmo_start_common.sh.in (r3) from the r2 template: every replaced passage must be there exactly once."""
t = open('../s01/src_r2/wmo_start_common.sh.in', encoding='utf-8').read()


def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)


def cut(a, z, b):                                            # from a (included) to z (excluded)
    global t
    assert t.count(a) == 1 and t.count(z) == 1, (a, z)
    i, j = t.index(a), t.index(z)
    assert i < j
    t = t[:i] + b + t[j:]


r('cl1135/s02/', 'cl1135/s05/')
r('(supplement CL1142, P-4 to P-7).\n', '(supplement CL1142, P-4 to P-7; dispatch CL1164, P-5 to P-7).\n')
r('EV=${WMO_EV:-}\n', 'EV=                                                    # set by this file only, never taken from the environment\n')
cut('wmo_begin() {', 'wmo_before() {', r'''wmo_identity() {                                       # the one run this call is about; the evidence program reads it
  printf '{"mode": "%s", "run_dir": "%s", "run_root": "%s", "config": "%s", "config_sha256": "%s", "release": "%s", "release_sha256": "%s", "shared_log_start_line_sha256": "%s", "caller": "%s", "caller_sha256": "%s", "common_sha256": "%s", "evidence_program_sha256": "%s"}\n' \
    "$MODE" "$RUN_DIR" "$ROOT" "$CONFIG" "$CONFIG_SHA" "$REL" "$REL_SHA" "$LINE_SHA" "$ME" "$(sha256sum "$ME" | cut -c1-64)" "$(sha256sum "$COMMON" | cut -c1-64)" "$EVID_SHA"
}
wmo_claim() { ( set -C; echo "$1 $(date -Iseconds)" > "$EV/CLAIM" ) 2>/dev/null; }   # exclusive: one side gets the folder, once

wmo_folder() {                                         # the evidence folder of this call; sets EV and TOKEN
  local out=$LAUNCH/$(date +%Y%m%dT%H%M%S)
  mkdir -p "$LAUNCH" && mkdir "$out" || wmo_no "evidence folder not created"
  EV=$out
  TOKEN=$(head -c 32 /dev/urandom | sha256sum | cut -c1-64)
  echo "caller $ME $(sha256sum "$ME" | cut -c1-64) release $REL_SHA start_line $LINE_SHA $(date -Iseconds)" > "$EV/CALL.txt" &&
    wmo_identity > "$EV/RUN.json" && printf %s "$TOKEN" | sha256sum | cut -c1-64 > "$EV/TOKEN_SHA256" || wmo_no "evidence folder not written"
}

wmo_inside() {                                         # $1 folder, $2 token: only the folder the outer call has just made, and only once
  [[ $1 == "$LAUNCH"/* && ${1#"$LAUNCH"/} =~ ^[0-9]{8}T[0-9]{6}$ && $2 =~ ^[0-9a-f]{64}$ ]] || wmo_no "inner call: not a folder of this launcher"
  [ -d "$1" ] && [ ! -L "$1" ] || wmo_no "inner call: evidence folder absent"
  [ "$(LC_ALL=C ls -A "$1" | tr '\n' ' ')" = "CALL.txt RUN.json TOKEN_SHA256 " ] || wmo_no "inner call: the evidence folder is not a new one"
  [ "$(cat "$1/TOKEN_SHA256")" = "$(printf %s "$2" | sha256sum | cut -c1-64)" ] || wmo_no "inner call: token"
  [ "$(cat "$1/RUN.json")" = "$(wmo_identity)" ] || wmo_no "inner call: the folder belongs to another call"
  EV=$1
  wmo_claim inner || { EV=; wmo_no "inner call: the evidence folder is already claimed"; }
  trap '' HUP INT QUIT TSTP                            # a lost terminal or a key pressed in it must not end or stop the one run
  : > "$EV/console.log"; : > "$EV/stderr.log"; : > "$EV/DURING.txt"
  tail -q -n +1 -f --pid=$$ "$EV/console.log" "$EV/stderr.log" "$EV/DURING.txt" 2>/dev/null &   # the only writer to the terminal
  exec < /dev/null >> "$EV/console.log" 2>&1           # from here on nothing of the run writes to the terminal
}

wmo_begin() {                                          # arguments; first call: open the session, read back, leave
  ME=$(readlink -f "$0")
  [ -z "${WMO_EV+x}" ] || wmo_no "WMO_EV is set in the environment: no evidence folder is taken from there"
  local folder= token= i
  if [ "${1:-}" = --inner ]; then
    [ $# -eq 6 ] || wmo_no "inner call: arguments"
    folder=$2; token=$3; shift 3
  fi
  [ $# -eq 3 ] || wmo_no "three arguments are needed: release path, its sha256, sha256 of the shared log's start line (got $#)"
  REL=$1; REL_SHA=$2; LINE_SHA=$3
  [[ $REL =~ ^/home/thsxw/cl131/cl1005_multiobj/womd/[A-Za-z0-9_./-]+$ ]] || wmo_no "release path"
  [[ $REL_SHA =~ ^[0-9a-f]{64}$ && $LINE_SHA =~ ^[0-9a-f]{64}$ ]] || wmo_no "a digest is not 64 hex characters"
  [ -z "$folder" ] || wmo_inside "$folder" "$token"
  [ -f "$REL" ] || wmo_no "release file absent"
  [ "$(sha256sum "$REL" | cut -c1-64)" = "$REL_SHA" ] || wmo_no "release digest differs"
  [ "$(sha256sum "$EVID" | cut -c1-64)" = "$EVID_SHA" ] || wmo_no "evidence program digest differs"
  [ "$(hostname)" = newslab-server-241 ] || wmo_no "wrong host"
  [ -z "$folder" ] || return 0
  wmo_gate
  tmux has-session -t "=$SESSION" 2>/dev/null && wmo_no "tmux session exists: $SESSION"
  wmo_folder
  if tmux new-session -d -s "$SESSION" "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $ME --inner $EV $TOKEN $REL $REL_SHA $LINE_SHA"; then
    for i in $(seq 1 60); do
      [ -s "$EV/REFUSED.txt" ] && { cat "$EV/REFUSED.txt"; exit 3; }
      [ -s "$EV/PROCESS.txt" ] && [ -s "$ROOT/run/EVENTS.jsonl" ] && break
      [ -e "$EV/EXIT" ] && break
      sleep 2
    done
  fi
  wmo_claim outer && wmo_no "the session did not take the evidence folder; it is closed now and no later start can use it"
  echo "session: $SESSION"; echo "evidence: $EV"; echo "run folder: $RUN_DIR"
  echo "label process: $(cat "$EV/PROCESS.txt" 2>/dev/null)"
  echo "first log line: $(head -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null)"
  if [ ! -e "$EV/EXIT" ] && [ -s "$ROOT/run/EVENTS.jsonl" ] && wmo_is_label "$(cat "$EV/PID" 2>/dev/null)" > /dev/null; then echo STARTED; exit 0; fi
  echo "NOT CONFIRMED: do not start again, look first.  exit file: $(cat "$EV/EXIT" 2>/dev/null)"; tail -3 "$EV/stdout.log" "$EV/stderr.log" 2>/dev/null
  exit 4
}

''')
i = t.index('wmo_watch() {')
t = t[:i] + r'''wmo_watch() {                                          # $1: pid of the label process, a child of this shell
  local pid=$1 rc i loop p= why=
  echo "$pid" > "$EV/PID"
  for i in $(seq 1 100); do p=$(wmo_is_label "$pid") && break; sleep 0.1; done
  echo "$p" > "$EV/PROCESS.txt"; echo "$p"
  ( while :; do                                        # at least one sample, also of a process that leaves at once
      wmo_card
      echo "last_event $(tail -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null | grep -o '"time": "[^"]*"' || echo none)"
      { [ -e "$EV/EXIT" ] || [ ! -d "/proc/$pid" ]; } && break
      for i in $(seq 1 $SAMPLE_SECONDS); do { [ -e "$EV/EXIT" ] || [ ! -d "/proc/$pid" ]; } && break; sleep 1; done
    done ) >> "$EV/DURING.txt" 2>&1 &
  loop=$!
  wait "$pid"; rc=$?
  echo "rc=$rc signal=$([ $rc -gt 128 ] && echo $((rc - 128)) || echo none) ended=$(date -Iseconds)" > "$EV/EXIT" || why="$why exit-file"
  /usr/bin/python3 -I -S -B "$EVID" post "$EV" "$RUN_DIR" $rc || why="$why post:$?"      # before the card is read: that reading can hang
  { wmo_card; wmo_room; } > "$EV/AFTER.txt"
  wait $loop
  /usr/bin/python3 -I -S -B "$EVID" check "$EV" > "$EV/EVIDENCE_CHECK.txt" 2>&1 || why="$why check:$?"
  cat "$EV/EXIT"; tail -1 "$EV/EVIDENCE_CHECK.txt"
  if [ -z "$why" ] && [ "$(tail -1 "$EV/EVIDENCE_CHECK.txt")" = "EVIDENCE COMPLETE" ]; then echo "$(date -Iseconds)" > "$EV/COMPLETE"
  else echo "$(date -Iseconds) failed:$why" > "$EV/EVIDENCE_INCOMPLETE"; fi
}
'''
open('src/wmo_start_common.sh.in', 'x', encoding='utf-8', newline='\n').write(t)
