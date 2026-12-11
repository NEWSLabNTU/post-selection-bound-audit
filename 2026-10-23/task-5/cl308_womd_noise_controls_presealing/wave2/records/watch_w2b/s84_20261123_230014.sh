nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2, chain W2B: bounded read-only watch.  Supersedes ssh/s78_w2_watch.template.sh (audit W01-W13, F03-F05,
# C04, C07).  No here-document, no Python, no file written.  A condition is an EVENT until its exact key is passed as
# seen; a changed file, count or pid is a new key.  Seen does not mean passed.  An alarm authorises no action on 241.
# Process arguments of others are tested in full and never printed.
T=/home/thsxw/cl131/cl308_womd_noise_w1; P=/proc; W=$T/work; S=$W/status; A=$T/ctl/w2_launcher/armed
G0=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
SEEN=" rc:pos_20261008_N1_0:0 rc:pos_20261008_N1_1:0 rc:pos_20261008_N1_2:0 rc:pos_20261008_N1_3:0 rc:pos_20261008_N1b_0:0 rc:pos_20261008_N1b_1:0 rc:pos_20261008_N1b_2:0 rc:pos_20261008_N1b_3:0 rc:pos_20261008_N2_0:0 rc:pos_20261008_N2_1:0 gpu0_unreadable:4024843 rc:seal_20261008:0 rc:accept_20261008:0 "
STAGES=""
for m in N1_0 N1_1 N1_2 N1_3 N1b_0 N1b_1 N1b_2 N1b_3 N2_0 N2_1; do STAGES="$STAGES pos_20261008_$m"; done
STAGES="$STAGES seal_20261008 accept_20261008"
EV=""
ev() { case "$SEEN" in *" $1 "*) : ;; *) EV="$EV $1";; esac; }
age() { local m; m=$(stat -c %Y "$1" 2>/dev/null) || { echo -1; return; }; echo $(( $(date +%s) - m )); }
sample() {
  NOW=$(date +%s); RUN=none; EL=-1
  if LS=$(ls "$S"); then
    for f in $LS; do
      case "$f" in STOP*|YIELD*) d=$(sha256sum "$S/$f" | cut -c1-12); ev "file:$f:${d:-unreadable}";; esac
    done
  else ev probe_failed:status_dir; fi
  for s in $STAGES; do
    if [ -e "$S/$s.rc" ]; then r=$(cat "$S/$s.rc"); [ -n "$r" ] && ev "rc:$s:$r"; fi
  done
  if B=$(sed -n '/chain start .*plan_W2B.txt/,$p' "$S/stages.log") && [ -n "$B" ]; then
    n=$(echo "$B" | grep -cE "chain halted|blocked: STOP|admission rc=")
    [ "$n" = 0 ] || ev "chain_halt:$n"
    last=$(echo "$B" | grep -E " (pos_20261008_[A-Za-z0-9_]+|seal_20261008|accept_20261008) (start|end) " | tail -n 1)
    set -- $last
    if [ $# -ge 3 ]; then
      ts=$(date -d "${1/,/.}" +%s) || ts=""
      if [ -z "$ts" ]; then ev probe_failed:stage_time
      elif [ "$3" = start ]; then
        RUN=$2; EL=$(( NOW - ts ))
        case "$RUN" in pos_*) LIM=18000;; seal_*) LIM=14400;; *) LIM=7200;; esac
        [ "$EL" -le "$LIM" ] || ev "overdue:$RUN"
        if [ "$EL" -gt 300 ]; then a=$(age "$S/monitor.jsonl"); { [ "$a" -ge 0 ] && [ "$a" -le 300 ]; } || ev "monitor_stale:$RUN"; fi
      else
        RUN="after:$2"; EL=$(( NOW - ts ))
        if [ "$EL" -gt 300 ] && [ "$2" != accept_20261008 ]; then ev "no_next_stage:$2"; fi
      fi
    fi
  else ev probe_failed:stages_log; fi
  if [ -e "$A/CHAIN_ENDED.json" ]; then ev chain_ended; fi
  L=$(pgrep -u thsxw -f '[w]2_launcher/cl308_w2_launcher.py real'); r=$?
  case $r in
    0) a=$(age "$A/CHECKS.jsonl"); { [ "$a" -ge 0 ] && [ "$a" -le 180 ]; } || ev check_log_stale;;
    1) ev launcher_not_running;;
    *) ev probe_failed:pgrep;;
  esac
  n=$(grep -c '"event": "guard_not_checked"' "$A/CHECKS.jsonl"); r=$?
  if [ $r -gt 1 ]; then ev probe_failed:checks; elif [ "$n" != 0 ]; then ev "guard_not_checked:$n"; fi
  H=$(grep -v -c '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl"); r=$?
  if [ $r -gt 1 ]; then ev probe_failed:h5guard; elif [ "$H" != 0 ]; then ev "h5_nonzero:$H"; fi
  if [ -e "$S/chain_W2B.out" ]; then
    n=$(stat -c %s "$S/chain_W2B.out") || n=""
    if [ -z "$n" ]; then ev probe_failed:chain_out; elif [ "$n" != 0 ]; then ev "chain_out:$n"; fi
  else ev probe_failed:chain_out; fi
  HOME_AVAIL=$(df -B1 --output=avail /home | tail -n 1 | tr -d ' ')
  case "$HOME_AVAIL" in
    ''|*[!0-9]*) ev probe_failed:df;;
    *) [ "$HOME_AVAIL" -ge 1000000000000 ] || ev home_below_floor;;
  esac
  OCC=""
  if APPS=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits); then
    IFS='
