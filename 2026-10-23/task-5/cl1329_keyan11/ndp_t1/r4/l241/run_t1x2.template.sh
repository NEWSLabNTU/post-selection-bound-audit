# NDPNet T1 rehearsal follow-up on 241 (research 11, 2026-12-23; dispatch DISPATCH_NDP_T1_PREP_20261223.md fac015c0,
# section 4 items 1 and 2, inside the section 3 rehearsal's throwaway roots and its approved one core / ~11 GiB).
# Runs only after both rehearsal roots have admin/exit.json and no rehearsal process is alive.
#   1. export (ndpx3.py) on r01 and on r02 in rehearsal mode: each writes its json in its own root's admin/ and
#      prints only "NDPX_STATUS <bytes> <sha256>" or "HOLD <field>"; no value is shown or sent.
#   2. post-read joint recovery (t1_rejoin2.py) on r01 into a new sibling root r01_rejoin_r01: dry run, then one
#      detached run; its result is read by a later look (status fields only).
# Deletes nothing, stops nothing, touches no S5 file or process, never the real root.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NDPX_SHA=__NDPX_SHA__
REJ_SHA=__REJ_SHA__
ORDER=fac015c031ce7d783d1a0f76c1c7dbdfde7067b36fa42f1cf59dc929e797d4c1
A1=NDPNet-T1-REHEARSAL-r01
A2=NDPNet-T1-REHEARSAL-r02
R1=/home/thsxw/cl1330_ndp_t1_$A1
R2=/home/thsxw/cl1330_ndp_t1_$A2
RX=${R1}_rejoin_r01
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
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
for R in "$R1" "$R2"; do
  if [ ! -s "$R/admin/exit.json" ]; then echo "STOP chain not finished $R"; exit 3; fi
