# Deepen batch 1 on 241 (research 11, 2026-12-25; coordinator order of 12-25 "做完接着排：尺子表，然后校准位移与做深第一批",
# main board note 8b58f774; acceptance plan supp01 62e33125).  Label-free: reads the stored first-read records of
# NDPNet, DenseTNT, AutoBot and Wayformer and their evaluation ledgers (paths bound inside deep_02.py), writes only the
# new folder /home/thsxw/cl1329_deep_1225.  Research 11's idle cores only, nice 19, best-effort lowest I/O class (the
# idle class starved the response runs, ssh #11538).  Deletes nothing, stops nothing, touches no other process.
# DenseTNT numbers only in 0600 files under out/densetnt.  Detaches and returns after the first lines; a separate read
# collects the result.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SHA=__SHA__
W=/home/thsxw/cl1329_deep_1225
MINE="8 11 15 16 17 18 21 22"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
df -P /home /mnt/evo | awk 'NR>1{print "FS", $1, $6}'
if [ -e "$W" ]; then echo "STOP $W exists"; exit 3; fi
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
CPUS=""
NC=0
for C in $MINE; do
  V=$(echo "$IDLE" | awk -v c="$C" '$1==c{print $2}')
  echo "IDLE $C $V"
  if awk -v v="$V" 'BEGIN{exit !(v>=0.80)}'; then CPUS="${CPUS:+$CPUS,}$C"; NC=$((NC+1)); fi
done
if [ "$NC" -lt 4 ]; then echo "STOP fewer than 4 idle cores of mine"; exit 6; fi
echo "CPUS $CPUS NC $NC"
mkdir -m 700 "$W" && mkdir -m 700 "$W/out" "$W/admin" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64__' | base64 -d > "$W/deep_02.py"
G=$(sha256sum "$W/deep_02.py" | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != "$SHA" ]; then echo "STOP program digest"; exit 5; fi
cat > "$W/admin/run.sh" <<'RUNEOF'
W=$1; PY=$2; CPUS=$3
P="$W/deep_02.py"; O="$W/out"; A="$W/admin"
date +%s%N > "$A/start_ns"
"$PY" -I -B "$P" selftest > "$A/selftest.txt" 2>&1; echo $? > "$A/selftest.rc"
if [ "$(cat "$A/selftest.rc")" != 0 ]; then date +%s%N > "$A/end_ns"; exit 3; fi
taskset -c "$CPUS" "$PY" -I -B "$P" rec "$O" > "$A/rec.txt" 2>&1; echo $? > "$A/rec.rc"
date +%s%N > "$A/rec_end_ns"
for M in NDPNet DenseTNT AutoBot Wayformer; do
  if [ "$M" = Wayformer ]; then K=4; else K=8; fi
  echo "$K" > "$A/K_$M"
  date +%s%N > "$A/led_${M}_start_ns"
  for k in $(seq 0 $((K-1))); do
    ( taskset -c "$CPUS" "$PY" -I -B "$P" led "$M" "$O" "$k" "$K" > "$A/led_${M}_$k.txt" 2>&1; echo $? > "$A/led_${M}_$k.rc" ) &
  done
  wait
  date +%s%N > "$A/led_${M}_end_ns"
  taskset -c "$CPUS" "$PY" -I -B "$P" merge "$M" "$O" "$K" > "$A/merge_$M.txt" 2>&1; echo $? > "$A/merge_$M.rc"
done
date +%s%N > "$A/end_ns"
RUNEOF
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash "$W/admin/run.sh" "$W" "$PY" "$CPUS" > "$W/admin/run.txt" 2>&1 < /dev/null &
sleep 90
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$W/deep_02.py" | grep -v grep | cut -c1-200
echo "IONICE $(for p in $(pgrep -f "$W/deep_02.py"); do ionice -p $p; done | sort | uniq -c | tr '\n' ' ')"
for F in selftest.rc rec.rc; do if [ -f "$W/admin/$F" ]; then echo "$F $(cat "$W/admin/$F")"; fi; done
echo "== selftest"
grep -v '^SELFTEST PASS' "$W/admin/selftest.txt"
echo "== rec first lines"
head -c 6000 "$W/admin/rec.txt"
echo
date '+DATE %F %T %z'
