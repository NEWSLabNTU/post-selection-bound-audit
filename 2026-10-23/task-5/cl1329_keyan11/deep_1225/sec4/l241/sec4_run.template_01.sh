# Section 4 of note f5477f2b, four cells, on 241 (research 11, 2026-12-25; coordinator schedule item 3,
# T5\cl1329_keyan11\ORDER_TONGCHOU_SEC4_SCHEDULE_V5_20261225.md).  Post-hoc description, not a registered result.
# Label-free and stream-free: reads the first-read records of NDPNet and DenseTNT (restricted actions.jsonl, seed.json),
# AutoBot (ARM_GAINS, window_quantities, SEED_AGGREGATES, store, ACTION_IDENTITIES) and Wayformer (REDUCED.bin), and
# deep_02.py from /home/thsxw/cl1329_deep_1225 (read only, digest checked by the program).  DenseTNT lines go to one 0600
# file in the 0700 folder below; stdout carries NDPNet, AutoBot and Wayformer lines and the DenseTNT file's size and digest.
# Writes only the new folder /home/thsxw/cl1329_sec4_01.  One core of research 11's set, not core 22 (the B-ledger
# response run, PID 2296165, is pinned there).  Deletes nothing, stops nothing.  Launches and returns after about a minute.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SEC4_SHA=__SEC4_SHA__
W=/home/thsxw/cl1329_sec4_01
DEEP=/home/thsxw/cl1329_deep_1225
MINE="8 11 15 16 17 18 21"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 8388608 ]; then echo "STOP memory"; exit 4; fi
if [ -e "$W" ]; then echo "STOP $W exists"; exit 3; fi
if [ ! -f "$DEEP/deep_02.py" ]; then echo "STOP deep_02 missing"; exit 3; fi
echo "DEEP_02 $(sha256sum "$DEEP/deep_02.py" | awk '{print $1}')"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
CPU=""
BEST=0
for C in $MINE; do
  V=$(echo "$IDLE" | awk -v c="$C" '$1==c{print $2}')
  echo "IDLE $C $V"
  if awk -v v="$V" -v b="$BEST" 'BEGIN{exit !(v>=0.30 && v>b)}'; then CPU=$C; BEST=$V; fi
done
if [ -z "$CPU" ]; then echo "STOP no core of mine at least 0.30 idle"; exit 6; fi
echo "CPU $CPU"
mkdir -m 700 "$W" && mkdir -m 700 "$W/out" "$W/admin" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64_SEC4__' | base64 -d > "$W/deep_sec4_01.py"
G1=$(sha256sum "$W/deep_sec4_01.py" | awk '{print $1}')
echo "PROGRAM $G1"
if [ "$G1" != "$SEC4_SHA" ]; then echo "STOP program digest"; exit 5; fi
printf '%s\n' "date +%s%N > \"$W/admin/start_ns\"" \
  "taskset -c $CPU \"$PY\" -I -B \"$W/deep_sec4_01.py\" run \"$DEEP\" \"$W/out\" > \"$W/admin/sec4.txt\" 2>&1" \
  "echo \$? > \"$W/admin/sec4_rc.txt\"" \
  "date +%s%N > \"$W/admin/end_ns\"" > "$W/admin/run.sh"
nohup setsid nice -n 19 ionice -c3 $ENVV bash "$W/admin/run.sh" > "$W/admin/run.txt" 2>&1 < /dev/null &
sleep 60
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$W/deep_sec4_01.py" | grep -v grep | cut -c1-200
echo "STEP read $(date '+%F %T')"
echo "rc $(cat "$W/admin/sec4_rc.txt" 2>/dev/null)"
if [ ! -s "$W/admin/end_ns" ]; then echo "STILL_RUNNING"; fi
cat "$W/admin/sec4.txt"
date '+DATE %F %T %z'
