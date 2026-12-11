#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
umask 077
root='/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2'
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
boot='import pathlib,runpy,sys; p=sys.argv.pop(1); sys.path.insert(0,str(pathlib.Path(p).parent)); runpy.run_path(p,run_name="__main__")'
package='/home/thsxw/cl131/formal_s20261007/code'
source='/home/thsxw/cl417_exposure/cl799_train_20261130_01'
targets_sha='0d71a61257641c58caa83042de6caf477616990526f22093bb3c4cabb24e6245'
receipt_sha='586e023eb25fb6b1b375453ec8bf216ecd1a898b20bbf5659ae90ee9194c3fb0'
history_sha='9dd3ff5ab164b290b894b9f15e26fd5fc118f155dd8d8a6f588598759cf5939f'

(cd "$root" && sha256sum --check INPUTS.sha256)
grep -q '^P1_PREFLIGHT_PASS ' "$root/records/p1.stdout.txt"
grep -q '^CL826_SCORE_SYNTHETIC_PASS ' "$root/records/score_synthetic.stdout.txt"
printf '%s  %s\n' "$targets_sha" "$root/incoming/training_targets.zip" "$receipt_sha" "$root/incoming/targets.pass.json" "$history_sha" "$root/incoming/history.pass.json" | sha256sum --check
[[ ! -e "$root/score" && ! -L "$root/score" ]]
mkdir -m 700 "$root/score_control"
set -o noclobber
cat > "$root/score_control/worker.sh" <<'CL826_SCORE_WORKER'
set -uo pipefail
root=$1
py=$2
boot=$3
package=$4
source=$5
targets_sha=$6
receipt_sha=$7
history_sha=$8
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
export TMPDIR="$root/score_control"
umask 077
date --iso-8601=seconds
printf 'SCORE_WORKER_START pid=%s boot=%s\n' "$$" "$(cat /proc/sys/kernel/random/boot_id)"
nice -n 12 "$py" -I -B -u -c "$boot" "$root/code/cl826_score_train.py" score \
  --package "$package" --source "$source" --output "$root/score" --incoming "$root/incoming" \
  --targets-sha256 "$targets_sha" --receipt-sha256 "$receipt_sha" --history-sha256 "$history_sha" \
  --partition-size 128 --workers 8
rc=$?
printf 'EXIT %s %s\n' "$rc" "$(date --iso-8601=seconds)"
printf '%s\n' "$rc" > "$root/score_control/exit_code"
exit "$rc"
CL826_SCORE_WORKER
bash -n "$root/score_control/worker.sh"
nohup setsid bash "$root/score_control/worker.sh" "$root" "$py" "$boot" "$package" "$source" "$targets_sha" "$receipt_sha" "$history_sha" </dev/null \
  > "$root/score_control/stdout.txt" 2> "$root/score_control/stderr.txt" &
printf '%s\n' "$!" > "$root/score_control/spawn.pid"
printf 'CL826_SCORE_REQUESTED root=%s pid=%s\n' "$root" "$!"