done
LIVE=$(pgrep -f "cl1330_ndp_t1_NDPNet-T1-REHEARSAL" | wc -l)
echo "LIVE_REHEARSAL_PROCESSES $LIVE"
if [ "$LIVE" -ne 0 ]; then echo "STOP rehearsal process alive"; exit 3; fi
echo "STEP names"
for D in "$RX" "$RF" "$R1/admin/ndpx.json" "$R2/admin/ndpx.json"; do if [ -e "$D" ]; then echo "EXISTS $D"; else echo "ABSENT $D"; fi; done
if [ -e "$RX" ] || [ -e "$RF" ] || [ -e "$R1/admin/ndpx.json" ] || [ -e "$R2/admin/ndpx.json" ]; then echo "STOP a name exists"; exit 3; fi
echo "STEP dirs"
mkdir -m 700 "$RX" || { echo "STOP mkdir"; exit 3; }
mkdir -m 700 "$RX/admin" "$RX/journal" "$RX/launch" "$RX/t1r" || { echo "STOP mkdir subdirs"; exit 3; }
echo "STEP unpack"
printf '%s' '__B64_NDPX__' | base64 -d > "$RX/t1r/ndpx3.py"
printf '%s' '__B64_REJ__' | base64 -d > "$RX/t1r/t1_rejoin2.py"
G1=$(sha256sum "$RX/t1r/ndpx3.py" | awk '{print $1}')
G2=$(sha256sum "$RX/t1r/t1_rejoin2.py" | awk '{print $1}')
echo "PROGRAMS $G1 $G2"
if [ "$G1" != "$NDPX_SHA" ] || [ "$G2" != "$REJ_SHA" ]; then echo "STOP program digest"; exit 5; fi
echo "STEP cpu"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
CPU="$(echo "$IDLE" | awk '{ if ($1!="0" && $1!="1" && $1!="3" && $2 >= 0.80) print }' | sort -k2,2nr -k1,1n | head -1 | awk '{print $1}')"
if [ -z "$CPU" ]; then echo "STOP no idle core"; exit 6; fi
echo "CPU $CPU"
echo "STEP export $(date '+%F %T')"
for X in "$A1:$R1" "$A2:$R2"; do
  A=${X%%:*}; R=${X##*:}
  if [ ! -f "$R/journal/primary" ]; then echo "EXPORT $A no primary record"; continue; fi
  PSHA=$(sha256sum "$R/journal/primary" | awk '{print $1}')
  PIN=$(grep -o '"pin": "[0-9a-f]\{64\}"' "$R/journal/begin" | head -1 | grep -o '[0-9a-f]\{64\}')
  echo "EXPORT_INPUT $A primary=$PSHA pin=$PIN"
  cd "$R" || exit 5
  T0=$(date +%s%N)
  nice -n 19 ionice -c3 taskset -c "$CPU" $ENVV "$PY" -I -B "$RX/t1r/ndpx3.py" "$A" "$PSHA" "$PIN" "rehearsal $A status only" "$R/admin/ndpx.json" > "$R/admin/ndpx.out" 2>&1 < /dev/null
  RC=$?
  T1=$(date +%s%N)
  echo "EXPORT $A rc=$RC ms=$(( (T1 - T0) / 1000000 )) $(head -c 200 "$R/admin/ndpx.out" | tr '\n' ' ')"
done
echo "STEP rejoin session"
END=$(( $(date +%s%N) + 21600000000000 ))
printf '{"attempt": "%s", "cpu": %d, "end_ns": %s, "mode": "rehearsal", "order_sha256": "%s", "original_root": "%s", "reason": "rehearsal: recovery from the three on-disk seeds, compared with the original bytes", "root": "%s"}\n' \
  "$A1" "$CPU" "$END" "$ORDER" "$R1" "$RX" > "$RX/launch/rejoin.json"
H=$(sha256sum "$RX/launch/rejoin.json" | awk '{print $1}')
echo "REJOIN_SESSION $H"
cat "$RX/launch/rejoin.json"
echo "STEP rejoin dry $(date '+%F %T')"
cd "$RX" || exit 5
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$RX/t1r/t1_rejoin2.py" "$RX/launch/rejoin.json" "$H" --dry > "$RX/launch/dry.txt" 2> "$RX/launch/dry.err" < /dev/null
echo "DRY rc=$?"
cat "$RX/launch/dry.txt"
tail -c 3000 "$RX/launch/dry.err"
echo "AFTER_DRY journal=$(ls -A "$RX/journal" | wc -l) admin=$(ls -A "$RX/admin" | wc -l) restricted=$( [ -e "$RX/restricted" ] && echo EXISTS || echo ABSENT )"
if ! grep -qF '"dry": "ok"' "$RX/launch/dry.txt"; then echo "STOP dry"; exit 8; fi
echo "STEP rejoin launch $(date '+%F %T')"
printf '%s\n' "date +%s%N > \"$RX/admin/start_ns\"" \
  "\"$PY\" -I -B \"$RX/t1r/t1_rejoin2.py\" \"$RX/launch/rejoin.json\" $H > \"$RX/admin/child.txt\" 2>&1" \
  "echo \$? > \"$RX/admin/rc.txt\"" \
  "date +%s%N > \"$RX/admin/end_ns\"" > "$RX/launch/run.sh"
cat "$RX/launch/run.sh"
nohup setsid nice -n 19 ionice -c3 $ENVV bash "$RX/launch/run.sh" > "$RX/launch/run.txt" 2>&1 < /dev/null &
sleep 60
echo "STEP readback $(date '+%F %T')"
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$RX" | grep -v grep
head -n 3 "$RX/admin/log.jsonl" 2>&1
echo "JOURNAL $(ls -A "$RX/journal" | tr '\n' ' ')"
if [ -s "$RX/admin/rc.txt" ]; then echo "ENDED rc=$(cat "$RX/admin/rc.txt")"; else echo "RUNNING rejoin"; fi
free -g | head -2
date '+DATE %F %T %z'
