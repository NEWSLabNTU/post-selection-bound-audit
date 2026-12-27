# Section 2 of note 7d7475b5 (research 11, 2026-12-25), step 2: read-only survey of the DenseTNT first read control files,
# its kit folder and dense_drive.py on 241.  Embedded program survey_02.py sha256 __SHA__ (names, sizes, digests, JSON key
# paths with digest/path/identifier strings only; no numbers).  Writes nothing; touches no process.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
P='__B64__'
echo "STEP host $(hostname) $(date '+%F %T %z')"
cd /home/thsxw || exit 3
G=$(printf '%s' "$P" | base64 -d | sha256sum | awk '{print $1}')
echo "PROGRAM $G"
if [ "$G" != "__SHA__" ]; then echo "STOP program digest"; exit 5; fi
printf '%s' "$P" | base64 -d | nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B -
echo "RC $?"
date '+DATE %F %T %z'
