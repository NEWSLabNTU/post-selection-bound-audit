set -euo pipefail
umask 077
nvidia-smi
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
uuid=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
expected=0cc3f1b1f1f8cbdab158f592b9921276b52b33db0e062b2001cef5864d8b1342
cd -- "$root"
printf '%s  %s\n' "$expected" s2_bound.json | sha256sum -c -
snapshot=$(nvidia-smi -i "$uuid" --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
printf 'CL829_S2_R2_GPU_PRE %s\n' "$snapshot"
free=$(printf '%s\n' "$snapshot" | awk -F ', ' -v id="$uuid" '$1==id {print $2}')
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 22528 ]]
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
set +e
/usr/bin/timeout -k 20s 1200s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$root/home" TMPDIR="$root/tmp" TMP="$root/tmp" TEMP="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" TORCH_HOME="$root/cache" TORCH_EXTENSIONS_DIR="$root/cache" CUDA_CACHE_PATH="$root/cache" CUDA_VISIBLE_DEVICES="$uuid" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONHASHSEED=20261006 CUDA_DEVICE_ORDER=PCI_BUS_ID CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B -u "$root/run_womd_s2_241_r2.py" "$expected" > "$root/s2_bound_stdout.txt" 2> "$root/s2_bound_stderr.txt"
rc=$?
set -e
printf 'CL829_S2_R2_EXIT %s\n' "$rc"
sha256sum "$root/s2_bound_stdout.txt" "$root/s2_bound_stderr.txt"
cat "$root/s2_bound_stdout.txt"
cat "$root/s2_bound_stderr.txt" >&2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exit "$rc"
