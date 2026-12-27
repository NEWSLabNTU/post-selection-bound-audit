# NDPNet T1 rejoin, stage 1b on 241 (research 11, 2026-12-25): the export after the rejoin (ndpx4, two roots) walked
# in rehearsal mode on the synthetic-truth roots NDPNet-T1-REHEARSAL-r08 and its rejoin root r08_rejoin_r01 (stage 1).
# Prints only the export's size, digest and shape; no value.  Writes only <rejoin root>/x4/ (new) and its own output.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
X3_SHA=__X3_SHA__
X4_SHA=__X4_SHA__
A=NDPNet-T1-REHEARSAL-r08
R=/home/thsxw/cl1330_ndp_t1_$A
RX=${R}_rejoin_r01
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
echo "HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then echo "STOP disk"; exit 4; fi
if [ ! -s "$RX/admin/result.json" ] || [ ! -f "$RX/journal/primary" ] || [ ! -f "$RX/journal/supplement" ]; then echo "STOP stage 1 root incomplete"; exit 3; fi
if [ -e "$RX/x4" ]; then echo "STOP $RX/x4 exists"; exit 3; fi
mkdir -m 700 "$RX/x4" || { echo "STOP mkdir"; exit 3; }
printf '%s' '__B64_X3__' | base64 -d > "$RX/x4/ndpx3.py"
printf '%s' '__B64_X4__' | base64 -d > "$RX/x4/ndpx4.py"
G1=$(sha256sum "$RX/x4/ndpx3.py" | awk '{print $1}')
G2=$(sha256sum "$RX/x4/ndpx4.py" | awk '{print $1}')
echo "PROGRAMS $G1 $G2"
if [ "$G1" != "$X3_SHA" ] || [ "$G2" != "$X4_SHA" ]; then echo "STOP program digest"; exit 5; fi
PSHA=$(sha256sum "$RX/journal/primary" | awk '{print $1}')
SSHA=$(sha256sum "$RX/journal/supplement" | awk '{print $1}')
PIN=$(grep -o '"pin": "[0-9a-f]\{64\}"' "$RX/journal/begin" | head -1 | grep -o '[0-9a-f]\{64\}')
echo "EXPORT_INPUT primary=$PSHA supplement=$SSHA pin=$PIN"
cd "$RX/x4" || exit 5
T0=$(date +%s%N)
nice -n 19 ionice -c3 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B "$RX/x4/ndpx4.py" "$A" "$RX" "$PSHA" "$SSHA" "$PIN" "rehearsal $A status only" > "$RX/x4/ndpx4.out" 2>&1 < /dev/null
RC=$?
T1=$(date +%s%N)
echo "EXPORT rc=$RC ms=$(( (T1 - T0) / 1000000 ))"
cat "$RX/x4/ndpx4.out"
echo "== negative: wrong supplement digest must HOLD"
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B "$RX/x4/ndpx4.py" "$A" "$RX" "$PSHA" "$PSHA" "$PIN" "rehearsal $A status only" 2>&1 < /dev/null | head -c 300; echo
echo "== negative: original root as the rejoin root must HOLD"
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B "$RX/x4/ndpx4.py" "$A" "$R" "$PSHA" "$SSHA" "$PIN" "rehearsal $A status only" 2>&1 < /dev/null | head -c 300; echo
date '+DATE %F %T %z'
