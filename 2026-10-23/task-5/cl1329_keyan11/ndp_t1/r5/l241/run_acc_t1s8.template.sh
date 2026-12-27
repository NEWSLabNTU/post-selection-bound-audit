# Acceptance of the NDPNet T1 241 rehearsal chain __ATTEMPT__ with the early seal (research 11, 2026-12-24; SUPP03
# 43ab8a21 section 2; plan ACCEPTANCE_PLAN_T1_R5_20261224_supp03.md; r08 version with row E7).  Sent once the chain has ended.  Checks that the
# chain's exit record exists and no process of this root runs, writes acc_t1s8.py and the export program ndpx3.py
# (0a90b843) into a new folder acc__NN__ of the rehearsal root (digests checked), and runs the acceptance with the 241
# interpreter (nice 19, idle I/O class, cores 4-7 outside S5's 0 1 3 and outside the MTR processes' allowed 8-23).
# The only write besides acc__NN__ is the export program's own sink admin/ndpx_acc__NN__.json (new name, O_EXCL).
# Prints the acceptance lines only (verdicts, counts, names, sizes, KiB, seconds).  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=__ATTEMPT__
R=/home/thsxw/cl1330_ndp_t1_$A
R3=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r03
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP check $(date '+%F %T %z')"
if [ ! -s "$R/admin/exit.json" ]; then echo "STOP no exit record"; exit 3; fi
if pgrep -f "$R/t1/" > /dev/null; then echo "STOP a process of this root runs"; exit 3; fi
if [ -e "$R/acc__NN__" ] || [ -e "$R/admin/ndpx_acc__NN__.json" ]; then echo "STOP acc__NN__ or the sink exists"; exit 3; fi
echo "EXIT $(cat "$R/admin/exit.json")"
mkdir -m 700 "$R/acc__NN__" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64_ACC__' | base64 -d > "$R/acc__NN__/acc_t1s8.py"
printf '%s' '__B64_NDPX__' | base64 -d > "$R/acc__NN__/ndpx3.py"
G1=$(sha256sum "$R/acc__NN__/acc_t1s8.py" | awk '{print $1}')
G2=$(sha256sum "$R/acc__NN__/ndpx3.py" | awk '{print $1}')
echo "PROGRAMS $G1 $G2"
if [ "$G1" != "__ACC_SHA__" ] || [ "$G2" != "__NDPX_SHA__" ]; then echo "STOP program digest"; exit 5; fi
echo "STEP acceptance $(date '+%F %T')"
T0=$(date +%s)
nice -n 19 ionice -c3 taskset -c 4-7 $ENVV "$PY" -I -B "$R/acc__NN__/acc_t1s8.py" "$A" "$R" "$R3" "$R/acc__NN__/ndpx3.py" "$R/admin/ndpx_acc__NN__.json" < /dev/null 2>&1 | cut -c1-1500
echo "ACC_RC ${PIPESTATUS[0]} seconds=$(( $(date +%s) - T0 ))"
date '+DATE %F %T %z'
