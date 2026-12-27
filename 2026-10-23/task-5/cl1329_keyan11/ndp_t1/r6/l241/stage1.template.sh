# NDPNet T1 rejoin, stage 1 on 241 (research 11, 2026-12-25; owner ruling 10:24; main board note f9d22a9a section 1).
# Synthetic truth only: the finished rehearsal root r08 is read, never changed.  Writes only the new sibling root
#   /home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08_rejoin_r01
#   1. t1_rejoin3 (rehearsal mode) re-joins r08's three seeds with the isolated extension; result.json says whether
#      joint.json, restricted_summary.json and the endpoint joint are byte-identical to r08's (written by the original
#      program in r08's own process);
#   2. t1_tietest compare: main table of the two joint.json value by value, plus a negative control;
#   3. t1_tietest ties: the two injected tie windows of note f9d22a9a section 1, hand computation of the three rules.
# One core of research 11's set; deletes nothing, stops nothing, touches no MTR process and not the formal root.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
REJ_SHA=__REJ_SHA__
ISO_SHA=__ISO_SHA__
TIE_SHA=__TIE_SHA__
ORDER=__ORDER_SHA__
A=NDPNet-T1-REHEARSAL-r08
R=/home/thsxw/cl1330_ndp_t1_$A
RX=${R}_rejoin_r01
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
MINE="8 11 15 16 17 18 21 22"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 20971520 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
echo "STEP state"
if [ ! -s "$R/restricted/joint.json" ] || [ ! -s "$R/admin/result.json" ]; then echo "STOP rehearsal root incomplete"; exit 3; fi
for X in "$R" "$RF"; do
  echo "KIT $(basename "$X") $(grep -o '"kit_sha256": "[0-9a-f]*"' "$X/launch/session.json") $(grep -o '"package_sha256": "[0-9a-f]*"' "$X/launch/session.json")"
done
if [ -e "$RX" ]; then echo "STOP $RX exists"; exit 3; fi
echo "STEP cpu"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
CPU=""
for C in $MINE; do
  V=$(echo "$IDLE" | awk -v c="$C" '$1==c{print $2}')
  echo "IDLE $C $V"
  if [ -z "$CPU" ] && awk -v v="$V" 'BEGIN{exit !(v>=0.80)}'; then CPU=$C; fi
done
if [ -z "$CPU" ]; then echo "STOP no idle core of mine"; exit 6; fi
echo "CPU $CPU"
echo "STEP dirs"
mkdir -m 700 "$RX" || { echo "STOP mkdir"; exit 3; }
mkdir -m 700 "$RX/admin" "$RX/journal" "$RX/launch" "$RX/t1r" || { echo "STOP mkdir subdirs"; exit 3; }
printf '%s' '__B64_REJ__' | base64 -d > "$RX/t1r/t1_rejoin3.py"
printf '%s' '__B64_ISO__' | base64 -d > "$RX/t1r/t1_iso.py"
printf '%s' '__B64_TIE__' | base64 -d > "$RX/t1r/t1_tietest.py"
G1=$(sha256sum "$RX/t1r/t1_rejoin3.py" | awk '{print $1}')
G2=$(sha256sum "$RX/t1r/t1_iso.py" | awk '{print $1}')
G3=$(sha256sum "$RX/t1r/t1_tietest.py" | awk '{print $1}')
echo "PROGRAMS $G1 $G2 $G3"
if [ "$G1" != "$REJ_SHA" ] || [ "$G2" != "$ISO_SHA" ] || [ "$G3" != "$TIE_SHA" ]; then echo "STOP program digest"; exit 5; fi
END=$(( $(date +%s%N) + 21600000000000 ))
printf '{"attempt": "%s", "cpu": %d, "dup_sha256": null, "end_ns": %s, "mode": "rehearsal", "order_sha256": "%s", "original_root": "%s", "reason": "rehearsal: the isolated-extension rejoin on a tie-free synthetic root, compared with the original bytes (owner ruling 2026-12-25 10:24)", "root": "%s"}\n' \
  "$A" "$CPU" "$END" "$ORDER" "$R" "$RX" > "$RX/launch/rejoin.json"
