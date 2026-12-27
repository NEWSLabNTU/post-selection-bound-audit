#!/bin/bash
# Start of the one formal run of the WOMD multi-object analysis (dispatch CL1135, P-4 to P-7).  Server 241.
# usage: launch_formal.sh RELEASE_PATH RELEASE_SHA256 SHARED_LOG_START_LINE_SHA256
# Everything else is a literal.  It decides once, waits for nothing, signals nothing, and starts the label process in
# tmux.  Evidence goes to $EV, outside the run folder.  Exit: 0 started and read back; 3 not started; 4 started but not
# confirmed (do not start again, look first).
# ---- literals
MODE=standin
CONFIG=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/config_reh.json
CONFIG_SHA=94e5485f3d82b23eced2ad370f8f8f9d256893983089b6ecafded0b13aa465bb
HOLD=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal
ACCESS_LOG=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal/ACCESS_LOG_WOMD_MULTI.jsonl
EV=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal_launch
SESSION=wmo_reh_cl1135
MIN_FREE_MIB=40000
# ---- end of literals
ROOT=$HOLD/root
V=/home/thsxw/cl131/cl1005_multiobj/womd/v4
SMI=/usr/bin/nvidia-smi
MIN_EVO_BYTES=70000000000
MIN_RAM_BYTES=25769803776
SAMPLE_SECONDS=30
set -u
umask 077
no() { echo "NOT STARTED: $*"; exit 3; }

