#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
umask 077
root='/home/thsxw/cl826_pc_train_scoring_20261201_02'
py='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
boot='import pathlib,runpy,sys; p=sys.argv.pop(1); sys.path.insert(0,str(pathlib.Path(p).parent)); runpy.run_path(p,run_name="__main__")'
package='/home/thsxw/cl799_train_cache_20261130_01/tool_package'
cache='/home/thsxw/cl799_train_cache_20261130_01/cache'
windows='/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01/windows.csv'

(cd "$root" && sha256sum --check INPUTS.sha256)
grep -q '^P2_SYNTHETIC_PASS ' "$root/records/p2_synthetic.stdout.txt"
mkdir -m 700 "$root/capture_control"
set -o noclobber
cat > "$root/capture_control/worker.sh" <<'CL826_CAPTURE_WORKER'
set -uo pipefail
root=$1
py=$2
boot=$3
package=$4
cache=$5
windows=$6
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
export TMPDIR="$root/capture_control"
umask 077
date --iso-8601=seconds
printf 'CAPTURE_START pid=%s boot=%s
' "$$" "$(cat /proc/sys/kernel/random/boot_id)"
nice -n 12 "$py" -I -B -u -c "$boot" "$root/code/cl826_capture_targets.py" capture   --package "$package" --cache "$cache" --windows "$windows" --output "$root/capture"
rc=$?
printf 'EXIT %s %s
' "$rc" "$(date --iso-8601=seconds)"
printf '%s
' "$rc" > "$root/capture_control/exit_code"
exit "$rc"
CL826_CAPTURE_WORKER
bash -n "$root/capture_control/worker.sh"
nohup setsid bash "$root/capture_control/worker.sh" "$root" "$py" "$boot" "$package" "$cache" "$windows" </dev/null   > "$root/capture_control/stdout.txt" 2> "$root/capture_control/stderr.txt" &
printf '%s
' "$!" > "$root/capture_control/spawn.pid"
printf 'CL826_CAPTURE_REQUESTED root=%s pid=%s
' "$root" "$!"
