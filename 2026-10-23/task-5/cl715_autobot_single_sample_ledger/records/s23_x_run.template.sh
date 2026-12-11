# CL715 plan addendum 03 s23: deploy the cross-seed script to a NEW dir on 241 (code_x/), run its self-test, then the real run over
# the three seeds' K outputs (after seed 20261008's K run: s22). CPU only, nice 19. Every input is opened by its explicit path
# (ruling CL742 section 2). X_SUMMARY.json is printed as one line between marker lines with its sha256, for the local table step.
# Limit: 1800 s. Basis: a K run read one actions.csv and looped over the windows in 21-45 s (#133, #137); this reads three and loops
# over six directions.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
for s in 20261006 20261007 20261008; do
  test -f $D/b/s$s/k/K_SUMMARY.json && test -f $D/b/s$s/k/per_window.npz || { echo "STOP: K output of s$s missing"; exit 3; }
done
for p in $D/code_x $D/code_x.tar $D/out_x $D/x; do test -e $p && { echo "STOP: $p exists"; exit 3; }; done
df -B1 /home | tail -1
mkdir -p $D/code_x $D/out_x $D/x
cat <<'B64' | base64 -d > $D/code_x.tar
__B64__
B64
sha256sum $D/code_x.tar
tar -xf $D/code_x.tar -C $D/code_x
cd $D/code_x && sha256sum *.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
$PY -B cl715_x_run.py --selftest $D/out_x/selftest.json; rc=$?
echo "selftest rc=$rc"
[ $rc -eq 0 ] || { echo "STOP: self-test did not pass"; exit 4; }
A6=$B/formal_s20261006/cl182/scoring/out; A7=$B/cl151_scoring/out; A8=$B/formal_s20261008/cl167/scoring/out
P7=$B/policy_real_cl231/runs/own/report_P7.json
echo "==== stored inputs as read (sha256)"
sha256sum $A6/actions.csv $A6/windows.csv $A7/actions.csv $A7/windows.csv $A8/actions.csv $A8/windows.csv $P7
sha256sum $D/b/s2026100[678]/k/* $D/b/s2026100[678]/compare/B_COMPARE.json
timeout 1800 /usr/bin/time -v -o $D/out_x/x_run.time nice -n 19 $PY -B cl715_x_run.py --seeds 20261006,20261007,20261008 \
  --k-dirs $D/b/s20261006/k,$D/b/s20261007/k,$D/b/s20261008/k \
  --b-compare $D/b/s20261006/compare/B_COMPARE.json,$D/b/s20261007/compare/B_COMPARE.json,$D/b/s20261008/compare/B_COMPARE.json \
  --actions $A6/actions.csv,$A7/actions.csv,$A8/actions.csv --windows $A6/windows.csv,$A7/windows.csv,$A8/windows.csv \
  --p7 $P7 --out $D/x/X_SUMMARY.json > $D/out_x/x_run.log 2>&1
rc=$?
echo "x_run rc=$rc"
grep -E 'Elapsed|Maximum resident' $D/out_x/x_run.time
tail -c 3000 $D/out_x/x_run.log
echo
echo X_SUMMARY_BEGIN
cat $D/x/X_SUMMARY.json
echo X_SUMMARY_END
echo "X_SUMMARY_SHA256 $(sha256sum $D/x/X_SUMMARY.json | cut -d' ' -f1)"
sha256sum $D/out_x/selftest.json
cat $D/b/chain.rc
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
