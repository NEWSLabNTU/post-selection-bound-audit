# Section 3 of note 7d7475b5 (research 11, 2026-12-25): two more numbers for 乙 (事后描述，非登记结果).  Places
# deep_sec3_01.py in /home/thsxw/cl1329_deep_1225/sec2 and runs it detached: NDPNet, AutoBot, Wayformer, and DenseTNT
# only when every step of the section-2 B-ledger pass (sec2/dtb02: led 0-7, propsum, merge) exited 0.  8 parts per
# model (4 for Wayformer, as in the deepen run) on research 11's cores, nice 19, best-effort lowest I/O class; writes only sec2/s3.  DenseTNT values stay in
# 0600 files under sec2/s3/out/densetnt; this script prints digests, byte counts and exit codes only.  Label-free; no
# model inference; deletes nothing, stops nothing, touches no other process.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SHA=__SHA__
W=/home/thsxw/cl1329_deep_1225
S=$W/sec2
T=$S/s3
CPUS=8,11,15,16,17,18,21,22
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
if [ -e "$T" ] || [ -e "$S/deep_sec3_01.py" ]; then echo "STOP s3 exists"; exit 3; fi
if [ "$(pgrep -fc "$S/deep_dt_b_02.py")" != 0 ]; then echo "STOP section-2 pass still running"; exit 3; fi
G0=$(sha256sum "$S/deep_dt_b_02.py" | awk '{print $1}')
echo "DEEP_DT_B_02 $G0"
if [ "$G0" != dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9 ]; then echo "STOP deep_dt_b_02 digest"; exit 5; fi
DTOK=1
for R in led_0 led_1 led_2 led_3 led_4 led_5 led_6 led_7 propsum merge; do
  V=$(cat "$S/dtb02/admin/$R.rc" 2>/dev/null)
  echo "SEC2_RC $R ${V:-missing}"
  if [ "$V" != 0 ]; then DTOK=0; fi
done
MODELS="NDPNet AutoBot Wayformer"
if [ "$DTOK" = 1 ]; then MODELS="$MODELS DenseTNT"; fi
echo "MODELS $MODELS"
printf '%s' '__B64__' | base64 -d > "$S/deep_sec3_01.py"
G=$(sha256sum "$S/deep_sec3_01.py" | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != "$SHA" ]; then echo "STOP program digest"; exit 5; fi
mkdir -m 700 "$T" && mkdir -m 700 "$T/out" "$T/admin" || { echo "STOP mkdir"; exit 3; }
cat > "$T/admin/run.sh" <<'RUNEOF'
W=$1; PY=$2; CPUS=$3; T=$4; MODELS=$5
P="$W/sec2/deep_sec3_01.py"; O="$T/out"; A="$T/admin"
date +%s%N > "$A/start_ns"
for M in $MODELS; do
  if [ "$M" = Wayformer ]; then K=4; else K=8; fi
  echo "$K" > "$A/K_$M"
  date +%s%N > "$A/part_${M}_start_ns"
  for k in $(seq 0 $((K-1))); do
    ( taskset -c "$CPUS" "$PY" -I -B "$P" part "$W" "$O" "$M" "$k" "$K" > "$A/part_${M}_$k.txt" 2>&1; echo $? > "$A/part_${M}_$k.rc" ) &
  done
  wait
  date +%s%N > "$A/part_${M}_end_ns"
  taskset -c "$CPUS" "$PY" -I -B "$P" sum "$W" "$O" "$M" "$K" > "$A/sum_$M.txt" 2>&1; echo $? > "$A/sum_$M.rc"
done
date +%s%N > "$A/end_ns"
RUNEOF
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash "$T/admin/run.sh" "$W" "$PY" "$CPUS" "$T" "$MODELS" > "$T/admin/run.txt" 2>&1 < /dev/null &
sleep 45
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$S/deep_sec3_01.py" | grep -v grep | cut -c1-200
echo "== files (name, bytes, sha256; contents not shown)"
for F in "$T"/admin/*; do [ -f "$F" ] && echo "F $(basename "$F") $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"; done
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
date '+DATE %F %T %z'
