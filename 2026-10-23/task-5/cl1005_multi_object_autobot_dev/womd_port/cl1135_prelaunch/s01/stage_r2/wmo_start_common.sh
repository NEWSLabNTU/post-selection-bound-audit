# Gates, evidence and monitoring of one start of the WOMD multi-object label process (supplement CL1142, P-4 to P-7).
# Sourced by call_formal.sh and call_rehearsal.sh, which pin this file by digest and set MODE CONFIG CONFIG_SHA RUN_DIR.
# It decides once, waits for no card, sends no signal, starts nothing twice.
# Exit of a caller: 0 started and read back; 3 not started; 4 started or unclear, look first and do not start again.
set -u
umask 077
EVID=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02/wmo_evidence.py
EVID_SHA=046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87
MIN_FREE_MIB=8192
MIN_EVO_BYTES=70000000000
MIN_RAM_KB=25165824
SAMPLE_SECONDS=30
ROOT=$RUN_DIR/root
SERVER_LOG=$RUN_DIR/ACCESS_LOG_WOMD_MULTI.jsonl
LAUNCH=${RUN_DIR}_launch
SESSION=wmo_$(basename "$(dirname "$RUN_DIR")")_$(basename "$RUN_DIR")
EV=${WMO_EV:-}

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
  echo "gates passed $(date -Iseconds) gpu0_free_mib=$f gate=$MIN_FREE_MIB evo_bytes=$e ram_kb=$r"
  [ -n "$EV" ] && echo "gates passed $(date -Iseconds) gpu0_free_mib=$f gate=$MIN_FREE_MIB evo_bytes=$e ram_kb=$r" > "$EV/GATE.txt"
  return 0
}

wmo_expected() { echo "python -B wmo_label.py --mode $MODE --config $CONFIG --config-sha $CONFIG_SHA --root $ROOT --release $REL --release-sha $REL_SHA --shared-line $LINE_SHA"; }
wmo_is_label() {                                       # is this pid the label process of this start?  prints what it is
  local c x n                                          # the process makes itself non-dumpable: then exe is not readable, comm and cmdline are
  [[ ${1:-} =~ ^[0-9]+$ ]] && [ -r "/proc/$1/cmdline" ] || { echo "pid=${1:-none} not readable"; return 1; }
  c=$(tr '\0' ' ' < "/proc/$1/cmdline"); c=${c% }; n=$(cat "/proc/$1/comm"); x=$(readlink "/proc/$1/exe" || echo unreadable)
  echo "pid=$1 ppid=$(ps -o ppid= -p "$1" | tr -d ' ') comm=$n exe=$x cmd=$c"
  [ "$c" = "$(wmo_expected)" ] && [[ $n == python* ]]
}

wmo_begin() {                                          # arguments; outside tmux: open the session, read back, leave
  [ $# -eq 3 ] || wmo_no "three arguments are needed: release path, its sha256, sha256 of the shared log's start line (got $#)"
  REL=$1; REL_SHA=$2; LINE_SHA=$3
  [[ $REL =~ ^/home/thsxw/cl131/cl1005_multiobj/womd/[A-Za-z0-9_./-]+$ ]] || wmo_no "release path"
  [[ $REL_SHA =~ ^[0-9a-f]{64}$ && $LINE_SHA =~ ^[0-9a-f]{64}$ ]] || wmo_no "a digest is not 64 hex characters"
  [ -f "$REL" ] || wmo_no "release file absent"
  [ "$(sha256sum "$REL" | cut -c1-64)" = "$REL_SHA" ] || wmo_no "release digest differs"
  [ "$(sha256sum "$EVID" | cut -c1-64)" = "$EVID_SHA" ] || wmo_no "evidence program digest differs"
  [ "$(hostname)" = newslab-server-241 ] || wmo_no "wrong host"
  if [ -n "$EV" ]; then
    [ -d "$EV" ] || { echo "NOT STARTED: evidence folder absent"; exit 3; }
    trap '' HUP                                        # a lost terminal must not end the one run
    return 0
  fi
  local me out i
  me=$(readlink -f "$0")
  wmo_gate
  tmux has-session -t "=$SESSION" 2>/dev/null && wmo_no "tmux session exists: $SESSION"
  out=$LAUNCH/$(date +%Y%m%dT%H%M%S)
  mkdir -p "$LAUNCH" && mkdir "$out" || wmo_no "evidence folder not created"
  EV=$out
  echo "caller $me $(sha256sum "$me" | cut -c1-64) release $REL_SHA start_line $LINE_SHA $(date -Iseconds)" > "$EV/CALL.txt"
  tmux new-session -d -s "$SESSION" "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin WMO_EV=$EV bash $me $REL $REL_SHA $LINE_SHA" || wmo_no "tmux session not created"
  for i in $(seq 1 60); do
    [ -s "$EV/REFUSED.txt" ] && { cat "$EV/REFUSED.txt"; exit 3; }
    [ -s "$EV/PROCESS.txt" ] && [ -s "$ROOT/run/EVENTS.jsonl" ] && break
    [ -e "$EV/EXIT" ] && break
    sleep 2
  done
  echo "session: $SESSION"; echo "evidence: $EV"; echo "run folder: $RUN_DIR"
  echo "label process: $(cat "$EV/PROCESS.txt" 2>/dev/null)"
  echo "first log line: $(head -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null)"
  if [ ! -e "$EV/EXIT" ] && [ -s "$ROOT/run/EVENTS.jsonl" ] && wmo_is_label "$(cat "$EV/PID" 2>/dev/null)" > /dev/null; then echo STARTED; exit 0; fi
  echo "NOT CONFIRMED: do not start again, look first.  exit file: $(cat "$EV/EXIT" 2>/dev/null)"; tail -3 "$EV/stdout.log" "$EV/stderr.log" 2>/dev/null
  exit 4
}

wmo_before() { { wmo_card; wmo_room; } > "$EV/BEFORE.txt"; cat "$EV/BEFORE.txt"; }

wmo_watch() {                                          # $1: pid of the label process, a child of this shell
  local pid=$1 rc i loop p=
  echo "$pid" > "$EV/PID"
  for i in $(seq 1 100); do p=$(wmo_is_label "$pid") && break; sleep 0.1; done
  echo "$p" | tee "$EV/PROCESS.txt"
  ( while :; do                                        # at least one sample, also of a process that leaves at once
      wmo_card
      echo "last_event $(tail -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null | grep -o '"time": "[^"]*"' || echo none)"
      [ -e "$EV/EXIT" ] && break
      for i in $(seq 1 $SAMPLE_SECONDS); do [ -e "$EV/EXIT" ] && break; sleep 1; done
    done ) 2>&1 | tee "$EV/DURING.txt" &
  loop=$!
  wait "$pid"; rc=$?
  echo "rc=$rc signal=$([ $rc -gt 128 ] && echo $((rc - 128)) || echo none) ended=$(date -Iseconds)" > "$EV/EXIT"
  { wmo_card; wmo_room; } > "$EV/AFTER.txt"
  /usr/bin/python3 -I -S -B "$EVID" post "$EV" "$RUN_DIR" $rc
  wait $loop
  /usr/bin/python3 -I -S -B "$EVID" check "$EV" > "$EV/EVIDENCE_CHECK.txt" 2>&1
  cat "$EV/EXIT"; tail -1 "$EV/EVIDENCE_CHECK.txt"
  echo "$(date -Iseconds)" > "$EV/COMPLETE"
}
