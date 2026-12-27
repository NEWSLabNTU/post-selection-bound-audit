# Batch 2, changed item 3 (note 47004812 section 3, research 11, 2026-12-26): read-only structure survey of the stored
# first-read files of the four cells, to find the per-outer-fold selection utility.  Embedded program util_survey_01.py
# sha256 __SHA__ (key paths, types, lengths and identifier strings; no number printed; DenseTNT structure to a 0600
# file).  Writes only the new folder /home/thsxw/cl1329_b2_01/survey01.  One of research 11's cores, nice 19.
# Deletes nothing, stops nothing, touches no other process (the batch-2 null run in /home/thsxw/cl1329_b2_01/null01
# keeps running).
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
W=/home/thsxw/cl1329_deep_1225
B=/home/thsxw/cl1329_b2_01
S=$B/survey01
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
MA=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
echo "HOME_AVAIL_KIB $AV MEM_AVAIL_KIB $MA"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ "$MA" -lt 16777216 ]; then echo "STOP memory"; exit 4; fi
if [ ! -d "$B" ]; then echo "STOP batch 2 folder"; exit 3; fi
if [ -e "$S" ]; then echo "STOP $S exists"; exit 3; fi
mkdir -m 700 "$S" "$S/out" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64__' | base64 -d > "$S/util_survey_01.py"
G=$(sha256sum "$S/util_survey_01.py" | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != __SHA__ ]; then echo "STOP program digest"; exit 5; fi
nice -n 19 ionice -c2 -n7 $ENVV taskset -c 22 timeout 900 "$PY" -I -B "$S/util_survey_01.py" "$W" "$S/out" > "$S/survey.txt" 2>&1
RC=$?
echo "SURVEY_RC $RC"
cut -c1-400 "$S/survey.txt"
echo "== files (name, bytes, sha256; contents not shown)"
for F in "$S"/out/*; do [ -f "$F" ] && echo "F $(basename "$F") $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"; done
echo "== null run state (rc files only)"
for F in "$B"/null01/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
date '+DATE %F %T %z'
