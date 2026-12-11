set -eu
cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_c
nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current,memory.free --format=csv
test "$(nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current --format=csv,noheader)" = "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, Disabled"
test -z "$(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader)"
vmstat 1 2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
set +e
timeout -k 20s 1200s env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe PYTHONHASHSEED=20261006 PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/home TMPDIR=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/tmp TMP=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/tmp TEMP=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/tmp XDG_CACHE_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache XDG_CONFIG_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache XDG_DATA_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache MPLCONFIGDIR=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache CUDA_CACHE_PATH=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache TORCH_HOME=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache TORCH_EXTENSIONS_DIR=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl464/venv310/bin/python -B -u -I -S /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/entry/entry_launcher.py --mode resume --config /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_c/s2_bound.json --config-sha256 3ae52701519b112985468be18260c68b46bda44c22deeb8ed0c0a21e42e92966 --resume-checkpoint /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/ref_a/runs/cl829-nuplan-142-short-ref_a-a/checkpoints/epoch=001-b1e7a797011844866.ckpt --resume-sha256 883ba6438a63b08c8c97033b22d51e1b72fba2f01e09c01106ee981ba2c711ce --resume-run-id 1e7a797011844866a7d6ee8a9ebcd343 --resume-root-id cl829-nuplan-142-short-ref_a-a > stdout.log 2> stderr.log
rc=$?
vmstat 1 2
tail -c 7500 stdout.log
tail -c 7500 stderr.log >&2
nvidia-smi -i 1 --query-compute-apps=pid --format=csv
exit "$rc"
