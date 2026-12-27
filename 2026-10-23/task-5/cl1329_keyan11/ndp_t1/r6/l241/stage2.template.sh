# NDPNet T1 rejoin, stage 2 on 241: the formal rejoin (research 11, 2026-12-25).
# Order: owner ruling 2026-12-25 10:24 (ORDER_OWNER_T1_REJOIN_20261225.md): "在旁目录、不读真值，从盘上三颗私表补做 ...
# 之后直接跑，不用等我和主线总表"; run only after stage 1 (synthetic, r08) passed.
# Reads the first-read root NDPNet-CL1330-T1-a01 (never written) and writes only the new sibling root
#   /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01_rejoin_r01
# Steps: t1_rejoin3 (formal) with the isolated extension and the label-free duplicate groups; then the export ndpx4
# (two roots; formal mode prints the export line, the designed reading path); then count2c_01 (per-window four-column
# counts and the window log, counts only) on the first-read root; then the digests of both journals.
# No truth source is opened (t1_site.LabelGuard; no reservation).  One core of research 11's set.  Deletes nothing,
# stops nothing, touches no MTR process.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
REJ_SHA=__REJ_SHA__
ISO_SHA=__ISO_SHA__
X3_SHA=__X3_SHA__
X4_SHA=__X4_SHA__
C2_SHA=__C2_SHA__
DUP_SHA=__DUP_SHA__
ORDER=__ORDER_SHA__
A=NDPNet-CL1330-T1-a01
R=/home/thsxw/cl1330_ndp_t1_$A
RX=${R}_rejoin_r01
DUP=/home/thsxw/cl1329_resp_r01/ndpnet/dup_groups.json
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
if [ ! -d "$R/restricted" ] || [ -e "$R/restricted/joint.json" ] || [ -e "$R/restricted/restricted_summary.json" ]; then echo "STOP first-read root not in the stopped state"; exit 3; fi
ls "$R/journal" | tr '\n' ' '; echo
if [ -e "$RX" ]; then echo "STOP $RX exists"; exit 3; fi
D0=$(sha256sum "$DUP" | awk '{print $1}')
echo "DUP $D0"
if [ "$D0" != "$DUP_SHA" ]; then echo "STOP duplicate-group file digest"; exit 5; fi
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
mkdir -m 700 "$RX/admin" "$RX/journal" "$RX/launch" "$RX/t1r" "$RX/x4" || { echo "STOP mkdir subdirs"; exit 3; }
printf '%s' '__B64_REJ__' | base64 -d > "$RX/t1r/t1_rejoin3.py"
printf '%s' '__B64_ISO__' | base64 -d > "$RX/t1r/t1_iso.py"
printf '%s' '__B64_X3__' | base64 -d > "$RX/x4/ndpx3.py"
printf '%s' '__B64_X4__' | base64 -d > "$RX/x4/ndpx4.py"
printf '%s' '__B64_C2__' | base64 -d > "$RX/x4/count2c_01.py"
cp "$DUP" "$RX/launch/dup_groups.json"
chmod 600 "$RX/launch/dup_groups.json"
GS="$(sha256sum "$RX/t1r/t1_rejoin3.py" "$RX/t1r/t1_iso.py" "$RX/x4/ndpx3.py" "$RX/x4/ndpx4.py" "$RX/x4/count2c_01.py" "$RX/launch/dup_groups.json" | awk '{print $1}' | tr '\n' ' ')"
echo "PROGRAMS $GS"
if [ "$GS" != "$REJ_SHA $ISO_SHA $X3_SHA $X4_SHA $C2_SHA $DUP_SHA " ]; then echo "STOP program digest"; exit 5; fi
END=$(( $(date +%s%N) + 21600000000000 ))
printf '{"attempt": "%s", "cpu": %d, "dup_sha256": "%s", "end_ns": %s, "mode": "formal", "order_sha256": "%s", "original_root": "%s", "reason": "owner ruling 2026-12-25 10:24: rejoin in a sibling root from the three private seed tables on disk, no truth read; the CL176 stop is recorded on its pairs only", "root": "%s"}\n' \
  "$A" "$CPU" "$DUP_SHA" "$END" "$ORDER" "$R" "$RX" > "$RX/launch/rejoin.json"
H=$(sha256sum "$RX/launch/rejoin.json" | awk '{print $1}')
echo "REJOIN_SESSION $H"
echo "STEP dry $(date '+%F %T')"
cd "$RX" || exit 5
nice -n 19 ionice -c2 -n7 $ENVV "$PY" -I -B "$RX/t1r/t1_rejoin3.py" "$RX/launch/rejoin.json" "$H" --dry > "$RX/launch/dry.txt" 2> "$RX/launch/dry.err" < /dev/null
echo "DRY rc=$?"
"$PY" -I -B - "$RX/launch/dry.txt" <<'PYEOF'
import json, sys
t = open(sys.argv[1]).read().strip()
try:
    d = json.loads(t.splitlines()[-1])
except Exception as e:
    print('DRY unreadable', type(e).__name__); sys.exit(0)
