# Batch 2 group 2 (second note 3c907ee3 section 2 items 1-2, research 11, 2026-12-26): D_A and O, key structure table,
# common-key recompute.  Embedded program b2_sec2_01.py sha256 __SHA__; it loads deep_sec4_01.py (e441bec0...) and
# deep_02.py (72d391a8...) by digest from /home/thsxw/cl1329_deep_1225 and /home/thsxw/cl1329_sec4_01 (read only; copied into the new run folder, digests checked).  Reads stored first-read records only;
# no truth, label, annotation or stream file (the program's open guard refuses them).  DenseTNT lines go to one 0600
# file.  Writes only the new folder /home/thsxw/cl1329_b2_01/sec2run01.  Research 11's cores only (shared with research
# 11's own batch-2 null run, which keeps running), nice 19.  Deletes nothing, stops nothing, touches no other process.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
W0=/home/thsxw/cl1329_deep_1225
W1=/home/thsxw/cl1329_sec4_01
B=/home/thsxw/cl1329_b2_01
S=$B/sec2run01
W=$S
MINE="8,11,15,16,17,18,21,22"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
if [ ! -d "$B" ]; then echo "STOP batch 2 folder"; exit 3; fi
if [ -e "$S" ]; then echo "STOP $S exists"; exit 3; fi
G0=$(sha256sum "$W0/deep_02.py" | awk '{print $1}')
G1=$(sha256sum "$W1/deep_sec4_01.py" | awk '{print $1}')
echo "DEEP_02 $G0"
echo "DEEP_SEC4_01 $G1"
if [ "$G0" != 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2 ]; then echo "STOP deep_02 digest"; exit 5; fi
if [ "$G1" != e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0 ]; then echo "STOP deep_sec4_01 digest"; exit 5; fi
echo "LOAD $(cat /proc/loadavg)"
echo "MINE_PROCS $(ps -eo psr,args | grep -F /home/thsxw/cl1329_ | grep -v grep | wc -l)"
mkdir -m 700 "$S" "$S/out" || { echo "STOP mkdir"; exit 3; }
cp "$W0/deep_02.py" "$W1/deep_sec4_01.py" "$S/" || { echo "STOP copy"; exit 3; }
echo "COPIED $(sha256sum "$S/deep_02.py" "$S/deep_sec4_01.py" | awk '{print $1}' | tr '\n' ' ')"
printf '%s' '__B64__' | base64 -d > "$S/b2_sec2_01.py"
G=$(sha256sum "$S/b2_sec2_01.py" | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != __SHA__ ]; then echo "STOP program digest"; exit 5; fi
nice -n 19 $ENVV taskset -c "$MINE" "$PY" -I -B "$S/b2_sec2_01.py" selftest "$W" > "$S/selftest.txt" 2>&1
SRC=$?
echo "SELFTEST_RC $SRC"
grep -E '^(SELFTEST [0-9]|SELFTEST FAIL|LOADED_PROGRAMS|STOP|ERROR|PROGRAM)' "$S/selftest.txt" | cut -c1-300
if [ "$SRC" != 0 ]; then echo "STOP selftest"; exit 7; fi
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash -c 'taskset -c "$1" "$2" -I -B "$3/b2_sec2_01.py" run "$4" "$3/out" > "$3/run.txt" 2>&1; echo $? > "$3/run.rc"' _ "$MINE" "$PY" "$S" "$W" > "$S/launch.txt" 2>&1 < /dev/null &
sleep 45
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$S/b2_sec2_01.py" | grep -v grep | cut -c1-200
echo "IONICE $(for p in $(pgrep -f "$S/b2_sec2_01.py"); do ionice -p $p; done | sort | uniq -c | tr '\n' ' ')"
[ -f "$S/run.rc" ] && echo "RUN_RC $(cat "$S/run.rc")"
echo "== first lines of run.txt"
head -c 3000 "$S/run.txt" 2>/dev/null | cut -c1-300
echo
echo "== null run state (rc files only)"
for F in "$B"/null01/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
date '+DATE %F %T %z'
