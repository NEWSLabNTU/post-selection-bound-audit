# Section 2 of note 7d7475b5 (research 11, 2026-12-25), item 3: DenseTNT 乙 and 丙 on the ledger the first read scored
# (B ledger /home/thsxw/womd_recv_v1/densetnt_b_cl1308, bound by the B4 close).  Places deep_dt_b_02.py in
# /home/thsxw/cl1329_deep_1225/sec2, runs its identity check (bind) in the foreground, and only if that passes starts
# the detached pass: led on 8 chunks, then propsum, then merge.  Label-free; no model inference; research 11's cores,
# nice 19, best-effort lowest I/O class.  Every DenseTNT value stays in 0600 files under sec2/dtb02; this script prints
# digests, byte counts and exit codes only.  Deletes nothing, stops nothing, touches no other process.
# Version 02: program deep_dt_b_02.py (per-seed B1 attempt names) and output folder dtb02; sec2/dtb and deep_dt_b_01.py
# of run 01 (bind stopped at seed 07, ssh #12124, nothing launched) stay as they are.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
SHA=__SHA__
W=/home/thsxw/cl1329_deep_1225
S=$W/sec2
T=$S/dtb02
CPUS=8,11,15,16,17,18,21,22
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 25165824 ]; then echo "STOP memory"; exit 4; fi
if [ ! -d "$S" ]; then echo "STOP sec2 folder"; exit 3; fi
if [ -e "$T" ] || [ -e "$S/deep_dt_b_02.py" ]; then echo "STOP dtb exists"; exit 3; fi
G0=$(sha256sum "$W/deep_02.py" | awk '{print $1}')
echo "DEEP_02 $G0"
if [ "$G0" != 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2 ]; then echo "STOP deep_02 digest"; exit 5; fi
printf '%s' '__B64__' | base64 -d > "$S/deep_dt_b_02.py"
G=$(sha256sum "$S/deep_dt_b_02.py" | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != "$SHA" ]; then echo "STOP program digest"; exit 5; fi
mkdir -m 700 "$T" && mkdir -m 700 "$T/out" "$T/admin" || { echo "STOP mkdir"; exit 3; }
echo "== bind (identity digests only)"
nice -n 19 ionice -c2 -n7 $ENVV taskset -c "$CPUS" "$PY" -I -B "$S/deep_dt_b_02.py" bind "$W" "$T/out" > "$T/admin/bind.txt" 2>&1
BRC=$?
echo "$BRC" > "$T/admin/bind.rc"
echo "BIND_RC $BRC"
grep -E '^(PROGRAM|SELFTEST|PROBE|BIND|OPEN_CHECK|STOP|ERROR)' "$T/admin/bind.txt" | cut -c1-400
if [ "$BRC" != 0 ]; then echo "STOP bind did not pass; nothing launched"; exit 7; fi
cat > "$T/admin/run.sh" <<'RUNEOF'
W=$1; PY=$2; CPUS=$3; T=$4
P="$W/sec2/deep_dt_b_02.py"; O="$T/out"; A="$T/admin"; K=8
date +%s%N > "$A/start_ns"
for k in $(seq 0 $((K-1))); do
  ( taskset -c "$CPUS" "$PY" -I -B "$P" led "$W" "$O" "$k" "$K" > "$A/led_$k.txt" 2>&1; echo $? > "$A/led_$k.rc" ) &
done
wait
date +%s%N > "$A/led_end_ns"
taskset -c "$CPUS" "$PY" -I -B "$P" propsum "$W" "$O" "$K" > "$A/propsum.txt" 2>&1; echo $? > "$A/propsum.rc"
taskset -c "$CPUS" "$PY" -I -B "$P" merge "$W" "$O" "$K" > "$A/merge.txt" 2>&1; echo $? > "$A/merge.rc"
date +%s%N > "$A/end_ns"
RUNEOF
nohup setsid nice -n 19 ionice -c2 -n7 $ENVV bash "$T/admin/run.sh" "$W" "$PY" "$CPUS" "$T" > "$T/admin/run.txt" 2>&1 < /dev/null &
sleep 60
ps -eo pid,ppid,psr,ni,etime,rss,args | grep -F "$S/deep_dt_b_02.py" | grep -v grep | cut -c1-200
echo "IONICE $(for p in $(pgrep -f "$S/deep_dt_b_02.py"); do ionice -p $p; done | sort | uniq -c | tr '\n' ' ')"
echo "== files (name, bytes, sha256; contents not shown)"
for F in "$T"/admin/* "$T"/out/densetnt/*; do
  [ -f "$F" ] && echo "F $(basename "$F") $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"
done
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
date '+DATE %F %T %z'