[ $# -eq 3 ] || no "three arguments are needed: release path, its sha256, sha256 of the shared log's start line (got $#)"
REL=$1; REL_SHA=$2; LINE_SHA=$3
[[ $REL =~ ^/home/thsxw/cl131/cl1005_multiobj/womd/[A-Za-z0-9_./-]+$ ]] || no "release path"
[[ $REL_SHA =~ ^[0-9a-f]{64}$ && $LINE_SHA =~ ^[0-9a-f]{64}$ ]] || no "a digest is not 64 hex characters"
[ -f "$REL" ] || no "release file absent"
[ "$(sha256sum "$REL" | cut -c1-64)" = "$REL_SHA" ] || no "release digest differs"
[ "$(hostname)" = newslab-server-241 ] || no "wrong host"
[ -e "$HOLD" ] || [ -L "$HOLD" ] && no "run folder exists: $HOLD"
[ -e "$EV" ] || [ -L "$EV" ] && no "evidence folder exists: $EV"
tmux has-session -t "=$SESSION" 2>/dev/null && no "tmux session exists: $SESSION"
FREE=$($SMI --query-gpu=memory.free --format=csv,noheader,nounits -i 0)
[[ $FREE =~ ^[0-9]+$ ]] || no "free memory of GPU 0 not readable"
[ "$FREE" -ge "$MIN_FREE_MIB" ] || no "GPU 0 has $FREE MiB free, the gate is $MIN_FREE_MIB MiB"
EVO=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')
[ "$EVO" -ge "$MIN_EVO_BYTES" ] || no "/mnt/evo has $EVO bytes free, the registered check needs $MIN_EVO_BYTES"
RAM=$(( $(awk '/^MemAvailable:/{print $2}' /proc/meminfo) * 1024 ))
[ "$RAM" -ge "$MIN_RAM_BYTES" ] || no "available RAM $RAM bytes, the config needs $MIN_RAM_BYTES"

# one reading of GPU 0: pid, account, memory of every process; nothing else about other people's jobs
card() {
  echo "$(date -Iseconds) gpu0 free_mib=$($SMI --query-gpu=memory.free --format=csv,noheader,nounits -i 0) used_mib=$($SMI --query-gpu=memory.used --format=csv,noheader,nounits -i 0)"
  $SMI --query-compute-apps=pid,used_memory --format=csv,noheader,nounits -i 0 | while IFS=', ' read -r p m; do
    echo "  pid=$p user=$(ps -o user:20= -p "$p" 2>/dev/null | tr -d ' ') used_mib=$m"
  done
}
room() { df -B1 --output=target,avail /mnt/evo /home | tail -2; grep MemAvailable /proc/meminfo; }

mkdir "$EV" || no "evidence folder not created"
{ echo "gates passed $(date -Iseconds): gpu0_free_mib=$FREE (gate $MIN_FREE_MIB) evo_bytes=$EVO ram_bytes=$RAM"
  echo "launcher_sha256=$(sha256sum "$0" | cut -c1-64) release_sha256=$REL_SHA start_line_sha256=$LINE_SHA"; room; card; } > "$EV/BEFORE.txt"
{ echo "# written by the launcher"; declare -p MODE CONFIG CONFIG_SHA HOLD ACCESS_LOG EV ROOT V SMI SAMPLE_SECONDS REL REL_SHA LINE_SHA; declare -f card room
cat <<'INNER'
set -u
umask 077
trap '' HUP                                  # a lost terminal must not end the one run
. $V/env.sh
cd $V || exit 9
ionice -c2 -n7 nice -n 19 python -B wmo_label.py --mode $MODE \
  --config $CONFIG \
  --config-sha $CONFIG_SHA \
  --root $ROOT \
  --release $REL --release-sha $REL_SHA --shared-line $LINE_SHA > $EV/stdout.log 2> >(tee $EV/stderr.log >&2) &
PID=$!
echo $PID > $EV/PID
( while [ ! -e $EV/EXIT ]; do card; sleep $SAMPLE_SECONDS; done ) 2>/dev/null | tee $EV/DURING.txt &
wait $PID
RC=$?
echo $RC > $EV/EXIT
sha() { if [ -f "$1" ]; then echo "\"$(sha256sum "$1" | cut -c1-64)\""; else echo null; fi; }
{ echo "label process ended $(date -Iseconds) rc=$RC"; room; card; } > $EV/AFTER.txt
if [ -d $HOLD ]; then (cd $HOLD && LC_ALL=C find . -printf '%y %m %s %TY-%Tm-%TdT%TH:%TM %P\n' | LC_ALL=C sort -k5) > $EV/FILES.txt; else echo "run folder absent" > $EV/FILES.txt; fi
F=null; for n in DONE STOP; do [ -f $ROOT/run/$n.json ] && F="\"$n.json\""; done
A=$(ls $ROOT/run/ACCESS_*.jsonl 2>/dev/null | head -1)
echo "{\"exit_code\": $RC, \"final_record\": $F, \"final_record_sha256\": $(sha $ROOT/run/$(echo $F | tr -d '"')), \"results_main_sha256\": $(sha $ROOT/RESULTS_MAIN.json), \"results_descriptive_sha256\": $(sha $ROOT/RESULTS_DESCRIPTIVE.json), \"server_log_sha256\": $(sha $ACCESS_LOG), \"access_record_sha256\": $(sha "$A")}" > $EV/END_FACTS.json
echo "$(date -Iseconds) evidence complete" | tee $EV/COMPLETE
INNER
} > "$EV/inner.sh"
bash -n "$EV/inner.sh" || no "inner script does not parse"
tmux new-session -d -s "$SESSION" "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $EV/inner.sh" || no "tmux session not created"
for _ in $(seq 1 60); do
  [ -s "$EV/PID" ] && [ -s "$ROOT/run/EVENTS.jsonl" ] && break
  [ -e "$EV/EXIT" ] && break
  sleep 2
done
P=$(cat "$EV/PID" 2>/dev/null)
echo "session: $SESSION"
echo "pid: $P"
echo "process: $(ps -o pid=,user=,ni=,lstart=,args= -p "${P:-0}")"
echo "first log line: $(head -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null)"
cat "$EV/BEFORE.txt"
if [ -s "$ROOT/run/EVENTS.jsonl" ] && [ -d "/proc/${P:-none}" ] && [ ! -e "$EV/EXIT" ]; then echo "STARTED"; exit 0; fi
echo "STARTED BUT NOT CONFIRMED: do not start again; exit file: $(cat "$EV/EXIT" 2>/dev/null)"; tail -5 "$EV/stdout.log" "$EV/stderr.log" 2>/dev/null
exit 4
