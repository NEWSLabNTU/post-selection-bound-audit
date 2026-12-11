set -eu
root=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(cat "$root/R2_RC")" = 0
test "$(cat "$root/R2_PASS")" = 1
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
nice -n 19 "$py" -B "$root/code/inspect_r2.py" "$root/private"
