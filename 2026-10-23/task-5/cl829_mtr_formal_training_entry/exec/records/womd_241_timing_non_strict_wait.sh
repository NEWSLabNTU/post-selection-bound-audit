set -euo pipefail
umask 077
nvidia-smi
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
uuid=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
expected=f4a422f7ef916829cb8844eaf312dcd0f9b77ad3d9b3510e4d04df8104bd8ce9
cd -- "$root"
printf '%s  %s\n' "$expected" timing_non_strict_wait.json | sha256sum -c -
snapshot=$(nvidia-smi -i "$uuid" --query-gpu=uuid,memory.free --format=csv,noheader,nounits)
printf 'CL829_TIMING_NON_STRICT_GPU_PRE %s\n' "$snapshot"
free=$(printf '%s\n' "$snapshot" | awk -F ', ' -v id="$uuid" '$1==id {print $2}')
[[ "$free" =~ ^[0-9]+$ && "$free" -ge 22528 ]]
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
ps -u thsxw -o pid,comm,pcpu --sort=-pcpu | sed -n '1,16p'
set +e
/usr/bin/timeout -k 20s 4800s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin LD_LIBRARY_PATH=/usr/local/cuda-12.8/lib64 HOME="$root/home" TMPDIR="$root/tmp" TMP="$root/tmp" TEMP="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" TORCH_HOME="$root/cache" TORCH_EXTENSIONS_DIR="$root/cache" CUDA_CACHE_PATH="$root/cache" CUDA_VISIBLE_DEVICES="$uuid" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled CL829_ARCHIVE_WAIT_SECONDS=1800 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -I -S -B "$root/native_entry_archive_wait/entry_launcher.py" --mode segment --config "$root/timing_non_strict_wait.json" --config-sha256 "$expected" > "$root/timing_non_strict_stdout.txt" 2> "$root/timing_non_strict_stderr.txt"
rc=$?
set -e
printf 'CL829_TIMING_NON_STRICT_EXIT %s\n' "$rc"
sha256sum "$root/timing_non_strict_stdout.txt" "$root/timing_non_strict_stderr.txt"
cat "$root/timing_non_strict_stdout.txt"
cat "$root/timing_non_strict_stderr.txt" >&2
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
ps -u thsxw -o pid,comm,pcpu --sort=-pcpu | sed -n '1,16p'
exit "$rc"
