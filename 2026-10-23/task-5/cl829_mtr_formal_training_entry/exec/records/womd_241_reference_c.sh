set -euo pipefail
umask 077
nvidia-smi
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
uuid=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
expected=cce85a32eb70f7c3f54949652c4d554efa5c9042911090dde3f0d9d21fe3d227
cd -- "$root"
printf '%s  %s\n' "$expected" reference_c.json | sha256sum -c -
snapshot=$(nvidia-smi -i "$uuid" --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
printf 'CL829_REF_C_GPU_PRE %s\n' "$snapshot"
free=$(printf '%s\n' "$snapshot" | awk -F ', ' -v id="$uuid" '$1==id {print $2}')
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 22528 ]]
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
set +e
/usr/bin/timeout -k 20s 1200s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$root/home" TMPDIR="$root/tmp" TMP="$root/tmp" TEMP="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" TORCH_HOME="$root/cache" TORCH_EXTENSIONS_DIR="$root/cache" CUDA_CACHE_PATH="$root/cache" CUDA_VISIBLE_DEVICES="$uuid" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled /home/thsxw/cl870_mtr_5090_short/venv/bin/python -I -S -B "$root/archive_entry_r2/entry_launcher.py" --mode resume --config "$root/reference_c.json" --config-sha256 "$expected" --resume-checkpoint "$root/reference_a/checkpoints/epoch=001-b791387bf18ff4649.ckpt" --resume-sha256 60136ed7f259ae397dff6340118601e0d98b762b05eaaef682e1c74d503940d0 --resume-run-id 791387bf18ff4649a0968e3fb6ff4724 --resume-root-id cl829-womd-241-reference-a > "$root/reference_c_stdout.txt" 2> "$root/reference_c_stderr.txt"
rc=$?
set -e
printf 'CL829_REF_C_EXIT %s\n' "$rc"
sha256sum "$root/reference_c_stdout.txt" "$root/reference_c_stderr.txt"
cat "$root/reference_c_stdout.txt"
cat "$root/reference_c_stderr.txt" >&2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exit "$rc"
