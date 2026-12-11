nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2, supplement 02 decision 4: read-only bounded watch (45 min, 30 s steps).  Returns at once on a receipt
# or decision not yet reviewed, a STOP / YIELD, a missing launcher or a stale check log.  Writes nothing on 241.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status; H=$T/ctl/w2_launcher; A=$H/armed
REVIEWED=" k_w2 pseudo_w2 r_20261008 v_20261008 pin_w2 pincheck_w2 DECISION "
STAGES="k_w2 pseudo_w2 r_20261008 v_20261008 pin_w2 pincheck_w2"
for m in N1_0 N1_1 N1_2 N1_3 N1b_0 N1b_1 N1b_2 N1b_3 N2_0 N2_1; do STAGES="$STAGES pos_20261008_$m"; done
STAGES="$STAGES seal_20261008 accept_20261008"
EV=""
for i in $(seq 1 90); do
  if [ -f "$A/DECISION.json" ]; then
    case "$REVIEWED" in *" DECISION "*) : ;; *) EV="$EV DECISION";; esac
  fi
  for s in $STAGES; do
    if [ -s "$S/$s.rc" ]; then
      case "$REVIEWED" in *" $s "*) : ;; *) EV="$EV rc:$s";; esac
    fi
  done
  if ls "$S" | grep -qE "^STOP|^YIELD"; then EV="$EV stop_or_yield"; fi
  if [ -z "$(pgrep -u thsxw -f 'w2_launcher/cl308_w2_launcher.py real')" ]; then
    EV="$EV launcher_not_running"
  elif [ $(( $(date +%s) - $(stat -c %Y "$A/CHECKS.jsonl") )) -gt 180 ]; then
    EV="$EV check_log_stale"
  fi
  [ -n "$EV" ] && break
  [ $((i % 2)) = 1 ] && echo "hb $(date +%T)"
  sleep 30
done
echo "now $(date -Ins)"
if [ -n "$EV" ]; then echo "EVENT$EV"; else echo "NO-EVENT"; fi
echo "--- decision"
if [ -f "$A/DECISION.json" ]; then
  echo "=== DECISION BEGIN"; cat "$A/DECISION.json"; echo "=== DECISION END"; sha256sum "$A/DECISION.json"
else
  echo "no DECISION.json"
fi
if [ -f "$T/ctl/plan_W2B.txt" ]; then sha256sum "$T/ctl/plan_W2B.txt"; else echo "plan_W2B absent"; fi
echo "--- stages"
for s in $STAGES; do [ -e "$S/$s.rc" ] && echo "$s rc=$(cat "$S/$s.rc")"; done
grep -E "_w2|20261008|W2B|plan_W2A" "$S/stages.log" | tail -n 8
echo "K done lines: $(grep -c ' done, fails ' "$W/logs/k_w2.log")"
ls "$S" | grep -E "^STOP|^YIELD"
echo "--- launcher"
for p in $(pgrep -u thsxw -f 'w2_launcher/cl308_w2_launcher.py real'); do ps -o pid,ppid,etimes,stat -p "$p" --no-headers; done
tail -n 2 "$A/CHECKS.jsonl"
sha256sum "$H/cl308_w2_launcher.py"
echo "--- gpu apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "=== end"
