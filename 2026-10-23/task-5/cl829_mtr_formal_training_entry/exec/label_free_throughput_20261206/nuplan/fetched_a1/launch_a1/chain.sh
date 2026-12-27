set -u
A=$1
ORIGIN=$2
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
T=$R/tree_4
L=$R/launch_$A
OUT=$R/run_$A
CTRL=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006
RUN06=/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002
mkdir -p "$R/home" "$R/cache" "$R/tmp_$A"
EXTRA=""
HARD=2670
if [ "$ORIGIN" != "none" ]; then
  NOW=$(date +%s)
  HARD=$(( ${ORIGIN%.*} + 2655 - NOW ))
  EXTRA="--budget-origin-unix $ORIGIN"
fi
echo "HARD_LIMIT_S $HARD ORIGIN $ORIGIN"
if [ "$HARD" -lt 300 ]; then
  echo "NO_START remaining budget $HARD s"
  echo '{"started": false, "remaining_s": '"$HARD"'}' > "$L/CHAIN_DONE.json"
  exit 4
fi
cd "$T/label_free_entry/throughput"
date -u +%s.%N > "$L/t_start_unix"
timeout -k 15s "${HARD}s" env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_$A TMP=$R/tmp_$A TEMP=$R/tmp_$A XDG_CACHE_HOME=$R/cache XDG_CONFIG_HOME=$R/cache XDG_DATA_HOME=$R/cache MPLCONFIGDIR=$R/cache CUDA_CACHE_PATH=$R/cache TORCH_HOME=$R/cache TORCH_EXTENSIONS_DIR=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u entry_tp.py throughput --mode real --seed 20261006 --input "$T/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e --out "$OUT" --plan "$T/plan/PLAN_TP_REAL.json" --plan-sha256 7fa5fb7dfe3979f5d92d5941a09d4f4cc643468f9dbe0fc47beba368ec549a55 --entry-dir /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry --formal-config "$CTRL/MTR_NUPLAN_S20261006_NAS_A0002.json" --formal-config-sha256 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24 --lineage "$RUN06/RUN_LINEAGE.jsonl" --epoch 40 --require-epochs 40 --device cuda:0 --gpu-index 1 $EXTRA > "$L/tp.stdout" 2> "$L/tp.stderr"
RC=$?
date -u +%s.%N > "$L/t_exit_unix"
echo "$RC" > "$L/tp.rc"
echo "TP_RC $RC"
nvidia-smi -i 1 --query-gpu=timestamp,uuid,pci.bus_id,memory.used,utilization.gpu --format=csv > "$L/release_gpu.csv" 2>&1
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv > "$L/release_apps.csv" 2>&1
date -u +%s.%N > "$L/t_release_unix"
RB=none
if [ -f "$OUT/SUMMARY.json" ]; then
  timeout -k 15s 1800s env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES= PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_$A TMP=$R/tmp_$A TEMP=$R/tmp_$A XDG_CACHE_HOME=$R/cache XDG_CONFIG_HOME=$R/cache XDG_DATA_HOME=$R/cache MPLCONFIGDIR=$R/cache CUDA_CACHE_PATH=$R/cache TORCH_HOME=$R/cache TORCH_EXTENSIONS_DIR=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u readback_tp.py "$OUT" > "$L/readback.stdout" 2> "$L/readback.stderr"
  RB=$?
fi
date -u +%s.%N > "$L/t_readback_end_unix"
echo "READBACK_RC $RB"
echo '{"started": true, "tp_rc": '"$RC"', "readback_rc": "'"$RB"'"}' > "$L/CHAIN_DONE.json"
