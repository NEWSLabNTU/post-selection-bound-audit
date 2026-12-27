# Item 1 of the start conditions 2026-12-24 16:07 (main.py line 82 context coverage), research 11.  In the rehearsal root r10:
# writes chk82_01.py (embedded below, digest checked) into the root's launch folder and runs it once under the
# production interpreter on the release's 8 cores (8,11,15,16,17,18,21,22), nice 19, idle I/O.  Part A reads the real
# roster, cache and features rows (label-free) through main.s own functions with the label guard on.
# Opens no scene, no truth, no locator, no ledger.  Writes only in the r10 root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
CHK=2699a2c9950ddc4014e99225a18bfc5add83f636350f0fb0684ad4a1b925222e
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK82 start"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
say "DF_HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then say "STOP home below 10 GiB"; exit 3; fi
MA=$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)
say "MEM_AVAILABLE_KIB $MA MEM_TOTAL_KIB $(awk '/^MemTotal:/{print $2}' /proc/meminfo)"
if [ "$MA" -lt 41943040 ]; then say "STOP MemAvailable below 40 GiB"; exit 3; fi
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk82_01.py" ] || [ -e "$R/launch/chk82.txt" ]; then say "STOP check file exists"; exit 3; fi
say "LOAD $(cat /proc/loadavg)"
cat > "$R/launch/chk82_01.py" <<'EOF_CHK82_01'
