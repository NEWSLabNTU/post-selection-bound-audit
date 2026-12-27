# F_statistics opening, step 2 (research 11, 2026-12-26; owner agreed 10:45, order via the coordinator, note cd49a828...
# section 3 item 2): key names only.  Embedded program fstat_keys_01.py sha256 __SHA__.  Reads, in the NDPNet and DenseTNT
# first-read roots, restricted/<seed>/seed.json and components.npz (three seeds), restricted/20261006/actions.jsonl, and
# DenseTNT restricted/joint.json and restricted_summary.json; prints key names, shapes, row-key counts (NDPNet) and
# digests before and after reading, never a value; DenseTNT key trees only into out/densetnt (0600).  No truth, label,
# stream, ledger or journal file (the program's open guard refuses them).  Writes only the new folder
# /home/thsxw/cl1329_b2_01/fstatkeys01.  Research 11's cores only, nice 19.  Deletes nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
B=/home/thsxw/cl1329_b2_01
S=$B/fstatkeys01
MINE="8,11,15,16,17,18,21,22"
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 8388608 ]; then echo "STOP memory"; exit 4; fi
if [ ! -d "$B" ]; then echo "STOP batch 2 folder"; exit 3; fi
if [ -e "$S" ]; then echo "STOP $S exists"; exit 3; fi
echo "LOAD $(cat /proc/loadavg)"
mkdir -m 700 "$S" "$S/out" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64__' | base64 -d > "$S/fstat_keys_01.py"
G=$(sha256sum "$S/fstat_keys_01.py" | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != __SHA__ ]; then echo "STOP program digest"; exit 5; fi
nice -n 19 $ENVV taskset -c "$MINE" "$PY" -I -B "$S/fstat_keys_01.py" selftest > "$S/selftest.txt" 2>&1
SRC=$?
echo "SELFTEST_RC $SRC"
grep -E '^(SELFTEST|STOP|ERROR|PROGRAM)' "$S/selftest.txt" | cut -c1-300
if [ "$SRC" != 0 ]; then echo "STOP selftest"; exit 7; fi
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash -c 'taskset -c "$1" "$2" -I -B "$3/fstat_keys_01.py" run "$3/out" > "$3/run.txt" 2>&1; echo $? > "$3/run.rc"' _ "$MINE" "$PY" "$S" > "$S/launch.txt" 2>&1 < /dev/null &
sleep 20
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$S/fstat_keys_01.py" | grep -v grep | cut -c1-200
[ -f "$S/run.rc" ] && echo "RUN_RC $(cat "$S/run.rc")"
echo "== first lines of run.txt"
head -c 2000 "$S/run.txt" 2>/dev/null | cut -c1-300
echo
date '+DATE %F %T %z'