for k in ('dry', 'refused', 'attempt', 'pin', 'failed', 'journal', 'isolation', 'dup_groups', 'outside_opened'):
    if k in d:
        print('DRY', k, json.dumps(d[k]))
PYEOF
tail -c 600 "$RX/launch/dry.err"
if ! grep -qF '"dry": "ok"' "$RX/launch/dry.txt"; then echo "STOP dry"; exit 8; fi
echo "STEP launch $(date '+%F %T')"
cat > "$RX/launch/run.sh" <<EOF
date +%s%N > "$RX/admin/start_ns"
taskset -c $CPU "$PY" -I -B "$RX/t1r/t1_rejoin3.py" "$RX/launch/rejoin.json" $H > "$RX/admin/child.txt" 2>&1
echo \$? > "$RX/admin/rc.txt"
date +%s%N > "$RX/admin/rejoin_end_ns"
if [ -f "$RX/journal/primary" ] && [ -f "$RX/journal/supplement" ]; then
  PSHA=\$(sha256sum "$RX/journal/primary" | awk '{print \$1}')
  SSHA=\$(sha256sum "$RX/journal/supplement" | awk '{print \$1}')
  PIN=\$(grep -o '"pin": "[0-9a-f]\{64\}"' "$RX/journal/begin" | head -1 | grep -o '[0-9a-f]\{64\}')
  echo "EXPORT_INPUT primary=\$PSHA supplement=\$SSHA pin=\$PIN" > "$RX/admin/export_input.txt"
  cd "$RX/x4"
  taskset -c $CPU "$PY" -I -B "$RX/x4/ndpx4.py" $A "$RX" \$PSHA \$SSHA \$PIN "NDPNet WOMD T1 rejoin export, owner ruling 2026-12-25 10:24" > "$RX/x4/ndpx4.out" 2> "$RX/x4/ndpx4.err"
  echo \$? > "$RX/admin/export_rc.txt"
fi
taskset -c $CPU "$PY" -I -B "$RX/x4/count2c_01.py" "$R" > "$RX/x4/count2c.txt" 2>&1
echo \$? > "$RX/admin/count_rc.txt"
for F in "$R"/journal/* "$RX"/journal/*; do
  if [ -f "\$F" ]; then echo "SHA \$(sha256sum "\$F" | awk '{print \$1}') \$(stat -c '%s %y' "\$F" | cut -c1-30) \$F"; fi
done > "$RX/admin/journal_digests.txt"
date +%s%N > "$RX/admin/end_ns"
EOF
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash "$RX/launch/run.sh" > "$RX/launch/run.txt" 2>&1 < /dev/null &
sleep 20
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$RX/" | grep -v grep | cut -c1-200
echo "STEP wait $(date '+%F %T')"
for i in $(seq 1 220); do
  if [ -s "$RX/admin/end_ns" ]; then break; fi
  sleep 15
done
echo "STEP read $(date '+%F %T')"
for F in rc export_rc count_rc; do echo "$F $(cat "$RX/admin/$F.txt" 2>/dev/null)"; done
if [ ! -s "$RX/admin/end_ns" ]; then echo "STILL_RUNNING"; ps -eo pid,etime,rss,args | grep -F "$RX/" | grep -v grep | cut -c1-200; fi
for F in start_ns rejoin_end_ns end_ns; do echo "$F $(cat "$RX/admin/$F" 2>/dev/null)"; done
"$PY" -I -B - "$RX/admin/result.json" <<'PYEOF'
import json, sys
try:
    r = json.load(open(sys.argv[1]))
except Exception as e:
    print('RESULT_JSON unreadable', type(e).__name__); sys.exit(0)
for k in ('status', 'error', 'failed', 'journal', 'consumers', 'same_bytes_as_original', 'label_guard', 'peak_bytes'):
    print('R', k, json.dumps(r.get(k)))
j = r.get('judge') or {}
print('R judge ok', j.get('ok'), 'lines', len(j.get('lines') or []))
d = r.get('done') or {}
for k in ('primary', 'supplement', 'side21_error', 'blocks', 'projection', 'posthoc'):
    print('D', k, json.dumps(d.get(k)))
if 'blocks' in r:
    print('R blocks_at_fault', json.dumps(r.get('blocks')))
print('FILES', json.dumps({k: v for k, v in (r.get('files') or {}).items()}))
PYEOF
echo "== child"; tail -c 600 "$RX/admin/child.txt"
echo "== export input"; cat "$RX/admin/export_input.txt" 2>/dev/null
echo "== export err"; tail -c 600 "$RX/x4/ndpx4.err" 2>/dev/null
echo "== export bytes $(wc -c < "$RX/x4/ndpx4.out" 2>/dev/null) sha $(sha256sum "$RX/x4/ndpx4.out" 2>/dev/null | awk '{print $1}')"
echo "== count2c"; cat "$RX/x4/count2c.txt" 2>/dev/null
echo "== journals"; cat "$RX/admin/journal_digests.txt" 2>/dev/null
echo "== export"; cat "$RX/x4/ndpx4.out" 2>/dev/null
echo
date '+DATE %F %T %z'
