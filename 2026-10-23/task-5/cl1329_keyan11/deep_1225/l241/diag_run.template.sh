# Read-only diagnostic of the DenseTNT 乙 stop of the deepen run (research 11, 2026-12-25).  Places deep_diag_01.py
# beside deep_02.py in /home/thsxw/cl1329_deep_1225 and runs it detached on research 11's cores (nice 19, best-effort
# lowest I/O); it prints counts only into admin/diag_01.txt.  Touches no other process, deletes nothing; the running
# deepen chain (AutoBot, then Wayformer) is left as it is.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SHA=__SHA__
W=/home/thsxw/cl1329_deep_1225
CPUS=8,11,15,16,17,18,21,22
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 16777216 ]; then echo "STOP memory"; exit 4; fi
if [ ! -d "$W/out/densetnt" ] || [ ! -d "$W/out/ndpnet" ]; then echo "STOP run folder"; exit 3; fi
if [ -e "$W/deep_diag_01.py" ] || [ -e "$W/admin/diag_01.txt" ]; then echo "STOP diag exists"; exit 3; fi
printf '%s' '__B64__' | base64 -d > "$W/deep_diag_01.py"
G=$(sha256sum "$W/deep_diag_01.py" | awk '{print $1}')
echo "DIAG_PROGRAM $G"
if [ "$G" != "$SHA" ]; then echo "STOP program digest"; exit 5; fi
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash -c 'date +%s%N > "$0/admin/diag_01.start_ns"; taskset -c "$1" "$2" -I -B "$0/deep_diag_01.py" "$0" > "$0/admin/diag_01.txt" 2>&1; echo $? > "$0/admin/diag_01.rc"; date +%s%N > "$0/admin/diag_01.end_ns"' "$W" "$CPUS" "$PY" > /dev/null 2>&1 < /dev/null &
sleep 40
ps -eo pid,psr,ni,etime,rss,args | grep -F "$W/deep_diag_01.py" | grep -v grep | cut -c1-160
echo "== diag first lines"
head -c 3000 "$W/admin/diag_01.txt"
echo
date '+DATE %F %T %z'
