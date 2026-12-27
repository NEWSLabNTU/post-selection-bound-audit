# Diagnostic for the p01 dry runs that printed nothing at 21:08 (research 11, 2026-12-22).  Starts no lane; the dry
# runs write nothing under the p01 root; their outputs and this diagnostic's files go to the p00 root (diag/).
# 1 descriptors and thread variables a background job inherits when started like the 21:08 dry runs;
# 2 dry run of lane A started as at 21:08, synchronous, with its exit code;
# 3 the same dry run through diag/dryx.py, which reports the exception, threads and descriptors;
# 4 the same dry run with the environment outer5.py gives its child (filtered variables, one thread each).
set -u
umask 077
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
P00=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p00
D=$P00/diag
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG=4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952
GSHA=$(sha256sum "$R/grant5.json" | awk '{print $1}')
echo "GRANT $GSHA"
if [ -e "$D" ]; then echo "STOP diag exists"; exit 3; fi
mkdir -m 700 "$D"
printf '%s' '__DRYX_B64__' | base64 -d > "$D/dryx.py"
echo "DRYX $(sha256sum "$D/dryx.py" | awk '{print $1}')"
cd "$R" || exit 5
echo "STEP 1 inherited"
env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 ls -l /proc/self/fd > "$D/fd_bg.txt" 2>&1 < /dev/null &
wait
cat "$D/fd_bg.txt"
env | grep -E '^(OMP|MKL|OPENBLAS|NUMEXPR|VECLIB)_' || echo "NO_THREAD_VARS"
echo "STEP 2 plain dry A"
env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -I -B "$R/code/entry5.py" "$R" "$GSHA" "$PKG" A --dry > "$D/dryA_plain.txt" 2> "$D/dryA_plain.err" < /dev/null
echo "PLAIN_RC $?"
cat "$D/dryA_plain.txt"; tail -c 2000 "$D/dryA_plain.err"
echo "STEP 3 dryx A"
env CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -I -B "$D/dryx.py" "$R" "$GSHA" "$PKG" A < /dev/null 2>&1 | cat
echo "STEP 4 outer environment dry A"
nice -n 19 ionice -c3 env -i PATH="$PATH" HOME="$HOME" USER="$USER" ${LANG+LANG="$LANG"} ${LC_ALL+LC_ALL="$LC_ALL"} \
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  "$PY" -I -B "$R/code/entry5.py" "$R" "$GSHA" "$PKG" A --dry > "$D/dryA_outerenv.txt" 2> "$D/dryA_outerenv.err" < /dev/null
echo "OUTERENV_RC $?"
cat "$D/dryA_outerenv.txt"; tail -c 2000 "$D/dryA_outerenv.err"
echo "STEP listing"
ls -A "$R/admin" "$R/restricted" "$R/restricted/packets"
pgrep -af "cl1330_ndp_s5_E9-S5-125705-p01" || echo "NO_PROCESS"
date '+DATE %F %T %z'
