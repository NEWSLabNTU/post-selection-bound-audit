# CL772 s35: deploy the CL772 scripts to a NEW dir on 241 (code_s02/), run their self-tests, then the window list for the
# rebuild (row R1; CPU only, nice 19, reads only the two seed-20261008 ledgers). Nothing is rebuilt here. Each step stops on failure.
# Limit for the list: 1800 s. Basis: the K0 locate read all 2,915 windows of the same two ledgers in 6:40 with a cold page cache
# (#146); the list reads about 1,800 of them.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
for p in $D/code_s02 $D/code_s02.tar $D/out_s02 $D/r_list; do test -e $p && { echo "STOP: $p exists"; exit 3; }; done
df -B1 /home | tail -1
mkdir -p $D/code_s02 $D/out_s02
cat <<'B64' | base64 -d > $D/code_s02.tar
__B64__
B64
sha256sum $D/code_s02.tar
tar -xf $D/code_s02.tar -C $D/code_s02
cd $D/code_s02 && sha256sum *.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl PYTHONPATH=$B/formal_s20261007/code
for t in list compare days; do
  $PY -B cl715_s02_$t.py --selftest $D/out_s02/selftest_$t.json; rc=$?
  echo "selftest $t rc=$rc"
  [ $rc -eq 0 ] || { echo "STOP: self-test $t did not pass"; exit 4; }
done
timeout 1800 /usr/bin/time -v -o $D/out_s02/list.time nice -n 19 $PY -B cl715_s02_list.py \
  --new $D/b/s20261008/ledger --formal $B/formal_s20261008/ledger --out-dir $D/r_list > $D/out_s02/list.log 2>&1
echo "list rc=$?"
grep -E 'Elapsed|Maximum resident' $D/out_s02/list.time
tail -c 3000 $D/out_s02/list.log
echo
echo "==== LIST.txt"
cat $D/r_list/LIST.txt
sha256sum $D/r_list/LIST.txt $D/r_list/LIST.json $D/out_s02/selftest_*.json
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
echo "=== end"
