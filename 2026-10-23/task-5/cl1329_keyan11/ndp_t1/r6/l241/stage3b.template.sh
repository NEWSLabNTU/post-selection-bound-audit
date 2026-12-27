# NDPNet T1 rejoin, stage 3b on 241 (ndpxp2: stage 3 held at the compare shape, ssh #11540, nothing printed) (research 11, 2026-12-25): export of the post-hoc CL176 tie-rule table.
# Order: owner ruling 2026-12-25 10:24 ("CL176 的三种取法对照 ... 照建议件第二节给"); recommendation 9b416fa3 section 2
# item 4 and item 6 (reading through the export path).  The rejoin root's restricted/posthoc_cl176.json (written by
# t1_iso.posthoc after the registered joint) is read by ndpxp2.py (beside ndpx3/ndpx4 placed by stage 2, digests
# checked); first a shape-only walk (sizes, digest, keys), then the value line.  Writes only <rejoin root>/x4/ndpxp2.*.
# No truth source; the first-read root is not opened.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
XP_SHA=__XP_SHA__
X3_SHA=0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f
X4_SHA=9fa2ec64467ad63596ce783cfc0a58ccdd1304f82d037b82eac4c66f8b919ec3
A=NDPNet-CL1330-T1-a01
RX=/home/thsxw/cl1330_ndp_t1_${A}_rejoin_r01
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
echo "STEP host $(date '+%F %T %z')"
if [ ! -f "$RX/journal/complete" ]; then echo "STOP rejoin not complete"; exit 3; fi
if [ ! -f "$RX/restricted/posthoc_cl176.json" ]; then echo "NO_POSTHOC (no pair stopped on positive ties)"; exit 0; fi
if [ -e "$RX/x4/ndpxp2.py" ]; then echo "STOP ndpxp2 already placed"; exit 3; fi
printf '%s' '__B64_XP__' | base64 -d > "$RX/x4/ndpxp2.py"
GS="$(sha256sum "$RX/x4/ndpxp2.py" "$RX/x4/ndpx3.py" "$RX/x4/ndpx4.py" | awk '{print $1}' | tr '\n' ' ')"
echo "PROGRAMS $GS"
if [ "$GS" != "$XP_SHA $X3_SHA $X4_SHA " ]; then echo "STOP program digest"; exit 5; fi
PSHA=$(sha256sum "$RX/journal/primary" | awk '{print $1}')
QSHA=$(sha256sum "$RX/restricted/posthoc_cl176.json" | awk '{print $1}')
echo "INPUT primary=$PSHA posthoc=$QSHA posthoc_bytes=$(wc -c < "$RX/restricted/posthoc_cl176.json")"
cd "$RX/x4" || exit 5
B="NDPNet WOMD T1 rejoin post-hoc CL176 tie-rule table, owner ruling 2026-12-25 10:24"
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B "$RX/x4/ndpxp2.py" "$A" "$RX" "$QSHA" "$PSHA" "$B" shape > "$RX/x4/ndpxp2_shape.out" 2>&1 < /dev/null
echo "SHAPE rc=$?"
cat "$RX/x4/ndpxp2_shape.out"
if ! grep -q '^NDPXP_STATUS ' "$RX/x4/ndpxp2_shape.out"; then echo "STOP shape walk"; exit 8; fi
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B "$RX/x4/ndpxp2.py" "$A" "$RX" "$QSHA" "$PSHA" "$B" > "$RX/x4/ndpxp2.out" 2> "$RX/x4/ndpxp2.err" < /dev/null
echo "VALUES rc=$? bytes $(wc -c < "$RX/x4/ndpxp2.out") sha $(sha256sum "$RX/x4/ndpxp2.out" | awk '{print $1}')"
tail -c 400 "$RX/x4/ndpxp2.err"
echo "== export"
cat "$RX/x4/ndpxp2.out"
echo
date '+DATE %F %T %z'
