# Gates, evidence and monitoring of one start of the held-out multi-object label process; from the WOMD r4 file (supplement CL1142, P-4 to P-7; dispatch CL1164, P-5 to P-7; ruling CL1174, R-1).
# Sourced by call_formal.sh and call_rehearsal.sh, which pin this file by digest and set MODE CONFIG CONFIG_SHA RUN_DIR.
# It decides once, waits for no card, sends no signal, starts nothing twice.
# Exit of a caller: 0 started and read back; 3 not started; 4 started or unclear, look first and do not start again.
set -u
umask 077
EVID=/home/thsxw/cl131/cl1005_multiobj/heldout/launch/ho_evidence.py
EVID_SHA=47eb92b1c92256566906c0226cb5570932d8c4566ff614d94efdae6a0430f170
PARENT_SHA=e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
MIN_FREE_MIB=8192
MIN_EVO_BYTES=70000000000
MIN_RAM_KB=25165824
SAMPLE_SECONDS=30
ROOT=$RUN_DIR/root
SERVER_LOG=$RUN_DIR/ACCESS_LOG_HO7B_MULTI.jsonl
LAUNCH=${RUN_DIR}_launch
SESSION=ho_$(basename "$(dirname "$RUN_DIR")")_$(basename "$RUN_DIR")
EV=                                                    # set by this file only, never taken from the environment

smi() { /usr/bin/nvidia-smi "$@"; }

wmo_no() {                                             # refusal: reason on the terminal and in a file, nothing started
  echo "NOT STARTED: $*"
  if [ -n "$EV" ] && [ -d "$EV" ]; then echo "$(date -Iseconds) NOT STARTED: $*" > "$EV/REFUSED.txt"
  else mkdir -p "$LAUNCH" && echo "$(date -Iseconds) NOT STARTED: $*" >> "$LAUNCH/REFUSALS.txt"; fi
  exit 3
}

wmo_card() {                                           # one reading of GPU 0; a failed reading is written as failed
  local x rc p m
  echo "sample $(date -Iseconds)"
  x=$(smi --query-gpu=memory.free,memory.used --format=csv,noheader,nounits -i 0 2>&1); rc=$?
  if [ $rc -eq 0 ] && [[ $x =~ ^([0-9]+),\ ([0-9]+)$ ]]; then echo "gpu0 free_mib=${BASH_REMATCH[1]} used_mib=${BASH_REMATCH[2]}"; else echo "SAMPLE FAILED memory rc=$rc raw=[$x]"; fi
  x=$(smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits -i 0 2>&1); rc=$?
  if [ $rc -ne 0 ]; then echo "SAMPLE FAILED processes rc=$rc raw=[$x]"
  elif [ -z "$x" ]; then echo "processes: none, reading ok"
  else while IFS= read -r m; do
      if [[ $m =~ ^([0-9]+),\ ([0-9]+)$ ]]; then p=$(ps -o user:20= -p "${BASH_REMATCH[1]}" 2>/dev/null | tr -d ' '); echo "pid=${BASH_REMATCH[1]} user=${p:-gone} used_mib=${BASH_REMATCH[2]}"
      else echo "SAMPLE FAILED process row raw=[$m]"; fi
    done <<< "$x"; fi
}
wmo_room() {
  local d
  for d in /mnt/evo "$(dirname "$RUN_DIR")"; do echo "disk $d $(df -B1 --output=avail "$d" | tail -1 | tr -d ' ')"; done
  echo "ram_available_kb $(awk '/^MemAvailable:/{print $2}' /proc/meminfo)"
}

