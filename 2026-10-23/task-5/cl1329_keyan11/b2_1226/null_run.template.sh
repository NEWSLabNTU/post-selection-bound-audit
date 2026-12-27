# Batch 2, added item 1 (geometry null model) on 241 (research 11, 2026-12-26; main board (2) note 47004812 section 3,
# forwarded by the owner).  Post-hoc description, not a registered result.  Label-free: reads the stored first-read
# records of NDPNet, DenseTNT, AutoBot and Wayformer and their evaluation ledgers through batch 1's readers (deep_02.py,
# DenseTNT through the B-ledger reader deep_dt_b_02.py, both checked by digest in /home/thsxw/cl1329_deep_1225 and not
# changed); no model inference.  Writes only the new folder /home/thsxw/cl1329_b2_01.  Research 11's idle cores only,
# nice 19, best-effort lowest I/O class.  Deletes nothing, stops nothing, touches no other process.  DenseTNT numbers
# only in 0600 files under out/densetnt; this script prints names, byte counts, digests and exit codes for them.
# Embedded: null_core.py sha256 __SHA_1__ (fixed 12-26 01:01), b2_null_run_01.py sha256 __SHA_2__.
# Detaches and returns after the first lines; a separate read collects the result.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
W=/home/thsxw/cl1329_deep_1225
B=/home/thsxw/cl1329_b2_01
T=$B/null01
MINE="8 11 15 16 17 18 21 22"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
if [ ! -d "$W/sec2" ]; then echo "STOP batch 1 folder"; exit 3; fi
if [ -e "$B" ]; then echo "STOP $B exists"; exit 3; fi
G0=$(sha256sum "$W/deep_02.py" | awk '{print $1}')
G1=$(sha256sum "$W/sec2/deep_dt_b_02.py" | awk '{print $1}')
echo "DEEP_02 $G0"
echo "DEEP_DT_B_02 $G1"
if [ "$G0" != 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2 ]; then echo "STOP deep_02 digest"; exit 5; fi
if [ "$G1" != dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9 ]; then echo "STOP deep_dt_b_02 digest"; exit 5; fi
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
mkdir -m 700 "$B" && mkdir -m 700 "$T" && mkdir -m 700 "$T/out" "$T/admin" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64_1__' | base64 -d > "$B/null_core.py"
printf '%s' '__B64_2__' | base64 -d > "$B/b2_null_run_01.py"
H1=$(sha256sum "$B/null_core.py" | awk '{print $1}')
H2=$(sha256sum "$B/b2_null_run_01.py" | awk '{print $1}')
echo "CORE $H1"
echo "PROGRAM $H2"
if [ "$H1" != __SHA_1__ ] || [ "$H2" != __SHA_2__ ]; then echo "STOP program digest"; exit 5; fi
echo "== selftest (null_core, numpy of the production interpreter)"
nice -n 19 $ENVV taskset -c "$CPUS" "$PY" -I -B "$B/b2_null_run_01.py" selftest "$W" > "$T/admin/selftest.txt" 2>&1
SRC=$?
echo "$SRC" > "$T/admin/selftest.rc"
echo "SELFTEST_RC $SRC"
grep -v '^SELFTEST PASS' "$T/admin/selftest.txt" | cut -c1-300
if [ "$SRC" != 0 ]; then echo "STOP selftest; nothing launched"; exit 7; fi
cat > "$T/admin/run.sh" <<'RUNEOF'
W=$1; PY=$2; CPUS=$3; T=$4; B=$5
P="$B/b2_null_run_01.py"; O="$T/out"; A="$T/admin"
date +%s%N > "$A/start_ns"
for M in NDPNet AutoBot Wayformer DenseTNT; do
  if [ "$M" = Wayformer ]; then K=4; else K=8; fi
  echo "$K" > "$A/K_$M"
  date +%s%N > "$A/run_${M}_start_ns"
  for k in $(seq 0 $((K-1))); do
    ( taskset -c "$CPUS" "$PY" -I -B "$P" run "$M" "$W" "$O" "$k" "$K" > "$A/run_${M}_$k.txt" 2>&1; echo $? > "$A/run_${M}_$k.rc" ) &
  done
  wait
  date +%s%N > "$A/run_${M}_end_ns"
  taskset -c "$CPUS" "$PY" -I -B "$P" merge "$M" "$W" "$O" "$K" > "$A/merge_$M.txt" 2>&1; echo $? > "$A/merge_$M.rc"
done
date +%s%N > "$A/end_ns"
RUNEOF
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash "$T/admin/run.sh" "$W" "$PY" "$CPUS" "$T" "$B" > "$T/admin/run.txt" 2>&1 < /dev/null &
sleep 60
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$B/b2_null_run_01.py" | grep -v grep | cut -c1-200
echo "IONICE $(for p in $(pgrep -f "$B/b2_null_run_01.py"); do ionice -p $p; done | sort | uniq -c | tr '\n' ' ')"
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
echo "== first lines of chunk 0 (NDPNet)"
head -c 3000 "$T/admin/run_NDPNet_0.txt" 2>/dev/null
echo
date '+DATE %F %T %z'
