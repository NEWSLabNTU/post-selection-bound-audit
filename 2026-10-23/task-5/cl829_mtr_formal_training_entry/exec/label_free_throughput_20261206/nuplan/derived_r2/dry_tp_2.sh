nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,utilization.gpu --format=csv
set -eu
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
free -b
AVAIL=$(free -b | awk '/^Mem:/{print $7}')
test "$AVAIL" -ge 17179869184
test -d "$R/tree_2"
test ! -e "$R/dry_02"
mkdir -p "$R/home" "$R/tmp_dry2" "$R/cache"
cd "$R/tree_2/label_free_entry/throughput"
set +e
timeout -k 15s 900s env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES= PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_dry2 TMP=$R/tmp_dry2 TEMP=$R/tmp_dry2 XDG_CACHE_HOME=$R/cache XDG_CONFIG_HOME=$R/cache XDG_DATA_HOME=$R/cache MPLCONFIGDIR=$R/cache CUDA_CACHE_PATH=$R/cache TORCH_HOME=$R/cache TORCH_EXTENSIONS_DIR=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u dry_tp.py $R/dry_02 $R/tree_2/plan/PLAN_TP_REAL.json /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24 /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl > $R/dry_02.stdout 2> $R/dry_02.stderr
rc=$?
echo "DRY_RC=$rc"
tail -c 6000 $R/dry_02.stdout
tail -c 4000 $R/dry_02.stderr
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
exit "$rc"
