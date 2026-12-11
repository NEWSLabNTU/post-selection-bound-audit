set -u
# CL429 step 2: the real run on the sealed RECORDS.npz (read-only), independent recomputation, CorrectionTable check,
# TABLES_SHA256SUMS.txt, outputs made read-only.  CPU only, nice 19, ionice idle.  Printed: counts, cut points,
# booleans, fixed codes, SHA-256 only.
date -Iseconds; hostname
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits
D=/home/thsxw/cl429_womd_train_tables; O=$D/out; L=$D/logs
IN=/mnt/evo/thsxw/womd_train/cl268_trbias/stage2/sealed/RECORDS.npz
H=4e95462a0ca88eb6c0402fddb0892ee4640e9081736f6470238bebf2a079b681
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $O && { echo "STOP: $O exists"; exit 3; }
grep -q '"all_pass": true' $D/synth/SYNTH_RESULT.json || { echo "STOP: synthetic pass missing"; exit 3; }
cd $D && sha256sum -c deploy.sha256 --quiet || { echo "STOP: deployed code changed"; exit 4; }
umask 077
mkdir -m 700 $L
stat -c '%a %U %s %y %n' $IN
echo "input sha before (shell): $(sha256sum $IN | cut -c1-64)"
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd $D/code
nice -n 19 ionice -c3 $PY -B cl429_tables.py --input $IN --input-sha256 $H --out $O --expect-n 36854 --expect-fast 31736 \
  < /dev/null > $L/tables.stdout 2> $L/tables.stderr; rc=$?
echo "tables rc $rc"; cat $L/tables.stdout; echo "tables stderr bytes $(wc -c < $L/tables.stderr)"
[ $rc -eq 0 ] || exit 0
nice -n 19 ionice -c3 $PY -B cl429_recompute.py --input $IN --tables $O < /dev/null > $L/recompute.stdout 2> $L/recompute.stderr; rr=$?
echo "recompute rc $rr"; cat $L/recompute.stdout; echo "recompute stderr bytes $(wc -c < $L/recompute.stderr)"
nice -n 19 ionice -c3 $PY -B cl429_ctcheck.py --input $IN --tables $O < /dev/null > $L/ctcheck.stdout 2> $L/ctcheck.stderr; rk=$?
echo "ctcheck rc $rk"; cat $L/ctcheck.stdout; echo "ctcheck stderr bytes $(wc -c < $L/ctcheck.stderr)"
echo "input sha after (shell): $(sha256sum $IN | cut -c1-64)"
stat -c '%a %U %s %y %n' $IN
cd $O && sha256sum C_TRAIN_*.npz C_TRAIN_*_META.json TABLE_12B_*.json $IN > TABLES_SHA256SUMS.txt
cat TABLES_SHA256SUMS.txt
chmod 400 $O/* && chmod 500 $O && chmod 400 $L/* && chmod 500 $L
ls -la $O $L
echo "=== meta (counts and cut points only)"
for s in 20261006 20261007 20261008; do
  $PY -B -c "import json,sys; m=json.load(open(sys.argv[1])); print(m['seed'], m['n_records'], m['n_fast'], m['layer_counts'], m['cuts_repr'], m['input_sha256'][:12])" $O/C_TRAIN_${s}_META.json
done
date -Iseconds
echo "=== end"
