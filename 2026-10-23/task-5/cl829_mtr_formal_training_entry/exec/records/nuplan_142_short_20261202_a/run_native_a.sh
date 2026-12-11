set -eu
cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a
nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current,memory.free --format=csv
test "$(nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current --format=csv,noheader)" = "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, Disabled"
test -z "$(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader)"
vmstat 1 2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
set +e
timeout -k 20s 1200s env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/home TMPDIR=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/tmp TMP=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/tmp TEMP=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/tmp XDG_CACHE_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache XDG_CONFIG_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache XDG_DATA_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache MPLCONFIGDIR=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache CUDA_CACHE_PATH=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache TORCH_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache TORCH_EXTENSIONS_DIR=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u -I -S entry/entry_launcher.py --mode segment --config /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/s2_bound.json --config-sha256 d7ca9cce2a542ae129f19c3373ce9b314d51ffb1d7ab9206c7a7e1c9d133605e > stdout.log 2> stderr.log
rc=$?
vmstat 1 2
tail -c 7500 stdout.log
tail -c 7500 stderr.log >&2
nvidia-smi -i 1 --query-compute-apps=pid --format=csv
exit "$rc"
