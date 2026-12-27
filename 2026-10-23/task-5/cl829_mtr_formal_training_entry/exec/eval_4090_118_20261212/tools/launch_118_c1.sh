nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL829 118 measurement c1 (supplement CL1017-19 section 3): admission, then a detached chain on GPU1 only.
set -eu
E=/home/thsxw/mtr_eval_118_20261212
GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
L=$E/launch_c1
OUT=$E/run_c1
date -Is
test -d "$E/tree"
test ! -e "$L"
test ! -e "$OUT"
AVAIL=$(df -B1 --output=avail "$E" | tail -1)
echo "ROOT_AVAIL $AVAIL"
test "$AVAIL" -ge 53687091200
MEM=$(free -b | awk '/^Mem:/{print $7}')
echo "MEM_AVAIL $MEM"
test "$MEM" -ge 64424509440
USED=$(nvidia-smi -i $GPU1 --query-gpu=memory.used --format=csv,noheader,nounits)
echo "GPU1_USED_MIB $USED"
test "$USED" -le 64
APPS=$(nvidia-smi -i $GPU1 --query-compute-apps=pid --format=csv,noheader)
echo "GPU1_APPS [$APPS]"
test -z "$APPS"
if pgrep -f "mig_cert_118.py supervise"; then echo "ADMISSION_FAIL another measurement"; exit 3; fi
(cd "$E" && sha256sum -c SUMS.sha256)
echo ADMISSION_PASS
mkdir -m 700 "$L"
cat > "$L/chain.sh" <<'CHAIN'
set -u
E=/home/thsxw/mtr_eval_118_20261212
GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
L=$E/launch_c1
OUT=$E/run_c1
PY=/home/thsxw/cl820/cl823/venv/bin/python
mkdir -p "$E/home" "$E/cache" "$E/tmp"
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$E"
date -u +%s.%N > "$L/t_start_unix"
timeout -k 15s 3900s env $ENVV CUDA_VISIBLE_DEVICES=$GPU1 $PY -B -u "$E/tools/mig_cert_118.py" supervise --mode real --seed 20261006 --plan "$E/PLAN_118_C1.json" --plan-sha256 f731e609c56db8145027d4bcda6cb657557748d9f3cf6b7d218e9b124cc3b947 --r4-dir "$E/tree/label_free_entry/throughput" --build-module formal_model_118 --input "$E/tree/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e --out "$OUT" --entry-dir /home/thsxw/mtr_formal_118/smoke_v1/entry --formal-config "$E/payload/EVAL_FORMAL_118.json" --formal-config-sha256 d0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0 --lineage "$E/payload/WEIGHTS_06_E40.json" --epoch 40 --require-epochs 40 > "$L/sup.stdout" 2> "$L/sup.stderr"
RC=$?
date -u +%s.%N > "$L/t_exit_unix"
echo "$RC" > "$L/sup.rc"
echo "SUP_RC $RC"
nvidia-smi -i $GPU1 --query-gpu=timestamp,memory.used,utilization.gpu --format=csv > "$L/release_gpu.csv" 2>&1
nvidia-smi -i $GPU1 --query-compute-apps=pid,used_memory --format=csv > "$L/release_apps.csv" 2>&1
date -u +%s.%N > "$L/t_release_unix"
CMP=none
if [ -f "$OUT/SUMMARY_MIG.json" ]; then
  timeout 900s env CUDA_VISIBLE_DEVICES= $PY -B "$E/tools/compare_mig_r3.py" "$OUT" - - - - "$OUT/COMPARE.json" > "$L/compare.stdout" 2> "$L/compare.stderr"
  CMP=$?
fi
echo "COMPARE_RC $CMP"
: > "$L/write_speed.txt"
mkdir -p "$E/write_test" /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_118_c1_write_test
for k in 1 2 3; do
  S=$OUT/w/formal_formal_w00.npz
  for D in "$E/write_test" /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_118_c1_write_test; do
    echo "TO $D pass $k bytes $(stat -c %s "$S")" >> "$L/write_speed.txt"
    dd if="$S" of="$D/formal_$k.npz" bs=4M conv=fsync 2>> "$L/write_speed.txt"
  done
done
LEFT=$(tail -n +2 "$L/release_apps.csv" | tr -d '[:space:]')
if [ -z "$LEFT" ]; then REL=true; else REL=false; fi
echo '{"started": true, "sup_rc": '"$RC"', "compare_rc": "'"$CMP"'", "gpu1_released": '"$REL"'}' > "$L/CHAIN_DONE.json"
CHAIN
sha256sum "$L/chain.sh"
setsid nohup bash "$L/chain.sh" > "$L/chain.log" 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 20
cat "$L/chain.log"
cut -c1-600 "$L/sup.stdout"
tail -c 1200 "$L/sup.stderr"
echo LAUNCH_118_DONE
