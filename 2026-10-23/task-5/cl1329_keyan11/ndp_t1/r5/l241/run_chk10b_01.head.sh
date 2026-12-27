# Item 2b on 241 (research 11, 2026-12-24; coordinator arrangement ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md item 2b,
# which lifts "the locator file is not opened" for this step only).  In the rehearsal root r10: writes chk10b_01.py
# (embedded below, digest checked) into the root's launch folder and runs it once under the production interpreter on
# the release's 8 cores (8,11,15,16,17,18,21,22), nice 19, idle I/O.  The program opens the real locator file, roster and
# cache through kit05's FormalTruth.plan; the label guard stays on and only the locator path is let through.  No scene
# is opened.  The locator file is stat-ed here before and after (never opened by this shell).  Writes only in the r10
# root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
LOC=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
CHK=bec6e49b31a6085487d262f140b585f8ce7b1ba012a7263161d3d89e2ea43274
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK10B start"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
say "DF_HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then say "STOP home below 10 GiB"; exit 3; fi
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk10b_01.py" ] || [ -e "$R/launch/chk10b.txt" ]; then say "STOP check file exists"; exit 3; fi
say "LOAD $(cat /proc/loadavg)"
say "BEFORE restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l)"
cat > "$R/launch/chk10b_01.py" <<'EOF_CHK10B_01'
