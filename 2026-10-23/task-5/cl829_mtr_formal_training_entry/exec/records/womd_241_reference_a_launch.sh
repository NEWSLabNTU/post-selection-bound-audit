set -euo pipefail
umask 077
nvidia-smi
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
uuid=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
expected=9988dad3aae68f4573e6a437d02966baa74e845b75482a266911d0fd7fc4c336
cd -- "$root"
printf '%s  %s\n' "$expected" reference_a_launch.json | sha256sum -c -
snapshot=$(nvidia-smi -i "$uuid" --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
printf 'CL829_REF_A_GPU_PRE %s\n' "$snapshot"
free=$(printf '%s\n' "$snapshot" | awk -F ', ' -v id="$uuid" '$1==id {print $2}')
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 22528 ]]
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
set +e
/usr/bin/timeout -k 20s 1200s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$root/home" TMPDIR="$root/tmp" TMP="$root/tmp" TEMP="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" TORCH_HOME="$root/cache" TORCH_EXTENSIONS_DIR="$root/cache" CUDA_CACHE_PATH="$root/cache" CUDA_VISIBLE_DEVICES="$uuid" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl870_mtr_5090_short/venv/bin/python -I -S -B "$root/archive_entry_r2/entry_launcher.py" --mode segment --config "$root/reference_a_launch.json" --config-sha256 "$expected" > "$root/reference_a_launch_stdout.txt" 2> "$root/reference_a_launch_stderr.txt"
rc=$?
set -e
printf 'CL829_REF_A_EXIT %s\n' "$rc"
sha256sum "$root/reference_a_launch_stdout.txt" "$root/reference_a_launch_stderr.txt"
cat "$root/reference_a_launch_stdout.txt"
cat "$root/reference_a_launch_stderr.txt" >&2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exit "$rc"