wmo_gate() {                                           # called by the caller on the line before the start
  local f e r
  { [ -e "$ROOT" ] || [ -L "$ROOT" ]; } && wmo_no "run root exists: $ROOT"
  { [ -L "$SERVER_LOG" ] || [ -s "$SERVER_LOG" ]; } && wmo_no "server-side access log already has content: $SERVER_LOG"
  f=$(smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0 2>/dev/null) || wmo_no "free memory of GPU 0 not readable"
  [[ $f =~ ^[0-9]+$ ]] || wmo_no "free memory of GPU 0 not readable: [$f]"
  [ "$f" -ge "$MIN_FREE_MIB" ] || wmo_no "GPU 0 has $f MiB free, the gate is $MIN_FREE_MIB MiB"
  e=$(df -B1 --output=avail /mnt/evo 2>/dev/null | tail -1 | tr -d ' ')
  [[ $e =~ ^[0-9]+$ ]] && [ "$e" -ge "$MIN_EVO_BYTES" ] || wmo_no "/mnt/evo: [$e] bytes free, needed $MIN_EVO_BYTES"
  r=$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)
  [[ $r =~ ^[0-9]+$ ]] && [ "$r" -ge "$MIN_RAM_KB" ] || wmo_no "available RAM: [$r] kB, needed $MIN_RAM_KB"
  # the last look before the start.  The report "not started" makes this mark first and looks for processes after it; this shell has the start line
  # in its command line: either the mark is seen here, or this call is seen there
  { [ -e "$LAUNCH/CLOSED_$LINE_SHA" ] || [ -L "$LAUNCH/CLOSED_$LINE_SHA" ]; } && wmo_no "this start line is closed: a report \"not started\" was asked for it"
  echo "gates passed $(date -Iseconds) gpu0_free_mib=$f gate=$MIN_FREE_MIB evo_bytes=$e ram_kb=$r"
  [ -n "$EV" ] && echo "gates passed $(date -Iseconds) gpu0_free_mib=$f gate=$MIN_FREE_MIB evo_bytes=$e ram_kb=$r" > "$EV/GATE.txt"
  return 0
}

wmo_expected() { echo "python -B ho_label.py --mode $MODE --config $CONFIG --config-sha $CONFIG_SHA --root $ROOT --release $REL --release-sha $REL_SHA --shared-line $LINE_SHA"; }
wmo_is_label() {                                       # is this pid the label process of this start?  prints what it is
  local c x n                                          # the process makes itself non-dumpable: then exe is not readable, comm and cmdline are
  [[ ${1:-} =~ ^[0-9]+$ ]] && [ -r "/proc/$1/cmdline" ] || { echo "pid=${1:-none} not readable"; return 1; }
  c=$(tr '\0' ' ' < "/proc/$1/cmdline"); c=${c% }; n=$(cat "/proc/$1/comm"); x=$(readlink "/proc/$1/exe" || echo unreadable)
  echo "pid=$1 ppid=$(ps -o ppid= -p "$1" | tr -d ' ') comm=$n exe=$x cmd=$c"
  [ "$c" = "$(wmo_expected)" ] && [[ $n == python* ]]
}

wmo_identity() {                                       # the one run this call is about; the evidence program reads it
  printf '{"mode": "%s", "run_dir": "%s", "run_root": "%s", "config": "%s", "config_sha256": "%s", "release": "%s", "release_sha256": "%s", "shared_log_start_line_sha256": "%s", "caller": "%s", "caller_sha256": "%s", "common_sha256": "%s", "evidence_program_sha256": "%s", "parent_sha256": "%s"}\n' \
    "$MODE" "$RUN_DIR" "$ROOT" "$CONFIG" "$CONFIG_SHA" "$REL" "$REL_SHA" "$LINE_SHA" "$ME" "$(sha256sum "$ME" | cut -c1-64)" "$(sha256sum "$COMMON" | cut -c1-64)" "$EVID_SHA" "$PARENT_SHA"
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
  [[ $REL =~ ^/home/thsxw/cl131/cl1005_multiobj/heldout/[A-Za-z0-9_./-]+$ ]] || wmo_no "release path"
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

wmo_before() { { wmo_card; wmo_room; } > "$EV/BEFORE.txt"; cat "$EV/BEFORE.txt"; }

wmo_watch() {                                          # $1: pid of the label process, a child of this shell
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