'
    for line in $APPS; do
      IFS=', '; set -- $line; unset IFS
      [ "$1" = "$G0" ] || continue
      u=$(ps -o user:20= -p "$2" | tr -d ' ')
      c=$(tr '\0' ' ' 2>/dev/null < "$P/$2/cmdline")
      if [ -z "$c" ]; then
        k=unreadable
        if [ -d "$P/$2" ]; then ev "gpu0_unreadable:$2"; fi
      elif [[ "$c" =~ cl417.*train_entry ]]; then k=cl417; ev "cl417_gpu0:$2"
      elif [[ "$c" == *cl308_womd_noise_w1/code/* ]]; then k=cl308
      else k=other; fi
      OCC="$OCC $2:${u:-unknown}:$3:$k"
    done
    unset IFS
  else ev probe_failed:nvidia_smi; fi
}
for i in $(seq 1 20); do
  sample
  if [ "$i" = 1 ]; then echo "occ $(date -Ins) stage=$RUN elapsed=$EL gpu0=[$OCC ]"; fi
  [ -n "$EV" ] && break
  [ "$i" = 20 ] && break
  echo "hb $(date +%T)"
  sleep 30
done
echo "now $(date -Ins)"
echo "stage $RUN elapsed_s $EL"
echo "home_avail $HOME_AVAIL h5_nonzero $H h5_lines $(wc -l < "$S/H5GUARD.jsonl")"
echo "gpu0 [$OCC ]"
echo "launcher [$(echo "$L" | tr '\n' ' ')]"
for p in $(pgrep -u thsxw -f '[c]l308_womd_noise_w1/code/'); do echo "own_process $(ps -o pid=,ppid=,etimes=,stat= -p "$p")"; done
for s in $STAGES; do [ -e "$S/$s.rc" ] && echo "rc $s $(cat "$S/$s.rc")"; done
tail -n 6 "$S/stages.log" | sed 's/^/stages /'
tail -n 1 "$A/CHECKS.jsonl" | sed 's/^/check /'
[ -e "$A/CHAIN_ENDED.json" ] && sed 's/^/chain_ended /' "$A/CHAIN_ENDED.json"
[ -s "$S/chain_W2B.out" ] && echo "chain_out bytes $(stat -c %s "$S/chain_W2B.out") sha256 $(sha256sum < "$S/chain_W2B.out" | cut -c1-64)"
if [ -n "$EV" ]; then echo "EVENT$EV"; else echo "NO-EVENT"; fi
echo "=== end"