H=$(sha256sum "$RX/launch/rejoin.json" | awk '{print $1}')
echo "REJOIN_SESSION $H"
echo "STEP dry $(date '+%F %T')"
cd "$RX" || exit 5
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$RX/t1r/t1_rejoin3.py" "$RX/launch/rejoin.json" "$H" --dry > "$RX/launch/dry.txt" 2> "$RX/launch/dry.err" < /dev/null
echo "DRY rc=$?"
head -c 1500 "$RX/launch/dry.txt"; echo
tail -c 1500 "$RX/launch/dry.err"
if ! grep -qF '"dry": "ok"' "$RX/launch/dry.txt"; then echo "STOP dry"; exit 8; fi
echo "STEP launch $(date '+%F %T')"
printf '%s\n' "date +%s%N > \"$RX/admin/start_ns\"" \
  "taskset -c $CPU \"$PY\" -I -B \"$RX/t1r/t1_rejoin3.py\" \"$RX/launch/rejoin.json\" $H > \"$RX/admin/child.txt\" 2>&1" \
  "echo \$? > \"$RX/admin/rc.txt\"" \
  "taskset -c $CPU \"$PY\" -I -B \"$RX/t1r/t1_tietest.py\" compare \"$R/restricted/joint.json\" \"$RX/restricted/joint.json\" > \"$RX/admin/compare.txt\" 2>&1" \
  "echo \$? > \"$RX/admin/compare_rc.txt\"" \
  "taskset -c $CPU \"$PY\" -I -B \"$RX/t1r/t1_tietest.py\" ties \"$R\" \"$RX\" $CPU > \"$RX/admin/ties.txt\" 2>&1" \
  "echo \$? > \"$RX/admin/ties_rc.txt\"" \
  "date +%s%N > \"$RX/admin/end_ns\"" > "$RX/launch/run.sh"
nohup setsid nice -n 19 ionice -c3 $ENVV bash "$RX/launch/run.sh" > "$RX/launch/run.txt" 2>&1 < /dev/null &
sleep 20
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$RX/t1r" | grep -v grep | cut -c1-200
echo "STEP wait $(date '+%F %T')"
for i in $(seq 1 140); do
  if [ -s "$RX/admin/end_ns" ]; then break; fi
  sleep 15
done
echo "STEP read $(date '+%F %T')"
for F in rc compare_rc ties_rc; do echo "$F $(cat "$RX/admin/$F.txt" 2>/dev/null)"; done
if [ ! -s "$RX/admin/end_ns" ]; then echo "STILL_RUNNING"; ps -eo pid,etime,rss,args | grep -F "$RX/t1r" | grep -v grep | cut -c1-200; fi
"$PY" -I -B - "$RX/admin/result.json" <<'PYEOF'
import json, sys
try:
    r = json.load(open(sys.argv[1]))
except Exception as e:
    print('RESULT_JSON unreadable', type(e).__name__); sys.exit(0)
for k in ('status', 'error', 'journal', 'consumers', 'same_bytes_as_original', 'label_guard', 'peak_bytes'):
    print('R', k, json.dumps(r.get(k)))
j = r.get('judge') or {}
print('R judge ok', j.get('ok'), 'lines', len(j.get('lines') or []))
d = r.get('done') or {}
for k in ('primary', 'supplement', 'side21_error', 'files', 'blocks', 'projection', 'posthoc'):
    print('D', k, json.dumps(d.get(k)))
print('FILES', json.dumps({k: v[0] for k, v in (r.get('files') or {}).items()}))
PYEOF
tail -c 1200 "$RX/admin/child.txt"
echo "== compare"; cat "$RX/admin/compare.txt"
echo "== ties"; cat "$RX/admin/ties.txt"
date '+DATE %F %T %z'
